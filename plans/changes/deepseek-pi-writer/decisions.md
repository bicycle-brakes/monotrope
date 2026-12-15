---
title: "Decisions — deepseek-pi-writer"
category: decisions
status: draft
implementation_status: none
date: 2026-12-15
created: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-363r.9
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, spike, pi, opencode-go]
---

# deepseek-pi-writer — Decisions

Class: spike (bead coding-harness-363r.9).

## SKIP · interview

status: skipped
reason: The maintainer fixed the spike's question, scope and frame on 2026-12-15 in the bead (coding-harness-363r.9): build the writing Pi route, measure deepseek-v4.1-flash on two or three merged changes (tests, duration, attempts, cost), switch no route, run in a session of its own. The write boundary of an unattended writing Pi run was answered on 2026-11-26 in the change pi-work-route (bead coding-harness-363r.3, its decisions.md Q-5 and Q-8: no shell, path-checked edit and write tools confined to the working tree). The spike runs as a sub-agent that cannot ask the maintainer; what it cannot settle itself it reports as questions for the maintainer with its result, not before it.
