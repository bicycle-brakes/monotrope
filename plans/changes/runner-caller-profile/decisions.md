---
title: "Decisions — runner-caller-profile"
category: decisions
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — runner-caller-profile

Phase-1a record for `runner-caller-profile` (bead `coding-harness-m77s`).

## Q-1 · Which Claude profile the runner's Claude calls use

asked: 2026-12-04
answer: "A — maintainer answered on 2026-12-04 (chat): the runner passes CLAUDE_CONFIG_DIR through for its Claude calls, so they use the profile of the calling session."
answered_by: maintainer
status: answered
context: |
  Topic: which Claude account the runner's own Claude calls use.
  Intention: calls must not fail unnoticed at another profile's usage limit.
  Today: the runner always uses the default profile; on 2026-11-24 its limit was reached and spec reviews fell back to a weaker model.
  Repository change: a small change in scripts/stage2.py and its tests.
  Architecture change: none.

In the context of runner calls that ignore the caller's profile, facing a choice between passing the profile through and naming the limit in the refusal, we decided to pass it through, to keep the calls on the caller's account, accepting that the session and the runner share one limit — 2026-12-04

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-4, 2026-12-05)

- **[DETAIL] S-1:** the test world sets `CLAUDE_CONFIG_DIR` to a profile inside its temporary home, so no test reads or writes the profile of the session running the suite; a test shows the fake `claude` receives that value and never the real one.
- **[DETAIL] S-2:** reading A. Every Claude Code call the runner starts passes the profile through, the explicit `--stage2-off` routes included.
- **[DETAIL] S-3:** a relative `CLAUDE_CONFIG_DIR` is made absolute against the runner's working directory once at the start; an empty value counts as unset.
- **[DETAIL] S-4:** the availability receipt records the profile; `explore` refuses a receipt made under another profile.
