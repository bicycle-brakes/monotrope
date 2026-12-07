---
title: "Findings — test-suite-speed"
category: findings
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-dca4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — test-suite-speed

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1464 files, 6924 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1467 files, 6925 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:9746e0a992082e7cc8414ff8e5d1f8cae9663163f10fff00cda7c210803b23d3

Spec review commit: 6ebf36d868b80cb752a3ee41c1395bf104e0988a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, Open decisions second [DETAIL] ("Limit this slice to the three slowest measured functions"), read with AC2 and Non-goals ("other test files") | The three functions get most of their cost through helpers they share with the rest of `tests/test_stage2.py`: the `world` fixture (tests/test_stage2.py:735–896, used by about 1,200 tests), `repair_world`, `script_repair`, `guard_step` and `reset_tree`. Reading A: the slice changes only code that the three functions alone use (their bodies or new helpers only they call). The other 47 measured calls and the rest of the file keep today's setup, and AC2 is trivially true because every test still has its own `tmp_path`. Reading B: the slice may change the shared fixture or helpers, for example the prepared git template the maintainer named in Q-1. That changes the setup of about 1,200 tests, and the only check on them is `make verify`. AC2's wording about temporary repository and stand-in state fits reading B. The two readings give different diffs, different risk and a different review surface. | Opus | open | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("preserve their existing scenarios"), read with Problem bullet 2 ("exercise multiple repair attempts") | The Problem puts the cost in repair attempts. `test_guard_proof_requires_clean_green_without_the_switch` scripts three failing attempts until the ladder is used up, in both its first and third scenarios. `test_guard_repairs_write_statuses_and_marks_only_after_complete_proof` scripts three, and `test_repair_prose_alone_still_needs_fixed_lines` scripts two per run. Reading A: a scenario is its planted input plus its asserted outcome. Scripting or patching fewer attempts (for example a shorter ladder) keeps the scenario as long as the asserted calls (`world.calls("codex")[1]`, `[4]`) still exist, and this is the biggest speed lever. Reading B: the attempt sequence is part of the scenario, so attempt counts stay fixed and only setup overhead can shrink. Which speedups are allowed depends on which reading holds. | Opus | open | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and its Refuted-by ("a stand-in replacing a proof whose real execution the test checks") | Each repair run also does real work that is not a proof: `leakcheck.check` over the git history (scripts/stage2.py:2248, :14835), the git checkpoint commit, prompt rendering, and the cheap and targeted checks through stand-ins. The tests check real execution only through text such as "clean guard proof: pytest ended 1 on the fixed code", which a stand-in could print just as well. Reading A: only the red-first and guard pytest runs are protected, so leak check, checkpoint and other non-proof steps may be monkeypatched away. Reading B: every production step the scenario reaches must stay real, and only test-side overhead may be removed. The Refuted-by does not list which executions are protected, so it cannot tell these two apart. | Opus | open | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC3 ("the sum of their median call durations") and its Refuted-by | `--durations` reports setup, call and teardown separately, and the `world` fixture's git init, commits, copy of `prompts/` and stand-in installation run in setup. Input: move the first `repair_world`/`script_repair` and its first `world.run("repair")` into a fixture. Resulting state: call time drops while setup + call + teardown stays the same, so AC3 passes although no cost was removed. The reverse also happens: a faster `world` fixture (the template idea from Q-1) cuts real cost but not call time, so AC3 can go red on a real improvement. AC3 does not measure the cost the goal names. | Opus | open | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC3, read with the first [DETAIL] (three serial runs per revision; any lower sum of medians passes) | Input: a change that leaves test behaviour untouched, such as a comment edit, measured exactly as specified. Resulting state: whenever normal run-to-run variation puts the after sum below the before sum, AC3 is green. No minimum difference is set and no spread is recorded, so a change that does nothing passes about half the time. AC3 cannot reliably go red when nothing improved. | Opus | open | — |
| S-6 | MINOR | SPEC | base | spec.md, AC2 ("another test's starting state remains independent") and its Refuted-by | A refuting case can be built: test A writes into a shared prepared repository, and test B's first `git rev-parse HEAD` or tree then differs. But the spec names no check that looks at another test's starting state. Existing tests assert only their own outcomes, and under `-n auto` the test order changes from run to run. A leaking shared state can therefore pass `make verify`, depending on scheduling, so AC2 goes red only by chance. The spec does not say whether the change must add such a check (which the three-function limit may forbid) or whether AC2 is checked by review. | Opus | open | — |
| S-7 | MAJOR | SPEC | base | spec.md, Definition of Done ("The pull request closes `coding-harness-dca4`"), read with the second [DETAIL] ("retaining the wider measurement for later work") | This slice handles only three of the 50 measured slow calls and leaves the rest for later work under the same topic. `plans/changes/swarm-test-speed/` is still `implementation_status: partial` (plans/INDEX.md:898–902), uses the same bead `coding-harness-dca4`, and its own spec also closes that bead (swarm-test-speed/spec.md:133–134). If this pull request closes the bead, the later work and the partial sibling change lose their tracker; if it does not, this DoD line cannot be met. The spec does not say which bead tracks the remaining work, or whether this pull request should close dca4 at all. | Opus | open | — |
