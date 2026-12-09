"""The write-allowlist guard for the repository's agent definitions (RB-A4).

A writing agent declares in its front matter where it may write: the `writes:`
key is either `none` (the definition writes nothing inside the repository) or
a nonempty list of bounded, repository-relative entries. A write-capable
definition without a valid declaration is a fault, and so is an entry that
reaches a decision path or the agent acceptance reports, that climbs out of
the repository, or that spans it whole. Read-only definitions (`Read`, `Grep`,
`Glob`, `WebFetch`, `WebSearch`) need no declaration; a declaration they carry
anyway is checked like any other.

`_declaration_violations` is the guard's one choke point. Under
`STAGE2_PLANT_FAULT=1` it reports nothing, standing for the guard being
absent: the planted missing declaration then goes uncaught, and the run
`STAGE2_PLANT_FAULT=1 python3 -m pytest tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write`
must fail.

The checks over the repository itself — the declarations, the raised rule
row, the closed valve — describe the change's end state; they turn green when
the definitions, `docs/governance/regelwerk.md` and `scripts/ramp_valves.py`
move together with this file.

The file also carries the no-shell guard for the five identified read-only
agents (RB-A2, bead coding-harness-5ane.22): each named definition must be
present and declare an explicit, nonempty tool list restricted to the
read-only allowlist. `_read_only_violations` is that guard's one choke
point; the planted-shell fixture feeds it a temporary copy with `Bash`
added and is always on, so no fault switch exists for it. RB-A2's remaining
clauses — executor shell scopes and the four deny entries — stay under the
valve `agents-tool-scopes`.
"""

from __future__ import annotations

import os
import posixpath
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGELWERK = REPO_ROOT / "docs" / "governance" / "regelwerk.md"

sys.path.insert(0, str(REPO_ROOT / "scripts"))

from ramp_valves import REGEL_VENTILE, _enforcer_exists  # noqa: E402

READ_ONLY_TOOLS = frozenset({"Read", "Grep", "Glob", "WebFetch", "WebSearch"})

# The five identified read-only agents (bead coding-harness-5ane.22): the fixed baseline the
# no-shell guard checks, by exact file name under .claude/agents/. Future roles are not classified
# automatically; covering them belongs in the follow-up bead coding-harness-1ecn.
READ_ONLY_BASELINES = (
    "explorer.md",
    "reviewer.md",
    "consistency-auditor.md",
    "migration-supervisor.md",
    "preconditions-gate-runner.md",
)
REPOSITORY_EDITOR_TOOLS = frozenset({"Write", "Edit", "MultiEdit", "NotebookEdit"})
WILDCARDS = frozenset("*?[]{}")
PLANT_FAULT_ENV = "STAGE2_PLANT_FAULT"
PLANS_CHANGES = "plans/changes/"
GUARD_REF = "tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write"

# Criterion 6: the obligations of RB-A4 that this guard does not hold (the human-check section,
# UNKNOWN results, never landing in the agent's own acceptance report) stay under their own valve,
# registered as (what is being waited for, which enforcer would close it, deadline). Its enforcer
# test does not exist yet, so the valve is not due on landing.
AGENT_REPORT_CONTRACT_VALVE = (
    "RB-A4: a writing agent's result carries the section 'was ein Mensch prüft', may be UNKNOWN, "
    "and never lands in its own acceptance report",
    "tests/test_agents.py::test_agent_results_carry_the_human_check_section",
    "2026-12-31",
)

# Criterion 6: RB-A2's remaining obligations stay under their own valve after this change narrowed
# it (bead coding-harness-5ane.22). The read-only no-shell clause is enforced below; the valve
# points at the deferred enforcer of the executor shell scopes and the four permissions.deny
# entries, so its rule-set reference stays valid while only the partial test has landed.
AGENT_TOOL_SCOPES_VALVE = (
    "RB-A2 (remaining clauses): executor shell scopes and four permissions.deny entries "
    "(read-only no-shell enforced by coding-harness-5ane.22)",
    "tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses",
    "2026-12-31",
)

# Criterion 4: the declarations of the write-capable repository definitions, without instance terms.
EXPECTED_DECLARATIONS: dict[str, list[str] | str] = {
    "code-generation-orchestrator.md": ["src/", "tests/"],
    "entity-builder.md": ["src/", "tests/"],
    "reconciliation-orchestrator.md": ["src/", "tests/"],
    "entity-deployer.md": "none",
}


# ---------------------------------------------------------------------------
# The guard
# ---------------------------------------------------------------------------


@dataclass
class _Definition:
    """One agent definition: where it comes from and its parsed front matter."""

    source: str
    front: dict[str, object]


@dataclass
class _Violation:
    """One fault the guard found: which definition, which rule, which entry."""

    source: str
    reason: str
    entry: str | None = None


def _tools_of(front: dict[str, object]) -> list[str] | None:
    """The declared tool names; None when the definition declares no tools key at all."""
    raw = front.get("tools")
    if raw is None:
        return None
    if isinstance(raw, str):
        return [part.strip() for part in raw.split(",") if part.strip()]
    if isinstance(raw, list):
        names = [str(part).strip() for part in raw]
        return [name for name in names if name]
    return [str(raw).strip()]


def _is_write_capable(front: dict[str, object]) -> bool:
    """A definition without a tools key counts as write-capable: the host then grants every tool."""
    tools = _tools_of(front)
    if tools is None:
        return True
    return any(tool not in READ_ONLY_TOOLS for tool in tools)


def _protected_locations() -> list[str]:
    """Decision paths (allowed exactly `[human-decided]` in provenance.yaml) plus the acceptance reports."""
    map_path = REPO_ROOT / "provenance.yaml"
    assert map_path.is_file(), "Precondition: provenance.yaml is present."
    data = yaml.safe_load(map_path.read_text(encoding="utf-8")) or {}
    locations = [str(entry["prefix"]) for entry in data.get("paths", []) if entry.get("allowed") == ["human-decided"]]
    return [*locations, PLANS_CHANGES]


def _fixed_part(entry: str) -> str:
    """The entry up to its first wildcard character (the whole entry when it has none)."""
    cuts = [entry.index(ch) for ch in WILDCARDS if ch in entry]
    return entry[: min(cuts)] if cuts else entry


def _entry_fault(entry: object, protected: list[str]) -> str | None:
    """The rule an entry violates, or None when the entry is well-formed and allowed."""
    if not isinstance(entry, str) or not entry:
        return "malformed: nonempty-string"
    if entry.startswith("/"):
        return "malformed: absolute"
    if "~" in entry:
        return "malformed: tilde"
    if ".." in entry.split("/"):
        return "malformed: traversal"
    if re.search(r"\s", entry):
        return "malformed: whitespace"
    normalized = posixpath.normpath(entry)
    if normalized == ".":
        return "unrestricted"
    first_segment = normalized.split("/", 1)[0]
    if any(ch in WILDCARDS for ch in first_segment):
        return "unrestricted"
    fixed = _fixed_part(normalized)
    if any(fixed.startswith(location) or location.startswith(fixed) for location in protected):
        return "protected"
    return None


def _check_one(definition: _Definition, protected: list[str]) -> list[_Violation]:
    """The faults of one definition's write declaration, or an empty list when it is valid."""
    front = definition.front
    if "writes" not in front:
        if _is_write_capable(front):
            return [_Violation(definition.source, "missing")]
        return []
    value = front["writes"]
    if value is None:
        return [_Violation(definition.source, "empty")]
    if isinstance(value, str):
        if value != "none":
            return [_Violation(definition.source, "malformed: value")]
        tools = _tools_of(front)
        if tools is None or any(tool in REPOSITORY_EDITOR_TOOLS for tool in tools):
            return [_Violation(definition.source, "malformed: none")]
        return []
    if not isinstance(value, list):
        return [_Violation(definition.source, "malformed: value")]
    if not value:
        return [_Violation(definition.source, "empty")]
    faults: list[_Violation] = []
    for raw_entry in value:
        fault = _entry_fault(raw_entry, protected)
        if fault is None:
            continue
        entry_text = raw_entry if isinstance(raw_entry, str) else repr(raw_entry)
        faults.append(_Violation(definition.source, fault, entry_text))
    return faults


def _declaration_violations(definitions: list[_Definition]) -> list[_Violation]:
    """The guard's one choke point, over parsed definitions.

    Under `STAGE2_PLANT_FAULT=1` it reports nothing, standing for the guard
    being absent: the planted missing declaration then goes uncaught, and the
    valve test must fail.
    """
    if os.environ.get(PLANT_FAULT_ENV) == "1":
        return []
    protected = _protected_locations()
    return [violation for definition in definitions for violation in _check_one(definition, protected)]


def _describe(violation: _Violation) -> str:
    text = f"{violation.source}: {violation.reason}"
    if violation.entry is not None:
        text += f" (entry {violation.entry!r})"
    return text


def _parse_definition(text: str, source: str) -> _Definition:
    """Parse the YAML front matter of one definition or fixture."""
    assert text.startswith("---\n"), f"{source}: no front matter to parse"
    end = text.find("\n---", 4)
    assert end != -1, f"{source}: the front matter is never closed"
    front = yaml.safe_load(text[4:end])
    assert isinstance(front, dict), f"{source}: the front matter is not a mapping"
    return _Definition(source=source, front=front)


def _repository_definitions() -> list[_Definition]:
    files = sorted((REPO_ROOT / ".claude" / "agents").glob("*.md"))
    assert files, "Precondition: there are agent definitions under .claude/agents/."
    return [_parse_definition(path.read_text(encoding="utf-8"), path.name) for path in files]


# ---------------------------------------------------------------------------
# The no-shell guard (RB-A2, bead coding-harness-5ane.22)
# ---------------------------------------------------------------------------


def _declared_tools(front: dict[str, object]) -> list[str] | str:
    """The tool names one definition declares, strictly parsed, or the declaration's fault.

    Unlike `_tools_of` this accepts only the two declaration forms RB-A2
    knows — an explicit nonempty comma-separated string or an explicit
    nonempty list of nonempty string names — and reports every other shape
    instead of coercing it: `_tools_of` stringifies non-string entries and
    silently drops empty segments, which is exactly the leak a strict
    allowlist must not have.
    """
    if "tools" not in front:
        return "missing: no tools key"
    raw = front["tools"]
    if raw is None:
        return "empty: null"
    if isinstance(raw, str):
        if not raw.strip():
            return "empty: no names"
        segments = raw.split(",")
        if any(not segment.strip() for segment in segments):
            return "malformed: empty segment"
        return [segment.strip() for segment in segments]
    if isinstance(raw, list):
        if not raw:
            return "empty: no names"
        if any(not isinstance(entry, str) for entry in raw):
            return "malformed: non-string entry"
        if any(not entry.strip() for entry in raw):
            return "malformed: blank entry"
        return [entry.strip() for entry in raw]
    return "malformed: neither string nor list"


def _read_only_violations(agents_dir: Path) -> list[str]:
    """The guard's one choke point, over a directory of agent definitions.

    Every identified baseline must be present under its exact name and carry
    an explicit, nonempty declaration of allowlisted read-only tools. Returns
    one message per fault; an empty list when the directory holds. The real
    definitions, the planted-shell copies and every fault fixture go through
    this same function, so a demonstration cannot run a different checker
    than the real check.
    """
    faults: list[str] = []
    for file_name in READ_ONLY_BASELINES:
        path = agents_dir / file_name
        if not path.is_file():
            faults.append(f"{file_name}: missing from the identified read-only baselines")
            continue
        definition = _parse_definition(path.read_text(encoding="utf-8"), file_name)
        declared = _declared_tools(definition.front)
        if isinstance(declared, str):
            faults.append(f"{file_name}: {declared}")
            continue
        offenders = sorted(tool for tool in declared if tool not in READ_ONLY_TOOLS)
        if offenders:
            faults.append(f"{file_name}: tools outside the read-only allowlist: {offenders}")
    return faults


def _baseline_copy(destination: Path) -> Path:
    """A fresh copy of the five identified definitions, for exercises through the shared checker."""
    destination.mkdir(parents=True)
    agents_dir = REPO_ROOT / ".claude" / "agents"
    for file_name in READ_ONLY_BASELINES:
        text = (agents_dir / file_name).read_text(encoding="utf-8")
        (destination / file_name).write_text(text, encoding="utf-8")
    return destination


# Criterion 1: one unlisted tool each, planted into a temporary baseline copy.
_UNLISTED_TOOL_FIXTURES: list[tuple[str, str]] = [
    ("tools: Read, Grep, Glob, Bash", "Bash"),
    ("tools: Write", "Write"),
    ("tools: Read, Edit, Grep", "Edit"),
    ("tools: MultiEdit", "MultiEdit"),
    ("tools: NotebookEdit", "NotebookEdit"),
    ("tools: Task", "Task"),
    ("tools: mcp__files__read_file", "mcp__files__read_file"),
    ("tools: Bash(git status)", "Bash(git status)"),
    ("tools: Read, read", "read"),
    ("tools: Read, WebRequest", "WebRequest"),
]

# Criterion 2: every invalid declaration form the spec names.
_INVALID_DECLARATION_FIXTURES: list[tuple[str, str]] = [
    ("description: no tools key at all", "missing: no tools key"),
    ("tools:", "empty: null"),
    ('tools: ""', "empty: no names"),
    ("tools: []", "empty: no names"),
    ("tools: 42", "malformed: neither string nor list"),
    ("tools: {read: everything}", "malformed: neither string nor list"),
    ("tools: true", "malformed: neither string nor list"),
    ("tools: Read,,Grep", "malformed: empty segment"),
    ("tools: Read, Grep,", "malformed: empty segment"),
    # A leading comma is an empty segment too; quoted, since a plain scalar may not start with one.
    ("tools: ',Read'", "malformed: empty segment"),
    ('tools: [Read, ""]', "malformed: blank entry"),
    ('tools:\n  - Read\n  - "  "', "malformed: blank entry"),
    ("tools:\n  - Read\n  - 42", "malformed: non-string entry"),
    ("tools:\n  - Read\n  -", "malformed: non-string entry"),
]

# Criterion 3: the valid forms — comma string and YAML list, including sloppy spacing.
_VALID_DECLARATION_FIXTURES: list[str] = [
    "tools: Read",
    "tools: Read, Grep, Glob",
    "tools: Read, Grep, Glob, WebFetch, WebSearch",
    "tools: Read , Grep",
    "tools:\n  - Read\n  - Grep\n  - Glob",
    "tools:\n  - Read\n  - Grep\n  - Glob\n  - WebFetch\n  - WebSearch",
]


# ---------------------------------------------------------------------------
# Fixtures (criterion 5): every invalid form, and the valid counterparts
# ---------------------------------------------------------------------------


def _fixture_text(source: str, front_body: str) -> str:
    """A fixture definition's full text: named, with the given front-matter lines."""
    return f"---\nname: {source}\n{front_body}\n---\n"


# A write-capable definition without a `writes:` key — one fault, several shapes of "write-capable".
_INVALID_FIXTURES: list[tuple[str, str, str, str | None]] = [
    ("fixture-write-no-declaration", "tools: Write", "missing", None),
    ("fixture-no-tools-key", "description: no tools key at all", "missing", None),
    ("fixture-bash-only", "tools: Bash", "missing", None),
    ("fixture-mcp-tool", "tools: mcp__files__write_file", "missing", None),
    ("fixture-multi-edit-only", "tools: MultiEdit", "missing", None),
    ("fixture-notebook-edit-only", "tools: NotebookEdit", "missing", None),
    ("fixture-tools-as-list", "tools:\n  - Write\n  - Grep", "missing", None),
    ("fixture-edit-mixed", "tools: Read, Edit, Grep", "missing", None),
    ("fixture-empty-list", "tools: Write\nwrites: []", "empty", None),
    ("fixture-key-without-value", "tools: Write\nwrites:", "empty", None),
    ("fixture-bare-string", "tools: Write\nwrites: src/", "malformed: value", None),
    ("fixture-entry-not-a-string", 'tools: Write\nwrites: [""]', "malformed: nonempty-string", ""),
    ("fixture-absolute-entry", 'tools: Write\nwrites: ["/etc/"]', "malformed: absolute", "/etc/"),
    ("fixture-tilde-entry", 'tools: Write\nwrites: ["~/notes/"]', "malformed: tilde", "~/notes/"),
    ("fixture-traversal-entry", 'tools: Write\nwrites: ["../outside/"]', "malformed: traversal", "../outside/"),
    ("fixture-whitespace-entry", 'tools: Write\nwrites: ["src dir/"]', "malformed: whitespace", "src dir/"),
    ("fixture-unrestricted-star", 'tools: Write\nwrites: ["*/**"]', "unrestricted", "*/**"),
    ("fixture-unrestricted-md-glob", 'tools: Write\nwrites: ["**/*.md"]', "unrestricted", "**/*.md"),
    ("fixture-unrestricted-brace", 'tools: Write\nwrites: ["{a,b}/"]', "unrestricted", "{a,b}/"),
    ("fixture-none-beside-write", "tools: Write\nwrites: none", "malformed: none", None),
    ("fixture-protected-decisions", 'tools: Write\nwrites: ["decisions/"]', "protected", "decisions/"),
    ("fixture-protected-plans", 'tools: Write\nwrites: ["plans/changes/x/"]', "protected", "plans/changes/x/"),
]

_VALID_WRITE_CAPABLE_FIXTURES: list[tuple[str, str]] = [
    ("fixture-bash-with-bounded-writes", "tools: Bash\nwrites: [src/]"),
    ("fixture-none-beside-bash", "tools: Bash\nwrites: none"),
    ("fixture-write-with-bounded-writes", "tools: Write, Grep\nwrites: [src/, tests/]"),
]

# Criterion 1, in the valve test: the four shapes of a missing or invalid declaration.
_CRITERION_ONE_CASES: list[tuple[str, dict[str, object]]] = [
    ("criterion-one-missing", {"tools": "Write"}),
    ("criterion-one-empty-list", {"tools": "Write", "writes": []}),
    ("criterion-one-malformed-entry", {"tools": "Write", "writes": ["../outside/"]}),
    ("criterion-one-unrestricted-entry", {"tools": "Write", "writes": ["**/*.md"]}),
]


# ---------------------------------------------------------------------------
# The rule set and its history
# ---------------------------------------------------------------------------

ROW_RE = re.compile(r"^\|\s*\*\*(RB-[AHGMPS]\d)\*\*\s*\|(.*)$")


def _regel_columns(text: str, rule_id: str) -> list[str]:
    """The pipe columns of one rule row, split as `tests/test_regelwerk.py` splits them."""
    for line in text.splitlines():
        matched = ROW_RE.match(line)
        if matched and matched.group(1) == rule_id:
            return [column.strip() for column in re.split(r"(?<!\\)\|", matched.group(2))]
    raise AssertionError(f"{rule_id}: no row found in the rule set")


def _regelwerk_frontmatter() -> dict[str, object]:
    text = REGELWERK.read_text(encoding="utf-8")
    assert text.startswith("---\n"), "the rule set has no front matter"
    front = yaml.safe_load(text[4 : text.find("\n---", 4)])
    assert isinstance(front, dict), "the rule set's front matter is not a mapping"
    return front


# ---------------------------------------------------------------------------
# The tests
# ---------------------------------------------------------------------------


def test_agents_declare_writes_allowlist_when_they_can_write() -> None:
    """Every write-capable repository definition declares its allowed writes (criteria 1 and 4).

    The planted missing declaration is checked first on purpose: under
    `STAGE2_PLANT_FAULT=1` the guard reports nothing, and this is the
    assertion the planted-fault run must fail on.
    """
    planted = _Definition(source="planted-fault-agent", front={"tools": "Write"})
    uncaught = _declaration_violations([planted])
    assert uncaught, (
        "the planted missing declaration went uncaught: a write-capable definition without `writes:` passed the guard"
    )
    for label, front in _CRITERION_ONE_CASES:
        findings = _declaration_violations([_Definition(source=label, front=front)])
        assert findings, f"{label}: the guard passed on a write-capable definition"
    definitions = _repository_definitions()
    findings = _declaration_violations(definitions)
    assert not findings, "a repository agent definition violates the write-allowlist rule:\n  " + "\n  ".join(
        _describe(violation) for violation in findings
    )
    for file_name, expected in EXPECTED_DECLARATIONS.items():
        definition = next((item for item in definitions if item.source == file_name), None)
        assert definition is not None, f"{file_name}: not among the agent definitions"
        actual = definition.front.get("writes")
        assert actual == expected, f"{file_name}: the writes declaration is {actual!r}, expected {expected!r}"


def test_invalid_write_allowlists_are_rejected() -> None:
    """Each invalid fixture fails with its named reason; each valid counterpart passes (criterion 5)."""
    for source, front_body, reason, entry in _INVALID_FIXTURES:
        definition = _parse_definition(_fixture_text(source, front_body), source)
        violations = _declaration_violations([definition])
        found = [(violation.source, violation.reason, violation.entry) for violation in violations]
        assert found == [(source, reason, entry)], f"{source}: expected {reason!r}, got {found}"
    for source, front_body in _VALID_WRITE_CAPABLE_FIXTURES:
        definition = _parse_definition(_fixture_text(source, front_body), source)
        findings = _declaration_violations([definition])
        assert not findings, f"{source}: a valid definition was refused: {_describe(findings[0])}"


def test_normalized_protected_write_paths_are_rejected(monkeypatch) -> None:
    """Equivalent paths cannot bypass the protected-location check."""
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        monkeypatch.setattr(posixpath, "normpath", lambda path: path)
    for entry in ("./decisions/", "./plans/changes/x/", "src/./../decisions/", "./src/./file"):
        definition = _Definition(source="fixture", front={"tools": "Write", "writes": [entry]})
        violations = _check_one(definition, _protected_locations())
        expected = (
            "malformed: traversal" if ".." in entry.split("/") else (None if entry == "./src/./file" else "protected")
        )
        assert [(v.reason, v.entry) for v in violations] == ([(expected, entry)] if expected else []), (
            f"{entry}: expected {expected}, got {violations}"
        )


def test_read_only_agent_needs_no_write_allowlist() -> None:
    """A read-only definition is not asked for a declaration; one it carries is still checked (criterion 3)."""
    source = "fixture-read-only-all-tools"
    read_only = _parse_definition(_fixture_text(source, "tools: Read, Grep, Glob, WebFetch, WebSearch"), source)
    assert not _declaration_violations([read_only]), "a read-only definition without a declaration was refused"
    for label, front_body, reason in (
        ("fixture-read-only-absolute", 'tools: Read\nwrites: ["/etc/"]', "malformed: absolute"),
        ("fixture-read-only-protected", 'tools: Read\nwrites: ["decisions/"]', "protected"),
    ):
        definition = _parse_definition(_fixture_text(label, front_body), label)
        found = [violation.reason for violation in _declaration_violations([definition])]
        assert found == [reason], f"{label}: a carried declaration is checked like any other ({reason!r}), got {found}"
    for definition in _repository_definitions():
        tools = _tools_of(definition.front)
        if tools is None or any(tool not in READ_ONLY_TOOLS for tool in tools):
            continue
        violations = _declaration_violations([definition])
        missing = [violation for violation in violations if violation.reason == "missing"]
        assert not missing, f"{definition.source}: a read-only definition was asked for a write declaration"


def test_rule_names_guard_at_level_four() -> None:
    """RB-A4 stands at level 4, names this guard, and parks its remainder in the new valve (criterion 6)."""
    text = REGELWERK.read_text(encoding="utf-8")
    columns = _regel_columns(text, "RB-A4")
    assert columns[1] == "4", f"RB-A4 stands at level {columns[1]!r}, expected 4"
    enforcer = columns[2].replace("`", "")
    assert GUARD_REF in enforcer, f"RB-A4 does not name the guard as its enforcer: {columns[2]!r}"
    assert "Ramp:agent-report-contract" in enforcer, f"RB-A4 does not name its remaining valve: {columns[2]!r}"
    row = next(line for line in text.splitlines() if line.startswith("| **RB-A4** |"))
    assert "Ramp:agent-writes-allowlist" not in row, "RB-A4 still names the closed valve"
    assert REGEL_VENTILE["agent-report-contract"] == AGENT_REPORT_CONTRACT_VALVE, (
        "the valve agent-report-contract is not registered as criterion 6 requires: "
        f"{REGEL_VENTILE.get('agent-report-contract')!r}"
    )


def test_allowlist_valve_closed_and_history_recorded() -> None:
    """The valve left the active list with a dated closing comment; the rule set records the raise (criterion 7)."""
    assert "agent-writes-allowlist" not in REGEL_VENTILE, "the valve agent-writes-allowlist is still active"
    ramp_text = (REPO_ROOT / "scripts" / "ramp_valves.py").read_text(encoding="utf-8")
    assert re.search(r'"agent-writes-allowlist"[^\n]*closed on \d{4}-\d{2}-\d{2}', ramp_text), (
        "ramp_valves.py holds no dated closing comment for agent-writes-allowlist"
    )
    version = str(_regelwerk_frontmatter()["version"])
    # The raise came with 8.0.0; a later release keeps it (RB-H4 took 9.0.0 next).
    assert tuple(int(n) for n in version.split(".")) >= (8, 0, 0), (
        f"the rule set stands at {version}, expected 8.0.0 or later (one major above 7.0.0)"
    )
    text = REGELWERK.read_text(encoding="utf-8")
    start = text.find("### 8.0.0 — ")
    assert start != -1, "the change history has no entry for 8.0.0"
    following = text.find("\n### ", start + 1)
    block = text[start : following if following != -1 else len(text)]
    tests_line = next((line for line in block.splitlines() if line.lstrip().startswith("- **Tests:**")), "")
    assert tests_line, "the 8.0.0 history entry has no Tests line"
    for required in ("tests/test_agents.py", "tests/test_regelwerk.py"):
        assert required in tests_line, f"the Tests line of 8.0.0 does not name {required}"
    for label in ("**Geändert:**", "**Agents/Hooks/Templates:**", "**lakeswitch-ai:**"):
        assert label in block, f"the 8.0.0 history entry lacks {label}"


# ---------------------------------------------------------------------------
# The no-shell guard tests (RB-A2, bead coding-harness-5ane.22)
# ---------------------------------------------------------------------------


def test_read_only_agents_have_no_bash(tmp_path: Path) -> None:
    """The five identified read-only agents declare only read-only tools (criterion 1).

    The unlisted-tool zoo runs through the same checker as the real
    definitions: a checker that let an unlisted tool pass would green the
    real tree and fail here first, on the planted copy.
    """
    faults = _read_only_violations(REPO_ROOT / ".claude" / "agents")
    assert not faults, "a read-only baseline carries a tool outside the allowlist:\n  " + "\n  ".join(faults)
    for index, (front_body, offender) in enumerate(_UNLISTED_TOOL_FIXTURES):
        work = _baseline_copy(tmp_path / f"unlisted-{index}")
        (work / "explorer.md").write_text(_fixture_text("explorer", front_body), encoding="utf-8")
        planted = _read_only_violations(work)
        expected = [f"explorer.md: tools outside the read-only allowlist: ['{offender}']"]
        assert planted == expected, f"{front_body!r}: the unlisted tool {offender!r} passed: {planted}"


def test_read_only_invalid_tools_are_rejected(tmp_path: Path) -> None:
    """Each invalid declaration form fails with its named fault, valid forms pass (criteria 2 and 3)."""
    for index, (front_body, fault) in enumerate(_INVALID_DECLARATION_FIXTURES):
        work = _baseline_copy(tmp_path / f"invalid-{index}")
        (work / "explorer.md").write_text(_fixture_text("explorer", front_body), encoding="utf-8")
        planted = _read_only_violations(work)
        assert planted == [f"explorer.md: {fault}"], f"{front_body!r}: expected {fault!r}, got {planted}"


def test_read_only_valid_tools_are_accepted(tmp_path: Path) -> None:
    """A valid nonempty allowlisted declaration passes as string or list (criterion 3)."""
    for index, front_body in enumerate(_VALID_DECLARATION_FIXTURES):
        work = _baseline_copy(tmp_path / f"valid-{index}")
        (work / "explorer.md").write_text(_fixture_text("explorer", front_body), encoding="utf-8")
        faults = _read_only_violations(work)
        assert faults == [], f"a valid declaration was refused: {front_body!r} -> {faults}"


def test_read_only_planted_shell_is_rejected(tmp_path: Path) -> None:
    """A planted Bash is reported by the same checker the real tree runs through (criterion 4).

    Always on, and always through a temporary copy: no repository definition
    is changed, and no fault switch exists for this guard.
    """
    agents_dir = REPO_ROOT / ".claude" / "agents"
    for index, planted_name in enumerate(READ_ONLY_BASELINES):
        _, head, body = (agents_dir / planted_name).read_text(encoding="utf-8").split("---\n", 2)
        front = yaml.safe_load(head)
        assert "Bash" not in str(front["tools"]), f"{planted_name}: precondition, the real definition carries no shell"
        # Parsed and written back, so no spelling of the declaration can break the planting (F-19, F-21).
        for form, tools in (("string", "Read, Grep, Glob, Bash"), ("list", ["Read", "Grep", "Glob", "Bash"])):
            work = _baseline_copy(tmp_path / f"planted-{index}-{form}")
            planted = yaml.safe_dump({**front, "tools": tools}, allow_unicode=True)
            (work / planted_name).write_text(f"---\n{planted}---\n{body}", encoding="utf-8")
            expected = [f"{planted_name}: tools outside the read-only allowlist: ['Bash']"]
            assert _read_only_violations(work) == expected, (
                f"{planted_name} ({form}): the planted shell was not reported"
            )


def test_read_only_missing_baseline_is_rejected(tmp_path: Path) -> None:
    """A missing or renamed baseline definition fails the checker (criterion 7)."""
    for index, absent in enumerate(READ_ONLY_BASELINES):
        work = _baseline_copy(tmp_path / f"missing-{index}")
        (work / absent).unlink()
        faults = _read_only_violations(work)
        expected = [f"{absent}: missing from the identified read-only baselines"]
        assert faults == expected, f"a removed baseline went unnoticed: {absent} -> {faults}"
    renamed = _baseline_copy(tmp_path / "renamed")
    (renamed / "explorer.md").rename(renamed / "explorer-under-a-new-name.md")
    faults = _read_only_violations(renamed)
    assert faults == ["explorer.md: missing from the identified read-only baselines"], (
        f"a renamed baseline went unnoticed: {faults}"
    )


def test_read_only_valve_predicate_recognizes_enforcer() -> None:
    """The valve predicate finds the no-shell test once it exists (criterion 5).

    The reference is synthetic — built here, not read from the valve — and
    the negative control pins the predicate against a constant True.
    """
    ref = "tests/test_agents.py::test_read_only_agents_have_no_bash"
    assert _enforcer_exists(ref), f"the valve predicate does not recognize the existing test {ref!r}"
    assert not _enforcer_exists("tests/test_agents.py::test_this_test_does_not_exist"), (
        "the valve predicate reports tests that do not exist"
    )


def test_read_only_valve_tracks_remaining_clauses() -> None:
    """The live valve names the deferred enforcer and deadline, never the enforced clause (criterion 6)."""
    assert REGEL_VENTILE.get("agents-tool-scopes") == AGENT_TOOL_SCOPES_VALVE, (
        "the live valve agents-tool-scopes differs from what criterion 6 requires: "
        f"{REGEL_VENTILE.get('agents-tool-scopes')!r}"
    )
