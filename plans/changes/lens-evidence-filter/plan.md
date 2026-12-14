---
title: "Plan — lens-evidence-filter"
status: draft
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-14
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
Done when:   Regression tests show evidence sidecars stay out of the lens input, other changes remain and resumed reviews use the right input revision.
Appetite:    3 hours for phase 4, including repairs; then stop.
Not now:     Cutting old inline records out of research.md; changes to publication, paid review, models or time limits.
Pre-mortem:  suppose it failed: most likely because one path of the loop still reads the unfiltered saved input.
Starts unless you say stop.
```

## Implementation

- `scripts/stage2.py`: apply the existing `drop_evidence_files` to the lens input where `_review_round` consumes it, for the `focused` stages (fresh and saved input) and the `free-round` stage, before chunking and `_input_revision`, so `_resumed_seats` rejects results of another revision. Filter also where a new `focused_input` is taken, so the state never stores a raw record; a `focused_input` stored earlier is not rewritten. Refuse before any model call, and before storing, when nothing is left. Do not change `change_diff`, `research_records.is_evidence_path` or the paid or legacy free paths.
- `tests/test_stage2.py`: exercise the real round with active and archived sidecars (added, modified, deleted, renamed, untracked), a non-sidecar file under `research-evidence/`, retained synthesis and ordinary changes over several chunks, a pre-fix saved input with completed seats, and a diff of sidecars only.
- `plans/changes/archive/2026-12-07-research-synthesis/plan.md`: the new tests make `tests/test_stage2.py` a file that names evidence sidecars, so `test_repair_plan_names_the_changed_tests` demands it there. Add `tests/test_stage2.py` to the file list of its step 4 (line 36) and to its `python -m pytest` command (line 74), and nothing else in that plan.
- The filter sits at the consumer, never inside `change_diff`; the pull request names the line. A guard test, green before and after, pins that `change_diff` keeps a sidecar section, unless an existing test already does.
- `docs/WORKFLOW.md`: the two passages on the free round and the paid exclusion; `docs/how-it-works.md`: the line on the free round's whole diff.
- `prompts/04b-review-loop.md` is a held path: the orchestrator edited its line on the free round's whole diff by hand. The implement attempt leaves `prompts/` untouched; a change there makes the runner reject the whole attempt.
- Do not alter research publication, storage, paid review policy or the runner split.

Explore used the Stage-1 route `haiku` (`claude-haiku-5-5`); the research record does not state why this route was used.

## Criterion ledger

- 1: tests/test_stage2.py::test_lens_input_drops_sidecar_sections — a sidecar section reaches a lens or free-round prompt.
- 2: tests/test_stage2.py::test_lens_input_keeps_every_other_section — a retained line or a non-sidecar file disappears.
- 3: tests/test_stage2.py::test_resumed_lens_input_is_filtered — a saved sidecar section reaches a call or an unfiltered result is counted.
- 4: tests/test_stage2.py::test_lens_stage_refuses_a_sidecar_only_diff — a seat is called with an empty diff.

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
2026-12-13 23:03:32–23:06:53 UTC, 201 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-13 23:07:21–23:32:30 UTC, 1509 s — implement · attempt 2 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
