---
title: "Decisions — identity-window-from-anchor-date"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-vxe6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-08", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# identity window from anchor date — Decisions

Phase 1a for `identity-window-from-anchor-date` (bead `coding-harness-vxe6`). The maintainer answered in the conversation on 2026-12-08, in German.

## Q-1 · How the commit identity check stops reading a branch's commits from before its anchor

asked: 2026-12-08
answer: "Ich will die Ursachen beheben — maintainer answered on 2026-12-08 (chat), after asking 'Ist das eine nachhaltige Lösung?' and the orchestrator's answer that it is, on the condition that the author date is read."
answered_by: maintainer
status: answered
context: |
  Topic: the window of `tests/test_repo_settings.py::in_scope_commits` (rule RB-P4, the commit identity check).
  Intention: the check reads the commits made since the rule was adopted, on every branch, and no lane needs a one-commit branch to pass it.
  Today: the window is `anchor..HEAD` (anchor `4fd4ad61d`, 2026-12-04, in `decisions/adoption.yaml`). On a branch that forked before the anchor, that span holds the branch's own older commits; runner commits before 2026-12-07 carry no assistant trailer, so `make verify` is red there once main is merged in. Measured on 2026-12-08: feat/review-fewer-rounds (commit 07cf56c8a of 2026-11-10), feat/advance-verb (5a717d08d of 2026-11-24), feat/model-registry-admission (four draft commits of 2026-12-03 to 2026-12-07). Offered: fix the window as a small change of its own (the orchestrator's recommendation); or build a one-commit branch for each affected lane.
  Repository change: a commit in `anchor..HEAD` is in scope only when its author date lies on or after the anchor's recorded `date`. The author date is read, not the committer date, because a rebase gives an old commit a new committer date. `scripts/adoption.py` reads and validates the `date` key it ignores today; a record whose date is missing or unreadable is a fault with a named reason, never a silent whole window. Every commit authored on or after the anchor date is checked as before. The anchor line in `decisions/adoption.yaml` does not change.
  Architecture change: none. The window stays set in one place; its second key becomes binding.

In the context of a window that reads older commits on long-lived branches, facing a choice between repairing each branch and repairing the window, we decided to bound the window by the anchor's date as well, to fix the cause for every lane, accepting that an author date can be set by hand — the check guards against oversight, not against intent. — 2026-12-08

- **[DETAIL] D-1:** the day is compared in UTC: a commit is in scope when its author time, in UTC, falls on or after 00:00 UTC of the anchor's date.
- **[DETAIL] D-2:** the pull request is a decision pull request if it touches a `human-decided` path (the RB-P4 row or its history entry in `docs/governance/regelwerk.md`, should the wording need the date); the enforcer's test file itself is not held.
- **[DETAIL] D-3:** `plans/changes/commit-identity/spec.md` is an archived record of the earlier change and is not rewritten; this change's spec states the new window.

## Spec review round 1 — settled by the orchestrator (2026-12-08)

Four rows (S-1 to S-4). Measured for S-1 on 2026-12-08 with `git log origin/main..<branch> --no-merges --author=stage2-runner`: runner commits without an assistant trailer lie on feat/advance-verb (six of 2026-11-24, two of 2026-12-04, three of 2026-12-08), on feat/model-registry-admission (one each of 2026-12-03 and 2026-12-05, two of 2026-12-07) and none on feat/review-fewer-rounds-2. Only those that touch a decision path are in the check's scope. The commits after the anchor date come from lanes whose own copy of the runner is older than the trailer fix: a lane runs the runner of its checkout until main is merged in.

- **[DETAIL] S-1 (MAJOR, settled here and in the plan):** the date boundary removes commits authored before the anchor date and nothing else. A runner commit authored on or after 2026-12-04 that touches a decision path and carries no trailer stays in scope and stays a finding: it violates the rule as adopted. The spec says so, and it says that a lane still red for such a commit is the expected result, not a refutation. Of the measured lanes the change clears feat/advance-verb (its in-scope commit is of 2026-11-24) and the 2026-12-03 commit of feat/model-registry-admission; that lane's commits of 2026-12-05 and 2026-12-07 stay in scope, and the maintainer approved a one-commit branch for it on 2026-12-08. Q-1's intention "no lane needs a one-commit branch" is narrowed to: no lane needs one for commits made before the rule was adopted.
- **[DETAIL] S-2 (MAJOR, settled here and in the plan):** reading B. The recorded `date` is valid only when it is an unquoted YAML date and equals the UTC day of the anchor commit's committer date (2026-12-04 for `4fd4ad61d`, committed 2026-12-04T20:29:24Z). A missing, malformed or differing date is a fault with a named reason in the live enforcer and in `ci_anchor_findings`; it never yields an empty window. `anchor_window_size` counts the same dated window the enforcer reads.
- **[DETAIL] S-3:** reading B. The rule set gains a new §7 entry with a raised `version:` that states the date boundary; entry 11.0.0 stays as written (append-only). This makes the pull request a decision pull request; `docs/governance/regelwerk.md` is a held path and the orchestrator enters the edit as a plan step of its own.
- **[DETAIL] S-4:** an anchor record without a `date`, the plain-string form included, becomes a named fault: "the anchor names no date; add `date: <the anchor commit's committer day, UTC>`". The `lakeswitch-ai:` line of the new §7 entry tells a receiving repository to add the date to its anchor before it takes the update.

## Spec review round 2 — settled by the orchestrator (2026-12-08)

Two rows.

- **[DETAIL] S-5:** the order is: read the record, check that `date` is present and well-formed, apply the existing skips, then compare. A missing or malformed `date` is a named fault in every clone, because it needs no history. The comparison of `date` with the anchor commit's committer day (UTC) needs the commit: it runs after the skips, so a shallow clone and an anchor outside HEAD still skip, as the non-goals say. Criterion 4's refutation "passes or skips" is narrowed to a history that holds the anchor commit.
- **[DETAIL] S-6:** reading A. The §7 entry is MAJOR, 13.0.0: the RB-P4 row promises less than before, and entry 11.0.0 classed the earlier narrowing of that row the same way.

## Loop round 2 — corrections by the orchestrator (2026-12-09)

- **L2-1:** the rule set moves in this pull request: `docs/governance/regelwerk.md` carries entry 13.0.0, `version: 13.0.0` and the RB-P4 wording with the date boundary (held path, entered by the orchestrator as plan step 4; the pull request is a decision pull request).
- **L2-2 (correction of S-1 above, which stays as written):** S-1 says the change clears feat/advance-verb. That was not measured for the lane's runner commits of 2026-12-04 and 2026-12-08, which lie on or after the boundary (measured again 2026-12-09: three of 2026-12-08, two of 2026-12-04, six of 2026-11-24, none with a trailer). Whether one of the five later commits touches a decision path is not measured here. If one does, feat/advance-verb stays red after this change and needs a one-commit branch like feat/model-registry-admission; that is checked when the lane is unparked. Q-1's context sentence "runner commits before 2026-12-07 carry no assistant trailer" describes main's runner; a lane runs the runner of its checkout until main is merged in.
