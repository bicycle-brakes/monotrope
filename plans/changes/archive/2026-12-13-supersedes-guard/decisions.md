---
title: "Decisions — supersedes-guard"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-ets4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — supersedes-guard

## SKIP · interview

status: skipped
reason: a bounded crash fix with one behaviour to copy. `superseded_by` was given the rule on 2026-12-13 (change drift-superseded, decision S8 and its repair): any value that is present and is not one nonempty path string is reported by the existing missing-target BLOCK instead of raising or passing silently. `supersedes` follows the same rule in the same check; `null` and an absent field stay silent; a path string is resolved against the repository root as today. No other rule changes.
