---
title: "Decisions — lens-evidence-filter"
category: decisions
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — lens-evidence-filter

## Q-1 · Whether the lens-diff repair gets an exception from lock Q-43 and in which form

asked: 2026-12-13
answer: 'Ja, Ausnahme heute Nacht (Recommended)'
answered_by: maintainer
status: answered
context: |
  Topic: the repair of the lens diff (bead coding-harness-5lpq: the review lenses cannot read a change that carries swarm research).
  Intention: without the maintainer's answer this lane parks at once in the night run that starts on 2026-12-13.
  Today: lock Q-43 of the runner split holds (no other lane changes scripts/stage2.py until stage 1 of the runner split has merged). The filter for raw research records already exists in scripts/stage2.py but is used only for the paid review. The lenses read the unfiltered diff (102,467 lines, 96,304 of them raw records).
  Repository change: the lenses get the same filter and read the judge model's filtered report instead of the raw records.
  Architecture change: no lens ever sees a raw research record again.

The question was asked in a dialog in the window of the attended session `claude-mp`, as question 2 of 15, with three options: the exception this night (recommended, chosen), no exception until stage 1 has merged, or the repair first with the runner split waiting for its merge. The downside shown with the chosen option: one more change to the locked file before the first cut, and the runner split merges `main` once more afterwards. Earlier the same day the maintainer had stated in the watch session's window that swarm research followed by the judge model's assessment is part of his automation and must work.

In the context of a review loop that cannot finish a round on a change carrying raw swarm research records, facing lock Q-43 on `scripts/stage2.py` before the runner split's first cut, we decided to grant this repair an exception and to apply the existing evidence filter to the lens input as well, to achieve that a change with swarm research passes the review loop without a hand-made evidence pull request, accepting one more change to the locked file before the first cut and that no lens reads a raw research record again. — 2026-12-13
