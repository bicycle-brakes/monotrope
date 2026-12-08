---
title: "Review-fewer-rounds calibration export — the contract for the shadow evidence"
category: research
created: 2026-12-04
updated: 2026-12-04
last_reviewed: 2026-12-04
owner: framework-architect
status: draft
implementation_status: none
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "GLM 5.3 Flash, 2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
bead: coding-harness-3rtn
tags: [review-loop, calibration, shadow-mode, evidence]
---

# Review-fewer-rounds calibration export

**This note is the export contract, not a measurement.** The shadow period
collects per-lens signals so the maintainer can later decide whether the
singleton-share rule is promoted to a live stopping rule. Every number that
exists travels through one idempotent export; nothing in this repository
states a calibration number until the first real export has written it.

## What the export is

`scripts/stage2_review_lenses.py export` writes
`docs/research/review-fewer-rounds-calibration.jsonl` — one record per
eligible complete shadow change, plus a summary — and is idempotent: running
it again over the same run evidence rewrites the same bytes. The file is
created by the first actual export and never committed with invented
samples. Before that first export the file does not exist, and no report
quotes it.

One record carries, at least:

- the change name, its class, its mode (`shadow`), and the frozen policy
  digest it ran under;
- per lens: the seat count actually served, the distinct-defect count `S`,
  `f1`/`f2`, the singleton share (undefined when `S = 0`), the applicable
  jackknife and, for three seats with `f2 > 0`, the Chao diagnostic;
- the round-2 provenance of every accepted free-round defect:
  `pre-existing`, `repair-introduced`, or `unknown` — only pre-existing
  defects count as observed misses, and unknowns stay explicit;
- per model and per lens: accepted share as accepted rows over triaged rows,
  with sample counts, `undefined` for zero rows, and the call, duration,
  token and verification measurements the run recorded, marking every
  unavailable measurement explicitly instead of inventing one.

## What counts

Only complete shadow changes: full (not `bounded`, not text-only), every
required focused and free-round seat served, triaged, and a phase-6 verdict
recorded. Early-ended changes and runs stopped by the maintainer or an outage
are reported separately and never enter the ten. A duplicate change name
enters once. The export names every excluded case with its reason, including
zero-finding lenses, so an omission is reviewable.

## What the report must present

The export's summary presents evidence; it does not decide. For each
candidate threshold — the observed distinct singleton shares, with no
unchosen live value presented as approved — it reports how many eligible
changes would have stopped at it, and how many of those carried at least one
accepted pre-existing MAJOR/BLOCKER miss in round 2; unknown-origin cases are
counted separately. Jackknife and Chao totals appear as diagnostics; an
undefined Chao value calls for re-review in that diagnostic comparison. The
fixed-seat overtake comparison uses at least twenty triaged rows per model on
the same lens since `seat1_since`, deduplicated by run and source row.

## Boundaries

Two correlated models cannot establish review completeness; the research
read of 2026-11-09 reports roughly 27% median underestimation for
three-inspector jackknife data, not a calibrated error rate for this
repository. Zero accepted findings are weak evidence. During the shadow
period both estimators stay diagnostics; the maintainer owns any later live
decision, made through the central configuration's `mode` value with a dated
decision and calibration report — never through this note.
