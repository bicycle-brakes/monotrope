#!/usr/bin/env bash
# Setup script for the Claude Code cloud environment (lakeswitch-ai, adhd-relief,
# coding-harness). Pasted into the environment's "Setup script" field; it runs
# outside any checkout, so it carries the bd checksum itself. See README.md.
# Idempotent. Global tools always; per-repo steps only where the repo is checked out.
set -uo pipefail

export PATH="$HOME/.local/bin:$PATH"
BD_VERSION=1.3.4
BD_SHA256=175c26904bde3ff9168d2282ff6b56f17b17f60c22fa5acb3dacc9fb3465303a  # = tools/beads/checksums/beads_1.3.4_linux_amd64.tar.gz.sha256
BD_DEST="$HOME/.local/bin/bd-$BD_VERSION"

# 1. Python 3.12 for both venvs (lakeswitch-ai requires >=3.12,<3.13, coding-harness requires >=3.12)
uv python install 3.12

# 2. bd, pinned and checksum-verified (fail closed). An existing binary counts
# only when its first line is exactly "bd version <pin>"; it is not re-hashed.
BD_EXACT="^bd version ${BD_VERSION//./\\.}([[:space:]]|\$)"
if ! { [ -x "$BD_DEST" ] && "$BD_DEST" version 2>/dev/null | head -1 | grep -qE "$BD_EXACT"; }; then
  TMP="$(mktemp -d)"
  TARBALL="beads_${BD_VERSION}_linux_amd64.tar.gz"
  curl -fsSL -o "$TMP/$TARBALL" \
    "https://github.com/gastownhall/beads/releases/download/v${BD_VERSION}/${TARBALL}"
  if [ "$(sha256sum "$TMP/$TARBALL" | awk '{print $1}')" = "$BD_SHA256" ]; then
    tar -xzf "$TMP/$TARBALL" -C "$TMP"
    mkdir -p "$(dirname "$BD_DEST")"
    install -m 0755 "$(find "$TMP" -type f -name bd -perm -u+x | head -1)" "$BD_DEST"
  else
    echo "bd checksum mismatch, not installed" >&2
  fi
  rm -rf "$TMP"
fi

# 3. PATH for later shells
grep -q 'lakeswitch-ai/.venv/bin' "$HOME/.bashrc" 2>/dev/null || \
  echo 'export PATH="/home/user/lakeswitch-ai/.venv/bin:$HOME/.local/bin:$PATH"' >> "$HOME/.bashrc"

# 4. Per-repo steps, only if the repo is already cloned
R=/home/user/lakeswitch-ai
if [ -f "$R/requirements-ci.txt" ]; then
  # A venv confirmed to be 3.12 is kept; any other, unreadable ones included, is
  # replaced. Nothing is installed unless that replacement succeeded. The check
  # reads the version the venv records (pyvenv.cfg, written by uv or venv) and
  # runs nothing from inside the checkout.
  VENV_READY=1
  if ! { [ -x "$R/.venv/bin/python" ] && grep -Eq '^version(_info)?[[:space:]]*=[[:space:]]*3\.12\.' "$R/.venv/pyvenv.cfg" 2>/dev/null; }; then
    if ! rm -rf "$R/.venv"; then
      echo "could not remove $R/.venv, dependencies not installed" >&2
      VENV_READY=0
    elif ! uv venv --python 3.12 "$R/.venv"; then
      echo "could not create $R/.venv, dependencies not installed" >&2
      VENV_READY=0
    fi
  fi
  if [ "$VENV_READY" = 1 ]; then
    uv pip install --python "$R/.venv/bin/python" -r "$R/requirements-ci.txt"
    uv pip install --python "$R/.venv/bin/python" -e "$R"
  fi
fi

R=/home/user/coding-harness
if [ -f "$R/requirements-ci.txt" ]; then
  uv venv --allow-existing --python 3.12 "$R/.venv"
  uv pip install --python "$R/.venv/bin/python" --require-hashes -r "$R/requirements-ci.txt"
fi

# Tracker databases: read-only clone from refs/dolt/data; bootstrap touches two
# tracked files under .beads/, which are restored afterwards.
for R in /home/user/adhd-relief /home/user/coding-harness; do
  if [ -x "$R/tools/bd" ] && [ -x "$BD_DEST" ]; then
    chmod 700 "$R/.beads"
    (cd "$R" && BD_NON_INTERACTIVE=1 tools/bd bootstrap --yes) || echo "bd bootstrap failed in $R" >&2
    git -C "$R" checkout -- .beads/.gitignore .beads/config.yaml 2>/dev/null
  fi
done

exit 0
