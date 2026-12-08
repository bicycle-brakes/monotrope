---
title: "Research — model-registry-routes"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-psfl
class: architectural
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# model registry routes — Research

This change is the second slice of `plans/changes/archive/2026-12-08-model-registry-core/`, which itself re-sliced `plans/changes/archive/2026-12-08-one-model-registry/` (part 1). The first slice is `plans/changes/model-registry-admission/` (bead `coding-harness-wq1m`), implemented on the branch this one starts from. No new research run was made for this slice: the question, the sources and the maintainer's answers are those of the two folders it comes from.

- Research: `plans/changes/archive/2026-12-08-one-model-registry/research.md` (four swarm runs of 2026-12-02, run `15b5502a` complete) and the evidence search for failure patterns in `plans/changes/archive/2026-12-08-model-registry-core/research.md`.
- Decisions: every answered record and detail of `plans/changes/archive/2026-12-08-model-registry-core/decisions.md`, carried into this folder's `decisions.md`, with the slice of this change at its end.
- What the first slice delivers and this one builds on: `scripts/model_registry.py`, `scripts/model_admission.py`, the held `model-registry.yaml`, and `tests/test_model_registry_admission.py` with the test that the registry's values equal the runner's constants (commit `f4fef27e2` of `feat/model-registry-admission`, 2026-12-08).
- Part 2 (bead `coding-harness-1nuy`) follows both slices.

## Topic (bead coding-harness-psfl)

> Second of the two slices of the model registry's part 1 (re-slice of 2026-12-08; plans/changes/model-registry-core/decisions.md, 'Re-slice along the 800-line border'). The first slice (change model-registry-admission, bead coding-harness-wq1m) delivers the registry reader, the one shared admission decision and the purpose-set readers, and proves that the registry's values equal the runner's constants. This slice (change model-registry-routes): each verb (explore, draft, spec review, implement, repair, review loop, review), each research-swarm role and seat and the --stage2-off routes resolve route, effort, time limits, attempts and pauses from the registry; fallback order; the skip of later routes on an endpoint after a recognized limit or unreachable failure; the notice on a refused route; the one-run seat override. Former criteria 1, 6, 7, 8, 15, 16, 17, 18, 19, 22 of model-registry-core/spec.md; every answered record there stays in force. Priority: P2 only because of the cap of ten P1 beads; it is next in the runner order and takes wq1m's place when that closes. Part 2 (coding-harness-1nuy) follows both; the kit change (coding-harness-2uk) needs both.
