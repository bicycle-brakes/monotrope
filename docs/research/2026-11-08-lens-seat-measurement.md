---
title: "Measured precision of the fixed review seat (2026-11-08)"
category: research
status: accepted
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
bead: coding-harness-3rtn
tags: [research, review-loop]
---

# Measured precision of the fixed review seat (2026-11-08)

The fixed seat of every review lens is `deepseek-v4.1-flash`. The figure behind
that choice was measured on 2026-11-08 over 1,205 released loop rows: the
orchestrator had taken 91% of the rows of `deepseek-v4.1-flash`; the lowest
share among the compared reviewers was 30% (`kimi-k2.7-code`).

This note repeats the figure from the interview record of the change
`review-fewer-rounds` (`decisions.md`, Q-2), so that `model-endpoints.yaml` can
cite a path that stays when the change folder is archived. It is an aggregate
over all rows, not a value per lens, and it was not measured again here.
