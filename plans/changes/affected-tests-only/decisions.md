---
title: "Decisions — affected-tests-only"
class: architectural
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-s3kf
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-08", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# affected tests only — Decisions

Phase 1a for `affected-tests-only` (bead `coding-harness-s3kf`). The maintainer answered six questions (T1 to T6 of the bead notes) and one question on the remaining research items in the conversation on 2026-12-08, in German, each through the question dialog with its options and their downsides. Research run: `12f270f7943bb3df742be2bf1c5d9c37`; all 83 handoff items are linked below.

## Q-1 · T1: start and order

asked: 2026-12-08
answer: "Spec jetzt, Bau nach erstem Modulschnitt"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-6
  - 12f270f7943bb3df742be2bf1c5d9c37/H-34
  - 12f270f7943bb3df742be2bf1c5d9c37/H-38
  - 12f270f7943bb3df742be2bf1c5d9c37/H-40
  - 12f270f7943bb3df742be2bf1c5d9c37/H-46
  - 12f270f7943bb3df742be2bf1c5d9c37/H-49
  - 12f270f7943bb3df742be2bf1c5d9c37/H-52
context: |
  Topic: when this change starts, given the earlier condition and the runner's coming module cuts.
  Intention: no idle time, and nothing is built against the one large test file that the module cuts dissolve.
  Today: the note of 2026-11-09 ranks the coverage selector as step 5, "only if layer 2 still misses tests", behind the testing-strategy spike; the maintainer's order of 2026-12-07 ("A, und dann C"; "Der Runner soll modularer werden und die Tests darauf basierend") pulls it forward. Offered: spec now and build after the first module cut of coding-harness-vg9 (the orchestrator's recommendation); everything at once against today's tests/test_stage2.py; wait until vg9 is done.
  Repository change: the spec, design and plan are written now; `implement` starts after vg9's first module cut has merged. The order of 2026-12-07 lifts the 2026-11-09 condition and the parking behind the spike, and it supersedes the 2026-11-11 answer of targeted-check-more-verbs Q-4 as far as that excluded coverage measurement.
  Architecture change: none.

In the context of a selector whose unit is about to change, facing a choice between building now, building after the first module cut and waiting for all cuts, we decided to write the spec now and build after the first cut, to lose no time and build once, accepting that the gain in verify time comes after vg9's first cut. — 2026-12-08

## Q-2 · T2: coverage beside the link closure

asked: 2026-12-08
answer: "Abdeckung zusätzlich"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-1
  - 12f270f7943bb3df742be2bf1c5d9c37/H-3
  - 12f270f7943bb3df742be2bf1c5d9c37/H-4
  - 12f270f7943bb3df742be2bf1c5d9c37/H-5
  - 12f270f7943bb3df742be2bf1c5d9c37/H-11
  - 12f270f7943bb3df742be2bf1c5d9c37/H-13
  - 12f270f7943bb3df742be2bf1c5d9c37/H-14
  - 12f270f7943bb3df742be2bf1c5d9c37/H-17
  - 12f270f7943bb3df742be2bf1c5d9c37/H-19
  - 12f270f7943bb3df742be2bf1c5d9c37/H-31
  - 12f270f7943bb3df742be2bf1c5d9c37/H-32
  - 12f270f7943bb3df742be2bf1c5d9c37/H-36
  - 12f270f7943bb3df742be2bf1c5d9c37/H-41
  - 12f270f7943bb3df742be2bf1c5d9c37/H-53
  - 12f270f7943bb3df742be2bf1c5d9c37/H-54
  - 12f270f7943bb3df742be2bf1c5d9c37/H-55
  - 12f270f7943bb3df742be2bf1c5d9c37/H-58
  - 12f270f7943bb3df742be2bf1c5d9c37/H-59
  - 12f270f7943bb3df742be2bf1c5d9c37/H-62
  - 12f270f7943bb3df742be2bf1c5d9c37/H-65
  - 12f270f7943bb3df742be2bf1c5d9c37/H-67
context: |
  Topic: how measured coverage and the static link closure select tests together.
  Intention: fewer tests per targeted check without a test being missed.
  Today: `stage2.py::targeted_selection` selects whole test files through the transitive import closure of `scripts/touch_map.py`, with full-check fallbacks (shared infrastructure, shared test configuration, no linked test, the whole tests/test_stage2.py). Offered: coverage as a second declared input beside the closure (the orchestrator's recommendation); coverage instead of the closure.
  Repository change: coverage is a declared second input inside the one targeted route (house rule 9: no second route). A test is selected when either source names it. Every existing fallback and refusal stays, `new_code_without_test` included; a missing, stale or unreadable coverage database means today's behaviour, never a narrower selection. The database lies in the shared state root, per checkout, keyed by `verify_run.tree_snapshot`. The full check before phase 6 and before every merge stays.
  Architecture change: the targeted check gains a persisted input; see Q-3.

In the context of a selection that must not miss a test, facing a choice between coverage beside the link closure and coverage instead of it, we decided for beside, to keep every existing safeguard, accepting that the selection is the union and so somewhat larger. — 2026-12-08

## Q-3 · T3: class and ADR form

asked: 2026-12-08
answer: "Architectural, Nachtrag in ADR 0025"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-2
  - 12f270f7943bb3df742be2bf1c5d9c37/H-20
  - 12f270f7943bb3df742be2bf1c5d9c37/H-21
  - 12f270f7943bb3df742be2bf1c5d9c37/H-23
  - 12f270f7943bb3df742be2bf1c5d9c37/H-24
  - 12f270f7943bb3df742be2bf1c5d9c37/H-25
  - 12f270f7943bb3df742be2bf1c5d9c37/H-27
  - 12f270f7943bb3df742be2bf1c5d9c37/H-28
  - 12f270f7943bb3df742be2bf1c5d9c37/H-29
  - 12f270f7943bb3df742be2bf1c5d9c37/H-30
  - 12f270f7943bb3df742be2bf1c5d9c37/H-33
  - 12f270f7943bb3df742be2bf1c5d9c37/H-37
  - 12f270f7943bb3df742be2bf1c5d9c37/H-42
  - 12f270f7943bb3df742be2bf1c5d9c37/H-45
  - 12f270f7943bb3df742be2bf1c5d9c37/H-47
  - 12f270f7943bb3df742be2bf1c5d9c37/H-51
  - 12f270f7943bb3df742be2bf1c5d9c37/H-57
  - 12f270f7943bb3df742be2bf1c5d9c37/H-64
  - 12f270f7943bb3df742be2bf1c5d9c37/H-73
context: |
  Topic: the change's class and where its decision is recorded.
  Intention: the decision to keep a coverage database stands in an ADR, without a new number.
  Today: the research ran under class feature; ADR 0025 fixes the selection rule ("the tests linked to the touched files") and its point 5 lets the testing-strategy spike amend it. Offered: architectural with a dated amendment in ADR 0025 (the orchestrator's recommendation); architectural with a new ADR; feature without an ADR change.
  Repository change: class architectural. The decision is a dated amendment inside `docs/adr/0025-targeted-check-after-repair.md`; no new ADR file and no new number. The pull request is a decision pull request; the ADR answer is recorded as "no new ADR" with `harness.py decide adr`. The two doctrine lines stay: a red targeted check never falls back, a green one never equals a full green.
  Architecture change: ADR 0025 gains measured coverage as a second selection input and the persisted database behind it.

In the context of a persisted subsystem added to a rule an ADR fixes, facing a choice between an amendment, a new ADR and no ADR change, we decided for class architectural with a dated amendment in ADR 0025, to record the decision where the rule stands, accepting a decision pull request. — 2026-12-08

## Q-4 · T4: dependency and gates

asked: 2026-12-08
answer: "Ja, coverage.py, kein neues Gate"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-7
  - 12f270f7943bb3df742be2bf1c5d9c37/H-8
  - 12f270f7943bb3df742be2bf1c5d9c37/H-9
  - 12f270f7943bb3df742be2bf1c5d9c37/H-10
  - 12f270f7943bb3df742be2bf1c5d9c37/H-26
  - 12f270f7943bb3df742be2bf1c5d9c37/H-39
  - 12f270f7943bb3df742be2bf1c5d9c37/H-56
  - 12f270f7943bb3df742be2bf1c5d9c37/H-61
context: |
  Topic: what measures coverage and whether `make verify` gains a gate.
  Intention: a maintained tool does the measuring, and verify does not grow.
  Today: no coverage tool is a dependency; the gate list is `decisions/gates.yaml`, a held file. Offered: coverage.py locked, no new gate (the orchestrator's recommendation); the same with a gate; no new dependency and an own tracer.
  Repository change: coverage.py becomes a locked dependency and is the one tool; its own data file is the format. Everything runs locally: no hosted service, no remote collection. `decisions/gates.yaml` is not changed and no gate is added; the change's own tests guard the selection.
  Architecture change: none beyond Q-3.

In the context of a measurement the repository cannot do today, facing a choice between a locked library with or without a gate and an own tracer, we decided for coverage.py without a new gate, to add no verify time and no own measuring code, accepting one more dependency. — 2026-12-08

## Q-5 · T5: evidence of the gain and of misses

asked: 2026-12-08
answer: "Gegen diese Ausgangswerte, plus Fehlzähler"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-12
  - 12f270f7943bb3df742be2bf1c5d9c37/H-22
  - 12f270f7943bb3df742be2bf1c5d9c37/H-43
  - 12f270f7943bb3df742be2bf1c5d9c37/H-60
  - 12f270f7943bb3df742be2bf1c5d9c37/H-63
  - 12f270f7943bb3df742be2bf1c5d9c37/H-66
  - 12f270f7943bb3df742be2bf1c5d9c37/H-71
  - 12f270f7943bb3df742be2bf1c5d9c37/H-75
  - 12f270f7943bb3df742be2bf1c5d9c37/H-76
context: |
  Topic: how the change's effect and its misses are judged.
  Intention: a measured gain and a visible count of what the selection missed.
  Today: baseline of 2026-12-07: tests/test_stage2.py 1,340 s at 6 workers, `make verify` 2,274 s. The slip counter pairs a green targeted run with a later red full run on the same tree. Offered: the baseline plus the slip count (the orchestrator's recommendation); run time only; a fixed target figure.
  Repository change: the pull request reports the targeted check's time against the baseline of 2026-12-07 and the slip count since the change. A miss is caught by the full check before phase 6 (ADR 0025's accepted residual risk) and counted; it is not an accepted limit under house rule 10 — a recorded miss is a finding against the selector. The failure of the measuring itself (a missing or broken database) is covered by Q-2's fallback.
  Architecture change: none.

In the context of a selector whose misses would otherwise stay unseen, facing a choice between time alone, a target figure and the baseline with a miss count, we decided for the baseline plus the slip count, to see both gain and misses, accepting that no target figure is set before the first measurement. — 2026-12-08

## Q-6 · T6: the kit

asked: 2026-12-08
answer: "Ja, reist mit dem Runner"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-18
  - 12f270f7943bb3df742be2bf1c5d9c37/H-72
context: |
  Topic: whether the selector reaches receiving repositories.
  Intention: one runner everywhere.
  Today: kit-into-instance Q-2 lets the runner travel with the kit. Offered: travels with the runner (the orchestrator's recommendation); here only for now.
  Repository change: the selector is part of the runner and ships with it; a receiving repository gets coverage.py as a dependency of the kit.
  Architecture change: none.

In the context of a runner that travels, facing a choice between shipping the selector with it and keeping it home, we decided that it travels, to avoid two runners, accepting the added dependency for receivers. — 2026-12-08

## Q-7 · The remaining research items: details, disagreements on facts, and the two older specs

asked: 2026-12-08
answer: "Details entscheidest du, alte Specs gelten als abgelöst"
answered_by: maintainer
status: answered
research_items:
  - 12f270f7943bb3df742be2bf1c5d9c37/H-15
  - 12f270f7943bb3df742be2bf1c5d9c37/H-16
  - 12f270f7943bb3df742be2bf1c5d9c37/H-35
  - 12f270f7943bb3df742be2bf1c5d9c37/H-44
  - 12f270f7943bb3df742be2bf1c5d9c37/H-48
  - 12f270f7943bb3df742be2bf1c5d9c37/H-50
  - 12f270f7943bb3df742be2bf1c5d9c37/H-68
  - 12f270f7943bb3df742be2bf1c5d9c37/H-69
  - 12f270f7943bb3df742be2bf1c5d9c37/H-70
  - 12f270f7943bb3df742be2bf1c5d9c37/H-74
  - 12f270f7943bb3df742be2bf1c5d9c37/H-77
  - 12f270f7943bb3df742be2bf1c5d9c37/H-78
  - 12f270f7943bb3df742be2bf1c5d9c37/H-79
  - 12f270f7943bb3df742be2bf1c5d9c37/H-80
  - 12f270f7943bb3df742be2bf1c5d9c37/H-81
  - 12f270f7943bb3df742be2bf1c5d9c37/H-82
  - 12f270f7943bb3df742be2bf1c5d9c37/H-83
research_neighbours:
  keep:
    - plans/changes/archive/2026-11-16-repair-targeted-check/spec.md
    - plans/changes/archive/2026-11-16-targeted-check-more-verbs/spec.md
  drop: []
  add: []
context: |
  Topic: the 17 handoff items the six answers above do not cover.
  Intention: nothing of the research is lost, and the maintainer is asked no question a look at the code answers.
  Today: six items are details, nine are disagreements between research seats about facts, two are neighbour relations to the specs of repair-targeted-check and targeted-check-more-verbs, which excluded coverage instrumentation and a complete dependency graph. Offered: the orchestrator decides the details, the older exclusions count as superseded (its recommendation); each put to the maintainer on its own.
  Repository change: the orchestrator settles the details below and checks the disputed facts at the code before the draft. The two older specs stay named as neighbours; their exclusions were limits of their own changes and are superseded by the order of 2026-12-07 (Q-1). Items outside this change go into one collecting bead.
  Architecture change: none.

In the context of 17 items that are details, checkable facts or older limits, facing a choice between one answer and eight more questions, we decided that the orchestrator settles them with reasons, to keep the maintainer's attention for decisions, accepting that these settlements are the orchestrator's. — 2026-12-08

Details (orchestrator, 2026-12-08):

- **H-15, H-35:** the selector stays in `scripts/stage2.py` and `scripts/touch_map.py` until vg9 cuts it out; this change's own attempts pay the full check, because both files are shared infrastructure. Accepted.
- **H-16:** the targeted path keeps reading the gates in declaration order; aligning it with `ci_gates.selection_at` is not part of this change.
- **H-44:** the research header's empty neighbour list is corrected in the spec, which names the two kept neighbours.
- **H-48, H-50:** outside this change — gate counts in README and the how-it-works page, and ADR 0025's point-6 deferral sentence after bead coding-harness-bxxt.7. They go into the change's one collecting bead.
- **H-68 to H-72, H-74 to H-81:** disagreements about facts (which reader the targeted path uses, which tree identity exists, what the kit manifest says of the runner, what the older non-goals mean, which durations were measured, what the web sources hold). The spec author reads the code and the records named in the items and states the fact; where the sources do not settle it, the spec says "not measured". The web claims of H-79 to H-81 are not evidence-backed and carry no criterion.
- **H-73** is answered with Q-3: ADR 0025's point 5 permits the spike to amend it and reserves nothing; this change amends it by the maintainer's decision.

## Spec review round 1 — settled by the orchestrator (2026-12-08)

Eleven rows. None changes a maintainer answer; S-2 refines the key that Q-2's record named.

- **[DETAIL] S-1 (MAJOR, settled here):** Q-3 stands: no new ADR file and no new number. The drafted `docs/adr/0027-coverage-union-draft.md` is removed from the branch, `adr_files` names ADR 0025 only, and the Definition of Done says that the pull request adds no file under `docs/adr/`.
- **[DETAIL] S-2 (MAJOR, settled here and in the plan):** a map describes a base, and the attempt's edits are the delta read against it. The key is a code snapshot: a hash over the content of the tracked Python files at one commit, a function beside `verify_run.tree_snapshot`, so a row written to findings.md does not move it. A full run publishes a map only from a tree whose Python files equal those of HEAD, keyed by HEAD's code snapshot. A map is valid for a targeted check when its key equals the code snapshot of the check's `against` commit; otherwise it is stale and criterion 2's fallback applies. This refines the key Q-2 named.
- **[DETAIL] S-3:** the gate command in `gates.yaml` stays unchanged, and a full run traces only when a switch is set: a pytest plugin in `tests/conftest.py` turns collection on when `HARNESS_COVERAGE_MAP=1`. The runner sets it for the full runs it starts itself; a run by hand and CI do not trace unless they set it. The pull request states the measured duration of a traced full run beside an untraced one, same workers; an overhead above ten percent is a finding, not an accepted limit.
- **[DETAIL] S-4:** reading A. "Completely" includes the Python child processes the tests start (coverage.py's subprocess measurement) and every xdist worker; a run whose data cannot be combined publishes nothing.
- **[DETAIL] S-5:** the map and coverage.py's data files lie under the state root, `${XDG_STATE_HOME:-~/.local/state}/coding-harness/coverage/<checkout>/`, never in the working tree, so collection does not move a snapshot. A checkout keeps the maps of its last five code snapshots.
- **[DETAIL] S-6:** this change gives a manifest entry of role `mechanismus` to every file it adds (the map module and the plugin); the role of `scripts/stage2.py` is not its subject. Criterion 10 reads: the added files are listed as mechanism, and the kit's empty-repository probe passes without coverage.py installed. It is refuted by an added file without an entry or by a probe that fails without coverage.py.
- **[DETAIL] S-7 (MAJOR, settled here and in the plan):** coverage.py is locked in the `dev` group, from which `requirements-ci.txt` is compiled. A receiving repository declares it itself; the kit's instance document says so. Without coverage.py the selector falls back to the link closure and prints one notice line per run naming the reason, so the missing dependency is visible.
- **[DETAIL] S-8:** reading A. The pull request carries a deliberate measurement: three named deltas (one script, one test file, one shared-infrastructure file), three repetitions each, six workers, the selector's choice and duration for each, compared with the 2026-12-07 baseline of 1,340 s for `tests/test_stage2.py` at six workers; the 2,274 s of `make verify` is quoted beside it. "Since this change" begins at its merge commit.
- **[DETAIL] S-9:** reading A, said aloud: implement-route targeted checks stay outside the slip count, and the pull request states that. Making them countable is not built here.
- **[DETAIL] S-10:** reading A. Criterion 12 binds the wording of this pull request and of the documents it edits: neither calls a miss an accepted limit. `docs/WORKFLOW.md` says that whoever sees a slip files it as a finding against the selector. No slip writer is built.
- **[DETAIL] S-11:** reading B. Phase 4 opens after the first cut of runner-modules that moves code out of `scripts/stage2.py` or splits `tests/test_stage2.py`; `availability-scrub-import` does not count.

## Spec review round 2 — settled by the orchestrator (2026-12-08)

Ten rows (S-12 to S-21). S-16 showed that the key rule of round one (detail S-2) could never match on a runner route; it is replaced here. Everything stays inside Q-1 to Q-7.

- **[DETAIL] S-16 (MAJOR, settled here and in the plan; replaces detail S-2):** a map belongs to a commit, not to an equal snapshot. A traced full run on a tree whose Python files equal those of HEAD publishes a map recorded under HEAD's commit id. The selector takes the newest map whose commit is an ancestor of HEAD. Its delta is every Python file that differs between that commit and the working tree, the attempt's edits included. It selects the test files the map ties to a file of the delta, in union with the link closure. With no ancestor map, criterion 2's fallback applies. A map on main therefore serves every lane that branched after it.
- **[DETAIL] S-15:** reading B. One store per shared git directory, so a map published from the main checkout or a sibling worktree is found by every worktree; the ancestor rule of S-16 decides whether it applies.
- **[DETAIL] S-12:** the plugin only collects. Publishing is the last step of `make verify`, after every gate is green, and runs only when `HARNESS_COVERAGE_MAP=1`; a traced `make verify` by hand publishes the same way. The second pytest process of the same verify (the `ruleset` gate) runs without the switch and adds nothing.
- **[DETAIL] S-19:** reading B. The runner sets the switch only for a full check on a committed tree, which is phase 6's; an attempt's fallback run and full-mode attempt verification do not trace.
- **[DETAIL] S-13 (MAJOR, settled here and in the plan):** the plugin carries the running test into child processes through the environment (`HARNESS_COVERAGE_TEST`, set per test), and a child's data is attributed to that test file.
- **[DETAIL] S-14 (MAJOR, settled here and in the plan):** a child started with a reduced environment is not measured, and the run cannot know it. The map therefore claims no completeness for such children: detail S-4 is narrowed to every xdist worker and every child that inherited the environment. The link closure stays in the union for exactly this case (Q-2), the limit is named in `docs/WORKFLOW.md`, and a slip that comes from it is a finding against the selector (Q-5).
- **[DETAIL] S-17:** the pull request reports the baseline and the measurement of detail S-8 and says that no run has been counted yet. The count since merge is not a merge condition: the slip report gains a line for coverage-selected runs, which criterion 11 tests, and the bead is closed with that count no earlier than fourteen days after the merge.
- **[DETAIL] S-18:** reading B. The plugin is a new file listed as `mechanismus`; this repository's `tests/conftest.py` loads it in one line. A receiving repository adds the same line to its own conftest, as the kit's instance document says; without it the selector falls back with the notice of detail S-7.
- **[DETAIL] S-20:** reading B. The map is a file of its own, derived from coverage.py's data: test file to production files, with a format version and the commit id. Reading it needs no coverage.py. Criterion 9's "different data format" means another format version, which the selector treats as no map.
- **[DETAIL] S-21:** the Definition of Done lists the comparison of one traced and one untraced full run, same workers, with both durations in the pull request.

## Spec review round 3 — settled by the orchestrator for the final draft (2026-12-09)

Seven rows (S-22 to S-28). This is the third round; the final draft carries these and no further review follows. The final draft works each answer into the criterion, term, non-goal, Definition-of-Done item or plan step it concerns, and adds no line that begins with the detail mark to the spec's Open decisions: after the third round the admission takes one final draft or detail answers, never both. A line of the spec's Open decisions that already begins with the detail mark either stays word for word or is removed because its content now stands in a criterion; none is reworded or extended, and none is added.

- **S-22:** one key only, the one of detail S-16: a map is recorded under the commit id of the traced run, and the selector takes the newest map whose commit is an ancestor of HEAD. Every mention of `verify_run.tree_snapshot` or of an equal snapshot as the map's key leaves the criteria, criterion 5 included.
- **S-23:** reading B. A test file the map names for a changed file counts as its link, so a changed file without a static link gets a targeted check when the map covers it.
- **S-24 (MAJOR, settled here and in the plan):** a criterion of its own: when a test starts a Python child that executes a production file, the map ties that file to that test file. It is refuted by a fixture run whose map ties the file to no test file or to every test file.
- **S-25:** reading B. "Measured" means every worker and every child that left data. A child killed before it writes, like one started with a reduced environment, is part of the limit of detail S-14 and is named with it.
- **S-26 (MAJOR, settled here and in the plan):** the case without coverage.py is a test that blocks the import (`sys.modules["coverage"] = None`) and then loads the plugin and the map module and runs the selector: all three work, and the selector falls back with the notice. The kit probe itself runs as it is.
- **S-27:** reading A. A targeted run is coverage-selected when the selector read a valid map. The targeted evidence gains one field for it; the slip report's line gives the number of such runs and the slips among them, and the bead is closed with that line.
- **S-28:** criterion 11's refutation names the numbers too: fewer than three deltas, fewer than three repetitions, another worker count than six, or implement-route checks in the count.
