---
title: "Decisions — commit-identity"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Q-1 · Ambiguity S-23

asked: 2026-12-04
answer: "Reading B — maintainer answered on 2026-12-04 (AskUserQuestion): one trailer per model whose edits the commit contains."
answered_by: maintainer
status: answered
context: |
  Topic: two models worked on one commit.
  Intention: the last open points of the spec; round 3 was the last allowed spec review.
  Today: no check exists.
  Repository change: spec.md, then tests/test_repo_settings.py and the runner's commit trailer.
  Architecture change: none.

In the context of a commit with text of two models, facing a choice between naming the last model and naming each, we decided on each, to attribute every edit, accepting longer commit messages — 2026-12-04


## Q-2 · Ambiguity S-24

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (AskUserQuestion): a branch whose history does not contain the anchor is skipped until main is merged in."
answered_by: maintainer
status: answered
context: |
  Topic: a branch older than the anchor commit.
  Intention: the last open points of the spec; round 3 was the last allowed spec review.
  Today: no check exists.
  Repository change: spec.md, then tests/test_repo_settings.py and the runner's commit trailer.
  Architecture change: none.

In the context of older branches, facing a choice between skipping and checking at once, we decided to skip until main is merged, to keep old branches green, accepting that violations show up later — 2026-12-04


## Q-3 · Ambiguity S-25

asked: 2026-12-04
answer: "Reading B — maintainer answered on 2026-12-04 (AskUserQuestion): the anchor stands in decisions/adoption.yaml, which only the maintainer edits."
answered_by: maintainer
status: answered
context: |
  Topic: where the anchor stands.
  Intention: the last open points of the spec; round 3 was the last allowed spec review.
  Today: no check exists.
  Repository change: spec.md, then tests/test_repo_settings.py and the runner's commit trailer.
  Architecture change: none.

In the context of the anchor, facing a choice between a constant in the test file and the adoption record, we decided on the adoption record, to keep it a decision, accepting that every move of the anchor waits for the maintainer — 2026-12-04


## Orchestrator `[DETAIL]` resolutions for round-3 spec review (S-22, S-26..S-29, 2026-12-05)

- **[DETAIL] S-22:** criterion 11 keeps the commit-identity ramp registered for the unchecked remainder at level 2 with its dated deadline; the checked part names the new test at level 4.
- **[DETAIL] S-26:** the separate anchor check stands in a test file the kit manifest classifies as `bestand`, so it never travels. Corrected by review row L2-4: what stays home is the check applied to this repository's record (`tests/test_this_repository_adoption.py::test_this_repositorys_configured_anchor_resolves`); the function it calls, `ci_anchor_findings`, travels in `tests/test_repo_settings.py` (`mechanismus`), whose own cases build their own trees and hold in the probe copy, and the manifest's reason for that file names the RB-P4 history reading.
- **[DETAIL] S-27:** the former criterion 16 is removed; moving the anchor is a decision pull request on `decisions/adoption.yaml` by the maintainer, whose body names the commits it excludes.
- **[DETAIL] S-28:** an empty set of in-scope commits skips with a named reason (RB-G7: an empty set is no result).
- **[DETAIL] S-29:** history is read with `--no-renames`, so a moved file counts at its old and its new path.
- **[DETAIL]** The rule-set edit is committed on this branch by the orchestrator (maintainer, 2026-12-04, see coding-harness-5ane.25 Q-1).
- **[DETAIL]** The first anchor value is handed to the maintainer as text for `decisions/adoption.yaml`; until it is set, the check skips with its named reason.

## Q-4 · May the orchestrator write the anchor line?

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-05 (chat): the orchestrator writes the commit_identity_anchor line in decisions/adoption.yaml on the decision branch; the merge stays the maintainer's."
answered_by: maintainer
status: answered
context: |
  Topic: the anchor of the commit-identity check.
  Intention: the blocking check examines real commits.
  Today: decisions/adoption.yaml held no commit_identity_anchor, so the history test and its CI guard skipped (review rows L1-2, L1-11, L1-21).
  Repository change: one line in decisions/adoption.yaml, the merge base of this branch with main (4fd4ad61d, 2026-12-04).
  Architecture change: none.

In the context of a blocking identity check without an anchor, facing a choice between the orchestrator writing the line and the maintainer writing it before the merge, we decided that the orchestrator writes it on the branch, to let phase 6 measure the check against real history, accepting that the merge confirms the anchor — 2026-12-05

## Q-5 · Which models does a runner checkpoint name?

asked: 2026-12-06
answer: "A — maintainer answered on 2026-12-06 (chat): the checkpoint names every model that ran an attempt on the checkpoint's tree, whether its edit survives or not; a trailer too many breaks no rule, one too few does."
answered_by: maintainer
status: answered
context: |
  Topic: the Assisted-by trailers of the runner's checkpoint commits (criterion 13).
  Intention: every model whose edit survives is named.
  Today: attribution by diff marks swung between phase-6 rounds: round 2 found a model named whose edit was overwritten, round 3 a failed model unnamed whose deletion survives.
  Repository change: scripts/stage2.py (_edit_marks, checkpoint_contributors) and its tests.
  Architecture change: none.

In the context of runner checkpoints whose diff-mark attribution swung between too many and too few models, facing a choice between naming every model that ran an attempt and keeping exact attribution, we decided that every model that ran an attempt on the checkpoint's tree is named, to keep a surviving edit from going unnamed, accepting that a trailer may name a model whose edit is gone — 2026-12-06
