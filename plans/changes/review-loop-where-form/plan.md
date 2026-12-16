---
title: "Plan — review-loop-where-form"
category: plan
status: draft
implementation_status: partial
date: 2026-12-16
created: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review-loop]
---

# Plan — review-loop-where-form

```text
For you:     Focused review seats are told to write the Where cell as path:line, the one form the runner admits, so their findings stop being dropped unseen.
Done when:   The four tests of the criterion ledger pass and make verify is green.
Appetite:    1 hour of phase 4, repairs included; stop at the limit.
Not now:     Sending a row without a location back to its seat, counting refused rows in the round line, the sentence in prompts/04b-review-loop.md.
Pre-mortem:  suppose it failed: most likely because the seats keep writing prose locations although the prompt asks for path:line, which only the next real loop shows.
Starts unless you say stop.
```

## Files

1. `scripts/stage2_review_lenses.py`: below `LOCATION`, add the constant `LOCATION_SENTENCE`, exactly:
   ``"Begin the Where cell with `path:line`, for example `scripts/example.py:42`; further places may follow it. The path has no whitespace, backtick, colon, comma, semicolon, parenthesis, bracket or pipe in it, and the line is a number; line 0, as in `docs/example.md:0`, names an item that is absent. The form `path::function`, a section name or a line range in words is not a location, and a row whose Where cell holds no `path:line` is not admitted."``
   with a one-line comment that it states the form `LOCATION` accepts and that the two tests of step 3 hold the two together.
2. `scripts/stage2.py`, `focused_review_requirements`: add `f"{stage2_review_lenses.LOCATION_SENTENCE}\n"` after the line that adds `SELF_CHECK_SENTENCE`. Nothing else in `scripts/stage2.py` changes.
3. `tests/test_stage2_review_lenses.py`, after `test_prompt_requires_self_check`, two tests. A location example is every backticked token of `lenses.LOCATION_SENTENCE` that ends in a colon and digits (spec, Terms).
   - `test_the_location_sentence_states_the_admitted_form` (criteria 3 and 5): `lenses.LOCATION_SENTENCE` is in `stage2.focused_review_requirements({"finding_cap": 3})`; the sentence equals its fixed wording, statement by statement, and the path characters it names are exactly those the path class of `LOCATION` excludes; it has at least one location example with a line above 0 and one with line 0.
   - `test_the_location_examples_are_admitted` (criteria 4 and 5): for each location example, `lenses.location_of` returns its path and its line as an int, and `lenses.admit_loop_rows` admits a MAJOR six-cell row whose Where cell is the example; a MAJOR row whose Where cell is `scripts/example.py::test_name` is not admitted, with the reason `no file and line (line 0 names an absent item)`; the examples list is not empty.
4. `tests/test_stage2.py`: in `test_focused_calls_keep_admission_and_leak_checks`, beside the assertion on `SELF_CHECK_SENTENCE`, assert `stage2_review_lenses.LOCATION_SENTENCE in prompt`; in `test_the_free_round_reads_the_whole_diff_without_lens_questions`, inside the loop over the free calls, the same assertion. No other line of this file changes.
5. `plan.md`: turn the "not yet written" ledger lines into test entries once the tests exist.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2_review_lenses.py
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2.py -k "focused_calls_keep_admission_and_leak_checks or free_round_reads_the_whole_diff_without_lens_questions"
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_stage2.py::test_focused_calls_keep_admission_and_leak_checks — a focused seat's prompt without the location sentence
- 2: tests/test_stage2.py::test_the_free_round_reads_the_whole_diff_without_lens_questions — a focused run's free-round prompt without the location sentence
- 3: tests/test_stage2_review_lenses.py::test_the_location_sentence_states_the_admitted_form — the sentence lost one of its four statements or a location example
- 4: tests/test_stage2_review_lenses.py::test_the_location_examples_are_admitted — an example refused or read with another line, or `path::function` admitted
- 5: tests/test_stage2_review_lenses.py::test_the_location_examples_are_admitted — `LOCATION` or `admit_rows` changed to refuse line 0 while the sentence still shows `docs/example.md:0`
- 5: tests/test_stage2_review_lenses.py::test_the_location_sentence_states_the_admitted_form — the line-0 example or the one with a line above 0 removed from the sentence

## What stays untouched

`prompts/04b-review-loop.md` (held, `human-written`), `ANSWER_FORMAT`, `MECHANISM_ROW_INSTRUCTIONS`, `free_round_prompt`, `loop_round_prompt`, the phase-6 and spec-review prompts, `LOCATION`, `admit_rows` and `admit_loop_rows`, and every part of `scripts/stage2.py` outside `focused_review_requirements`. No step edits a held path.

## Explore route

On 2026-12-16 exploration ran through the runner's route `haiku`, model `claude-haiku-5-5` (job `20261216T000748Z-b5bac5`, exit 0), the class route for a `bounded` change, not a Stage-1 fallback; it returned no exploration, and the orchestrating sub-agent (Opus 5.5) wrote it by hand (`research.md`). Phases 2 and 3 were written by hand with Opus 5.5 because the runner's `draft` verb has no working route since the Codex and GLM subscriptions ended (2026-12-15 and 2026-12-08; `prompts/02-spec.md`, Stage 2 off).

## Runner route — 2026-12-16

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-16

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Time used

2026-12-16 01:01:18–01:26:44 UTC, 1527 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-16 07:17:38–07:19:05 UTC, 86 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_stage2_review_lenses.py`, `tests/test_stage2_review_policy.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
