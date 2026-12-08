---
title: "Decisions — identity-window-from-anchor-date"
class: bounded
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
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
