---
title: "Decisions — queue-test-red-in-probe"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wy5q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — queue-test-red-in-probe

## SKIP · interview

status: skipped
reason: A bounded fix of one tool's output. The bead names the second first step itself: the probe prints the failing assertion of an undeclared red case (bead coding-harness-wy5q, CI run 49286212672 of 2026-12-14). On 2026-12-14 the maintainer let the night session fill the free lane places with P1 and P2 bugs that leave `scripts/stage2.py` unchanged (answer 'A', relayed by the watch session, 08:53 UTC), and extended the run with all three lanes filled (13:12 UTC, relayed).

## Decided by the agent

[DETAIL] This change makes the kit probe print why an undeclared red case failed. It does not change the queue test, its waiting times, `scripts/jobs.py` or `scripts/verify_lock.py`. Reason: the assertion that failed is unknown, so any change to the test would be a guess.

[DETAIL] The cause of the red run stays open in its own bead, coding-harness-mhkf. Measured on 2026-12-14 at `8017e0dca`: 48 local runs of the case, 12 at once, 0 red, 1.9 to 2.4 s each, on macOS; CI runs Linux.

[DETAIL] The text goes out only for a red case that blocks, that is one without an entry in `REIST_NICHT`. Declared red cases are expected, and their text would bury the one that matters.

[DETAIL] The text of one case is cut to a fixed length with a visible note that it was cut. What the probe blocks on, its exit codes and its counts stay as they are.

[DETAIL] The probe's output goes into the CI log. It shows the same kind of text the pytest step of the same job already prints for a red test, and nothing beyond it.
