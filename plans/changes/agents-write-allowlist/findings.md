---
title: "Findings — agents-write-allowlist"
category: findings
status: draft
implementation_status: none
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.20
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — agents-write-allowlist

Stage-2 call, 2026-11-29: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6244 commits, 12 rules.

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6245 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:2c108f286868bd9ecd2240e260601be55b3edcd0c4c9f211819f5f6b75172827

Spec review commit: 1ea6e569d8ed2a56cf30ee1711e3ec99d42e2ac3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC6 and AC7; Non-goals, first bullet | The RB-A4 row holds four obligations: the write declaration, the "never into the decision tree, never into its own acceptance report" clause, the „was ein Mensch prüft" section and a result in which `UNKNOWN` may occur. Rule-set §2 says a `Ramp:` entry means "this part is not yet enforced". Reading A follows the 7.0.0 precedent for RB-A1: the whole row goes to level 4 and names only the guard. Without any Ramp left, the row then claims a machine holds all four obligations, which contradicts Non-goal 1. Reading B follows the RB-M1 precedent, a level-4 row that names tests plus a Ramp: the row names the guard plus a new dated valve for the parts nobody enforces, or the row is split or reworded. The spec names no such valve, enforcer or deadline. AC6's refutation only forbids the old valve, so it does not choose between the two. The readings give different `REGEL_VENTILE` contents, a different row and a different §7 entry. | Opus | in spec — reading B: criterion 6 adds valve agent-report-contract (bounded standing grant) | — |
| S-2 | MAJOR | SPEC | base | spec.md, AC1 and AC2; Open decisions | The spec does not say what form the declaration takes, and research.md ("What is unclear") left this open too. Undecided: a frontmatter key or a body section (the RB-A1 pattern, possibly with a §6 clause); its key or heading name; the entry syntax (path prefix, glob, list); and which files count as agent definitions (only `.claude/agents/*.md`, or also the `.codex/agents/*.toml` definitions the 7.0.0 entry expects). Without a grammar, the "malformed" case in AC2 cannot be refuted, because any parse the implementer invents decides what counts as malformed. | Opus | in spec — Terms: writes: key in .claude/agents front matter with its grammar | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and AC2 ("unrestricted repository-wide entry"); Open decisions, second bullet ("bounded patterns") | Reading A: only entries that name the whole tree (`.`, `/`, `*`, `**`, `**/*`) count as unrestricted, so `**/*.md` or `*/**` pass as bounded patterns. Reading B: any entry whose first segment is a wildcard reaches every top-level directory and counts as unrestricted, so `**/*.md` fails. The two readings produce different guards and accept different declarations. | Opus | in spec — reading B: Terms, unrestricted entry (bounded standing grant) | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, Protected areas; Non-goals, first bullet; Definition of Done, third bullet | Reading A: the guard rejects any allowlist entry that covers decision records or agent acceptance reports. That needs a path mapping the spec does not give (`decisions/`, ADRs, `plans/changes/*/decisions.md`, `findings.md`?), and research.md notes the terms are not pinned to paths. The guard would then enforce RB-A4's "never into the decision tree, never into its own acceptance report". Reading B: that clause is one of the "other obligations" Non-goal 1 excludes, and the guard does not check what entries point at. Then nothing checks it: the DoD check of the PR's file list cannot show what a declaration permits. Under A, an entry `decisions/**` fails the guard; under B, it passes. | Opus | in spec — reading A: criterion 2 refuses decision-path entries (bounded standing grant) | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC1 and AC3 | AC1 triggers on `Write`, `Edit` or `Bash`, and AC3 exempts "only read-only tools", but no list of read-only tools exists. Three cases are undecided. First, a definition that carries another write-capable tool (`NotebookEdit`, `MultiEdit`, an MCP write tool) and none of the three named ones. Second, a definition without a `tools:` key, which Claude Code gives every tool. Third, `tools:` written as a YAML list instead of a comma string. AC1 and AC3 together cover none of these, so the implementer has to decide whether such a definition must declare. | Opus | in spec — Terms: read-only tool set, missing tools: is write-capable | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC1 ("nonempty", "repository-relative"); Open decisions, first bullet | Counting `Bash` as write-capable pulls in `entity-deployer` (`Read, Bash, Grep, Glob`). That agent writes "in die Zielumgebung", which is outside the repository. AC1 still requires a nonempty list of repository-relative locations for it. The spec does not say what an agent declares when its writes go outside the repository, or when it writes nothing there. The implementer either invents a placeholder path or invents a "no repository writes" form, and AC1's "nonempty" forbids the second. | Opus | in spec — Terms: writes: none for agents that write outside the repository | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("repository-relative"); Non-goals, second bullet | `.claude/agents/` travels with the kit as a mechanism (`scripts/kit/manifest.yaml:208`), and RB-A4 applies in P, L and I. `entity-builder` and `code-generation-orchestrator` write according to the contract of the repository the session runs in. Reading A: locations are relative to this harness repository, and the guard may check that they exist here, so the declarations describe a layout that instances do not share. Reading B: locations are relative to the repository the session runs in, and the guard checks only their shape. An entry such as `src/entities/**` that does not exist here fails under A and passes under B. | Opus | in spec — reading B: shape check only (bounded standing grant) | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC2 and AC5 | The guard is a test over the repository's real definitions, and the planted-fault run in AC5 only covers the "missing" case. No criterion asks for committed counter-tests for the empty, malformed and unrestricted cases (the fixture pattern of `tests/test_explorer_reviewer_agents.py`). A guard that only checks whether a declaration exists passes AC4, AC5 and every check that would be committed. Those three AC2 cases can only go red through a manual edit of a real definition that leaves no record. | Opus | in spec — criterion 5: committed fixtures for every fault | — |
| S-9 | MINOR | SPEC | base | spec.md, AC7 ("the version is not raised appropriately") | The spec names no target version. Rule-set §4 maps MAJOR to a rule removed or its meaning changed, MINOR to a new rule and PATCH to wording or a test name. A change of level and enforcer fits none of these literally; 7.0.0 called it MAJOR. Both 8.0.0 and 7.0.1 can be argued, and a split row under S-1 would add a new rule. So no version can be shown to refute the criterion. | Opus | in spec — criterion 7: one major above the base version | — |
| S-10 | MINOR | SPEC | base | spec.md, Definition of Done, second bullet; Non-goals, second bullet | The definitions the guard checks travel with the kit as a mechanism. A new `tests/test_agents.py` would fall under the `tests/` catch-all as `bestand` (`scripts/kit/manifest.yaml:407`), so it would not travel with them. The spec does not say whether the enforcer travels. That decides what the §7 `lakeswitch-ai:` line says, and whether the guard must also hold in the probe copy. | Opus | in spec — criterion 7: test stays bestand, lakeswitch-ai line | — |

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6248 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:9f2e2e13a5d7539963c89344e7b188f21657ad071026e5448f1aaaa5c2689501

Spec review commit: 67f49ce982b766074223cf1bebbc933d7b4b939a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-11 | [AMBIGUITY] | SPEC | fix-r1 | spec.md, AC2 (definition of "decision path" and its refutation) | In `provenance.yaml`, the prefixes whose allowed classes are exactly `[human-decided]` are `docs/governance/quality-gates.md`, `docs/governance/regelwerk.md`, `decisions/answers/`, `decisions/adoption.yaml`, `decisions/gates.yaml`, `docs/adr/` and `.claude/rules/`. `decisions/` itself has no entry. Reading A: an entry is "under a decision path" when it lies inside such a prefix, that is, when it starts with one. Then `decisions/` and `decisions/**` pass the guard, which is exactly the case AC2's own refutation forbids. Reading B: an entry is "under a decision path" when what it covers overlaps a decision prefix, parent directories included. Then `decisions/`, `docs/`, `docs/governance/`, `.claude/` and globs such as `decisions/*.yaml` or `docs/**` all fail. This reading also needs a way to match a glob against a prefix, and the spec does not define one. The two readings produce different guards. | Opus | in spec — reading B: Terms, protected location with prefix matching both ways (bounded standing grant) | — |
| S-12 | MAJOR | SPEC | fix-r1 | spec.md, AC6 (new valve `agent-report-contract`) | Every `REGEL_VENTILE` entry is a triple: what is missing, an enforcer ref, and a deadline. `_regel_ventil` makes the valve due as soon as that ref exists (`scripts/ramp_valves.py:192`, `:330`). AC6 gives the valve's name and date only. It does not give the condition sentence, the enforcer ref the valve waits for, or the file where that enforcer would live. The implementer has to invent both. If the invented ref already exists (for example the new guard itself), the valve is due on the day it lands and the `ramp-valves` gate goes red. AC6's refutation passes whatever ref is chosen, so a wrong ref cannot make it fail. | Opus | in spec — criterion 6 gives the valve triple and a not-yet-existing enforcer ref | — |
| S-13 | MAJOR | SPEC | base | spec.md, AC4; Protected areas | AC4 says `code-generation-orchestrator`, `entity-builder` and `reconciliation-orchestrator` get lists, but not which entries the lists hold or where those entries come from. The three bodies name no location. They defer to the `AGENTS.md` of the repository the session runs in, and `test_agent_definitions_carry_no_instance_terms` forbids naming an instance's systems. So the implementer invents the locations (`src/`? `models/`? `tests/`?). AC4 passes on any list that has the right shape and avoids decision paths, so a wrong limit cannot make it fail. The promise in Protected areas, that acceptance reports are not made writable, depends on these lists. "Agent acceptance report" is mapped to no path anywhere. | Opus | in spec — criterion 4 fixes the lists; plans/changes/ is a protected location | — |
| S-14 | [AMBIGUITY] | SPEC | fix-r1 | spec.md, Terms ("Write declaration", `none`); AC1 | Terms allow `writes: none` and gloss it as "the agent writes nothing in the repository". Reading A: `none` is a valid value for any write-capable definition. Then a definition with `tools: Read, Write, Edit` and `writes: none` passes the guard, and any writing agent can leave the allowlist with one word. Reading B: the gloss is a condition. Then `none` is refused wherever the definition carries a file-writing tool (`Write`, `Edit`, `MultiEdit`, `NotebookEdit`), and only definitions limited to Bash or MCP tools, such as `entity-deployer`, may use it. AC1's refutation names neither case. | Opus | in spec — reading B: none refused beside a file-writing tool (bounded standing grant) | — |
| S-15 | [AMBIGUITY] | SPEC | fix-r1 | spec.md, Terms ("Write declaration", "Unrestricted entry") | Terms speak of "a glob whose wildcards (`*`, `**`)" appear after a first segment free of wildcards. Reading A: the parenthesis is the complete list, so `?`, `[...]` and `{...}` are literal characters. Then `{decisions,src}/` and `?/` count as a prefix or file path and pass both the unrestricted check and the decision-path check. Reading B: the parenthesis gives examples, and any glob metacharacter counts as a wildcard. Then both entries have a wildcard in their first segment, count as unrestricted, and fail. | Opus | in spec — reading B: every glob metacharacter is a wildcard (bounded standing grant) | — |
| S-16 | [AMBIGUITY] | SPEC | fix-r1 | spec.md, AC1, AC2 and AC3 | The criteria give three different scopes. AC1 applies the form in Terms only "while an agent definition carries a write-capable tool". AC2 applies to any write declaration. AC3 only says a read-only definition need not declare. Take a read-only definition that carries `writes:` anyway. Reading A: the guard ignores the declaration, so `writes: [/etc/]` and `writes: [decisions/]` both pass. Reading B: every declaration that is present is checked, so both fail. Reading C: only AC2 applies, so `decisions/` fails and `/etc/` passes. | Opus | in spec — reading B: a present declaration is always checked (bounded standing grant) | — |
| S-17 | MAJOR | SPEC | fix-r1 | spec.md, AC5 (fixture list); Terms ("Read-only tool") | AC5's fixtures cover a definition without `tools:`, a read-only definition and the declaration faults. None covers a definition whose only write-capable tool is `Bash`, an MCP tool, `MultiEdit` or `NotebookEdit`, and none writes `tools:` as a YAML list. A guard that treats only `Write`/`Edit` as write-capable, or that reads only comma strings, still passes AC4 (`entity-deployer` declares `none` either way) and every committed fixture. The reverse error also goes unseen: a guard that counts `WebFetch` or `WebSearch` as write-capable passes unless the read-only fixture carries all five read-only tools. So the tool classification in Terms cannot fail through any committed check. Only a manual edit of a real definition would show it. | Opus | in spec — criterion 5 fixtures for each tool class and the YAML list form | — |
| S-18 | MINOR | SPEC | fix-r1 | spec.md, AC5 ("a malformed entry (each rule of Terms once)", "a definition without `tools:`") | One fixture per rule cannot be built for the form rule. That rule allows a path prefix, a file path, or a glob whose first segment has no wildcard. Every entry that breaks it is already unrestricted, because any string without a wildcard counts as a file path and a wildcard in the first segment is unrestricted by definition. For that rule the fixture either repeats the unrestricted fixture or does not exist, and the spec does not say which reason `*/**` should report. The fixture without `tools:` has the same problem: it can report the missing declaration or a reason of its own. In both cases nothing fixes which reason is expected, so the "named reason" cannot be checked. | Opus | in spec — criterion 5 names the expected reason per fixture | — |

Stage-2 call, 2026-11-30: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1328 files, 6250 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-30

Spec fingerprint: sha256:ac7acaa1215a00ae3ba682a226596c60f059065b35cdc0d6292f2354100c1331

Spec review commit: cff6315ede261e1fe8723550c29ecd31236524e3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-19 | MAJOR | SPEC | fix-r2 | spec.md, Terms ("Write declaration"); AC1 and AC5 | Terms allow exactly two value forms, the string `none` and a nonempty YAML list, but no criterion or fixture covers a `writes:` value that is neither: a bare string (`writes: src/`, plausibly written by whoever edits a definition) or a key with no value (YAML null). AC1's refutation enumerates only "no key, an empty list, a malformed entry, an unrestricted entry", and AC5's `empty` is defined as "an empty list" only. So a guard whose checker treats the key as present-and-fine passes both criteria while a definition declares nothing usable, and a guard that rejects the value must invent both the verdict and the reason string, which no fixture pins. Reading A (accept it as one entry) and reading B (reject it as `malformed` or `empty`) both satisfy every criterion as written. | deepseek-v4.1-flash | in spec — Terms and criterion 5: bare string malformed, null empty (final draft after round 3) | — |
| S-20 | [AMBIGUITY] | SPEC | fix-r2 | spec.md, Non-goals, first bullet; AC2 with Terms ("Protected location"); AC6 | The repair of S-1 left the spec saying both that RB-A4's "never into its own acceptance report" is unenforced and that the guard enforces it. Terms make `plans/changes/` a protected location precisely because the agent acceptance reports (`findings.md`) live there, and AC2 requires the guard to fail on `plans/changes/x/`; that is the declaration-level reading of the clause. Non-goals then list "the own acceptance report" among the obligations that stay unenforced and forbid "claiming the declaration guard enforces them", and AC6 justifies the new valve with the same obligation ("never lands in its own acceptance report"). Reading A: the declaration is already held by the guard and only the runtime landing is open, so the Non-goals bullet and the valve's condition sentence are wrong and the row must separate the two halves. Reading B: the guard's `plans/changes/` protection is not enforcement of that clause, which leaves the Terms gloss of `plans/changes/` unexplained. The two readings produce different row text in a human-decided file and different valve triples. | deepseek-v4.1-flash | in spec — reading A: the guard holds the declaration half, the valve the run-time half (final draft after round 3, bounded standing grant) | — |
| S-21 | MINOR | SPEC | fix-r2 | spec.md, AC7 (Tests line); Definition of Done, first bullet | AC7 fixes the §4 **Tests** line as "`tests/test_agents.py` added", yet the raise cannot leave `make verify` green without editing `tests/test_regelwerk.py`: `test_a_level_four_rule_without_an_enforcer_is_caught` copies the rule set and asserts that the string `\| 2 \| \`Ramp:agent-writes-allowlist\`` is present (`_kopie`, "mutation does not take"), and once RB-A4 is raised that literal is gone. The spec names no such edit, so the implementer must invent whether the mutation gets a new victim, and AC7 as worded then requires a change-history line that omits a test file the same pull request changed. AC7's refutation ("the history entry missing one of the four lines") cannot catch a Tests line whose parenthetical is incomplete. | deepseek-v4.1-flash | in spec — criterion 7 names the test_regelwerk mutation move (final draft after round 3) | — |

Stage-2 call, 2026-11-30: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1328 files, 6253 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_agents.py` +396 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_agents.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> FFF..                                                                    [100%]
> =================================== FAILURES ===================================
> _______________ test_allowlist_valve_closed_and_history_recorded _______________
> [gw4] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_allowlist_valve_closed_and_history_recorded() -> None:
>         """The valve left the active list with a dated closing comment; the rule set records the raise (criterion 7)."""
> >       assert "agent-writes-allowlist" not in REGEL_VENTILE, "the valve agent-writes-allowlist is still active"
> E       AssertionError: the valve agent-writes-allowlist is still active
> E       assert 'agent-writes-allowlist' not in {'adversarial-record': ('RB-M3: an accepted contract presupposes an adversarial source verification', 'tests/test_vali...ore the delivery unit', 'tests/test_human_gates.py::test_a_unit_cannot_close_while_a_gate_is_open', '2026-12-31'), ...}
>
> tests/test_agents.py:375: AssertionError
> _____________________ test_rule_names_guard_at_level_four ______________________
> [gw3] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_rule_names_guard_at_level_four() -> None:
>         """RB-A4 stands at level 4, names this guard, and parks its remainder in the new valve (criterion 6)."""
>         text = REGELWERK.read_text(encoding="utf-8")
>         columns = _regel_columns(text, "RB-A4")
> >       assert columns[1] == "4", f"RB-A4 stands at level {columns[1]!r}, expected 4"
> E       AssertionError: RB-A4 stands at level '2', expected 4
> E       assert '2' == '4'
> E         
> E         - 4
> E         + 2
>
> tests/test_agents.py:361: AssertionError
> ___________ test_agents_declare_writes_allowlist_when_they_can_write ___________
> [gw0] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_agents_declare_writes_allowlist_when_they_can_write() -> None:
>         """Every write-capable repository definition declares its allowed writes (criteria 1 and 4).
>     
>         The planted missing declaration is checked first on purpose: under
>         `STAGE2_PLANT_FAULT=1` the guard reports nothing, and this is the
>         assertion the planted-fault run must fail on.
>         """
>         planted = _Definition(source="planted-fault-agent", front={"tools": "Write"})
>         uncaught = _declaration_violations([planted])
>         assert uncaught, (
>             "the planted missing declaration went uncaught: a write-capable definition without `writes:` passed the guard"
>         )
>         for label, front in _CRITERION_ONE_CASES:
>             findings = _declaration_violations([_Definition(source=label, front=front)])
>             assert findings, f"{label}: the guard passed on a write-capable definition"
>         definitions = _repository_definitions()
>         findings = _declaration_violations(definitions)
> >       assert not findings, "a repository agent definition violates the write-allowlist rule:\n  " + "\n  ".join(
>             _describe(violation) for violation in findings
>         )
> E       AssertionError: a repository agent definition violates the write-allowlist rule:
> E           code-generation-orchestrator.md: missing
> E           entity-builder.md: missing
> E           entity-deployer.md: missing
> E           reconciliation-orchestrator.md: missing
> E       assert not [_Violation(source='code-generation-orchestrator.md', reason='missing', entry=None), _Violation(source='entity-builder....md', reason='missing', entry=None), _Violation(source='reconciliation-orchestrator.md', reason='missing', entry=None)]
>
> tests/test_agents.py:313: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_agents.py::test_allowlist_valve_closed_and_history_recorded
> FAILED tests/test_agents.py::test_rule_names_guard_at_level_four - AssertionE...
> FAILED tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write
> 3 failed, 2 passed in 0.58s
> ```

Stage-2 call, 2026-11-30: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1329 files, 6255 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/agents-write-allowlist/plan.md` +6 -6
> - `tests/test_regelwerk.py` +10 -6
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .FFF..                                                                   [100%]
> =================================== FAILURES ===================================
> _____________________ test_rule_names_guard_at_level_four ______________________
> [gw3] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_rule_names_guard_at_level_four() -> None:
>         """RB-A4 stands at level 4, names this guard, and parks its remainder in the new valve (criterion 6)."""
>         text = REGELWERK.read_text(encoding="utf-8")
>         columns = _regel_columns(text, "RB-A4")
> >       assert columns[1] == "4", f"RB-A4 stands at level {columns[1]!r}, expected 4"
> E       AssertionError: RB-A4 stands at level '2', expected 4
> E       assert '2' == '4'
> E         
> E         - 4
> E         + 2
>
> tests/test_agents.py:361: AssertionError
> _______________ test_allowlist_valve_closed_and_history_recorded _______________
> [gw4] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_allowlist_valve_closed_and_history_recorded() -> None:
>         """The valve left the active list with a dated closing comment; the rule set records the raise (criterion 7)."""
> >       assert "agent-writes-allowlist" not in REGEL_VENTILE, "the valve agent-writes-allowlist is still active"
> E       AssertionError: the valve agent-writes-allowlist is still active
> E       assert 'agent-writes-allowlist' not in {'adversarial-record': ('RB-M3: an accepted contract presupposes an adversarial source verification', 'tests/test_vali...ore the delivery unit', 'tests/test_human_gates.py::test_a_unit_cannot_close_while_a_gate_is_open', '2026-12-31'), ...}
>
> tests/test_agents.py:375: AssertionError
> ___________ test_agents_declare_writes_allowlist_when_they_can_write ___________
> [gw0] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_agents_declare_writes_allowlist_when_they_can_write() -> None:
>         """Every write-capable repository definition declares its allowed writes (criteria 1 and 4).
>     
>         The planted missing declaration is checked first on purpose: under
>         `STAGE2_PLANT_FAULT=1` the guard reports nothing, and this is the
>         assertion the planted-fault run must fail on.
>         """
>         planted = _Definition(source="planted-fault-agent", front={"tools": "Write"})
>         uncaught = _declaration_violations([planted])
>         assert uncaught, (
>             "the planted missing declaration went uncaught: a write-capable definition without `writes:` passed the guard"
>         )
>         for label, front in _CRITERION_ONE_CASES:
>             findings = _declaration_violations([_Definition(source=label, front=front)])
>             assert findings, f"{label}: the guard passed on a write-capable definition"
>         definitions = _repository_definitions()
>         findings = _declaration_violations(definitions)
> >       assert not findings, "a repository agent definition violates the write-allowlist rule:\n  " + "\n  ".join(
>             _describe(violation) for violation in findings
>         )
> E       AssertionError: a repository agent definition violates the write-allowlist rule:
> E           code-generation-orchestrator.md: missing
> E           entity-builder.md: missing
> E           entity-deployer.md: missing
> E           reconciliation-orchestrator.md: missing
> E       assert not [_Violation(source='code-generation-orchestrator.md', reason='missing', entry=None), _Violation(source='entity-builder....md', reason='missing', entry=None), _Violation(source='reconciliation-orchestrator.md', reason='missing', entry=None)]
>
> tests/test_agents.py:313: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_agents.py::test_rule_names_guard_at_level_four - AssertionE...
> FAILED tests/test_agents.py::test_allowlist_valve_closed_and_history_recorded
> FAILED tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write
> 3 failed, 3 passed in 0.43s
> ```

Stage-2 call, 2026-11-30: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1329 files, 6256 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/agents-write-allowlist/plan.md` +6 -6
> - `tests/test_regelwerk.py` +1 -4
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .FF.F.                                                                   [100%]
> =================================== FAILURES ===================================
> _____________________ test_rule_names_guard_at_level_four ______________________
> [gw3] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_rule_names_guard_at_level_four() -> None:
>         """RB-A4 stands at level 4, names this guard, and parks its remainder in the new valve (criterion 6)."""
>         text = REGELWERK.read_text(encoding="utf-8")
>         columns = _regel_columns(text, "RB-A4")
> >       assert columns[1] == "4", f"RB-A4 stands at level {columns[1]!r}, expected 4"
> E       AssertionError: RB-A4 stands at level '2', expected 4
> E       assert '2' == '4'
> E         
> E         - 4
> E         + 2
>
> tests/test_agents.py:361: AssertionError
> _______________ test_allowlist_valve_closed_and_history_recorded _______________
> [gw4] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_allowlist_valve_closed_and_history_recorded() -> None:
>         """The valve left the active list with a dated closing comment; the rule set records the raise (criterion 7)."""
> >       assert "agent-writes-allowlist" not in REGEL_VENTILE, "the valve agent-writes-allowlist is still active"
> E       AssertionError: the valve agent-writes-allowlist is still active
> E       assert 'agent-writes-allowlist' not in {'adversarial-record': ('RB-M3: an accepted contract presupposes an adversarial source verification', 'tests/test_vali...ore the delivery unit', 'tests/test_human_gates.py::test_a_unit_cannot_close_while_a_gate_is_open', '2026-12-31'), ...}
>
> tests/test_agents.py:375: AssertionError
> ___________ test_agents_declare_writes_allowlist_when_they_can_write ___________
> [gw0] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/agents-write-allowlist/.venv/bin/python3
>
>     def test_agents_declare_writes_allowlist_when_they_can_write() -> None:
>         """Every write-capable repository definition declares its allowed writes (criteria 1 and 4).
>     
>         The planted missing declaration is checked first on purpose: under
>         `STAGE2_PLANT_FAULT=1` the guard reports nothing, and this is the
>         assertion the planted-fault run must fail on.
>         """
>         planted = _Definition(source="planted-fault-agent", front={"tools": "Write"})
>         uncaught = _declaration_violations([planted])
>         assert uncaught, (
>             "the planted missing declaration went uncaught: a write-capable definition without `writes:` passed the guard"
>         )
>         for label, front in _CRITERION_ONE_CASES:
>             findings = _declaration_violations([_Definition(source=label, front=front)])
>             assert findings, f"{label}: the guard passed on a write-capable definition"
>         definitions = _repository_definitions()
>         findings = _declaration_violations(definitions)
> >       assert not findings, "a repository agent definition violates the write-allowlist rule:\n  " + "\n  ".join(
>             _describe(violation) for violation in findings
>         )
> E       AssertionError: a repository agent definition violates the write-allowlist rule:
> E           code-generation-orchestrator.md: missing
> E           entity-builder.md: missing
> E           entity-deployer.md: missing
> E           reconciliation-orchestrator.md: missing
> E       assert not [_Violation(source='code-generation-orchestrator.md', reason='missing', entry=None), _Violation(source='entity-builder....md', reason='missing', entry=None), _Violation(source='reconciliation-orchestrator.md', reason='missing', entry=None)]
>
> tests/test_agents.py:313: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_agents.py::test_rule_names_guard_at_level_four - AssertionE...
> FAILED tests/test_agents.py::test_allowlist_valve_closed_and_history_recorded
> FAILED tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write
> 3 failed, 3 passed in 0.43s
> ```

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1329 files, 6258 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1329 files, 6259 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1329 files, 6260 commits, 12 rules.
