---
title: "Decisions — runner-caller-profile"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Review loop round 1 — measurement and decisions (orchestrator, 2026-12-08)

The maintainer answered row L1-8 on 2026-12-06: option B, runner calls get only the caller profile's login, measured first; if Claude Code does not allow it, option C. The measurement of 2026-12-08 (research.md, "What a passed-through profile loads under the runner's flags") shows that the flags the runner already passes keep a profile's hooks and instruction files out while its login works. B therefore holds without a new mechanism; the repair pins it with a test over all three Claude calls of the runner.

Twelve rows: eight taken (L1-1, L1-2, L1-3, L1-4, L1-7, L1-8, L1-10, L1-12), four duplicates (L1-5 of L1-1, L1-9 of L1-2, L1-6 and L1-11 of L1-3). The Origin cells that read "round 1" are `fix-r1`, the form the runner accepts.

- **[DETAIL] L1-1** (corrected 2026-12-08 after the repair was read): a leading `~` is expanded; a relative profile value stays resolved against the directory the runner starts in, as the spec says, and is not refused. The existence check of L1-2 (the resolved profile must be a directory) covers the hazard of a profile that resolves inside the worktree by accident. The first wording of this line ("refused, not resolved") did not match the repair that was accepted.
- **[DETAIL] L1-10:** the receipt version is raised; receipts live 900 seconds, so no stored receipt needs a migration.


## Phase-6 re-check row R1 — checked by the orchestrator at the maintainer's request (2026-12-09)

R1 (MAJOR) said the runner should pass a profile path that does not exist yet, because criteria 1 to 3 name "every nonempty path". The refusal stays.

- **Measured 2026-12-09, Claude Code 2.1.340:** `CLAUDE_CONFIG_DIR=<a path that does not exist> claude -p "Say OK" --max-turns 1` creates the directory (`.claude.json`, `backups`, `plugins`, `projects`, `sessions`) and answers `Not logged in · Please run /login`. A mistyped or stale path therefore starts a fresh, logged-out profile and every call on it fails without naming the path — the unnoticed failure this change exists to prevent (loop rows L1-2 and L1-9).
- **Reading of criteria 1 to 3:** they say which path a call receives, not that a path with no profile behind it is usable. The refusal happens before any call and names the resolved path; no call receives a different path or none.
- The spec is not edited after its reviews; this record is the place where the deviation from its literal wording stands.
