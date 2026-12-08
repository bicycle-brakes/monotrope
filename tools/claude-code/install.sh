#!/bin/bash
# Install the maintainer's Claude Code session display into the calling
# profile: $CLAUDE_CONFIG_DIR, else ~/.claude. The /night entry point
# (night_session.py) and the dispatch module it imports are copied from
# scripts/ beside the night launcher, so /night works in any directory.
#
#   tools/claude-code/install.sh           copy the files, merge settings.json
#   tools/claude-code/install.sh --check   say what differs; change nothing
#
# This directory and the repository scripts/ directory are the sources. Reinstall after changes; a file
# edited only in ~/.claude is overwritten by the next install. --check shows
# that first, and every file an install replaces is kept beside it as
# <name>.bak-<timestamp>.
#
# settings.json is merged, not replaced: statusLine is set, and each hook of
# ./settings.json is added unless a hook with the same command is there
# already. Everything else in the file is left as it is.

set -euo pipefail

src=$(cd "$(dirname "$0")" && pwd)
dst="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
repo_scripts="$src/../../scripts"
stamp=$(date +%Y%m%d-%H%M%S)
files=(
  statusline.sh
  night.py
  night_session.py
  terminal_dispatch.py
  night-settings.json
  hooks/recap.sh
  hooks/handover.sh
  hooks/parallel-sessions.sh
  hooks/session-scan.sh
  hooks/tracker-trust.sh
  commands/night.md
  skills/handover/SKILL.md
)

source_file() {
  case "$1" in night_session.py|terminal_dispatch.py) printf '%s/%s' "$repo_scripts" "$1" ;; *) printf '%s/%s' "$src" "$1" ;; esac
}

for tool in jq git perl; do
  command -v "$tool" >/dev/null || { echo "missing: $tool (required)" >&2; exit 2; }
done
missing_scripts=0
for required in night_session.py terminal_dispatch.py; do
  if [ ! -f "$repo_scripts/$required" ]; then
    echo "missing: $repo_scripts/$required (required)" >&2
    missing_scripts=1
  fi
done
[ "$missing_scripts" -eq 0 ] || exit 2
command -v claude >/dev/null || echo "note: 'claude' not on PATH — the rolling recap and the session note stay empty"
command -v bd >/dev/null || echo "note: 'bd' not on PATH — the beads line stays hidden"

# The tracker trust list (bead coding-harness-5ane.2), at the same path the
# tracker-trust helper reads: under an absolute, nonempty XDG_CONFIG_HOME,
# else $HOME/.config. An install never creates or seeds it.
trust_list_dir=${XDG_CONFIG_HOME:-}
case $trust_list_dir in
  '' | [^/]*) trust_list_dir=$HOME/.config ;;
esac
trust_list=$trust_list_dir/coding-harness/trusted-repositories

# The settings as they would be after an install.
merged_settings() {
  { if [ -s "$dst/settings.json" ]; then cat "$dst/settings.json"; else echo '{}'; fi; } \
  | jq --arg dst "$dst" --arg home "$HOME" --slurpfile frag "$src/settings.json" '
    def profile_command: sub("^~/.claude/"; (($dst | @sh) + "/"));
    def commands($groups): [ $groups[]?.hooks[]?.command
      | if $dst == ($home + "/.claude") then profile_command else . end ];
    ($frag[0] | .statusLine.command |= profile_command
      | .hooks |= with_entries(.value |= map(.hooks |= map(.command |= profile_command)))) as $f
    | .statusLine = $f.statusLine
    | .hooks = reduce ($f.hooks | to_entries[]) as $e ((.hooks // {});
        (.[$e.key] // []) as $have
        | .[$e.key] = $have + [ $e.value[]
            | select(.hooks[0].command as $c | commands($have) | any(.[]; . == $c) | not) ])
  '
}

if [ "${1:-}" = "--check" ]; then
  drift=0
  for f in "${files[@]}"; do
    if [ ! -e "$dst/$f" ]; then echo "missing    $dst/$f"; drift=1
    elif ! cmp -s "$(source_file "$f")" "$dst/$f"; then echo "differs    $dst/$f"; drift=1
    fi
  done
  if ! diff -q <(jq -S . "$dst/settings.json" 2>/dev/null || echo '{}') <(merged_settings | jq -S .) >/dev/null; then
    echo "differs    $dst/settings.json (status line or hooks)"; drift=1
  fi
  # An absent trust list is a note with the exact line to add, not drift: the
  # wrapper repositories simply stay untrusted until the person adds one.
  if [ ! -e "$trust_list" ]; then
    origin=$(git -C "$src" remote get-url origin 2>/dev/null) || origin=""
    echo "Hinweis    Keine Tracker-Vertrauensliste unter $trust_list"
    if [ -n "$origin" ]; then
      echo "           Eine Origin-URL pro Zeile hinzufügen; für dieses Repository diese Zeile:"
      echo "           $origin"
    else
      echo "           Eine Origin-URL pro Zeile hinzufügen"
    fi
  fi
  [ "$drift" -eq 0 ] && echo "in sync with $src"
  exit "$drift"
fi

backup_file() {
  local source=$1 backup="$1.bak-$stamp" suffix=0
  while [ -e "$backup" ] || [ -L "$backup" ]; do
    suffix=$((suffix + 1))
    backup="$source.bak-$stamp-$suffix"
  done
  cp -p "$source" "$backup"
  echo "kept       $backup"
}

for f in "${files[@]}"; do
  mkdir -p "$(dirname "$dst/$f")"
  if [ -e "$dst/$f" ] && ! cmp -s "$(source_file "$f")" "$dst/$f"; then
    backup_file "$dst/$f"
  fi
  cp "$(source_file "$f")" "$dst/$f"
  case "$f" in *.sh) chmod +x "$dst/$f" ;; esac
  echo "installed  $dst/$f"
done

new=$(merged_settings)
if [ ! -s "$dst/settings.json" ] || ! diff -q <(jq -S . "$dst/settings.json") <(printf '%s' "$new" | jq -S .) >/dev/null; then
  if [ -s "$dst/settings.json" ]; then backup_file "$dst/settings.json"; fi
  printf '%s\n' "$new" > "$dst/settings.json.tmp" && mv "$dst/settings.json.tmp" "$dst/settings.json"
  echo "merged     $dst/settings.json"
else
  echo "unchanged  $dst/settings.json"
fi
echo "Restart Claude Code (or open /hooks) for the hooks to take effect."
