---
title: "Decisions — commit-identity"
category: decisions
status: draft
implementation_status: none
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-30", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, gates]
---

# Decisions — commit-identity

Phase-1a record for `commit-identity` (bead `coding-harness-5ane.21`).

## SKIP · interview

status: skipped
reason: "Bounded enforcer the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25) and the maintainer's 2026-11-25 order to build the audit-437 enforcers (bead coding-harness-5ane.1): tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers holds today and fails on a planted fault, then the ramp valve 'commit-identity' is due and rule RB-P4 is raised. No product or architectural choice is open."

## The maintainer's answers of 2026-12-02

Given in the conversation of 2026-12-02 and recorded in bead
`coding-harness-5ane.21` the same day; repeated here for the redraft:

1. **Window:** commits after a fixed anchor commit on `main`; CI fetches the full
   history, a shallow clone skips with a named reason.
2. **Paths:** the prefixes of `provenance.yaml` whose only allowed class is
   `human-decided`, read live.
3. **Merge commits** are not checked.
4. **Level 4:** the check blocks.
5. **Identities:** the roster identities of `provenance.yaml`, and
   `stage2-runner <stage2-runner@invalid>` only with an assistant trailer.
6. **Trailers:** `Co-Authored-By:` and `Assisted-by:` count where an assistant took
   part. A commit made by hand under a roster identity needs none.

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-12, 2026-12-04)

The answers above settle S-1 to S-6 and S-11. The BLOCKER S-8 is for the redraft:
criterion 1 must name the window and the paths, so that a violation inside them
is red on today's `main`.

- **[DETAIL] S-7:** in the kit probe the check skips with a named reason, because
  the anchor commit does not exist there.
- **[DETAIL] S-9:** criteria demand both directions: a violation inside the window
  and paths fails, one outside passes.
- **[DETAIL] S-10:** the planted commits go through git in a temporary repository,
  read with the same command as the real history.
- **[DETAIL] S-12:** the gate `ramp-valves` demands the raise; the named test is not
  recreated.
- **[DETAIL] Anchor:** the newest commit of `origin/main` at implementation time,
  written as a constant with its date.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-13..S-21, 2026-12-04)

S-13 (BLOCKER) follows from answer 5: the trailer is "emitted by stage2.py". The
redraft adds it to this change: every runner checkpoint writes
`Assisted-by: <program> <model>` for the model that wrote the attempt.

- **[DETAIL] S-14:** the email decides. It must belong to a roster identity; a
  listed name with another address fails.
- **[DETAIL] S-15:** reading A. The key counts, its value is not judged.
- **[DETAIL] S-16:** reading A. A commit with the runner as author or committer
  needs the trailer.
- **[DETAIL] S-17:** a receiving repository sets its own anchor in one place; until
  it does, the check skips with a named reason.
- **[DETAIL] S-18:** criteria 8 and 9 are merged: an anchor that is not in the
  history skips with a named reason. In this repository's CI a second test demands
  that the anchor exists, so the check cannot vanish unnoticed.
- **[DETAIL] S-19:** reading B. Reachability from the anchor decides, not dates.
- **[DETAIL] S-20:** the remedy is moving the anchor in a decision pull request; the
  maintainer merges it, and its body names the skipped commits.
- **[DETAIL] S-21:** the rule row is split: the checked part goes to level 4, the rest
  keeps its level. The maintainer decides it with the pull request.
