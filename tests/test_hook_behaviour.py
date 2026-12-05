"""Guard registrations carry no silencers and matchers select tools only; the fail-closed rule stays deferred (RB-H1/RB-H3, bead coding-harness-5ane.23).

Rule RB-H1: neither a guard registration nor its script silences itself
(``|| true``, ``2>/dev/null`` and the other forms of the spec's closed
list), and report hooks are not silenced either. Rule RB-H3: a matcher is
a tool name, and arguments are filtered by the Python policy parser —
never by shell ``grep``. Rule RB-H2 (a guard fails closed with exit 2)
stays deferred behind the ramp valve ``hook-behaviour-tests`` until
2026-12-31 (bead coding-harness-2l9y): the valve points at the deferred
test, so this file's landing does not turn the valve due.

The checks read the real surfaces for the live test and one-file fixture
trees under ``tmp_path`` for the planted-fault tests — the same helpers
judge both. A missing, unreadable or unparseable surface is a named
failure, never a vacuous pass.
"""

from __future__ import annotations

import ast
import json
import os
import re
import shlex
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(REPO_ROOT / "scripts"))

from agent_policy import REGISTRATIONS  # noqa: E402
from ramp_valves import REGEL_VENTILE, valves  # noqa: E402

# ---------------------------------------------------------------------------
# The check's vocabulary, pinned by the accepted spec
# ---------------------------------------------------------------------------

ADAPTER_SCRIPT = "scripts/agent_policy_hooks.py"
GUARD_REGISTRATION_FILES: tuple[str, ...] = (".claude/settings.json", ".agents/hooks.json")
# A matcher equals these strings exactly: reordered, widened, omitted-tool and
# argument-syntax forms do not equal them.
EXPECTED_MATCHERS: dict[str, str] = {
    ".claude/settings.json": "Bash|.*merge_pull_request",
    ".agents/hooks.json": "run_command|.*merge_pull_request",
}
GUARD_CODE_FILES: tuple[str, ...] = (
    "scripts/agent_policy_hooks.py",
    "scripts/agent_policy.py",
    "scripts/merge_guard.py",
    "scripts/omnigent_policy.py",
)
# Report commands are never silenced either (RB-H1's second half). `statusLine`
# counts as an event key, because its command sits directly under it.
REPORT_SURFACES: dict[str, tuple[str, ...]] = {
    ".claude/settings.json": ("SessionStart",),
    ".agents/hooks.json": ("SessionStart",),
    ".codex/hooks.json": ("SessionStart", "UserPromptSubmit", "PreCompact", "PostCompact"),
    "tools/claude-code/settings.json": ("SessionStart", "UserPromptSubmit", "Stop", "statusLine"),
}
HOOK_EVENT_KEYS = {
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
    "statusLine",
}

# The closed list of prohibited shell forms; each pattern also catches the
# direct whitespace variants. Anything outside the list is not a silencer —
# the Antigravity registration's `|| printf python3`, a redirect to a real
# file, Python suppression and prose stay clean
# (test_benign_forms_are_not_flagged).
# The closed list's canonical spellings plus its whitespace variants; every
# one of them must be rejected on every applicable surface.
SILENCER_PLANTINGS: tuple[str, ...] = (
    "|| true",
    "||true",
    "|| :",
    "2>/dev/null",
    "2> /dev/null",
    ">/dev/null",
    "&>/dev/null",
    "; exit 0",
    "||  true",
    "||   :",
    "2>  /dev/null",
    ">  /dev/null",
    "&> /dev/null",
    ";exit 0",
)
GREP_FILTER = re.compile(r"\bgrep\b")

EXPECTED_COMMANDS = {
    ".claude/settings.json": 'python3 "$CLAUDE_PROJECT_DIR/scripts/agent_policy_hooks.py" claude-code',
    ".agents/hooks.json": (
        "cd .. && ${HARNESS_PYTHON:-$( [ -x .venv/bin/python ] && printf .venv/bin/python "
        "|| printf python3 )} scripts/agent_policy_hooks.py antigravity"
    ),
}
# The closed list of modules a guard may import, as measured on 2026-12-05. A new import is a visible change
# here, so no module that starts programs (subprocess, pty, posix, ctypes, asyncio, ...) slips in by another name.
ALLOWED_IMPORTS = {
    "__future__",
    "agent_policy",
    "argparse",
    "celpy",
    "codecs",
    "collections",
    "contextlib",
    "dataclasses",
    "datetime",
    "fnmatch",
    "json",
    "merge_guard",
    "omnigent",
    "omnigent_policy",
    "os",
    "pathlib",
    "re",
    "shlex",
    "shutil",
    "sys",
    "tempfile",
    "types",
    "yaml",
}
ALLOWED_OS_ATTRIBUTES = {"environ", "fdopen", "access", "X_OK"}


DEFERRED_ENFORCER = (
    "tests/test_hook_behaviour.py::test_guards_fail_closed_with_exit_2_on_missing_interpreter_or_unreadable_input"
)
DEFERRED_DESCRIPTION = (
    "RB-H2: guards fail closed on unreadable input or missing interpreter "
    "(RB-H1/RB-H3 enforced by coding-harness-5ane.23)"
)


# ---------------------------------------------------------------------------
# The shared checks: the live tests run them on REPO_ROOT, the planted-fault
# tests run the same helpers on one-file fixture trees
# ---------------------------------------------------------------------------


@dataclass
class _Surface:
    """The commands and matcher groups of one registration file, by event."""

    commands: dict[str, list[str]] = field(default_factory=dict)
    matchers: dict[str, list[str]] = field(default_factory=dict)


def _read_surface(root: Path, rel: str) -> tuple[_Surface, list[str]]:
    """Parse one registration file; a missing or unreadable file is a fault, not an empty surface."""
    path = root / rel
    if not path.is_file():
        return _Surface(), [f"registration file {rel} is missing"]
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        return _Surface(), [f"registration file {rel} is not readable: {error}"]
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        return _Surface(), [f"registration file {rel} is not readable JSON: {error}"]
    surface = _Surface()
    faults: list[str] = []

    def walk(node: object, keys: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            event = next((key for key in reversed(keys) if key in HOOK_EVENT_KEYS), None)
            command = node.get("command")
            if isinstance(command, str):
                if event is None:
                    faults.append(f"{rel}: registration without a hook event: {command!r}")
                else:
                    surface.commands.setdefault(event, []).append(command)
            elif "command" in node:
                faults.append(f"{rel}: a registration whose command is not a string")
            if event is not None and isinstance(node.get("matcher"), str):
                surface.matchers.setdefault(event, []).append(node["matcher"])
            elif event is not None and "matcher" in node:
                faults.append(f"{rel} ({event}): a matcher group whose matcher is not a string")
            for key, value in node.items():
                walk(value, (*keys, key))
        elif isinstance(node, list):
            for item in node:
                walk(item, keys)

    walk(data, ())
    groups = data.get("hooks", {}).get("PreToolUse", []) if isinstance(data, dict) else []
    if isinstance(groups, list):
        for group in groups:
            if isinstance(group, dict) and "matcher" not in group:
                faults.append(f"{rel} (PreToolUse): group carries no matcher")
    return surface, faults


def _silencer_faults(location: str, command: str) -> list[str]:
    """Every prohibited form of the closed list found in one shell string."""
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|<>")
    lexer.whitespace_split = True
    lexer.commenters = ""
    try:
        tokens = list(lexer)
    except ValueError:
        # A partial Python literal need not be a complete shell program.
        lexer = shlex.shlex(command, posix=False, punctuation_chars=";&|<>")
        lexer.whitespace_split = True
        lexer.commenters = ""
        try:
            tokens = list(lexer)
        except ValueError:
            return []
    prohibited = any(
        tokens[i : i + 2] in (["||", "true"], ["||", ":"], [">", "/dev/null"], ["&>", "/dev/null"])
        or tokens[i : i + 3] == [";", "exit", "0"]
        for i in range(len(tokens))
    )
    return [f"{location}: prohibited silencer in {command!r}"] if prohibited else []


def registration_silencer_faults(root: Path, rel: str, events: tuple[str, ...]) -> list[str]:
    """Prohibited silencers in the commands of `events`; a missing file or event is a fault."""
    surface, faults = _read_surface(root, rel)
    for event in events:
        commands = surface.commands.get(event)
        if not commands:
            faults.append(f"{rel}: required registration surface ({event}) carries no command")
            continue
        for command in commands:
            faults.extend(_silencer_faults(f"{rel} ({event})", command))
    return faults


def guard_code_faults(root: Path, rel: str) -> list[str]:
    """Reject process-starting imports and calls, and silenced registration templates."""
    path = root / rel
    if not path.is_file():
        return [f"guard code {rel} is missing"]
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        return [f"guard code {rel} is not readable: {error}"]
    try:
        tree = ast.parse(text, filename=rel)
    except SyntaxError as error:
        return [f"guard code {rel} does not parse: {error}"]
    faults: list[str] = []
    attribute_bases = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == "os" and id(node) not in attribute_bases:
            faults.append(f"{rel}: process-starting risk in os used other than as os.<name>")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in ALLOWED_IMPORTS:
                    faults.append(f"{rel}: process-starting risk, import outside the allowed list: {alias.name}")
                if alias.name == "os" and alias.asname is not None:
                    faults.append(f"{rel}: process-starting risk in aliased os import")
        elif isinstance(node, ast.ImportFrom):
            if node.level or node.module.split(".")[0] not in ALLOWED_IMPORTS - {"os"}:
                faults.append(f"{rel}: process-starting risk in import from {node.module}")
        elif (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == "os"
            and node.attr not in ALLOWED_OS_ATTRIBUTES
        ):
            faults.append(f"{rel}: process-starting risk in os.{node.attr}")
    if rel == "scripts/agent_policy.py" and not faults:
        # Loaded only once the source scan found nothing that could start a program.
        faults.extend(_registration_template_faults(path, rel))
    return faults


REGISTRATIONS_PROBE = """
import json, runpy, sys
sys.path.insert(0, sys.argv[2])
print(json.dumps(runpy.run_path(sys.argv[1], run_name="registrations_probe")["REGISTRATIONS"]))
"""


def _registration_template_faults(path: Path, rel: str) -> tuple[str, ...]:
    """Load the module and pin the command texts it ends up with, however they were built."""
    run = subprocess.run(
        [sys.executable, "-c", REGISTRATIONS_PROBE, str(path), str(REPO_ROOT / "scripts")],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    try:
        registrations = json.loads(run.stdout)
        commands = {host: [hook["command"] for hook in entry["hooks"]] for host, entry in registrations.items()}
    except (ValueError, KeyError, TypeError, AttributeError):
        return (f"{rel}: REGISTRATIONS cannot be loaded: {run.stderr.strip()[-200:]}",)
    expected = {
        "claude-code": [EXPECTED_COMMANDS[".claude/settings.json"]],
        "antigravity": [EXPECTED_COMMANDS[".agents/hooks.json"]],
    }
    return () if commands == expected else (f"{rel}: REGISTRATIONS commands differ from pinned texts",)


def matcher_faults(root: Path, registrations: tuple[str, ...] = GUARD_REGISTRATION_FILES) -> list[str]:
    """Every PreToolUse matcher selects the registered tools exactly and never arguments."""
    faults: list[str] = []
    for rel in registrations:
        surface, read_faults = _read_surface(root, rel)
        faults.extend(read_faults)
        expected = EXPECTED_MATCHERS[rel]
        commands = surface.commands.get("PreToolUse")
        if not commands:
            faults.append(f"{rel}: required registration surface (PreToolUse) carries no command")
        matchers = surface.matchers.get("PreToolUse")
        if not matchers:
            faults.append(f"{rel}: required registration surface (PreToolUse) carries no matcher")
            continue
        for matcher in matchers:
            if matcher != expected:
                faults.append(f"{rel} (PreToolUse): matcher {matcher!r} does not equal {expected!r}")
    return faults


def delegation_faults(root: Path, registrations: tuple[str, ...] = GUARD_REGISTRATION_FILES) -> list[str]:
    """PreToolUse commands delegate to the adapter and never filter arguments with shell grep."""
    faults: list[str] = []
    for rel in registrations:
        surface, read_faults = _read_surface(root, rel)
        faults.extend(read_faults)
        commands = surface.commands.get("PreToolUse")
        if not commands:
            faults.append(f"{rel}: required registration surface (PreToolUse) carries no command")
            continue
        for command in commands:
            expected = EXPECTED_COMMANDS[rel]
            if command != expected:
                faults.append(f"{rel} (PreToolUse): command {command!r} does not delegate to {ADAPTER_SCRIPT} exactly")
            if GREP_FILTER.search(command):
                faults.append(f"{rel} (PreToolUse): command {command!r} filters arguments with shell grep")
    return faults


def guard_faults(root: Path) -> list[str]:
    """All RB-H1 findings over the guard surfaces under `root`."""
    faults: list[str] = []
    for rel in GUARD_REGISTRATION_FILES:
        faults.extend(registration_silencer_faults(root, rel, ("PreToolUse",)))
    for rel in GUARD_CODE_FILES:
        faults.extend(guard_code_faults(root, rel))
    return faults


def report_faults(root: Path, surfaces: dict[str, tuple[str, ...]] | None = None) -> list[str]:
    """All RB-H1 findings over the report registrations under `root`."""
    faults: list[str] = []
    for rel, events in (surfaces if surfaces is not None else REPORT_SURFACES).items():
        faults.extend(registration_silencer_faults(root, rel, events))
    return faults


# ---------------------------------------------------------------------------
# Fixture helpers: temporary copies judged by the same helpers
# ---------------------------------------------------------------------------


def _assert_named(faults: list[str], needle: str) -> None:
    """Assert one failure names `needle` — and show every failure when none does."""
    named = [f for f in faults if needle in f]
    assert named, f"no failure names {needle!r}:\n  " + "\n  ".join(faults)


def _fixture_root(tmp_path: Path, rel: str, text: str) -> Path:
    """A one-file tree under `tmp_path`: `rel` holds `text`."""
    root = tmp_path / "fixture"
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return root


def _real_registration(rel: str) -> dict:
    """The parsed real registration file — the base of every planted copy."""
    data = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
    assert isinstance(data, dict), f"precondition: {rel} is a JSON object"
    return data


def _command_nodes(data: object, event: str) -> list[dict]:
    """The dict nodes carrying a command under `event`, in document order."""
    nodes: list[dict] = []

    def walk(node: object, keys: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            if event in keys and isinstance(node.get("command"), str):
                nodes.append(node)
            for key, value in node.items():
                walk(value, (*keys, key))
        elif isinstance(node, list):
            for item in node:
                walk(item, keys)

    walk(data, ())
    assert nodes, f"precondition: {event} registers a command"
    return nodes


def _matcher_groups(data: object, event: str) -> list[dict]:
    """The dict nodes under `event` that carry a matcher key."""
    groups: list[dict] = []

    def walk(node: object, keys: tuple[str, ...]) -> None:
        if isinstance(node, dict):
            if event in keys and "matcher" in node:
                groups.append(node)
            for key, value in node.items():
                walk(value, (*keys, key))
        elif isinstance(node, list):
            for item in node:
                walk(item, keys)

    walk(data, ())
    assert groups, f"precondition: {event} has a matcher group"
    return groups


def _planted_code_text(rel: str, planting: str) -> str:
    """A guard script with a silenced subprocess invocation appended."""
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    return text + f'\n\nimport subprocess\n\nsubprocess.run("true {planting}", shell=True)\n'


# ---------------------------------------------------------------------------
# Criterion 1: the live face of RB-H1
# ---------------------------------------------------------------------------


def test_no_guard_is_registered_with_a_silencer() -> None:
    """The real guard surfaces and report registrations carry no prohibited silencer."""
    faults = guard_faults(REPO_ROOT)
    assert not faults, "silencers on the guard surfaces:\n  " + "\n  ".join(faults)
    faults = report_faults(REPO_ROOT)
    assert not faults, "silenced report hooks (RB-H1 covers them too):\n  " + "\n  ".join(faults)


# ---------------------------------------------------------------------------
# Criterion 2: every prohibited form, planted on every guard surface
# ---------------------------------------------------------------------------

GUARD_PLANT_SURFACES: tuple[tuple[str, str], ...] = tuple(
    (kind, rel)
    for kind, rels in (
        ("append", GUARD_REGISTRATION_FILES),
        ("rogue", GUARD_REGISTRATION_FILES),
        ("code", GUARD_CODE_FILES),
    )
    for rel in rels
)


@pytest.mark.parametrize("planting", SILENCER_PLANTINGS, ids=str)
@pytest.mark.parametrize("kind,rel", GUARD_PLANT_SURFACES, ids=str)
def test_planted_guard_silencers_are_rejected(tmp_path: Path, kind: str, rel: str, planting: str) -> None:
    """Every prohibited form planted on every guard surface is named by the shared check."""
    clean = guard_faults(REPO_ROOT)
    assert not clean, "precondition: the real guard surfaces carry no silencer:\n  " + "\n  ".join(clean)
    if kind == "append":
        data = _real_registration(rel)
        _command_nodes(data, "PreToolUse")[0]["command"] += planting
        root = _fixture_root(tmp_path, rel, json.dumps(data))
        faults = registration_silencer_faults(root, rel, ("PreToolUse",))
    elif kind == "rogue":
        data = _real_registration(rel)
        data["hooks"]["PreToolUse"].append(
            {
                "matcher": EXPECTED_MATCHERS[rel],
                "hooks": [{"type": "command", "command": f"bash -c 'true'{planting}"}],
            }
        )
        root = _fixture_root(tmp_path, rel, json.dumps(data))
        faults = registration_silencer_faults(root, rel, ("PreToolUse",))
    else:
        root = _fixture_root(tmp_path, rel, _planted_code_text(rel, planting))
        faults = guard_code_faults(root, rel)
    _assert_named(faults, "process-starting" if kind == "code" else planting)


# ---------------------------------------------------------------------------
# Criterion 3: every prohibited form, planted on every report registration
# ---------------------------------------------------------------------------

REPORT_PLANT_SURFACES: tuple[tuple[str, str], ...] = tuple(
    (rel, event) for rel, events in REPORT_SURFACES.items() for event in events
)


@pytest.mark.parametrize("planting", SILENCER_PLANTINGS, ids=str)
@pytest.mark.parametrize("rel,event", REPORT_PLANT_SURFACES, ids=str)
def test_planted_report_silencers_are_rejected(tmp_path: Path, rel: str, event: str, planting: str) -> None:
    """Every prohibited form planted on every specified report registration is named."""
    clean = report_faults(REPO_ROOT)
    assert not clean, "precondition: the real report hooks carry no silencer:\n  " + "\n  ".join(clean)
    data = _real_registration(rel)
    _command_nodes(data, event)[0]["command"] += planting
    faults = registration_silencer_faults(_fixture_root(tmp_path, rel, json.dumps(data)), rel, REPORT_SURFACES[rel])
    _assert_named(faults, planting)


# ---------------------------------------------------------------------------
# Criterion 4: the matchers are exact
# ---------------------------------------------------------------------------

MATCHER_FAULTS: dict[str, tuple[str, ...]] = {
    ".claude/settings.json": (
        ".*merge_pull_request|Bash",
        "Bash|.*merge_pull_request|WebFetch",
        ".*merge_pull_request",
        "Bash(git merge*)",
    ),
    ".agents/hooks.json": (
        ".*merge_pull_request|run_command",
        "run_command|.*merge_pull_request|Shell",
        ".*merge_pull_request",
        "run_command(git merge*)",
    ),
}
MATCHER_PARAMS: tuple[tuple[str, str], ...] = tuple(
    (rel, planted) for rel, plantings in MATCHER_FAULTS.items() for planted in plantings
)


@pytest.mark.parametrize("rel,planted", MATCHER_PARAMS, ids=str)
def test_guard_matchers_cover_tools_without_arguments(tmp_path: Path, rel: str, planted: str) -> None:
    """A reordered, widened, omitted-tool or argument matcher is rejected; the real ones are exact."""
    live = matcher_faults(REPO_ROOT)
    assert not live, "precondition: the real matchers are exact:\n  " + "\n  ".join(live)
    data = _real_registration(rel)
    _matcher_groups(data, "PreToolUse")[0]["matcher"] = planted
    faults = matcher_faults(_fixture_root(tmp_path, rel, json.dumps(data)), registrations=(rel,))
    _assert_named(faults, planted)
    # and a group that loses its matcher key cannot slip through either
    data = _real_registration(rel)
    del _matcher_groups(data, "PreToolUse")[0]["matcher"]
    faults = matcher_faults(_fixture_root(tmp_path, rel, json.dumps(data)), registrations=(rel,))
    _assert_named(faults, "carries no matcher")


# ---------------------------------------------------------------------------
# Criterion 5: the commands delegate to the parser's adapter, not to grep
# ---------------------------------------------------------------------------

DELEGATION_PARAMS: tuple[tuple[str, str], ...] = tuple(
    (rel, mode) for rel in GUARD_REGISTRATION_FILES for mode in ("grep", "no-adapter")
)


@pytest.mark.parametrize("rel,mode", DELEGATION_PARAMS, ids=str)
def test_guard_commands_delegate_argument_filtering(tmp_path: Path, rel: str, mode: str) -> None:
    """A shell-grep filter and a command without the adapter are both rejected."""
    live = delegation_faults(REPO_ROOT)
    assert not live, "precondition: the real commands delegate cleanly:\n  " + "\n  ".join(live)
    data = _real_registration(rel)
    node = _command_nodes(data, "PreToolUse")[0]
    if mode == "grep":
        node["command"] += " | grep -v risky"
        needle = "filters arguments with shell grep"
    else:
        node["command"] = "python3 scripts/agent_policy.py claude-code"
        needle = "does not delegate to " + ADAPTER_SCRIPT
    faults = delegation_faults(_fixture_root(tmp_path, rel, json.dumps(data)), registrations=(rel,))
    _assert_named(faults, needle)


# ---------------------------------------------------------------------------
# Criterion 6: the valve tracks the deferred fail-closed rule only
# ---------------------------------------------------------------------------


def test_hook_valve_defers_fail_closed_rule() -> None:
    """The valve names the deferred rule and its deadline while it remains open."""
    description, enforcer, deadline = REGEL_VENTILE["hook-behaviour-tests"]
    assert enforcer == DEFERRED_ENFORCER, "the valve does not point at the deferred fail-closed test"
    assert deadline == "2026-12-31", "the valve does not keep the deferred rule's deadline"
    assert description == DEFERRED_DESCRIPTION, (
        "the description does not say RB-H2 is deferred and RB-H1/RB-H3 enforced"
    )
    active = {valve.name: valve for valve in valves()}
    if "hook-behaviour-tests" in active:
        assert active["hook-behaviour-tests"].deadline == date(2026, 12, 31)
    module_text = Path(__file__).read_text(encoding="utf-8")
    deferred_name = DEFERRED_ENFORCER.split("::")[1]
    assert not re.search(rf"^def {deferred_name}\(", module_text, re.MULTILINE), (
        "the deferred test is defined here — the valve would be due at once"
    )


# ---------------------------------------------------------------------------
# The check never passes vacuously: a missing or unreadable surface is named
# ---------------------------------------------------------------------------


def test_missing_or_unreadable_surfaces_fail(tmp_path: Path) -> None:
    """A required surface that is gone, unreadable or eventless is a named failure."""
    faults = registration_silencer_faults(tmp_path, ".claude/settings.json", ("PreToolUse",))
    _assert_named(faults, "registration file .claude/settings.json is missing")
    faults = registration_silencer_faults(tmp_path, ".codex/hooks.json", REPORT_SURFACES[".codex/hooks.json"])
    _assert_named(faults, "registration file .codex/hooks.json is missing")
    broken = _fixture_root(tmp_path / "broken", ".codex/hooks.json", '{"hooks":')
    faults = registration_silencer_faults(broken, ".codex/hooks.json", REPORT_SURFACES[".codex/hooks.json"])
    _assert_named(faults, "registration file .codex/hooks.json is not readable JSON")
    empty = _fixture_root(tmp_path / "empty", ".agents/hooks.json", json.dumps({"hooks": {"PreToolUse": []}}))
    faults = registration_silencer_faults(empty, ".agents/hooks.json", ("PreToolUse",))
    _assert_named(faults, "required registration surface (PreToolUse) carries no command")
    faults = guard_code_faults(tmp_path, "scripts/merge_guard.py")
    _assert_named(faults, "guard code scripts/merge_guard.py is missing")
    unparseable = _fixture_root(tmp_path / "unparseable", "scripts/agent_policy.py", "def broken(:\n")
    faults = guard_code_faults(unparseable, "scripts/agent_policy.py")
    _assert_named(faults, "guard code scripts/agent_policy.py does not parse")
    faults = guard_faults(tmp_path)
    _assert_named(faults, "registration file .claude/settings.json is missing")
    _assert_named(faults, "guard code scripts/merge_guard.py is missing")
    faults = report_faults(tmp_path)
    _assert_named(faults, "registration file .codex/hooks.json is missing")
    faults = matcher_faults(tmp_path)
    _assert_named(faults, "registration file .claude/settings.json is missing")
    faults = delegation_faults(tmp_path)
    _assert_named(faults, "registration file .agents/hooks.json is missing")


# ---------------------------------------------------------------------------
# The counterweight: only the closed list is prohibited
# ---------------------------------------------------------------------------


def test_benign_forms_are_not_flagged(tmp_path: Path) -> None:
    """`|| printf python3`, real-file redirects, suppression and prose stay clean."""
    data = _real_registration(".claude/settings.json")
    _command_nodes(data, "PreToolUse")[0]["command"] += " || printf python3 2>/tmp/audit.log"
    root = _fixture_root(tmp_path / "guard-benign", ".claude/settings.json", json.dumps(data))
    assert not registration_silencer_faults(root, ".claude/settings.json", ("PreToolUse",))

    data = _real_registration(".codex/hooks.json")
    _command_nodes(data, "SessionStart")[0]["command"] += " >/tmp/audit.log 2>&1"
    root = _fixture_root(tmp_path / "report-benign", ".codex/hooks.json", json.dumps(data))
    assert not registration_silencer_faults(root, ".codex/hooks.json", REPORT_SURFACES[".codex/hooks.json"])

    text = (REPO_ROOT / "scripts/agent_policy_hooks.py").read_text(encoding="utf-8")
    text += (
        "\n\ndef _note() -> str:\n"
        '    """Even `cmd || true` redirected to >/dev/null in prose stays prose."""\n'
        '    # os.system("tool 2>/dev/null || true")  # a comment, outside the check\n'
        "    with contextlib.suppress(OSError):\n"
        "        pass\n"
        "    return 'a plain string is not an invocation'\n"
    )
    root = _fixture_root(tmp_path / "code-benign", "scripts/agent_policy_hooks.py", text)
    assert not guard_code_faults(root, "scripts/agent_policy_hooks.py")


def test_registration_template_silencers_are_detected(tmp_path: Path) -> None:
    """The guard scanner reads command templates, including f-string fragments."""
    rel = "scripts/agent_policy.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        planted = text.replace(" claude-code',", " claude-code || true',", 1)
        assert planted != text, "registration template fault was not planted"
        text = planted
    root = _fixture_root(tmp_path, rel, text)
    assert not guard_code_faults(root, rel), "registration command template contains a silencer"


def test_adapter_name_alone_is_not_delegation(tmp_path: Path) -> None:
    """Naming the adapter in echo does not invoke the parser."""
    rel = ".claude/settings.json"
    data = _real_registration(rel)
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        _command_nodes(data, "PreToolUse")[0]["command"] = "echo scripts/agent_policy_hooks.py"
    root = _fixture_root(tmp_path, rel, json.dumps(data))
    assert not delegation_faults(root, (rel,)), "command does not invoke the policy adapter"


def test_every_guard_group_has_matcher(tmp_path: Path) -> None:
    rel = ".claude/settings.json"
    data = _real_registration(rel)
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        data["hooks"]["PreToolUse"].append({"hooks": [{"type": "command", "command": "true"}]})
    root = _fixture_root(tmp_path, rel, json.dumps(data))
    assert not matcher_faults(root, (rel,)), "every guard group must carry its matcher"


def test_imported_subprocess_call_is_scanned(tmp_path: Path) -> None:
    rel = "scripts/merge_guard.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += '\nfrom subprocess import run as invoke\ninvoke("command || true", shell=True)\n'
    root = _fixture_root(tmp_path, rel, text)
    assert not guard_code_faults(root, rel), "imported subprocess call contains a silencer"


def test_quoted_separator_is_not_delegation(tmp_path: Path) -> None:
    rel = ".claude/settings.json"
    data = _real_registration(rel)
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        _command_nodes(data, "PreToolUse")[0]["command"] = "echo 'x; python3 scripts/agent_policy_hooks.py'"
    root = _fixture_root(tmp_path, rel, json.dumps(data))
    assert not delegation_faults(root, (rel,)), "quoted text does not invoke the adapter"


def test_dev_null_prefix_is_real_file(tmp_path: Path) -> None:
    rel = ".claude/settings.json"
    data = _real_registration(rel)
    suffix = ">/dev/null" if os.environ.get("STAGE2_PLANT_FAULT") == "1" else ">/dev/null.log"
    _command_nodes(data, "PreToolUse")[0]["command"] += " " + suffix
    root = _fixture_root(tmp_path, rel, json.dumps(data))
    assert not registration_silencer_faults(root, rel, ("PreToolUse",)), "only /dev/null is prohibited"


def test_alias_process_guard_fault(tmp_path: Path) -> None:
    text = "message = 'command'\n"
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += 'import subprocess as sp\nsp.run("command", shell=True)\n'
    root = _fixture_root(tmp_path, "scripts/merge_guard.py", text)
    assert not guard_code_faults(root, "scripts/merge_guard.py"), "aliased subprocess contains a silencer"


def test_exact_delegation_guard_fault(tmp_path: Path) -> None:
    rel = ".claude/settings.json"
    data = _real_registration(rel)
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        _command_nodes(data, "PreToolUse")[0]["command"] = (
            "false && " + _command_nodes(data, "PreToolUse")[0]["command"]
        )
    assert not delegation_faults(_fixture_root(tmp_path, rel, json.dumps(data)), (rel,)), (
        "registration must equal the rendered command"
    )


def test_shell_token_guard_fault() -> None:
    command = "command || true-helper"
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        command = "command || true"
    assert not _silencer_faults("fixture", command), "only the exact shell token true is prohibited"


@pytest.mark.parametrize(
    "plant",
    [
        'import subprocess as sp\nsp.run("command || " + "true", shell=True)',
        "import pty as p",
        "from multiprocessing import Process as P",
        'import os as operating\noperating.execv("x", [])',
        'from os import posix_spawn as launch\nlaunch("x", [], {})',
    ],
)
def test_guard_process_starts_are_forbidden(tmp_path: Path, plant: str) -> None:
    text = "message = 'ordinary'\n"
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += plant + "\n"
    root = _fixture_root(tmp_path, "scripts/merge_guard.py", text)
    assert not guard_code_faults(root, "scripts/merge_guard.py"), "guard must not start a program"


def test_guard_ordinary_strings_are_not_commands(tmp_path: Path) -> None:
    rel = "scripts/agent_policy.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    text += '\nmessage = "example: command || true"\n'
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += "\nimport subprocess\n"
    root = _fixture_root(tmp_path, rel, text)
    assert not guard_code_faults(root, rel), "ordinary strings are allowed; process imports are not"


def test_guard_command_is_pinned_independently_of_template(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    rel = ".claude/settings.json"
    data = _real_registration(rel)
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        command = "echo scripts/agent_policy_hooks.py"
        _command_nodes(data, "PreToolUse")[0]["command"] = command
        monkeypatch.setitem(REGISTRATIONS["claude-code"]["hooks"][0], "command", command)
    root = _fixture_root(tmp_path, rel, json.dumps(data))
    assert not delegation_faults(root, (rel,)), "registration must equal the independently pinned command"


def test_guard_wildcard_os_import_is_rejected(tmp_path: Path) -> None:
    rel = "scripts/merge_guard.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += '\nfrom os import *\nsystem("command")\n'
    assert not guard_code_faults(_fixture_root(tmp_path, rel, text), rel), "wildcard os import is forbidden"


def test_guard_registration_variable_is_pinned(tmp_path: Path) -> None:
    rel = "scripts/agent_policy.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text = text.replace(
            "REGISTRATIONS: dict[str, dict] = {",
            'cmd = "python3 hook.py || true"\nREGISTRATIONS: dict[str, dict] = {',
            1,
        )
        text = text.replace("f'python3 \"$CLAUDE_PROJECT_DIR/scripts/{HOOK_SCRIPT}\" claude-code'", "cmd", 1)
        assert '"command": cmd' in text
    assert not guard_code_faults(_fixture_root(tmp_path, rel, text), rel), (
        "evaluated registration must match pinned command"
    )


def test_guard_os_is_used_only_by_attribute(tmp_path: Path) -> None:
    rel = "scripts/merge_guard.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += '\nimport os\ngetattr(os, "system")("true")\n'
    assert not guard_code_faults(_fixture_root(tmp_path, rel, text), rel), "os may not be passed on as a value"


def test_guard_registration_changed_later_is_pinned(tmp_path: Path) -> None:
    rel = "scripts/agent_policy.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        marker = "\nif __name__ =="
        assert marker in text
        planted = '\nREGISTRATIONS["claude-code"]["hooks"][0]["command"] += " || true"\n'
        text = text.replace(marker, planted + marker, 1)
    assert not guard_code_faults(_fixture_root(tmp_path, rel, text), rel), "the loaded command must match its pin"


def test_guard_source_is_scanned_before_it_is_loaded(tmp_path: Path) -> None:
    rel = "scripts/agent_policy.py"
    marker = tmp_path / "executed"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8") + f"\nimport os\nos.system('touch {marker}')\n"
    root = _fixture_root(tmp_path, rel, text)
    assert guard_code_faults(root, rel), "the planted program start is reported"
    assert not marker.exists(), "the inspected guard module was executed before the scan rejected it"


@pytest.mark.parametrize(
    "plant",
    [
        "import posix\nposix.system('true')",
        "from posix import system\nsystem('true')",
        "import pty\npty.spawn('true')",
        "import asyncio\nasyncio.run(asyncio.create_subprocess_shell('true'))",
        "import ctypes\nctypes.CDLL(None).system(b'true')",
    ],
)
def test_guard_imports_stay_on_the_closed_list(tmp_path: Path, plant: str) -> None:
    rel = "scripts/merge_guard.py"
    text = (REPO_ROOT / rel).read_text(encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text += f"\n{plant}\n"
    assert not guard_code_faults(_fixture_root(tmp_path, rel, text), rel), "a guard imports only the listed modules"
