#!/usr/bin/env python3
"""Launch Claude Code in the night profile: sourced asks become denies, and nothing waits for a person.

An unattended session starts Claude Code through this launcher
(`python3 ~/.claude/night.py`, followed by the arguments a normal `claude` call
would take; plans/changes/night-stall-guard). It reads the explicit permission
rules of the supported settings scopes — the user settings under
`$CLAUDE_CONFIG_DIR` (else `~/.claude`), the current Git worktree's
`.claude/settings.json` and the optional `.claude/settings.local.json` beside
it; outside Git the working directory is the project root — and writes a
private overlay that repeats their denies and turns every sourced ask rule into
a deny. The overlay also carries the allow rules of the fragment beside this
file (`night-settings.json`, plans/changes/night-allow-list): the recorded
shell commands and the user-level path reads, and — only when Git identifies
the worktree's origin, by host, owner and repository name, as a repository
listed under `nightRepositories` in the fragment — the Edit and Write rules for
the worktree's absolute root, spelled in Claude Code's absolute `//` form;
everywhere else those repository rules are omitted. The overlay carries nothing
else: inherited non-permission settings stay in their native layers, and
Claude Code still reads them there. It then starts `claude --settings <overlay>
--permission-mode dontAsk` with the remaining arguments as an argv list, waits
for the child, removes the overlay and forwards the child's exit status. The
child's environment carries `HARNESS_UNATTENDED=1`, so the agent-policy hook
(`scripts/agent_policy_hooks.py`) turns an ask into a deny as well
(plans/changes/agent-policy-list). The installed copy under `~/.claude` takes
this on only when the maintainer reinstalls it (`tools/claude-code/install.sh`).

An unattended session cannot answer a permission question, so the profile
refuses instead of waiting. The launch stops before `claude` runs when a
present settings file cannot be read or parsed — a half-read profile could
silently lose a brake — when the fragment itself is malformed, and when an
argument would replace the profile (`--settings`, `--permission-mode`,
`--dangerously-skip-permissions`, in `--flag value` and `--flag=value` form).
Everything from the first `--` on is prompt text: the checks run on the options
before the separator only, so a prompt that begins with a profile flag reaches
the interactive session as text. No source setting is ever rewritten.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CLAUDE = "claude"
LOCAL_SETTINGS = ".claude/settings.local.json"
PROJECT_SETTINGS = ".claude/settings.json"
USER_SETTINGS = "settings.json"
FRAGMENT_NAME = "night-settings.json"

# Arguments that would silently replace or bypass the night profile.
PROFILE_FLAGS = ("--settings", "--permission-mode", "--dangerously-skip-permissions")

# The signal the agent-policy hook reads: an unattended run, where every ask is a deny.
UNATTENDED = {"HARNESS_UNATTENDED": "1"}

# The placeholder in the fragment's repository rules. `night.py` expands it to
# the worktree's absolute root in Claude Code's absolute `//` form — a single
# leading slash would be read relative to the overlay file and never match
# (measured 2026-11-16T22:55Z, run 2026-11-16-a) — and only after Git
# identified the origin as a repository the fragment lists; elsewhere the
# repository rules are omitted.
WORKTREE_PLACEHOLDER = "__NIGHT_WORKTREE_ROOT__"
WORKTREE_RULES = (f"Edit(//{WORKTREE_PLACEHOLDER}/**)", f"Write(//{WORKTREE_PLACEHOLDER}/**)")

# The fragment's list of repositories whose checkouts receive the worktree rules.
REPOSITORIES_KEY = "nightRepositories"

# Origin spellings that are the same identity: `git@github.com:owner/name.git`,
# `ssh://git@github.com/owner/name.git` and `https://github.com/owner/name`
# (optionally `.git`, a port, a userinfo). Anything else — a local path, a
# deeper URL — parses as nothing and matches no listed repository.
_URL_ORIGIN = re.compile(r"^(?:ssh|https?|git)://(?:[^@/]+@)?([^/:]+)(?::[0-9]+)?/([^/]+)/([^/]+?)(?:\.git)?/?$")
_SCP_ORIGIN = re.compile(r"^(?:[^@/]+@)?([^:/]+):([^/]+)/([^/]+?)(?:\.git)?/?$")


def child_environment(base: dict[str, str] | None = None) -> dict[str, str]:
    """The child's environment: the launcher's own, marked unattended."""
    return {**(dict(os.environ) if base is None else base), **UNATTENDED}


class SettingsError(Exception):
    """A present settings file cannot be read or parsed; the profile would be built on a guess."""


def user_settings_path() -> Path:
    """The user settings file: under `$CLAUDE_CONFIG_DIR` when set, else `~/.claude`."""
    configured = os.environ.get("CLAUDE_CONFIG_DIR")
    return Path(configured) / USER_SETTINGS if configured else Path.home() / ".claude" / USER_SETTINGS


def project_root(cwd: Path) -> Path:
    """The current Git worktree's root, else the working directory itself."""
    try:
        done = subprocess.run(
            ["git", "-C", str(cwd), "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return cwd
    top = done.stdout.removesuffix("\n") if done.returncode == 0 else ""
    return Path(top) if top else cwd


def parse_origin_url(url: str) -> tuple[str, str, str] | None:
    """(host, owner, name) from an SSH or HTTPS origin spelling, else None."""
    text = url.strip()
    for pattern in (_URL_ORIGIN, _SCP_ORIGIN):
        matched = pattern.match(text)
        if matched:
            return matched.group(1), matched.group(2), matched.group(3)
    return None


def origin_identity(root: Path) -> tuple[str, str, str] | None:
    """The worktree's origin as a repository identity, or None when Git gives none that parses."""
    try:
        worktree = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--is-inside-work-tree"],
            capture_output=True,
            text=True,
            check=False,
        )
        if worktree.returncode != 0 or worktree.stdout.strip() != "true":
            return None
        done = subprocess.run(
            ["git", "-C", str(root), "remote", "get-url", "origin"],
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return None
    if done.returncode != 0:
        return None
    return parse_origin_url(done.stdout.strip())


def repositories_from_fragment(fragment: dict) -> list[dict[str, str]]:
    """The repository identities the fragment covers, checked; ValueError on a malformed entry."""
    listed = fragment.get(REPOSITORIES_KEY, [])
    if not isinstance(listed, list):
        raise ValueError(f"the night settings fragment: '{REPOSITORIES_KEY}' is not a list")
    for entry in listed:
        if (
            not isinstance(entry, dict)
            or set(entry) != {"host", "owner", "name"}
            or not all(isinstance(entry[field], str) and entry[field] for field in ("host", "owner", "name"))
        ):
            raise ValueError(
                f"the night settings fragment: every '{REPOSITORIES_KEY}' entry carries exactly "
                "nonempty 'host', 'owner' and 'name' strings"
            )
    return listed


def repository_listed(identity: tuple[str, str, str], listed: list[dict[str, str]]) -> bool:
    """Whether the origin's host, owner and name name one repository the fragment lists."""
    host, owner, name = identity
    return any(
        entry["host"].casefold() == host.casefold() and entry["owner"] == owner and entry["name"] == name
        for entry in listed
    )


def load_settings(path: Path) -> dict | None:
    """A present settings file, parsed and shape-checked; None when absent; SettingsError on unreadable or malformed."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise SettingsError(f"cannot read {path}: {exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SettingsError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise SettingsError(f"{path} is not a JSON object")
    permissions = data.get("permissions")
    if permissions is not None and not isinstance(permissions, dict):
        raise SettingsError(f"{path}: 'permissions' is not an object")
    if isinstance(permissions, dict):
        for kind in ("ask", "deny"):
            rules = permissions.get(kind)
            if rules is not None and (not isinstance(rules, list) or not all(isinstance(r, str) for r in rules)):
                raise SettingsError(f"{path}: 'permissions.{kind}' is not a list of strings")
    return data


def checked_allow(rules: object) -> list[str]:
    """The fragment's allow rules, checked; ValueError when they are not a list of strings."""
    if rules is None:
        return []
    if not isinstance(rules, list) or not all(isinstance(rule, str) for rule in rules):
        raise ValueError("the night settings fragment: 'permissions.allow' is not a list of strings")
    for rule in rules:
        if WORKTREE_PLACEHOLDER in rule and rule not in WORKTREE_RULES:
            raise ValueError(
                "the night settings fragment: the worktree placeholder stands only in "
                f"{WORKTREE_RULES[0]} or {WORKTREE_RULES[1]}, not in {rule!r}"
            )
    return list(rules)


def expand_worktree_rule(rule: str, worktree_root: Path | None) -> str:
    """One allow rule: the placeholder becomes the absolute `//` root, or the rule is omitted."""
    if WORKTREE_PLACEHOLDER not in rule:
        return rule
    if worktree_root is None:
        return ""
    root = str(worktree_root).lstrip("/")
    if not root or any(char in root for char in "()*"):
        raise ValueError(f"unsafe worktree path for permission rule: {worktree_root}")
    return rule.replace(WORKTREE_PLACEHOLDER, root)


def build_overlay(fragment: dict, layers: list[dict], worktree_root: Path | None = None) -> dict:
    """The night overlay: the fragment's allow rules, plus every existing deny and every sourced ask as a deny.

    The fragment's allow rules pass through, except the worktree rules: they carry the
    `__NIGHT_WORKTREE_ROOT__` placeholder and are expanded to the worktree's absolute root only
    when `worktree_root` names it — the caller passes it only after Git identified the origin as a
    listed repository — and are omitted otherwise. Sourced asks are never carried as asks and no
    blanket allow is added; the deny order follows the layers, each layer's denies before its asks,
    duplicates taken once. A malformed fragment raises ValueError before anything launches.
    """
    overlay = json.loads(json.dumps(fragment))
    permissions = overlay.setdefault("permissions", {})
    if not isinstance(permissions, dict):
        raise ValueError("the night settings fragment: 'permissions' is not an object")
    asks = permissions.get("ask")
    if asks:
        raise ValueError(f"the night settings fragment must not carry ask rules: {asks}")
    permissions.pop("ask", None)
    allow = checked_allow(permissions.pop("allow", None))
    expanded = [rule for rule in (expand_worktree_rule(rule, worktree_root) for rule in allow) if rule]
    if expanded:
        permissions["allow"] = expanded
    deny = list(permissions.get("deny", []))
    for layer in layers:
        sourced = layer.get("permissions") or {}
        for kind in ("deny", "ask"):
            for rule in sourced.get(kind) or []:
                if rule not in deny:
                    deny.append(rule)
    permissions["deny"] = deny
    overlay.pop(REPOSITORIES_KEY, None)
    return overlay


def split_options_and_prompt(argv: list[str]) -> tuple[list[str], list[str] | None]:
    """Split at the first `--`: the checked options before it, the prompt text after it.

    None as the second part means no separator was given. Everything after the
    separator is prompt text and is never checked against the profile flags.
    """
    if "--" in argv:
        cut = argv.index("--")
        return argv[:cut], argv[cut + 1 :]
    return argv, None


def profile_conflict(argv: list[str]) -> str | None:
    """The first argument that would replace or bypass the profile, or None."""
    for arg in argv:
        for flag in PROFILE_FLAGS:
            if arg == flag or arg.startswith(flag + "="):
                return arg
    return None


def main(argv: list[str] | None = None) -> int:
    """Build the overlay and run Claude Code with it; the child's exit status, or the launcher's own refusal."""
    argv = list(sys.argv[1:] if argv is None else argv)
    checked, passthrough = split_options_and_prompt(argv)
    conflict = profile_conflict(checked)
    if conflict is not None:
        print(
            f"night.py refuses {conflict}: the night profile fixes its own settings, mode and bypass flags",
            file=sys.stderr,
        )
        return 2

    root = project_root(Path.cwd())
    layer_paths = [user_settings_path(), root / PROJECT_SETTINGS, root / LOCAL_SETTINGS]
    try:
        layers = [data for path in layer_paths if (data := load_settings(path)) is not None]
    except SettingsError as exc:
        print(f"night.py: {exc}", file=sys.stderr)
        return 3

    fragment_path = Path(__file__).resolve().with_name(FRAGMENT_NAME)
    try:
        fragment = json.loads(fragment_path.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"night.py: cannot read the night settings fragment {fragment_path}: {exc}", file=sys.stderr)
        return 3
    except json.JSONDecodeError as exc:
        print(f"night.py: the night settings fragment {fragment_path} is not valid JSON: {exc}", file=sys.stderr)
        return 3
    if not isinstance(fragment, dict):
        print(f"night.py: the night settings fragment {fragment_path} is not a JSON object", file=sys.stderr)
        return 3
    try:
        listed = repositories_from_fragment(fragment)
        identity = origin_identity(root)
        worktree_root = root if identity is not None and repository_listed(identity, listed) else None
        overlay = build_overlay(fragment, layers, worktree_root)
    except ValueError as exc:
        print(f"night.py: {exc}", file=sys.stderr)
        return 3

    overlay_dir = Path(tempfile.mkdtemp(prefix="claude-night-"))
    try:
        overlay_path = overlay_dir / "settings.json"
        overlay_path.write_text(json.dumps(overlay, indent=2) + "\n", encoding="utf-8")
        prompt_argv = list(checked)
        if passthrough is not None:
            prompt_argv += ["--", *passthrough]
        try:
            done = subprocess.run(
                [CLAUDE, "--settings", str(overlay_path), "--permission-mode", "dontAsk", *prompt_argv],
                env=child_environment(),
            )
        except FileNotFoundError:
            print("night.py: 'claude' was not found on the PATH", file=sys.stderr)
            return 127
        except OSError as exc:
            print(f"night.py: cannot launch 'claude': {exc}", file=sys.stderr)
            return 127
        return done.returncode if done.returncode >= 0 else 128 - done.returncode
    finally:
        shutil.rmtree(overlay_dir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
