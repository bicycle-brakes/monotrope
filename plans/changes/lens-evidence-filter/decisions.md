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

## Flash spec round — settled by the orchestrator, without the maintainer (2026-12-13)

The 28 rows of the Flash round rested on four points the draft had opened beyond Q-1. The night session settled them by returning the spec to the small form of Q-1; the watch session read them against Q-1, decision 2 of the night start handover and the filter's code, and agreed with conditions that are met here.

1. A raw record is exactly a path `research_records.is_evidence_path` accepts. The draft's `research/` category has no ground: no commit ever held such a directory (`git log --all -- "plans/changes/*/research/*"` empty, 2026-12-13).
2. **Open for the maintainer:** inline records of a legacy `research.md` are not cut out. This narrows the sentence of Q-1 "no lens ever sees a raw research record again" for diffs that edit such a file. Cutting them out of diff hunks would be the larger change to the locked file; it can follow as its own change. Counted on `origin/main` at `790392b9d` with `grep -r -c -E "^[^<a-zA-Z0-9 -]{3,}research-swarm/v2 " plans/changes --include=research.md`, which matches fence lines and not the run markers: five archived files and `ontology-relation-layer`. The `research.md` of `runner-modules` and of `research-blocking-items` carries run markers and evidence reference lines only, no fence line.
3. The free round of a focused run reads the same whole diff as the lens stages, so it is filtered too.
4. Filtering applies where the input is consumed, and a diff of sidecars only is refused before any model call.
