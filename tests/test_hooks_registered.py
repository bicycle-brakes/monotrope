"""Every hook script is registered and every registration is runnable (RB-H4).

The rule is bidirectional, so the check measures both directions:

* every hook-location file is the target of at least one registration or a
  declared helper, and every declared helper is named by a registered target;
* every registration matches one of the supported command forms, its target is
  runnable (readable for an interpreter form, tracked with mode 100755 for a
  direct invocation), and the registrations as a whole equal the pinned
  inventory — a registration added, removed or retargeted fails the check.

The check never executes a hook and never reads host installation state: it
takes the repository root, the registration inventory and the helper list as
parameters. The real-repository test pins today's inventory and helper list;
every planted-fault test builds its own fixture tree with its own inventory and
helper list and asserts the named failure of its planted fault. A registration
command that matches no supported form is a failure, never a skip.

Enforcer of rule RB-H4 (rule set 9.0.0); the ramp valve
`hooks-registered-tests` closed when this file landed.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGELWERK = REPO_ROOT / "docs" / "governance" / "regelwerk.md"
VALVE_SCRIPT = REPO_ROOT / "scripts" / "ramp_valves.py"

sys.path.insert(0, str(REPO_ROOT / "scripts"))

from ramp_valves import REGEL_VENTILE, valves  # noqa: E402

# ---------------------------------------------------------------------------
# The check's vocabulary, pinned by the accepted spec
# ---------------------------------------------------------------------------

HOOK_DIRS = (".agents/hooks/", "tools/claude-code/hooks/", ".beads/hooks/")
SINGLE_HOOK_FILES = ("scripts/agent_policy_hooks.py", "tools/claude-code/statusline.sh")
REGISTRATION_FILES = (
    ".claude/settings.json",
    "tools/claude-code/settings.json",
    ".agents/hooks.json",
    ".codex/hooks.json",
)
HOOK_EVENTS = {
    "SessionStart",
    "SessionEnd",
    "UserPromptSubmit",
    "PreToolUse",
    "PostToolUse",
    "Notification",
    "Stop",
    "SubagentStop",
    "PreCompact",
    "PostCompact",
}
GIT_HOOK_NAMES = {
    "applypatch-msg",
    "pre-applypatch",
    "post-applypatch",
    "pre-commit",
    "pre-merge-commit",
    "prepare-commit-msg",
    "commit-msg",
    "post-commit",
    "pre-rebase",
    "post-checkout",
    "post-merge",
    "pre-push",
    "pre-receive",
    "update",
    "post-receive",
    "post-update",
    "push-to-checkout",
    "reference-transaction",
    "pre-auto-gc",
    "post-auto-gc",
    "post-rewrite",
    "sendemail-validate",
    "fsmonitor-watchman",
    "p4-changelist",
    "p4-prepare-changelist",
    "p4-post-changelist",
    "p4-pre-submit",
    "post-index-change",
}
INSTALLER = "tools/claude-code/install.sh"
INSTALLED_PREFIX = "tools/claude-code/"
EXEC_MODE = "100755"
REGULAR_MODES = {"100644", EXEC_MODE}
ENFORCER_REF = "tests/test_hooks_registered.py::test_every_hook_script_here_is_registered"

# Trailing argument words: each form may carry zero or more of these after the
# target — nothing else. `&&`, `;`, `|`, a redirection or a second program make
# the command an unknown form.
_ARG = r"[A-Za-z0-9_-]+"
_ARGS = rf"(?: {_ARG})*"
_INTERPRETER_RE = re.compile(rf'(bash|python3) "\$CLAUDE_PROJECT_DIR/([^"\s]+)"{_ARGS}')
_INSTALLED_RE = re.compile(rf"~/\.claude/([A-Za-z0-9._/-]+){_ARGS}")
_AGENTS_RE = re.compile(rf"\./hooks/([A-Za-z0-9._-]+){_ARGS}")
# The Antigravity prefix is a fixed literal of its form, so no second program
# can hide inside it.
_ANTIGRAVITY_RE = re.compile(
    rf"cd \.\. && \$\{{HARNESS_PYTHON:-\$\( \[ -x \.venv/bin/python \] "
    rf"&& printf \.venv/bin/python \|\| printf python3 \)\}} ([A-Za-z0-9._/-]+){_ARGS}"
)
_CODEX_RE = re.compile(rf'"\$\(git rev-parse --show-toplevel\)"/tools/bd codex-hook ({_ARG}){_ARGS}')


@dataclass(frozen=True)
class Registration:
    """One registration entry: where it stands, which event it serves, what runs."""

    file: str
    event: str
    command: str


# The inventory pinned as of this change (spec, terms: registration inventory).
# A registration that is added, removed or retargeted must move this list in
# the same pull request — that is what turns criterion 3 red.
REAL_INVENTORY: list[tuple[str, str, str]] = [
    (".claude/settings.json", "PreToolUse", "scripts/agent_policy_hooks.py"),
    (".claude/settings.json", "SessionStart", "tools/claude-code/hooks/beads-start.sh"),
    ("tools/claude-code/settings.json", "statusLine", "tools/claude-code/statusline.sh"),
    ("tools/claude-code/settings.json", "SessionStart", "tools/claude-code/hooks/handover.sh"),
    ("tools/claude-code/settings.json", "SessionStart", "tools/claude-code/hooks/parallel-sessions.sh"),
    ("tools/claude-code/settings.json", "UserPromptSubmit", "tools/claude-code/hooks/recap.sh"),
    ("tools/claude-code/settings.json", "UserPromptSubmit", "tools/claude-code/hooks/parallel-sessions.sh"),
    ("tools/claude-code/settings.json", "Stop", "tools/claude-code/hooks/recap.sh"),
    (".agents/hooks.json", "SessionStart", ".agents/hooks/session-start.sh"),
    (".agents/hooks.json", "PreToolUse", "scripts/agent_policy_hooks.py"),
    (".codex/hooks.json", "PostCompact", "tools/bd"),
    (".codex/hooks.json", "PreCompact", "tools/bd"),
    (".codex/hooks.json", "SessionStart", "tools/bd"),
    (".codex/hooks.json", "UserPromptSubmit", "tools/bd"),
    (".beads/hooks/", "post-checkout", ".beads/hooks/post-checkout"),
    (".beads/hooks/", "post-merge", ".beads/hooks/post-merge"),
    (".beads/hooks/", "pre-commit", ".beads/hooks/pre-commit"),
    (".beads/hooks/", "pre-push", ".beads/hooks/pre-push"),
    (".beads/hooks/", "prepare-commit-msg", ".beads/hooks/prepare-commit-msg"),
]
REAL_HELPERS = ["tools/claude-code/hooks/session-scan.sh", "tools/claude-code/hooks/tracker-trust.sh"]

# ---------------------------------------------------------------------------
# The check
# ---------------------------------------------------------------------------


def _git_environment() -> dict[str, str]:
    """Ignore host Git configuration and repository selection variables."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    return env


def _tracked_entries(root: Path, path: str) -> dict[str, str]:
    """Repository-relative path -> index mode, for tracked files under `path`."""
    out = subprocess.run(
        ["git", "-c", "core.fileMode=true", "-C", str(root), "ls-files", "-s", "-z", "--", path],
        env=_git_environment(),
        capture_output=True,
        text=True,
        check=True,
    )
    tracked: dict[str, str] = {}
    for entry in out.stdout.split("\0"):
        if not entry:
            continue
        meta, _, rel = entry.partition("\t")
        tracked[Path(rel).as_posix()] = meta.split()[0]
    return tracked


def _tracked_mode(root: Path, rel: str) -> str | None:
    """The index mode of one tracked file, or None when it is not tracked."""
    return _tracked_entries(root, rel).get(rel)


def _disk_fault(root: Path, rel: str, *, executable: bool) -> str | None:
    """The one place where the working tree is judged, whatever the index says.

    A target, Git hook or helper can differ from its index entry: deleted, replaced by a
    directory, or stripped of its execute bit without a staged change. Every check below
    asks this function first, so one mechanism has one choke point (phase-6 P6-1, P6-3).
    """
    path = root / rel
    if not path.exists():
        return "missing"
    if not path.is_file():
        return "not a regular file"
    if not os.access(path, os.R_OK):
        return "not readable"
    if executable and not os.access(path, os.X_OK):
        return "not executable in the working tree"
    return None


def _runnable_failure(reg: Registration, target: str, root: Path) -> str | None:
    """A direct invocation needs a target tracked with mode 100755."""
    fault = _disk_fault(root, target, executable=False)
    if fault is not None:
        return f"{reg.file} ({reg.event}): target {target} is {fault}"
    mode = _tracked_mode(root, target)
    if mode is None:
        return f"{reg.file} ({reg.event}): target {target} is not tracked"
    if mode != EXEC_MODE:
        return f"{reg.file} ({reg.event}): target {target} is tracked with mode {mode}, not {EXEC_MODE}"
    fault = _disk_fault(root, target, executable=True)
    if fault is not None:
        return f"{reg.file} ({reg.event}): target {target} is {fault}"
    return None


def _readable_failure(reg: Registration, target: str, root: Path) -> str | None:
    """An interpreter form only needs a readable target — never an execute bit."""
    fault = _disk_fault(root, target, executable=False)
    if fault is not None:
        return f"{reg.file} ({reg.event}): target {target} is {fault}"
    if _tracked_mode(root, target) not in REGULAR_MODES:
        return f"{reg.file} ({reg.event}): target {target} is not tracked as a regular file"
    return None


def _installer_files(root: Path) -> tuple[set[str], str | None]:
    """The `files` list of the installer; an installed form must be listed there."""
    path = root / INSTALLER
    if not path.exists():
        return set(), f"{INSTALLER} is missing — installed-form registrations cannot be resolved"
    block = re.search(r"^files=\(\n(.*?)^\)$", path.read_text(encoding="utf-8"), re.M | re.S)
    if block is None:
        return set(), f"{INSTALLER}: files list not found"
    lines = {line.strip() for line in block.group(1).splitlines() if line.strip() and not line.strip().startswith("#")}
    return lines, None


def _resolve_target(reg: Registration, root: Path, installer_files: set[str]) -> tuple[str | None, str | None]:
    """Match the command against the supported forms and resolve its target."""
    cmd = reg.command
    m = _INTERPRETER_RE.fullmatch(cmd)
    if m:
        target = m.group(2)
        return target, _readable_failure(reg, target, root)
    m = _INSTALLED_RE.fullmatch(cmd)
    if m:
        rel = m.group(1)
        if rel not in installer_files:
            return (
                None,
                f"{reg.file} ({reg.event}): installed-form target {rel} is not in the files list of {INSTALLER}",
            )
        target = INSTALLED_PREFIX + rel
        return target, _runnable_failure(reg, target, root)
    m = _AGENTS_RE.fullmatch(cmd)
    if m and reg.file == ".agents/hooks.json":
        target = f".agents/hooks/{m.group(1)}"
        return target, _runnable_failure(reg, target, root)
    m = _ANTIGRAVITY_RE.fullmatch(cmd)
    if m:
        target = m.group(1)
        return target, _readable_failure(reg, target, root)
    m = _CODEX_RE.fullmatch(cmd)
    if m:
        if m.group(1) != reg.event:
            return None, f"{reg.file} ({reg.event}): codex-hook event {m.group(1)} does not match event {reg.event}"
        return "tools/bd", _runnable_failure(reg, "tools/bd", root)
    return None, f"unknown registration form in {reg.file} ({reg.event}): {cmd}"


def _collect_registrations(root: Path) -> tuple[list[Registration], list[str]]:
    """Every JSON object with a `command` key in a registration file, and its event."""
    registrations: list[Registration] = []
    faults: list[str] = []

    def walk(node: object, file: str, path: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            command = node.get("command")
            if "command" in node and not isinstance(command, str):
                faults.append(f"{file}: registration whose command is not a string: {json.dumps(command)}")
            elif isinstance(command, str):
                event = next((key for key in reversed(path) if key in HOOK_EVENTS or key == "statusLine"), None)
                if event is None:
                    faults.append(f"{file}: registration without a hook event: {command}")
                else:
                    registrations.append(Registration(file, event, command))
            for key, value in node.items():
                walk(value, file, (*path, key))
        elif isinstance(node, list):
            parent = path[-1] if path else None
            for item in node:
                # A matcher group stands in an event's list and carries its own
                # `hooks` array; an entry of a `hooks` array always needs a command.
                group = parent in HOOK_EVENTS and isinstance(item, dict) and isinstance(item.get("hooks"), list)
                if (
                    isinstance(item, dict)
                    and (parent == "hooks" or parent in HOOK_EVENTS)
                    and "command" not in item
                    and not group
                ):
                    faults.append(f"{file}: hook entry without a command: {json.dumps(item, sort_keys=True)}")
                walk(item, file, path)

    for file in REGISTRATION_FILES:
        path = root / file
        if not path.exists():
            faults.append(f"registration file {file} is missing")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            faults.append(f"registration file {file} is not readable JSON: {error}")
            continue
        walk(data, file, ())
    return registrations, faults


def _git_hook_registrations(root: Path) -> tuple[list[tuple[str, str, str]], list[str]]:
    """A tracked file in `.beads/hooks/` named like a Git hook registers itself."""
    triples: list[tuple[str, str, str]] = []
    faults: list[str] = []
    for rel, mode in sorted(_tracked_entries(root, ".beads/hooks/").items()):
        name = PurePosixPath(rel).name
        if name not in GIT_HOOK_NAMES or mode not in REGULAR_MODES or "/" in rel[len(".beads/hooks/") :]:
            continue
        triples.append((".beads/hooks/", name, rel))
        fault = _disk_fault(root, rel, executable=False)
        if fault is None and mode != EXEC_MODE:
            fault = f"tracked with mode {mode}, not {EXEC_MODE}"
        if fault is None:
            fault = _disk_fault(root, rel, executable=True)
        if fault is not None:
            faults.append(f"(.beads/hooks/, {name}): target {rel} is {fault}")
    return triples, faults


def _hook_locations(root: Path) -> tuple[set[str], list[str]]:
    """Tracked regular files directly in the hook directories, plus the two singles."""
    locations: set[str] = set()
    faults: list[str] = []
    for directory in HOOK_DIRS:
        for rel, mode in _tracked_entries(root, directory).items():
            if mode not in REGULAR_MODES:
                continue
            if "/" in rel[len(directory) :]:
                faults.append(f"unchecked nested hook location: {rel}")
                continue
            locations.add(rel)
    for rel in SINGLE_HOOK_FILES:
        if _tracked_mode(root, rel) is None:
            faults.append(f"hook location {rel} is not tracked")
        else:
            locations.add(rel)
    return locations, faults


def _target_names(root: Path, targets: set[str], name: str) -> bool:
    """Does any registered target call `name` — as its path or on a code line?

    A mention in a comment does not count (review-loop L4-1): only a line whose
    first non-blank character is not `#` and that holds `name` as a whole path
    token (not a fragment of a longer file name) names the helper.
    """
    token = re.compile(rf"(?<![\w.-]){re.escape(name)}(?![\w.-])")
    if any(token.search(target) for target in targets):
        return True
    for target in sorted(targets):
        path = root / target
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for line in text.splitlines():
            if line.lstrip().startswith("#"):
                continue
            if token.search(line):
                return True
    return False


def _check_helpers(root: Path, helpers: list[str], targets: set[str]) -> list[str]:
    """A helper needs no registration, but a registered target must name it."""
    faults: list[str] = []
    for helper in helpers:
        fault = _disk_fault(root, helper, executable=False)
        if fault is not None:
            faults.append(f"helper {helper} is {fault}")
            continue
        mode = _tracked_mode(root, helper)
        if mode is None:
            faults.append(f"helper {helper} is not tracked")
            continue
        if mode != EXEC_MODE:
            faults.append(f"helper {helper} is tracked with mode {mode}, not {EXEC_MODE}")
        else:
            fault = _disk_fault(root, helper, executable=True)
            if fault is not None:
                faults.append(f"helper {helper} is {fault}")
        name = PurePosixPath(helper).name
        if not _target_names(root, targets, name):
            faults.append(f"helper {helper} is named by no registered target")
    return faults


# The rule's "Vorlage und Skelett": every tree a new repository is built from.
TEMPLATE_TREES = ("templates", "skeleton")


def _templates_faults(root: Path) -> list[str]:
    """Template and skeleton trees ship no hooks of their own — a planted one is unchecked."""
    faults: list[str] = []
    for tree in TEMPLATE_TREES:
        base = root / tree
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(root).as_posix()
            if "hooks" in PurePosixPath(rel).parts[:-1] or path.name == "hooks.json":
                faults.append(f"unchecked hook location in {tree}/: {rel}")
                continue
            if path.name != "settings.json":
                continue
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
                faults.append(f"template settings {rel} is not readable JSON: {error}")
                continue
            if isinstance(data, dict) and "hooks" in data:
                faults.append(f"unchecked hook location in {tree}/: {rel} carries a hooks key")
    return faults


def check_repository(root: Path, inventory: list[tuple[str, str, str]], helpers: list[str]) -> list[str]:
    """Run the whole RB-H4 check; return one named failure per fault.

    Parameters are the repository root, the pinned registration inventory and
    the declared helper list — never host state, never an executed hook.
    """
    faults: list[str] = []
    installer_files, installer_fault = _installer_files(root)
    if installer_fault:
        faults.append(installer_fault)

    registrations, parse_faults = _collect_registrations(root)
    faults += parse_faults
    triples: list[tuple[str, str, str]] = []
    for reg in registrations:
        target, fault = _resolve_target(reg, root, installer_files)
        if fault:
            faults.append(fault)
        if target:
            triples.append((reg.file, reg.event, target))

    git_triples, git_faults = _git_hook_registrations(root)
    faults += git_faults
    triples += git_triples

    for label, expected, found in (
        ("removed", Counter(inventory), Counter(triples)),
        ("added", Counter(triples), Counter(inventory)),
    ):
        for file, event, target in sorted(expected - found):
            faults.append(f"registration {label}: ({file}, {event}, {target})")

    targets = {target for _, _, target in triples}
    locations, location_faults = _hook_locations(root)
    faults += location_faults
    helper_set = set(helpers)
    for rel in sorted(locations - targets - helper_set):
        faults.append(f"unregistered hook script: {rel}")

    faults += _check_helpers(root, helpers, targets)
    faults += _templates_faults(root)
    return sorted(faults)


def _assert_named(faults: list[str], needle: str) -> None:
    """Assert one failure names `needle` — and show every failure when none does."""
    named = [f for f in faults if needle in f]
    assert named, f"no failure names {needle!r}:\n  " + "\n  ".join(faults)


# ---------------------------------------------------------------------------
# The real repository (criteria 1, 2, 3 and 5 in one run)
# ---------------------------------------------------------------------------


def test_every_hook_script_here_is_registered() -> None:
    """The whole check holds on this repository at its pinned inventory."""
    faults = check_repository(REPO_ROOT, REAL_INVENTORY, REAL_HELPERS)
    assert not faults, "RB-H4 findings on the real repository:\n  " + "\n  ".join(faults)


# ---------------------------------------------------------------------------
# Fixture tree and planted faults
# ---------------------------------------------------------------------------

CMD_AGENT_POLICY = 'python3 "$CLAUDE_PROJECT_DIR/scripts/agent_policy_hooks.py" claude-code'
CMD_BEADS_START = 'bash "$CLAUDE_PROJECT_DIR/tools/claude-code/hooks/beads-start.sh"'
CMD_CODEX = '"$(git rev-parse --show-toplevel)"/tools/bd codex-hook {event}'
ANTIGRAVITY_COMMAND = (
    "cd .. && ${HARNESS_PYTHON:-$( [ -x .venv/bin/python ] && printf .venv/bin/python || printf python3 )} "
    "scripts/agent_policy_hooks.py antigravity"
)

CLAUDE_SETTINGS = {
    "hooks": {
        "PreToolUse": [
            {
                "matcher": "Bash",
                "hooks": [
                    {"type": "command", "command": CMD_AGENT_POLICY},
                ],
            },
        ],
        "SessionStart": [
            {
                "matcher": "",
                "hooks": [
                    {"type": "command", "command": CMD_BEADS_START},
                ],
            },
        ],
    },
}
TOOLS_SETTINGS = {
    "statusLine": {"type": "command", "command": "~/.claude/statusline.sh"},
    "hooks": {
        "SessionStart": [
            {
                "hooks": [
                    {"type": "command", "command": "~/.claude/hooks/handover.sh start"},
                ],
            },
        ],
    },
}
AGENTS_SETTINGS = {
    "coding-harness-start": {
        "SessionStart": [
            {"type": "command", "command": "./hooks/session-start.sh"},
        ],
    },
    "hooks": {
        "PreToolUse": [
            {
                "matcher": "run_command",
                "hooks": [
                    {"type": "command", "command": ANTIGRAVITY_COMMAND},
                ],
            },
        ],
    },
}
CODEX_SETTINGS = {
    "hooks": {
        "PreCompact": [
            {
                "hooks": [
                    {"type": "command", "command": CMD_CODEX.format(event="PreCompact")},
                ],
            },
        ],
    },
}
UNKNOWN_FORM_SETTINGS = {
    "hooks": {
        "SessionStart": [
            {
                "hooks": [
                    {"type": "command", "command": CMD_BEADS_START + " && echo done"},
                ],
            },
        ],
    },
}
EVENT_MISMATCH_CODEX = {
    "hooks": {
        "PreCompact": [
            {
                "hooks": [
                    {"type": "command", "command": CMD_CODEX.format(event="PostCompact")},
                ],
            },
        ],
    },
}
NO_COMMAND_SETTINGS = {
    "hooks": {
        "PreToolUse": [
            {
                "hooks": [
                    {"type": "command", "timeout": 10},
                ],
            },
        ],
    },
}
DUPLICATED_CODEX = {
    "hooks": {
        "PreCompact": [
            {
                "hooks": [
                    {"type": "command", "command": CMD_CODEX.format(event="PreCompact")},
                    {"type": "command", "command": CMD_CODEX.format(event="PreCompact")},
                ],
            },
        ],
    },
}

ADDED_CODEX = {
    "hooks": {
        "PreCompact": [
            {
                "hooks": [
                    {"type": "command", "command": CMD_CODEX.format(event="PreCompact")},
                ],
            },
        ],
        "PostCompact": [
            {
                "hooks": [
                    {"type": "command", "command": CMD_CODEX.format(event="PostCompact")},
                ],
            },
        ],
    },
}
REMOVED_SETTINGS = {
    "hooks": {
        "SessionStart": [
            {
                "hooks": [
                    {"type": "command", "command": "~/.claude/hooks/handover.sh start"},
                ],
            },
        ],
    },
}
BEADS_START_TEXT = '#!/bin/sh\n"$hook_dir/session-scan.sh" "$sid" "$cwd"\n'
SILENT_BEADS_START = "#!/bin/sh\n# nothing here\n"
INSTALLER_TEXT = "# installer\nfiles=(\n  statusline.sh\n  hooks/handover.sh\n  hooks/session-scan.sh\n)\n"
NARROW_INSTALLER_TEXT = "# installer\nfiles=(\n  statusline.sh\n)\n"

GOOD_FILES: dict[str, int] = {
    "scripts/agent_policy_hooks.py": 0o644,
    ".agents/hooks/session-start.sh": 0o755,
    "tools/claude-code/hooks/beads-start.sh": 0o755,
    "tools/claude-code/hooks/session-scan.sh": 0o755,
    "tools/claude-code/hooks/handover.sh": 0o755,
    "tools/claude-code/statusline.sh": 0o755,
    "tools/bd": 0o755,
    ".beads/hooks/pre-commit": 0o755,
    ".beads/hooks/pre-push": 0o755,
}
GOOD_TEXTS: dict[str, str] = {
    ".claude/settings.json": json.dumps(CLAUDE_SETTINGS),
    "tools/claude-code/settings.json": json.dumps(TOOLS_SETTINGS),
    ".agents/hooks.json": json.dumps(AGENTS_SETTINGS),
    ".codex/hooks.json": json.dumps(CODEX_SETTINGS),
    "tools/claude-code/install.sh": INSTALLER_TEXT,
    "tools/claude-code/hooks/beads-start.sh": BEADS_START_TEXT,
}
GOOD_INVENTORY: list[tuple[str, str, str]] = [
    (".claude/settings.json", "PreToolUse", "scripts/agent_policy_hooks.py"),
    (".claude/settings.json", "SessionStart", "tools/claude-code/hooks/beads-start.sh"),
    ("tools/claude-code/settings.json", "statusLine", "tools/claude-code/statusline.sh"),
    ("tools/claude-code/settings.json", "SessionStart", "tools/claude-code/hooks/handover.sh"),
    (".agents/hooks.json", "SessionStart", ".agents/hooks/session-start.sh"),
    (".agents/hooks.json", "PreToolUse", "scripts/agent_policy_hooks.py"),
    (".codex/hooks.json", "PreCompact", "tools/bd"),
    (".beads/hooks/", "pre-commit", ".beads/hooks/pre-commit"),
    (".beads/hooks/", "pre-push", ".beads/hooks/pre-push"),
]
GOOD_HELPERS = ["tools/claude-code/hooks/session-scan.sh"]
TEMPLATE_FILES = {
    **GOOD_FILES,
    "templates/x/hooks.json": 0o644,
    "templates/y/settings.json": 0o644,
    "templates/z/hooks/w.sh": 0o755,
}
TEMPLATE_TEXTS = {
    **GOOD_TEXTS,
    "templates/x/hooks.json": "{}",
    "templates/y/settings.json": json.dumps({"hooks": {"SessionStart": []}}),
    "templates/z/hooks/w.sh": "#!/bin/sh\n",
}


def _make_repo(tmp_path: Path, files: dict[str, int], texts: dict[str, str]) -> Path:
    """A fixture tree with its own Git index: tracked files with real modes."""
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    for rel, text in texts.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    for rel, mode in files.items():
        path = root / rel
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"#!/bin/sh\n# {rel}\n", encoding="utf-8")
        path.chmod(mode)
    subprocess.run(
        ["git", "-c", "core.fileMode=true", "init", "-q"],
        cwd=root,
        env=_git_environment(),
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-c", "core.fileMode=true", "add", "-A", "-f"],
        cwd=root,
        env=_git_environment(),
        check=True,
        capture_output=True,
    )
    return root


def _fixture(tmp_path: Path, name: str) -> Path:
    """The fault-free fixture: every supported form once, checked clean."""
    root = _make_repo(tmp_path / name, GOOD_FILES, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    assert not faults, "fixture precondition: the fault-free tree must pass:\n  " + "\n  ".join(faults)
    return root


def test_unregistered_hook_fails(tmp_path: Path) -> None:
    """A tracked hook script with no registration and no helper status is named."""
    _fixture(tmp_path, "good")
    files = {**GOOD_FILES, "tools/claude-code/hooks/planted.sh": 0o755}
    root = _make_repo(tmp_path / "planted", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "unregistered hook script: tools/claude-code/hooks/planted.sh")


def test_broken_target_fails(tmp_path: Path) -> None:
    """Missing, unreadable and non-runnable targets fail in every form."""
    _fixture(tmp_path, "good")
    # missing target (interpreter form)
    files = {k: v for k, v in GOOD_FILES.items() if k != "scripts/agent_policy_hooks.py"}
    root = _make_repo(tmp_path / "missinginterpreted", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "target scripts/agent_policy_hooks.py is missing")
    # missing target (relative form of .agents/hooks.json)
    files = {k: v for k, v in GOOD_FILES.items() if k != ".agents/hooks/session-start.sh"}
    root = _make_repo(tmp_path / "missing", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "target .agents/hooks/session-start.sh is missing")
    # Root can read mode 000 files, so only skip these permission fixtures there.
    if os.geteuid() != 0:
        root = _fixture(tmp_path, "unreadable")
        (root / "scripts/agent_policy_hooks.py").chmod(0o000)
        assert not os.access(root / "scripts/agent_policy_hooks.py", os.R_OK)
        faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
        _assert_named(faults, "target scripts/agent_policy_hooks.py is not readable")
        _assert_named(faults, ".agents/hooks.json (PreToolUse): target scripts/agent_policy_hooks.py is not readable")
    # The Antigravity registration must report its own missing target.
    files = {k: v for k, v in GOOD_FILES.items() if k != "scripts/agent_policy_hooks.py"}
    root = _make_repo(tmp_path / "missing_antigravity", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, ".agents/hooks.json (PreToolUse): target scripts/agent_policy_hooks.py is missing")
    # a directory at an interpreter-form target is no runnable script (loop row L1-1)
    files = {k: v for k, v in GOOD_FILES.items() if k != "scripts/agent_policy_hooks.py"}
    root = _make_repo(tmp_path / "directory", files, GOOD_TEXTS)
    (root / "scripts/agent_policy_hooks.py").mkdir(parents=True)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "target scripts/agent_policy_hooks.py is not a regular file")
    # non-runnable target (installed form: a direct invocation needs mode 100755)
    files = {**GOOD_FILES, "tools/claude-code/statusline.sh": 0o644}
    root = _make_repo(tmp_path / "nonexec", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "target tools/claude-code/statusline.sh is tracked with mode 100644")
    # non-runnable wrapper target (Codex form)
    files = {**GOOD_FILES, "tools/bd": 0o644}
    root = _make_repo(tmp_path / "wrapper", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "target tools/bd is tracked with mode 100644")
    # non-runnable Git hook target
    files = {**GOOD_FILES, ".beads/hooks/pre-push": 0o644}
    root = _make_repo(tmp_path / "githook", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "target .beads/hooks/pre-push is tracked with mode 100644")


def _fault_enabled() -> bool:
    return os.environ.get("STAGE2_PLANT_FAULT") == "1"


def test_antigravity_fault_guard(tmp_path: Path, monkeypatch) -> None:
    """The Antigravity branch must check its own missing and unreadable target."""
    if _fault_enabled():
        original = _resolve_target

        def broken(reg, root, installer_files):
            if reg.command == ANTIGRAVITY_COMMAND:
                return "scripts/agent_policy_hooks.py", None
            return original(reg, root, installer_files)

        monkeypatch.setitem(globals(), "_resolve_target", broken)
    test_broken_target_fails(tmp_path)


def test_root_permission_guard(tmp_path: Path, monkeypatch) -> None:
    """Root skips only the unreadable fixture while the other cases still run."""
    monkeypatch.setattr(os, "geteuid", lambda: 0)
    original = _fixture

    def guarded(path, name):
        assert name != "unreadable", "root must skip the unreadable fixture"
        return original(path, name)

    monkeypatch.setitem(globals(), "_fixture", guarded)
    if _fault_enabled():
        monkeypatch.setattr(os, "geteuid", lambda: 1)
    test_broken_target_fails(tmp_path)


def test_interpreter_untracked_guard(tmp_path: Path, monkeypatch) -> None:
    """An interpreter target left on disk but removed from the index fails."""
    root = _fixture(tmp_path, "untracked")
    target = "tools/claude-code/hooks/beads-start.sh"
    subprocess.run(
        ["git", "rm", "--cached", "-f", "--", target], cwd=root, env=_git_environment(), check=True, capture_output=True
    )
    if _fault_enabled():
        original = _tracked_mode
        monkeypatch.setitem(globals(), "_tracked_mode", lambda r, p: "100755" if p == target else original(r, p))
    _assert_named(check_repository(root, GOOD_INVENTORY, GOOD_HELPERS), f"target {target} is not tracked")


def test_template_invalid_json_guard(tmp_path: Path, monkeypatch) -> None:
    """Unreadable and malformed template settings fail closed with their path."""
    root = _fixture(tmp_path, "templates_invalid")
    path = root / "templates/x/settings.json"
    path.parent.mkdir(parents=True)
    path.write_text('{"hooks":', encoding="utf-8")
    if _fault_enabled():
        monkeypatch.setitem(globals(), "_templates_faults", lambda _root: [])
    _assert_named(
        check_repository(root, GOOD_INVENTORY, GOOD_HELPERS),
        "template settings templates/x/settings.json is not readable JSON",
    )
    path.write_text("{}", encoding="utf-8")
    original = Path.read_text

    def unreadable(self, *args, **kwargs):
        if self == path:
            raise PermissionError("planted unreadable file")
        return original(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", unreadable)
    _assert_named(
        check_repository(root, GOOD_INVENTORY, GOOD_HELPERS),
        "template settings templates/x/settings.json is not readable JSON",
    )


def test_registration_forms_are_checked(tmp_path: Path) -> None:
    """Every supported form checks its target; an unknown form is never skipped."""
    _fixture(tmp_path, "good")
    # installed-form target left out of the installer's files list
    texts = {**GOOD_TEXTS, "tools/claude-code/install.sh": NARROW_INSTALLER_TEXT}
    root = _make_repo(tmp_path / "unlisted", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "installed-form target hooks/handover.sh is not in the files list")
    # unknown form: trailing `&&` and a second program after the target
    texts = {**GOOD_TEXTS, ".claude/settings.json": json.dumps(UNKNOWN_FORM_SETTINGS)}
    root = _make_repo(tmp_path / "unknown", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "unknown registration form in .claude/settings.json (SessionStart)")
    _assert_named(
        faults,
        "registration removed: (.claude/settings.json, SessionStart, tools/claude-code/hooks/beads-start.sh)",
    )
    # Codex form: the event word must equal the registration's event
    texts = {**GOOD_TEXTS, ".codex/hooks.json": json.dumps(EVENT_MISMATCH_CODEX)}
    root = _make_repo(tmp_path / "eventmismatch", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "codex-hook event PostCompact does not match event PreCompact")
    # a hook entry inside a hooks array without a command is named, not skipped
    texts = {**GOOD_TEXTS, ".claude/settings.json": json.dumps(NO_COMMAND_SETTINGS)}
    root = _make_repo(tmp_path / "nocommand", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "hook entry without a command")
    # a registration added on top of the pinned inventory is named
    texts = {**GOOD_TEXTS, ".codex/hooks.json": json.dumps(ADDED_CODEX)}
    root = _make_repo(tmp_path / "added", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "registration added: (.codex/hooks.json, PostCompact, tools/bd)")
    # a second copy of an existing triple is named too: the inventory is a multiset (P6-5)
    texts = {**GOOD_TEXTS, ".codex/hooks.json": json.dumps(DUPLICATED_CODEX)}
    root = _make_repo(tmp_path / "duplicated", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "registration added: (.codex/hooks.json, PreCompact, tools/bd)")
    # a registration removed from the pinned inventory is named
    texts = {**GOOD_TEXTS, "tools/claude-code/settings.json": json.dumps(REMOVED_SETTINGS)}
    root = _make_repo(tmp_path / "removed", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(
        faults,
        "registration removed: (tools/claude-code/settings.json, statusLine, tools/claude-code/statusline.sh)",
    )


def test_helper_needs_no_registration(tmp_path: Path) -> None:
    """The session-scan helper passes only as a declared helper (criterion 4)."""
    root = _fixture(tmp_path, "good")
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    assert not any("session-scan.sh" in f for f in faults), faults
    # Without the declaration the same file is reported — the declaration is
    # what spares it, and the check really measures helper status.
    root = _make_repo(tmp_path / "undeclared", GOOD_FILES, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, [])
    _assert_named(faults, "unregistered hook script: tools/claude-code/hooks/session-scan.sh")
    # Declared but named by no registered target.
    texts = {**GOOD_TEXTS, "tools/claude-code/hooks/beads-start.sh": SILENT_BEADS_START}
    root = _make_repo(tmp_path / "unnamed", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "helper tools/claude-code/hooks/session-scan.sh is named by no registered target")
    # Named only in a comment or as a fragment of another name (review-loop L4-1).
    commented = '#!/bin/sh\n# consider folding into session-scan.sh later\necho "$hook_dir/old-session-scan.sh"\n'
    texts = {**GOOD_TEXTS, "tools/claude-code/hooks/beads-start.sh": commented}
    root = _make_repo(tmp_path / "commented", GOOD_FILES, texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "helper tools/claude-code/hooks/session-scan.sh is named by no registered target")
    # Declared but missing from the tree.
    files = {k: v for k, v in GOOD_FILES.items() if k != "tools/claude-code/hooks/session-scan.sh"}
    root = _make_repo(tmp_path / "nohelper", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "helper tools/claude-code/hooks/session-scan.sh is missing")
    # Declared but not tracked with mode 100755.
    files = {**GOOD_FILES, "tools/claude-code/hooks/session-scan.sh": 0o644}
    root = _make_repo(tmp_path / "helpermode", files, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "helper tools/claude-code/hooks/session-scan.sh is tracked with mode 100644")


def test_template_and_skeleton_faults_fail(tmp_path: Path) -> None:
    """Templates ship no hooks: a planted one fails as an unchecked location."""
    _fixture(tmp_path, "good")
    # A repository without templates or skeleton passes.
    root = _make_repo(tmp_path / "notemplates", GOOD_FILES, GOOD_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    assert not any("templates/" in f for f in faults), faults
    root = _make_repo(tmp_path / "templates", TEMPLATE_FILES, TEMPLATE_TEXTS)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "unchecked hook location in templates/: templates/x/hooks.json")
    _assert_named(faults, "unchecked hook location in templates/: templates/y/settings.json")
    _assert_named(faults, "unchecked hook location in templates/: templates/z/hooks/w.sh")
    # The skeleton half of the rule (review-loop L2-2): a skeleton/ tree is walked too.
    skeleton_files = {path.replace("templates/", "skeleton/", 1): mode for path, mode in TEMPLATE_FILES.items()}
    skeleton_texts = {path.replace("templates/", "skeleton/", 1): text for path, text in TEMPLATE_TEXTS.items()}
    root = _make_repo(tmp_path / "skeleton", skeleton_files, skeleton_texts)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    _assert_named(faults, "unchecked hook location in skeleton/: skeleton/x/hooks.json")
    _assert_named(faults, "unchecked hook location in skeleton/: skeleton/y/settings.json")
    _assert_named(faults, "unchecked hook location in skeleton/: skeleton/z/hooks/w.sh")


# ---------------------------------------------------------------------------
# Criterion 6: the rule stands at level 4 with this test as its enforcer
# ---------------------------------------------------------------------------

HISTORY_LABELS = ("**Geändert:**", "**Tests:**", "**Agents/Hooks/Templates:**", "**lakeswitch-ai:**")
RAISED_ROW = f"| **RB-H4** | Regel | 4 | `{ENFORCER_REF}` | P L I |"
RAMPED_ROW = "| **RB-H4** | Regel | 2 | `Ramp:hooks-registered-tests` | P L I |"
# A rule set that carries the complete raise: the counterpart's starting point.
RAISED_DOC = f"""---
version: 9.0.0
---

{RAISED_ROW}

### 9.0.0 — 2026-12-01

- **Geändert:** RB-H4 — level 2 → 4
- **Tests:** `tests/test_hooks_registered.py` added
- **Agents/Hooks/Templates:** no hook changed
- **lakeswitch-ai:** adds the same check for its own hook locations
"""


def _frontmatter_version(text: str) -> object:
    """The `version:` of the rule set's YAML frontmatter."""
    frontmatter = yaml.safe_load(text[4 : text.find("\n---", 4)]) or {}
    return frontmatter.get("version")


def _valve_close_faults(valve_text: str) -> list[str]:
    """Every way the closed valve can fall back into the active list."""
    faults: list[str] = []
    if "hooks-registered-tests" in REGEL_VENTILE:
        faults.append("the valve hooks-registered-tests is still in the active list")
    if "hooks-registered-tests" in {v.name for v in valves()}:
        faults.append("the valve hooks-registered-tests is still active")
    if not re.search(r'"hooks-registered-tests".{0,300}?closed on \d{4}-\d{2}-\d{2}', valve_text, re.S):
        faults.append("the closed valve carries no dated closing comment")
    return faults


# The rule-set release that raises RB-H4 (9.0.0: RB-A4 took 8.0.0 first, PR #485).
RAISE_VERSION = "9.0.0"


def _regelwerk_raise_faults(text: str) -> list[str]:
    """Every way the rule raise can fall back to the ramp (criterion 6)."""
    faults: list[str] = []
    version = _frontmatter_version(text)
    # The raise came with RAISE_VERSION; a later release keeps it, so any version from it on passes.
    parts = tuple(int(n) for n in version.split(".")) if version and re.fullmatch(r"\d+\.\d+\.\d+", version) else None
    if parts is None or parts < tuple(int(n) for n in RAISE_VERSION.split(".")):
        faults.append(f"rule set version is {version!r}, not {RAISE_VERSION} or later")
    row = re.search(r"^\| \*\*RB-H4\*\* \|(.*?)\|\s*4\s*\|(.*?)\|\s*P L I\s*\|\s*$", text, re.M)
    if row is None:
        faults.append("RB-H4 does not stand at level 4")
    else:
        # The rule set writes a reference with or without a backtick before `::`.
        enforcers = row.group(2).replace("`", "")
        if ENFORCER_REF not in enforcers:
            faults.append(f"RB-H4 does not name {ENFORCER_REF}: {enforcers.strip()}")
        if "Ramp:hooks-registered-tests" in enforcers:
            faults.append("RB-H4 still names the ramp")
    start = text.find(f"### {RAISE_VERSION} — ")
    if start == -1:
        faults.append(f"no {RAISE_VERSION} entry in the change history")
    else:
        end = text.find("\n### ", start + 1)
        block = text[start : end if end != -1 else len(text)]
        lines = [ln.strip().removeprefix("- ") for ln in block.splitlines()]
        entry = {label: next((ln for ln in lines if ln.startswith(label)), "") for label in HISTORY_LABELS}
        for label, line in entry.items():
            if not line:
                faults.append(f"{RAISE_VERSION} history entry without {label}")
        changed = entry["**Geändert:**"]
        if "RB-H4" not in changed:
            faults.append(f"the Geändert line does not name RB-H4: {changed}")
        tests_line = entry["**Tests:**"]
        if "tests/test_hooks_registered.py" not in tests_line:
            faults.append(f"the Tests line does not name the new test: {tests_line}")
    return faults


def test_rule_is_raised_and_valve_closed() -> None:
    """RB-H4 is held by a machine: level 4, this test named, the valve closed."""
    valve_faults = _valve_close_faults(VALVE_SCRIPT.read_text(encoding="utf-8"))
    assert not valve_faults, "the valve close is incomplete:\n  " + "\n  ".join(valve_faults)
    faults = _regelwerk_raise_faults(REGELWERK.read_text(encoding="utf-8"))
    assert not faults, "the rule raise is incomplete:\n  " + "\n  ".join(faults)


def test_a_reverted_raise_is_caught() -> None:
    """A raise reverted to the ramp, and a valve without its date, are caught."""
    assert not _regelwerk_raise_faults(RAISED_DOC), "precondition: the complete raise must pass"
    # the row reverted: level back to 2, the ramp named again
    faults = _regelwerk_raise_faults(RAISED_DOC.replace(RAISED_ROW, RAMPED_ROW))
    _assert_named(faults, "RB-H4 does not stand at level 4")
    # a level-4 row that still names the ramp instead of the test
    faults = _regelwerk_raise_faults(RAISED_DOC.replace(ENFORCER_REF, "Ramp:hooks-registered-tests"))
    _assert_named(faults, "RB-H4 still names the ramp")
    _assert_named(faults, "RB-H4 does not name")
    # the version not raised
    faults = _regelwerk_raise_faults(RAISED_DOC.replace("version: 9.0.0", "version: 8.0.0"))
    _assert_named(faults, "rule set version is '8.0.0'")
    # a later release keeps the raise and must not fail the check (P6-4)
    assert not _regelwerk_raise_faults(RAISED_DOC.replace("version: 9.0.0", "version: 10.0.0")), (
        "a later release failed"
    )
    assert not _regelwerk_raise_faults(RAISED_DOC.replace("version: 9.0.0", "version: 9.1.0")), "a later release failed"
    # each of the four history lines missing
    for label in HISTORY_LABELS:
        faults = _regelwerk_raise_faults(RAISED_DOC.replace(label, "**Other:**"))
        _assert_named(faults, f"{RAISE_VERSION} history entry without {label}")
    # the closing comment without its date
    valve_text = VALVE_SCRIPT.read_text(encoding="utf-8")
    reopened = re.sub(r"closed on \d{4}-\d{2}-\d{2}", "closed without a date", valve_text)
    _assert_named(_valve_close_faults(reopened), "no dated closing comment")


def test_git_fixture_isolation_guard(tmp_path: Path, monkeypatch) -> None:
    """Fixture modes and listings survive hostile inherited Git settings."""
    config = tmp_path / "host.gitconfig"
    config.write_text("[core]\n\tfileMode = false\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "wrong-git-dir"))
    monkeypatch.setenv("GIT_WORK_TREE", str(tmp_path / "wrong-work-tree"))
    if _fault_enabled():
        monkeypatch.setitem(globals(), "_git_environment", lambda: dict(os.environ))
    try:
        root = _fixture(tmp_path, "isolated")
        assert _tracked_mode(root, "tools/bd") == "100755"
    except subprocess.CalledProcessError as error:
        pytest.fail(f"fixture Git commands must ignore host repository settings: {error}")


def test_nested_hook_locations_guard(tmp_path: Path, monkeypatch) -> None:
    """Nested tracked files fail closed; direct Beads files remain hook locations."""
    paths = ("tools/claude-code/hooks/vendor/x.sh", ".beads/hooks/managed/pre-commit")
    root = _make_repo(tmp_path, {**GOOD_FILES, **dict.fromkeys(paths, 0o755), ".beads/hooks/marker": 0o644}, GOOD_TEXTS)
    if _fault_enabled():
        original = _hook_locations

        def broken(repo):
            locations, faults = original(repo)
            return locations, [fault for fault in faults if not fault.startswith("unchecked nested hook location:")]

        monkeypatch.setitem(globals(), "_hook_locations", broken)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    for path in paths:
        _assert_named(faults, f"unchecked nested hook location: {path}")
    _assert_named(faults, "unregistered hook script: .beads/hooks/marker")


def test_fault_switch_value_guard(monkeypatch) -> None:
    """Only the exact value 1 enables fault planting."""
    plant = _fault_enabled()
    if plant:
        monkeypatch.setitem(globals(), "_fault_enabled", lambda: bool(os.environ.get("STAGE2_PLANT_FAULT")))
    for value in ("0", "true", ""):
        monkeypatch.setenv("STAGE2_PLANT_FAULT", value)
        assert not _fault_enabled(), f"{value!r} must not enable fault planting"
    monkeypatch.setenv("STAGE2_PLANT_FAULT", "1")
    assert _fault_enabled()


def test_indexed_missing_targets_guard(tmp_path: Path, monkeypatch) -> None:
    """A tracked executable deleted from disk must be reported for every role."""
    root = _fixture(tmp_path, "deleted")
    targets = ("tools/claude-code/statusline.sh", ".beads/hooks/pre-push", GOOD_HELPERS[0])
    for target in targets:
        (root / target).unlink()
        assert _tracked_mode(root, target) == EXEC_MODE
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        original = Path.exists

        def broken(path):
            return True if path in {root / target for target in targets} else original(path)

        monkeypatch.setattr(Path, "exists", broken)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    for target in targets[:2]:
        _assert_named(faults, f"target {target} is missing")
    _assert_named(faults, f"helper {targets[2]} is missing")


def test_working_tree_divergence_guard(tmp_path: Path, monkeypatch) -> None:
    """A tracked executable replaced by a directory, or stripped of its execute bit
    on disk only, must be reported for every role (phase-6 P6-3: one choke point,
    `_disk_fault`, judges the working tree for targets, Git hooks and helpers)."""
    root = _fixture(tmp_path, "diverged")
    targets = ("tools/claude-code/statusline.sh", ".beads/hooks/pre-push", GOOD_HELPERS[0])
    for target in targets:
        (root / target).unlink()
        (root / target).mkdir()
        assert _tracked_mode(root, target) == EXEC_MODE
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        monkeypatch.setitem(globals(), "_disk_fault", lambda *_args, **_kwargs: None)
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    for target in targets[:2]:
        _assert_named(faults, f"target {target} is not a regular file")
    _assert_named(faults, f"helper {targets[2]} is not a regular file")

    if os.geteuid() == 0:
        return
    root = _fixture(tmp_path, "stripped")
    for target in targets:
        (root / target).chmod(0o644)
        assert _tracked_mode(root, target) == EXEC_MODE
    faults = check_repository(root, GOOD_INVENTORY, GOOD_HELPERS)
    for target in targets[:2]:
        _assert_named(faults, f"target {target} is not executable in the working tree")
    _assert_named(faults, f"helper {targets[2]} is not executable in the working tree")
