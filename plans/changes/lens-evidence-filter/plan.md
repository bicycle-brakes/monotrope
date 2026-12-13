---
title: "Plan — lens-evidence-filter"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review-loop]
---

# Plan — lens-evidence-filter

```text
For you:     Review lenses see the research assessment without the bulky raw records.
Done when:   Regression tests show raw records are excluded, useful changes remain and resumed reviews use the right input revision.
Appetite:    3 hours for phase 4, including repairs; then stop.
Not now:     Changes to research publication, review models or time limits.
Pre-mortem:  suppose it failed: most likely because an older research format still reaches a lens.
Starts unless you say stop.
```

## Implementation

- `scripts/stage2.py`: at the focused-input boundary, filter before chunking and revision binding, including saved input on resume; reuse the sidecar filter and extend focused filtering for the reported change `research/` files and legacy embedded `research-swarm/v2` records, keeping synthesis and unrelated diff text. Handle both paths of a rename and each diff operation; do not change `change_diff`, the paid or free paths, or the stored original input. Use the filtered bytes for `_input_revision` so `_resumed_seats` rejects results from another revision. If a legacy diff cannot be safely separated, stop the focused review before model calls rather than send raw records or discard unrelated changes.
- `tests/test_stage2.py`: exercise the actual focused round with active and archived sidecars, `research/` records and legacy inline records, retained synthesis and ordinary changes, multiple chunks, and a pre-fix saved input with completed seats. Cover added, modified, deleted, renamed and untracked evidence; assert prompt contents and revision-based seat reuse.
- `tests/test_research_synthesis.py`: preserve the existing paid-filter tests and add a full-diff regression that observes evidence through `change_diff` and a focused-filter regression for the legacy and research-directory cases.
- Do not alter research publication, storage, free and paid review policy, or the runner split. No held path needs an implementation edit.

Explore used the Stage-1 route `haiku` (`claude-haiku-5-5`); the research record does not state why this route was used.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_focused_review_excludes_all_raw_research_formats — a raw record or renamed evidence reaches a prompt.
- 2: not yet written tests/test_stage2.py::test_focused_review_keeps_synthesis_and_other_changes — the synthesis or an unrelated changed line disappears.
- 3: not yet written tests/test_stage2.py::test_focused_resume_filters_saved_input — a saved raw record reaches a resumed call.
- 4: not yet written tests/test_stage2.py::test_focused_resume_discards_results_for_unfiltered_revision — a prior seat result is reused after filtering changes its input.
- 5: not yet written tests/test_stage2.py::test_focused_filtered_input_is_fully_chunked — a retained line is absent from the combined chunks.
- 6: not yet written tests/test_research_synthesis.py::test_full_change_diff_keeps_evidence — the full diff excludes an evidence change.

## Verification

```sh
python3 -m pytest -q tests/test_stage2.py tests/test_research_synthesis.py
```

```sh
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job's exit and output before phase 6.

## Time used

2026-12-13 15:42:52–15:45:37 UTC, 164 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
