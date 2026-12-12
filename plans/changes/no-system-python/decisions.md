---
title: "Decisions — no-system-python"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-nysb
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — no-system-python

## SKIP · interview

status: skipped
reason: bounded bug whose direction the maintainer set in the bead — on 2026-12-10 he asked for the cause to be solved durably, and on 2026-12-11 (interview with claude-bddh, answer "a") he made it a P1 bug with the stated goal that hooks and skills call `.venv/bin/python` and fail loudly when it is missing. Scope limit from the plan of night run 2026-12-11-a — `scripts/stage2.py` stays untouched while the runner is split (bead coding-harness-vg9). Texts in held paths go to him as exact wording in the pull request; no choice is left for an interview at night.
