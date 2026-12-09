---
title: "Research — implement-stop-report"
status: draft
implementation_status: none
date: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: human-written
tags: [research]
---

# implement stop report — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-b46l)

> Measured twice on bead coding-harness-wq1m (2026-12-07 job 3c1296: 50 s and 32 s; 2026-12-08 job f624c4: 52 s and 29 s): Sonnet and then Codex ended an implement attempt without a change, and the runner recorded 'no work done: the attempt left no model work' plus the unwritten ledger tests. Nothing said why. A reproduction on 2026-12-08 that wrapped stage2.run_work_model and kept the answer showed that the model had stopped correctly and written a complete stop report (expected / found / relevant / proposal): the maintainer-held model-registry.yaml lacked entries the plan promised before the attempt, and the attempt may not edit a held file. implement calls run_work_model and discards the answer (scripts/stage2.py, the implement loop); a repair attempt does save its 'protected answer' under <git-dir>/stage2/attempts/. Cost: the top-priority lane stood for most of a day twice, and the orchestrator needed a throwaway worktree to read one answer. Wanted: an implement attempt that leaves no work keeps the model's answer (same place as repair), prints where, and quotes the stop report's first lines in findings.md; a stop report is told apart from a failed call. The captured answer of 2026-12-08 is saved in the run state directory of run 2026-12-07-a (wq1m-implement-stop-report-2026-12-08.md). Related: coding-harness-ytua (a verified tree refused as 'no work done').

## Pointer from the orchestrator (2026-12-09)

- Seen again on 2026-12-09, model-registry-routes (bead coding-harness-psfl): two implement runs in a row (Sonnet 5.5, then gpt-6.1-terra; jobs e51ad9 and 5c1c59) ended "no work done". What the models answered was not kept. By hand the orchestrator found the first time that a ledger entry of another change's plan was red, the second time that nothing was left to do — and then accepted the implementation by hand (commit cfeae4bc1).
- Where to read: the implement loop in `scripts/stage2.py` (the call of `run_work_model` and the "no work done" diagnosis) and the place where a repair attempt keeps its protected answer under `<git-dir>/stage2/attempts/`.
- Wanted (bead text): an implement attempt that leaves no work keeps the model's answer in the same place as a repair, prints where, and quotes the first lines of a stop report in `findings.md`; a stop report is told apart from a failed call. Raised to P1 by the maintainer on 2026-12-09.
