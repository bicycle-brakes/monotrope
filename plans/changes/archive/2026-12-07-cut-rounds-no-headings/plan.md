---
title: "Plan — cut-rounds-no-headings"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-jmtl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review-loop]
---

# Plan — cut-rounds-no-headings

```text
For you:     A loop record without round headings no longer crashes cut-round detection.
Done when:   Heading-less and valid records, released history and release rendering pass regression tests, and make verify is green.
Appetite:    1 hour of phase 4, including repairs; stop at the limit.
Not now:     Changes to review-loop policy, other readers' heading grammar or unrelated fixes.
Pre-mortem:  suppose it failed: most likely because cut detection disagrees with the other readers about a heading.
Starts unless you say stop.
```

## Files and steps

1. `tests/test_stage2.py`: add the ledger regressions, including a cut marker after a malformed heading within a valid round, and heading-less records with a valid state line for released history and release rendering; preserve the named refusal for a missing state line.
2. `scripts/stage2.py`: make `cut_rounds` use the existing `ROUND_HEADING` grammar, extracting each matched round number while preserving record order and boundaries; return an empty list when there are no matches. Keep the existing released-history and release behavior.
3. `plans/changes/cut-rounds-no-headings/spec.md`, `plans/changes/cut-rounds-no-headings/plan.md`, and `plans/changes/cut-rounds-no-headings/findings.md`: maintain the yardstick, plan and review dispositions if review requires them. `plans/INDEX.md`: regenerate through its writer only if artifact headers make it stale.

Do not change other readers' grammar, review or release policy, ADRs, or unrelated fixes. No held path needs an implementation edit.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2.py -k 'cut_rounds or headingless'
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job's exit with `python3 scripts/jobs.py list`; a started job alone is not green verification.

## Criterion ledger

- 1: tests/test_stage2.py::test_cut_rounds_headingless_record — an exception or a cut round is returned for heading-less text, including a cut marker.
- 2: tests/test_stage2.py::test_cut_rounds_ignores_invalid_headings — an incomplete heading starts a round or changes a valid round's boundary.
- 3: tests/test_stage2.py::test_cut_rounds_valid_headings_preserve_order — marked rounds are omitted, unmarked rounds included, or order changes.
- 4: tests/test_stage2.py::test_headingless_record_uses_released_cut_history — a released cut round is missed or an exception is raised.
- 5: tests/test_stage2.py::test_headingless_record_release_has_no_rounds — release raises, reports a nonzero count, or emits cut rounds.

## Time used

2026-12-01 21:12:17–21:14:13 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 21:27:50–21:29:38 UTC, 108 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 21:56:35–22:23:29 UTC, 1615 s — implement · attempt 1 · route flash · model glm-5.3-flash · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-01 23:20:42–23:45:46 UTC, 1504 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
