---
title: "Findings — agents-write-allowlist"
category: findings
status: accepted
implementation_status: done
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-07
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

Stage-2 call, 2026-11-30: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1329 files, 6282 commits, 12 rules.

## Phase 6 — Codex, 2026-11-30

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R-1 | MAJOR | MAINT | base | tests/test_agents.py::_entry_fault | A declaration such as `writes: [./decisions/]` or `writes: [./plans/changes/x/]` passes the guard, although it refers to a protected location. The prefix check compares the unnormalized text, so `./` bypasses the protection. | Codex | fixed — guard test — tests/test_agents.py::test_normalized_protected_write_paths_are_rejected | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write — fault: the switch makes the checker return no violations, allowing a definition with `Write` and no `writes:` declaration to go undetected — catches without switch: yes, if the same checker fault is introduced independently, the test’s missing-declaration fixture detects it.

Reviewed commit: 59316f43d09ba6a9609e21b09b21d1b6e1dded1c

Phase 6 verdict: codex 01a22d77-338f-7a40-adb6-56b0c76b1324, 2026-11-30
Reviewer session: codex 01a22d77-338f-7a40-adb6-56b0c76b1324 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-11-30

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | Completeness | tests/test_agents.py | tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write | The test requires exact writes declarations in four .claude/agents definitions, but the diff contains no changes to those definitions; the file's own docstring says the definitions must move with the test, so the added test can fail on landing. | hy4-flash-free | rejected — commit b3233f9b adds writes: to the four .claude/agents definitions; tests/test_agents.py passes (5 passed); the reviewer saw a diff without .claude/ | no | disagree — The diff adds the required declarations to all four agent definitions. |
| L1-2 | MAJOR | Completeness | tests/test_agents.py | tests/test_agents.py::test_rule_names_guard_at_level_four and test_allowlist_valve_closed_and_history_recorded | These tests require regelwerk version 8.0.0, an 8.0.0 history entry, and RB-A4 at level 4 with the new enforcer/valve, but docs/governance/regelwerk.md is not changed in this diff. | hy4-flash-free | rejected — commit b3233f9b changes docs/governance/regelwerk.md (8.0.0, RB-A4 level 4, history entry); both tests pass; the reviewer saw a diff without docs/governance/ | no | disagree — The diff updates the rule set to version 8.0.0, adds the history entry, and raises RB-A4 with the guard and valve. |

Rounds run: 1

Record digest: sha256:d2f5c8de51b615c590f5568a2a8ffa809ac4198ca0906ae5e4bda693d23199c4

Record identity: sha256:92323a5c4c6cc5b6a7313ad8a7d2190c1a02abdb6e5a6b852010ea1bf537589a

Loop state: {"availability": {"checked_at": "2026-11-30T01:34:52+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["hy4-flash-free", "deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "kimi-k2.7-code", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "glm-5.2": "absent from the fresh provider catalog", "hy4": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": ["the data terms of deepseek-v4.1-flash expire on 2026-11-30 (0 days left)", "the data terms of deepseek-v4-pro expire on 2026-11-30 (0 days left)"]}, "consumed": ["free"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-11-30T01:29:50+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796002189896, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": ["hy4-flash-free"], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "kimi-k2.7-code", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "kimi-k2.7-code", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: hy4, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen4-max.
> Notice: the data terms of deepseek-v4.1-flash expire on 2026-11-30 (0 days left).
> Notice: the data terms of deepseek-v4-pro expire on 2026-11-30 (0 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

<!-- End of released loop record -->

Stage-2 call, 2026-11-30: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1329 files, 6282 commits, 12 rules.

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1329 files, 6284 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_agents.py` +20 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/agents-write-allowlist/plan.md, plans/changes/agents-write-allowlist/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_agents.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - R-1: tests/test_agents.py::test_normalized_protected_write_paths_are_rejected: planted guard proof: tests/test_agents.py::test_normalized_protected_write_paths_are_rejected names STAGE2_PLANT_FAULT nowhere in `test_normalized_protected_write_paths_are_rejected`; a guard proof plants nothing there
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/agents-write-allowlist/stage2/attempts/agents-write-allowlist/attempt-1-20261130T172026227062Z-7b6446b7.md
> ```

Stage-2 call, 2026-11-30: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1329 files, 6284 commits, 12 rules.

Runner restoration, 2026-11-30: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/agents-write-allowlist/plan.md, plans/changes/agents-write-allowlist/spec.md — unchanged

Stage-2 call, 2026-11-30: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1329 files, 6288 commits, 12 rules.

## Phase 6 — Codex, 2026-11-30

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write — fault: the checker returns no violations, allowing a write-capable agent without a declaration to pass — catches without switch: yes, the test checks a missing-declaration fixture.
> 
> Guard evidence: tests/test_agents.py::test_normalized_protected_write_paths_are_rejected — fault: path normalization is disabled, allowing `./decisions/` and `./plans/changes/x/` to bypass protected-path checks — catches without switch: yes, the same assertions catch independently disabled normalization.

Reviewed commit: 04c5c15efb13ad47453aecf15425e789587a6685

Phase 6 verdict: codex 01a22d94-2f81-7121-aea4-6db7ca286128, 2026-11-30
Reviewer session: codex 01a22d94-2f81-7121-aea4-6db7ca286128 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
