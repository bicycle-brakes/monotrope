---
title: "Plan — minor-rows-do-not-hold"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, spec-review]
---

# Plan — minor-rows-do-not-hold

```text
For you:     Small spec-review rows can be answered without an extra review from round two.
Done when:   Admission and boundary tests pass and the repository instructions match the rule.
Appetite:    4 hours for implementation and repairs; stop at the limit.
Not now:     Changes to review rounds, model routing or substantive decisions.
Pre-mortem:  suppose it failed: most likely because an unrelated spec edit is mistaken for a detail answer.
Starts unless you say stop.
```

## Steps

1. Change `scripts/stage2.py` in shared review admission, including inventory: establish each body version since the newest qualifying Opus review, including an Opus re-check; compare outside Open decisions exactly and accept only blank lines and one-line `[DETAIL] <row id>: <nonempty text>` added after that review additions for unique eligible Severity cells in that block. Parse the heading outside fences, stop at the next level-two heading outside fences, ignore fenced headings; disable the exception for absent or duplicate unfenced headings and unavailable history, leaving existing admission rules in force, preserve reviewed lines in order, and permit removal of `None open.` only for the first answer. From round two, release only matching open ambiguities when the whole exception applies; for an Opus review, if any line beginning `[DETAIL]` was added in the readable current section and any version has a change other than added detail lines and blank lines, refuse even the final-draft route; if the reviewed section is unreadable, compare those current lines with the entire reviewed body. Preserve the final-draft route without a detail answer, fallback blocks, legacy handling and other gates; open MAJOR or BLOCKER rows hold only as under existing rules.
2. Change `tests/test_stage2.py`: cover implement and inventory, round two and multiple third-round commits, ambiguity release, exact row syntax and severity, section boundaries and placeholder, missing history, fallback, unrelated edits in either order, and the unchanged final-draft route.
3. Change `docs/WORKFLOW.md` to reconcile currency, ambiguity, final draft and the night-run destination for MINOR and `[AMBIGUITY]` answers, keeping MAJOR answers on the existing route and making clear that eligible detail answers do not park a night lane as substantive spec changes. After accepting the implementation attempt, the orchestrator edits held paths `AGENTS.md` and `prompts/02a-spec-review.md` to describe the same rule; the attempt must not edit either.
4. Run `python3 -m pytest tests/test_stage2.py` and `python3 scripts/jobs.py start -- make verify`; wait for and record the detached verification result before phase 6.

Phase 1 fallback: Stage 1, `claude-haiku-5-5` through `claude-code-plan`, because Z.ai returned `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Criterion ledger

- 1: tests/test_stage2.py::test_detail_only_answers_keep_review_current — round-two or two third-round detail commits are refused as stale.
- 2: tests/test_stage2.py::test_detail_answer_settles_open_ambiguity — a matching answer still holds admission or an answer predating the newest review releases its newly raised row.
- 3: tests/test_stage2.py::test_detail_exception_rejects_other_body_edits — a criterion edit, wrapped answer or removed reviewed line passes alongside a detail line, including when only the reviewed section is unreadable; or the restriction changes fallback admission.
- 4: tests/test_stage2.py::test_detail_exception_requires_eligible_review_row — an invalid, duplicate, multiple, MAJOR or BLOCKER reference qualifies.
- 5: tests/test_stage2.py::test_detail_exception_requires_reviewed_body — missing history or missing or duplicated unfenced headings enable the exception, or a fenced example disables it despite a real heading.
- 6: tests/test_stage2.py::test_detail_exception_starts_at_second_round — a first-round edit qualifies.
- 7: tests/test_stage2.py::test_unanswered_ambiguity_still_holds — an unmatched open ambiguity passes solely after round two.
- 8: tests/test_stage2.py::test_final_draft_route_remains_independent — an otherwise eligible final draft without a detail answer is refused.
- 9: tests/test_stage2.py::test_detail_exception_excludes_fallback_review — a fallback detail edit qualifies, its re-check treatment changes, or an Opus re-check cannot qualify.
- 10: tests/test_stage2.py::test_detail_section_preserves_reviewed_lines — an existing line changes or removing the first-answer placeholder is refused.
- 11: not a test — phase-6 review checks all three documents, including the night-run destinations, ambiguity instructions, the night-run parking boundary and an accurate exception sentence in AGENTS.md; a conflicting or missing rule fails review.

## Do not touch

Leave tracker data, ADRs, phase-4b review-loop rules, other changes and held paths other than the orchestrator's `AGENTS.md` and `prompts/02a-spec-review.md` edits alone.

## Time used

2026-12-05 06:28:56–06:31:05 UTC, 129 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 07:08:04–07:10:51 UTC, 168 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 09:55:43–09:57:38 UTC, 115 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 16:00:42–16:02:45 UTC, 123 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 16:04:31–16:31:42 UTC, 1631 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-06 16:31:57–17:06:24 UTC, 2067 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-06 19:29:47–20:27:44 UTC, 3478 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 20:28:01–21:27:28 UTC, 3567 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-06 21:43:51–22:34:52 UTC, 3061 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 22:35:08–23:08:53 UTC, 2025 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-07 02:20:21–03:00:09 UTC, 2388 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-07 03:10:11–03:38:06 UTC, 1674 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-07 07:57:21–08:14:05 UTC, 1003 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 08:14:21–08:41:28 UTC, 1627 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
