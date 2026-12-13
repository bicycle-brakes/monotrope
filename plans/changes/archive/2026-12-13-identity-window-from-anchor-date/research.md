---
title: "Research — identity-window-from-anchor-date"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-vxe6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-08", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# identity window from anchor date — Research

## Topic (bead coding-harness-vxe6)

> Found 2026-12-08 in night run 2026-12-07-a: tests/test_repo_settings.py::in_scope_commits takes 'anchor..HEAD' (decisions/adoption.yaml commit_identity_anchor 4fd4ad61d, 2026-12-04). On a branch that diverged before the anchor, that span includes the branch's own older commits; runner commits before 2026-12-07 carry no assistant trailer, so every such branch that touched a decision path fails make verify (measured: feat/review-fewer-rounds, commit 07cf56c8a of 2026-11-10). Branches of stale-claims, isolated-attempts and others hold the same kind of commits. Today's workaround: squash the branch's difference to main into one commit with a trailer (coding-harness-3rtn, feat/review-fewer-rounds-2). Possible fix: limit the window to commits not reachable from the anchor's own history AND made after the anchor date, or to commits reachable from HEAD but not from the merge base with origin/main as of the anchor. This is an enforcer of the rule set (RB-P4): the fix is a decision pull request, the maintainer's.

Stage-2 call, 2026-12-08: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1485 files, 7058 commits, 12 rules.

## Runner exploration — 2026-12-08

## Research: identity window from anchor date (`coding-harness-vxe6`)

I read the files below with Read, Grep and Glob only. I did not run git, `make verify` or the `stage2.py` commands, and I did not read other branches. Every fact is from the file named. Claims about git semantics are my reading of the code, not measured results. Nothing was written to `research.md`.

### What exists today

**The window is `anchor..HEAD`.** `in_scope_commits(root, anchor, prefixes)` in `tests/test_repo_settings.py` builds `span = f"{anchor}..HEAD"` and runs `git log --no-merges` over it. It keeps commits whose touched paths fall under a human-decided prefix, and counts the records against `git rev-list --no-merges --count` on the same span. The function's docstring says "after the anchor, no merges, touching a decision path (answers 1-3)". Under standard git semantics `anchor..HEAD` lists commits reachable from HEAD and not from the anchor. A branch that forked before the anchor therefore includes its own older commits in the window, because they are not ancestors of the anchor. This matches the mechanism described in the topic. I have not run it on a real branch.

**The anchor record carries a `date`, and no code reads it.** `decisions/adoption.yaml` line 13 holds `commit_identity_anchor: {commit: 4fd4ad61d3a06fe205f5688c0bd8f16c84b38aa6, date: 2026-12-04}`. In `scripts/adoption.py`, `_anchor_record` (around lines 105–133) reads only `commit` and returns `AnchorRecord(commit, declared, reason)`, which has no date field. `commit_identity_anchor` (around lines 235–273) has a docstring that names the `{commit, date}` mapping as read, but its code does not use `date`. I found no reader of `date` in `scripts/adoption.py` or `tests/test_repo_settings.py`. The only other `date:` use in that test file is a fixture at line 2247, which writes `date: 2026-12-05`.

**Callers and checks that depend on the window:**
- `history_findings(root)` (`tests/test_repo_settings.py` around 2025–2048) gets the record through `adoption.commit_identity_anchor`, then calls `window_skips`, `in_scope_commits`, `commit_findings`. It returns a named skip for an empty window.
- `window_skips(root, anchor)` (around 1824–1842) returns a named reason for a shallow clone, an unresolvable anchor, or an anchor that is not an ancestor of HEAD.
- `ci_anchor_findings(root)` (around 2051–2078) requires this repository's own anchor to resolve. It reads the checked-out record only (`checkout_only=True`).
- The enforcer is `test_recent_commits_carry_a_real_identity_and_trailers` (`tests/test_repo_settings.py`, constant `ENFORCER_TEST` at line 1691). The rule text is RB-P4 in `docs/governance/regelwerk.md:160`, at level 4, and it is the row the enforcer checks.
- `attribution_findings` (around 1999–2017) demands an accepted trailer, `Co-Authored-By` or `Assisted-by`, on a commit that has the runner address as author or committer. Commits with an identity finding are skipped by this check.
- `allowed_emails` (line 1922) is the roster plus `RUNNER_EMAIL = "stage2-runner@invalid"` (line 1693).

**Where the anchor is read from.** `commit_identity_anchor` reads the checked-out `decisions/adoption.yaml`. If that record names no commit, it also reads `main` and `origin/main` (`_records_text_from_main`, `MAIN_REFS` in `scripts/adoption.py`). This is what lets an older branch take the anchor from `main`. The docstring says this follows "decisions.md#Q-2 reading A, S-19 reading B". That decision file is not read here.

### Where the rule and the decision come from

- The history of this window is in `plans/changes/commit-identity/`. Its `decisions.md` line 145 records the maintainer's answer of 2026-12-05 (chat): the orchestrator writes the `commit_identity_anchor` line on the decision branch, and the merge stays the maintainer's. `decisions.md` line 152 names the merge base as `4fd4ad61d`, dated 2026-12-04.
- Its `spec.md` criterion 1 reads "after the recorded anchor". Criterion 6 says a commit reachable from the anchor is not rejected. Criterion 8 says an anchor that is not an ancestor of HEAD skips with a named reason. Criterion 15 says the window is set in one place, `decisions/adoption.yaml`.
- The spec's `[DETAIL]` line (around `spec.md:91`) says "The fixed anchor excludes its own commit; this preserves a stable, non-sliding boundary." That choice is recorded as reversible.
- `plans/changes/commit-identity/findings.md` S-21 (MINOR) notes that RB-P4's first sentence covers all commits, while the check covers only decision paths. The row was narrowed on purpose, and `docs/governance/regelwerk.md:215–227` records the narrowing as a MAJOR change.
- The topic is marked as a decision pull request: the fix changes an enforcer of RB-P4, which is `human-decided`.

### What is unclear

1. **Whether the topic's examples hold.** The topic reports `feat/review-fewer-rounds` at commit `07cf56c8a` (2026-11-10) as measured. The other branches named there, stale-claims and isolated-attempts, are not confirmed. I did not read those branches, and the repository files do not list them.
2. **What "made after the anchor date" would mean.** `date:` is written in the record but read nowhere. Whether it is a valid input for a window, and how it relates to commit author or committer dates (which git reports separately), is open. Git's `--since` filters on the committer date, which is not the same as the author date.
3. **Whether reachability from the merge base would change the result.** The topic's second option is "commits reachable from HEAD but not from the merge base with origin/main as of the anchor". I have not computed what that set would contain for the affected branches, and the merge-base-at-anchor calculation is not present in the code.
4. **Whether the other fix options keep the enforcer's guarantee.** Criterion 1 and the RB-P4 row promise that new decision-path commits carry an identity and a trailer. The topic's "limit to commits not reachable from the anchor's history and made after the anchor date" would narrow the window. I have not checked whether an identity-less commit on a branch could then pass silently. That question is open.
5. **Which decision file defines S-19 and Q-2.** The reading labels are cited in code comments. `plans/changes/commit-identity/decisions.md` probably holds them, but I did not read it end to end.
6. **The bead notes.** The bead `coding-harness-vxe6` notes and the handover's "Needed from the maintainer" entry are not readable with these tools. The handover `docs/journal/handover/2026-12-08-afternoon-claude-run-2026-12-07-a.md:86` only lists the bead as parked with grouped questions.

### Files a change would have to touch

- `tests/test_repo_settings.py`: `in_scope_commits` (line 1927) and the span it builds, and `history_findings` (line 2025) if the window's input changes. The test fixtures from around line 2131 and line 2246 write the anchor and date, so they would need the same change.
- `scripts/adoption.py`: `_anchor_record` and `AnchorRecord` if the `date` key is to be read or validated. Both `commit_identity_anchor` and `_anchor_record` would be affected.
- `decisions/adoption.yaml`: the anchor line, if the window's start moves. The topic says the fix is a decision pull request, and the maintainer decides it. Editing this file is the act that the decision stands behind.
- `docs/governance/regelwerk.md`: the RB-P4 row (line 160) and its §7 entry, only if the enforcer's scope or wording changes. This file is `human-decided`.
- `plans/changes/commit-identity/spec.md`: criteria 1 and 6, if the window's definition is rewritten.
- `tests/test_this_repository_adoption.py`: the case that applies `ci_anchor_findings` to this repository's record, if the anchor moves.

### Tests and gates

- `make verify` runs the enforcer in the default gate list. The topic says it failed on the affected branches; that is the reported measurement, not one I reproduced.
- `tests/test_repo_settings.py` has the fixture helpers that build real temporary Git repositories for the faults. The spec calls them out, so a new window rule should be tested the same way.
