---
title: "Decisions — agents-write-allowlist"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-5ane.20
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-29", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, gates]
---

# Decisions — agents-write-allowlist

Phase-1a record for `agents-write-allowlist` (bead `coding-harness-5ane.20`).

## SKIP · interview

status: skipped
reason: "Bounded enforcer the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25) and the maintainer's 2026-11-25 order to build the audit-437 enforcers (bead coding-harness-5ane.1): tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write holds today and fails on a planted fault, then the ramp valve 'agent-writes-allowlist' is due and rule RB-A4 is raised. No product or architectural choice is open."
