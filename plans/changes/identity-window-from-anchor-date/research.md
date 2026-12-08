---
title: "Research — identity-window-from-anchor-date"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vxe6
owner: Data Architect
provenance: human-written
tags: [research]
---

# identity window from anchor date — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-vxe6)

> Found 2026-12-08 in night run 2026-12-07-a: tests/test_repo_settings.py::in_scope_commits takes 'anchor..HEAD' (decisions/adoption.yaml commit_identity_anchor 4fd4ad61d, 2026-12-04). On a branch that diverged before the anchor, that span includes the branch's own older commits; runner commits before 2026-12-07 carry no assistant trailer, so every such branch that touched a decision path fails make verify (measured: feat/review-fewer-rounds, commit 07cf56c8a of 2026-11-10). Branches of stale-claims, isolated-attempts and others hold the same kind of commits. Today's workaround: squash the branch's difference to main into one commit with a trailer (coding-harness-3rtn, feat/review-fewer-rounds-2). Possible fix: limit the window to commits not reachable from the anchor's own history AND made after the anchor date, or to commits reachable from HEAD but not from the merge base with origin/main as of the anchor. This is an enforcer of the rule set (RB-P4): the fix is a decision pull request, the maintainer's.
