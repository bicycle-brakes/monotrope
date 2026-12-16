---
title: "Findings — review-loop-where-form"
category: findings
status: draft
implementation_status: none
date: 2026-12-16
created: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: pi, version: "2026-12-16"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — review-loop-where-form

Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1729 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-16

Flash round record: {"fingerprint": "sha256:f70a7f89bb6d3737f6449e16700d7936688146409a726af0105038601394ca68", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F2-1", "F2-2", "F3-1", "F4-1", "F4-2", "F4-3", "F5-1"]}

- pass 1 (ambiguity): 2 rows
- pass 2 (testability): 2 rows
- pass 3 (contradiction): 1 rows
- pass 4 (gap): 3 rows
- pass 5 (role-free): 1 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md · Acceptance criteria 3 | "names `path::function` as not a location" admits two readings: (A) the sentence must contain that literal token, or (B) it must name that form with any concrete path, e.g. `scripts/example.py::test_main`. The sentence "`scripts/example.py::test_main` is not a location" passes the refuted-by clause (the named non-location is refused) under B, but fails a literal-substring test or check under A; the criterion does not say which is required. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 3: the form is written literally as `path::function` | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md · Acceptance criteria 3 | "one with line 0 for an absent item" admits two readings: (A) the sentence must state that line 0 marks an absent item, or (B) it need only include an example numbered 0. Input: "Use `scripts/example.py:42`; a line of 0, as in `docs/example.md:0`, is also accepted." satisfies B and the "read by the admission" clause, but fails A ("a sentence without one of these parts"); the criterion does not say whether the absent-item explanation is a required part. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 3: the sentence states that line 0 names an item that is absent | — |
| F2-1 | MINOR | SPEC | base | spec.md, Acceptance criteria 3 | [AMBIGUITY] "gives ... one with line 0 for an absent item" admits two readings. Reading A: the sentence must state that line 0 means the item is absent (so the reviewer knows when to write `:0`), and the test must check that clause; Reading B: the sentence need only show a line-0 example such as `docs/example.md:0`, with no statement about absence. Under reading B a sentence that shows `docs/example.md:0` with no mention of an absent item passes, and the test in the plan (`docs/example.md:0` in the sentence) only enforces reading B. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-2 | — |
| F2-2 | MINOR | SPEC | base | spec.md, Acceptance criteria 3 | [AMBIGUITY] "each example it gives is read by the admission with the path and line it shows and admitted" does not say how a test identifies the examples inside a prose sentence, nor whether the sentence may give more than the two mandated examples. Reading A: the test hardcodes the two example tokens named in the sentence and checks those; Reading B: the test extracts every backticked `path:N` token from the sentence and checks each. Under reading A a third example added to the sentence that the admission reads with another path or line would not fail the test, though criterion 3 says each example it gives is read as shown. (pass: testability) | deepseek-v4.1-flash | taken — Terms "Location example": every backticked token ending in a colon and digits; criterion 4 holds each one | — |
| F3-1 | MAJOR | SPEC | base | `spec.md:23` (summary), `spec.md:41-43` (criterion 3) | The summary promises "a test keeps the two from drifting apart", but criterion 3 is phrased only as a property of the sentence against the admission: its refutations are a sentence missing a part, an example refused or read differently, or a named non-location admitted. An implementation that adds a correct sentence and writes no `LOCATION_SENTENCE`/`LOCATION` drift test at all satisfies criteria 1–3, and the test that does exist can hardcode the two examples instead of reading them out of the sentence without any criterion going red; the test promised in the summary therefore needs its own acceptance criterion. (pass: contradiction) | deepseek-v4.1-flash | taken — criterion 5: a test that make verify runs goes red when rule and sentence disagree | — |
| F4-1 | [AMBIGUITY] | SPEC | base | Acceptance criteria 3 | "gives one example with line 0 for an absent item" admits two readings: (a) the sentence must explain that line 0 marks an item absent from the change as well as show the example, or (b) the sentence need only include an example ending in `:0`, with "for an absent item" describing the spec's intent. Reading (a) makes a sentence that just lists `docs/example.md:0` fail; reading (b) accepts a sentence that never tells a reviewer when line 0 is meant. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-2 | — |
| F4-2 | [AMBIGUITY] | SPEC | base | Acceptance criteria 3 | "each example it gives is read by the admission with the path and line it shows and admitted" does not say whether "example" includes the `path::function` form the sentence also names. Read as every example in the sentence, a concrete non-location example such as `scripts/example.py::main` would have to be both admitted and refused; read as only the two location examples, the non-location example is outside the admission check. The sentence and its test differ by that reading. (pass: gap) | deepseek-v4.1-flash | taken — Terms "Location example" excludes the `path::function` form; criterion 4 refuses that form separately | — |
| F4-3 | MINOR | SPEC | base | Acceptance criteria 3 | The spec's Problem names `MECHANISM_ROW_INSTRUCTIONS` asking for "every affected place" in the Where cell, but neither Acceptance criteria 3 nor the Open decisions says whether the location sentence must tell the reviewer how to combine the required `path:line` with that list. A sentence that only says the Where cell names a `path:line` location can be read as replacing the list of every affected place, while one saying to begin with the location and list further places after it does not. (pass: gap) | deepseek-v4.1-flash | taken — criterion 3: the Where cell begins with the location and further places may follow it | — |
| F5-1 | MAJOR | SPEC | base | Acceptance criteria / Definition of Done | The opening sentence promises "a test keeps the two from drifting apart" and decisions.md says one test reads the examples out of the sentence and runs them through the rule, but no acceptance criterion or DoD item requires that test to exist or to fail when the sentence and the admission diverge; an implementation that adds the sentence to `focused_review_requirements` and writes no new test satisfies AC1–AC3 and `verify` green, so the promised drift guard can be omitted unchecked. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F3-1 | — |

Stage-2 call, 2026-12-16: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8295 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-16

Spec fingerprint: sha256:1301b3c1c91f16adfc6cae587438c26b309efc4c976234878e5b505f5b2fc50d

Spec review commit: 710a8eb344de6781f92497f88f4b271d7fa128e7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S2-1 | [AMBIGUITY] | SPEC | base | spec.md:46-47 (Acceptance criteria 5) | Criterion 5 says the test must go red when a change makes criterion 4 fail. Its refutation also counts "a location example removed from the sentence", but removing an example does not make criterion 4 fail. Every remaining example is still admitted as shown, and with no example left criterion 4 holds trivially. Reading A follows the criterion's own wording: the test pulls the examples out of the sentence, runs each through the admission and checks that a `path::function` cell is refused. If the line-0 example is dropped, `make verify` stays green, so the change is refuted by its own Refuted-by clause. Reading B follows the refutation: the test also requires examples to be present, either the minimum from criterion 3 (one line above 0 and one line 0) or the exact set the sentence carries today. Under the exact-set version, changing the wording of any example breaks the test. The two readings produce different tests, and only B survives the stated refutation. | Opus | in spec — criterion 5, reading B: the test also requires the two location examples of criterion 3, so removing one turns it red; decided by the orchestrating session under the standing night grant for bounded lanes, not by the maintainer | — |
| S2-2 | MINOR | SPEC | base | spec.md:47 (Acceptance criteria 5, Refuted by) | The criterion covers any change to "the admission rule" that breaks criterion 4, and the Non-goals list `admit_rows` as part of that rule. The refutation only names changes to `LOCATION`. But `admit_rows` makes its own admission decision through `_has_location` (`line >= 0`). If that check became `line > 0`, every line-0 Where cell would be refused, including the sentence's line-0 example, while `LOCATION` and `location_of` still read it as a valid path and line. A test that only runs the examples through `location_of` survives every listed refutation and stays green under that drift. A test that runs them through `admit_loop_rows` goes red. The refutation leaves out the one case that tells these two tests apart, so a test that checks less than criterion 4 asks for would pass it. | Opus | in spec — criterion 5 names `admit_rows` refusing line 0 in its refutation, and the plan runs the examples through `admit_loop_rows` | — |
| S2-3 | MINOR | SPEC | base | spec.md:65 (Definition of Done), spec.md:59 (Protected areas), spec.md:51 (Non-goals) | The Definition of Done says the protected areas are untouched and the non-goals unbuilt, "shown by the pull request's file list". That check cannot fail for some of them. The change has to edit `scripts/stage2.py`, because `focused_review_requirements` includes the sentence, and `scripts/stage2_review_lenses.py`, because the sentence constant sits beside `LOCATION` (decisions.md). Both files therefore appear in the file list whether or not any of these was touched: the protected phase-6 route in `scripts/stage2.py`, `LOCATION`, `admit_rows`, `admit_loop_rows`, or the asked-again call. The file list can only show that `prompts/`, `provenance.yaml` and `model-endpoints.yaml` are untouched. For the protected area and the non-goals that live inside the two edited files, no check that could fail is stated. | Opus | in spec — Definition of Done: the diff of the two edited scripts shows that only `focused_review_requirements` changes and only the sentence is added beside `LOCATION`; phase 6 reads it | — |

Stage-2 call, 2026-12-16: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8296 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-16

Spec fingerprint: sha256:99ae4637ee59c61df0c57ff9c854b4a10489198daa15cdbf265c2db472fed3cd

Spec review commit: a3dc0818f8a207d869b311019f333ba89819f36d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S3-1 | [AMBIGUITY] | SPEC | base | plans/changes/review-loop-where-form/spec.md:46-47 (Acceptance criteria 5) | Criterion 5's body says a test goes red whenever a change to the sentence makes criterion 3 fail. Criterion 3 requires four statements: the Where cell begins with a location and further places may follow; line 0 names an absent item; `path::function` is not a location; a row without `path:line` is not admitted. The Refuted-by clause only lists removing one of the two location examples. Reading A follows the body: the test pins each of the four statements. A test can only do that by checking fixed words, so any rewording turns `make verify` red, and a sentence that keeps those words but reverses a statement still passes. Reading B follows the Refuted-by clause: the test pins only the two examples. Under B, a sentence that drops the line-0 statement or the "further places may follow" statement but keeps `docs/example.md:0` stays green, even though criterion 3 no longer holds, so criterion 5 is refuted by its own body. The two readings lead to different tests, and the same edit to the sentence turns one red while the other stays green. | Opus | in spec — [DETAIL] S3-1 in the spec's Open decisions | — |
| S3-2 | MINOR | SPEC | base | plans/changes/review-loop-where-form/spec.md:38-41 (Acceptance criteria 1 and 2), scripts/stage2.py:18817-18818 | Criterion 5 requires a test only for criteria 3 and 4. The spec does not say whether criteria 1 and 2 need a test of the prompt as the runner sends it. The only existing check on a sent prompt (`tests/test_stage2.py:2491`, the self-check sentence) builds a focused seat's prompt. No test builds the free-round prompt of a focused run or checks that `focused_review_requirements` reaches it. If the free-round branch of `prompt_for` stopped adding the requirements, that prompt would lose the location sentence while `admit_loop_rows` still judges its rows, and `make verify` would stay green. That is exactly the drift between prompt and admission that the summary says a test prevents. The builder has to decide alone whether a sent-prompt test for both stage kinds is required, or whether checking that the sentence is in `focused_review_requirements` is enough. | Opus | in spec — [DETAIL] S3-2 in the spec's Open decisions | — |

Stage-2 call, 2026-12-16: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1731 files, 8299 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8300 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8302 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8304 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8305 commits, 12 rules.

Stage-2 call, 2026-12-16: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1731 files, 8306 commits, 12 rules.

Runner restoration, 2026-12-16: repair · attempt 1 · route stage-1 — lifecycle fields: plans/changes/review-loop-where-form/plan.md, plans/changes/review-loop-where-form/spec.md — unchanged

## Phase 6 — Opus 5.5 reviewer agent, 2026-12-16

Reviewer: Claude Opus 5.5 through Claude Code's read-only `reviewer` agent, in a fresh context without the author's reasoning and without a session id, in place of the runner's Codex review (the Codex subscription ended on 2026-12-15), by the maintainer's answer of 2026-12-16 (`decisions.md`, Q-2); recorded here by hand by the orchestrating sub-agent. Scope: the whole change against `spec.md`, at the head named below, after the full `make verify` of job 20261216T072000Z-a4dc2d on that head (green: 9741 passed, 17 skipped, 18 min). The agent formed its verdict before it read any loop row.

What it checked, by reading: criteria 1 and 2 at `scripts/stage2.py:3423` (`focused_review_requirements`), `:18807` and `:18819` (`prompt_for`, focused seat and focused run's free round), `:7300-7309` (the free-round stage) and `:19232` (where `admit_loop_rows` judges those two stage kinds); criteria 3 and 4 at `scripts/stage2_review_lenses.py:54-60` and `tests/test_stage2_review_lenses.py:694-755`; criteria 1 and 2's sent-prompt assertions at `tests/test_stage2.py:2483-2556`; criterion 5 by reasoning its red cases from the code. What it did not do: it ran no tests, planted no mutation for criterion 5, and had no git access. The change adds or changes no guard test (no test names `STAGE2_PLANT_FAULT`).

Opus 5.5 reviewer agent reported no finding.

Reviewed commit: 0f5bea658fc9f18880e1932619cb34a08190cf29

Phase 6 verdict: Opus 5.5 reviewer agent, 2026-12-16
