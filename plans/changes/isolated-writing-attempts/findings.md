---
title: "Findings — isolated-writing-attempts"
category: findings
status: draft
implementation_status: none
date: 2026-11-24
created: 2026-11-24
last_reviewed: 2026-11-24
updated: 2026-12-02
supersedes: null
superseded_by: null
bead: coding-harness-s9r
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-24"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — isolated-writing-attempts

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1203 files, 5665 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0027-isolated-writing-attempts.md` +48 -0
> - `plans/changes/isolated-writing-attempts/design.md` +63 -0
> - `plans/changes/isolated-writing-attempts/plan.md` +68 -0
> - `plans/changes/isolated-writing-attempts/spec.md` +144 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0026-isolated-attempts.md`, `docs/adr/0027-isolated-writing-attempts.md`
> ```

Stage-2 call, 2026-11-24: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1208 files, 5665 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/isolated-writing-attempts/design.md` +1 -1
> - `plans/changes/isolated-writing-attempts/plan.md` +1 -1
> - `plans/changes/isolated-writing-attempts/spec.md` +3 -3
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0026-isolated-attempts.md`, `docs/adr/0027-isolated-writing-attempts.md`
> ```

Stage-2 call, 2026-11-24: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.4 · reason two Codex draft attempts failed · leak check clean over 1208 files, 5666 commits, 12 rules.

> Attempt 3 (glm) failed its call: claude call failed: exit 1 ([claude-code:unrecognized_model] {"model":"glm-5.4","query_source":"sdk"})
>
> the attempt is saved at refs/stage2/attempts/isolated-writing-attempts/draft-attempt-3-20261124T171121272561Z (4d1b4c992f9b); `git diff d0e0ed6cc8c2 refs/stage2/attempts/isolated-writing-attempts/draft-attempt-3-20261124T171121272561Z` shows it.
>
> The runner put back:
> - `docs/adr/0027-isolated-writing-attempts.md`
> - `plans/changes/isolated-writing-attempts/design.md`
> - `plans/changes/isolated-writing-attempts/plan.md`
> - `plans/changes/isolated-writing-attempts/spec.md`

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1203 files, 5674 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1207 files, 5681 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-24

Spec fingerprint: sha256:736f03a2e5598e2099b9e0e22055a3338b6e6d1584622cbc0010089401acebab

Spec review commit: acba01223a8a5cb459fa886824ad795fef8a11da

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-1 | [AMBIGUITY] | SPEC | base | spec.md criteria 11, 17, 19 | Criterion 17 refuses a start when the lane carries uncommitted or untracked changes, with no exception for the call that just failed, while criterion 19 has draft and implement run through the lifecycle with isolation disabled in PR 1 and criterion 11 demands their fall-through. Reading A: 17 governs isolated attempts only, so a non-isolated fall-through starts on the lane tree the failed call left dirty; then "starts from the saved state" is empty for those verbs (criterion 14 saves state for isolated attempts only) and the next route inherits the failed bytes. Reading B: 17 governs every attempt in the lifecycle, so the first failed draft or implement call in PR 1 refuses its own fall-through and criterion 11 cannot be met for draft and implement before PR 2. The spec settles neither. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-2 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 17 | "Tracked and untracked files" has two readings for the same words in both criteria. Reading A: untracked means the entries `git status --porcelain` reports, so `.venv`, `node_modules`, `tools/pi/node_modules` and test caches stay outside the check. Reading B: every path no commit tracks counts, ignored ones included; then nearly every lane refuses every attempt, and criterion 3 rejects an attempt in which Python merely wrote a `__pycache__` into the linked `.venv`. The two readings differ in whether the change works at all and in what a test must assert. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-3 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 16, 17, 18 | "Runner-owned records" is used by three criteria and enumerated nowhere; the file it names, `findings.md`, also carries reviewer rows, statuses, human notes and orchestrator edits. Reading A: whole files are exempt, so a model that rewrites the lane's findings prose is accepted, and criterion 3 cannot go red for that file. Reading B: only the runner's own blocks and marks are exempt, so the check needs a byte-level boundary between runner blocks and everything else in the same file, and criterion 16 requires the runner to write inside that boundary mid-run. Which files, and which spans of them, count is left to the implementer. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-4 | [AMBIGUITY] | SPEC | base | spec.md criteria 11, 13 | The two criteria overlap on one input. A model that deletes the `Makefile` or breaks an import in `scripts/stage2.py` makes verification unstartable: criterion 11 sends "its post-run checks are red" to the next route, criterion 13 stops the run on "an unstartable verification". Reading A: unstartable wins, one attempt ends the run. Reading B: unstartable is a red post-run check and the next route starts. The spec names both triggers and gives no precedence, so the count of model calls in a run depends on which is chosen. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |
| 2a-5 | [AMBIGUITY] | SPEC | base | spec.md criteria 9, 13 | Criterion 9 says the runner stops when "either restored checksum still differs" and names no basis for the comparison. Reading A: compare against the checksum taken before the attempt; a fresh `make venv` and `tools/pi/install.sh` do not reproduce a byte-identical environment (build ids, timestamps, resolved versions), so restoration is ineffective on the first rejection and every environment rejection stops the run, making the rebuild path a stop before a stop. Reading B: rebaseline the restored environment; then an ineffective restoration is never detected and criterion 13's "ineffective restoration" cannot go red. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-28 (2026-11-24) | — |
| 2a-6 | [AMBIGUITY] | SPEC | base | spec.md criteria 8, 9 | Criterion 8 does not say which object carries the read-only permissions. Reading A: set on the link inside the attempt worktree; a symlink's own mode is ignored on Linux and macOS, so ordinary writes through the link still succeed and the criterion's refutation always holds. Reading B: set on the lane's `.venv` and Pi themselves, which makes the shared lane environment non-writable for the duration; the spec then says nothing about who restores the write bit after a rejection, after an accepted attempt, or after a crashed runner, and a lane left read-only is one no later `make venv` or `make verify` can use. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-28 (2026-11-24) | — |
| 2a-7 | [AMBIGUITY] | SPEC | base | spec.md criteria 2, 3, 11, 13 | Criterion 3 ends with "rejects the attempt" and does not say what rejection does to the run, while criterion 13 lists the stopping causes and omits it. Reading A: a lane change ends the run as an internal failure, since the lane is no longer trusted for a pinned base. Reading B: it falls through like a model failure, with the next route in a new worktree from the saved state. Two builds follow, and a test written against one reading fails against the other. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |
| 2a-8 | [AMBIGUITY] | SPEC | base | spec.md criteria 6, 7, 21 | The spec fixes where the worktree lives (criterion 4) but never where the invocation record, the process-id lock and the saved-state index are written, and criterion 5's "record keys scanned" names a term the spec does not define. Reading A: they sit in the state directory beside the worktrees, outside the repository and outside every lane. Reading B: they sit inside each attempt worktree or in the lane's git directory. The two differ for worktree discovery, for whether those records make the lane dirty under criteria 3 and 17, and for what a foreign harness can find after the worktree is removed by criterion 14. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-30 (2026-11-24) | — |
| 2a-9 | [AMBIGUITY] | SPEC | base | spec.md criteria 1, 6, 9, 19 | "Isolation disabled" is defined only by contrast and the criteria do not say what the lifecycle still does in that mode. Reading A: only the worktree is skipped; checksums, the invocation record, the lock and the lane check still run, so PR 1's draft and implement keep their damage detection. Reading B: the whole isolation is off, and PR 1's draft and implement only route their call through the module, keeping the lane writes and the manual clean-up the change exists to end. The damage exposure of the first pull request depends on the reading. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-31 (2026-11-24) | — |
| 2a-10 | [AMBIGUITY] | SPEC | base | spec.md criterion 20, Non-goals, Definition of Done | "The later rollout" is claimed and disclaimed at once. Reading A: criterion 20 and the DoD's later-rollout evidence ship in this change, and the Non-goals move only the evidence gate that decides PR 2, so the evidence named in the DoD has no criterion here to judge it. Reading B: PR 2 is itself one of the follow-up changes, criterion 20 describes code this change does not contain and can never go red in it, and the DoD asks for evidence in a pull request this change does not produce. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-31 (2026-11-24) | — |
| 2a-11 | MAJOR | SPEC | base | spec.md criterion 18 | Criterion 18 cannot go red as written. It is satisfied by either of two commits joined by "or", and the second, the orchestrator's records commit, happens outside the runner and outside any test the change can write; a run that leaves the records uncommitted in the lane satisfies neither commit yet is indistinguishable from one whose orchestrator will commit them later. No input and no state refutes it without a defined observable (for example the record present in the tree of the next landing commit), so it states an intention rather than a criterion. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-12 | [AMBIGUITY] | SPEC | base | spec.md criterion 22 (with decisions Q-5, Q-8) | "The doctrine" is not named down to sentences, and the decisions disagree about which they are: Q-5 amends the `docs/WORKFLOW.md` section 3 sentence, Q-8 the section 4 sentences "The runner is the only way" and "a failed call stops". Reading A: only section 4 changes, and the section 3 sentence that "a failed model process stops instead of silently changing route" stands unchanged, so the doctrine still contradicts criterion 11 while a document test on section 4 is green. Reading B: both sections change. The spec names files only, and the DoD repeats the file list. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-32 (2026-11-24) | — |

Stage-2 call, 2026-11-24: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1207 files, 5688 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash (Opus re-check of the fallback review, same round), 2026-11-24

Spec fingerprint: sha256:736f03a2e5598e2099b9e0e22055a3338b6e6d1584622cbc0010089401acebab

Spec review commit: 914fe2be657aaa77ae09d609d72d182246399f4e

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-13 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 17 | "Tracked and untracked files" is undefined at the boundary that decides whether the change works at all. Reading A: untracked means what `git status --porcelain` lists, so ignored paths stay outside the check — and `.venv/` is gitignored in this repository (`.gitignore:30`), as is `tools/pi/node_modules/`. Reading B: every path no commit tracks counts, ignored ones included; then criterion 17 refuses any lane that carries a `.venv` (no attempt ever starts) and criterion 3 rejects an attempt in which Python merely wrote a `__pycache__` through the linked environment. The two readings differ in whether any attempt can run and in what a test asserts. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-14 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 16, 17, 18 | "Runner-owned records" drives four criteria and is enumerated nowhere; the file the criteria point at, `findings.md`, also carries reviewer rows, status cells, human notes and orchestrator edits. Reading A: whole files are exempt, so a model that rewrites the lane's findings prose or `plan.md` is accepted and criterion 3 can never go red for those files. Reading B: only the runner's own blocks, audit lines and marks are exempt, so the check needs a byte-level boundary inside one file and criterion 16 has the runner writing into that boundary mid-run. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-15 | [AMBIGUITY] | SPEC | base | spec.md criteria 9, 13 | Criterion 9 stops the run when "either restored checksum still differs" and names no basis for the comparison. Reading A: compare against the checksum taken before the attempt; a fresh `make venv` plus `tools/pi/install.sh` does not reproduce a byte-identical tree, so every environment rejection stops the run and criterion 11's "clean baseline after an environment checksum rejection" is unreachable. Reading B: rebaseline after the rebuild; then criterion 13's "ineffective restoration" can never go red. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-28 (2026-11-24) | — |
| 2a-16 | [AMBIGUITY] | SPEC | base | spec.md criteria 8, 9 | Criterion 8 says "file permissions make its linked lane environment and Pi read-only" and never names the object that carries the mode. Reading A: the mode goes on the link inside the attempt worktree; a symlink's own mode is ignored on Linux and macOS, so ordinary writes through the link still succeed and the criterion's refutation holds by construction. Reading B: the mode goes on the lane's `.venv` and Pi themselves; then criterion 9's rebuild and reinstall need the write bit back, no criterion says who restores it after an accepted attempt, a rejection or a killed runner, and a lane left read-only fails the next `make verify`. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-28 (2026-11-24) | — |
| 2a-17 | [AMBIGUITY] | SPEC | base | spec.md criteria 11, 13 | One input satisfies both triggers and the criteria give no precedence: a model that deletes the `Makefile` or breaks an import in `scripts/stage2.py` makes verification unstartable, which criterion 11 calls "its post-run checks are red" (next route starts) and criterion 13 calls "an unstartable verification" (whole run stops). Reading A: unstartable wins, one model call ends the run. Reading B: unstartable is a red post-run check and the next route starts. The number of model calls in a night follows from the choice, and a test written for one reading fails for the other. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |
| 2a-18 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 13, 15 | Criterion 3 ends in "rejects the attempt" and criterion 13's stop list omits a lane change, so what a lane-change rejection does to the run is open. Reading A: it stops the run, since the lane is no longer a trusted pinned base. Reading B: it falls through like a model failure, the next route starting from the saved state in a new worktree. Criterion 15 stops explicitly for a moved lane, which reads as evidence for A and as a contrast that leaves B open for criterion 3. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |
| 2a-19 | [AMBIGUITY] | SPEC | base | spec.md criteria 1, 19 | "Isolation disabled" is defined only by contrast, and no criterion says what the lifecycle still does in that mode — the mode PR 1 ships draft and implement in. Reading A: only the worktree is skipped, while checksums, the invocation record, the lock and the lane check still run, so PR 1's draft and implement keep the damage detection. Reading B: the whole isolation is off and PR 1 only routes the call through the module, keeping the lane writes and the hand clean-up the change exists to end. Criterion 1's refutation ("starts its model outside that lifecycle") is judged differently under the two. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-31 (2026-11-24) | — |
| 2a-20 | [AMBIGUITY] | SPEC | base | spec.md criterion 20, Non-goals, Definition of Done | The later rollout is claimed and disclaimed at once. Reading A: PR 2 is in this change, so criterion 20 can go red here; then the DoD's "later rollout evidence" is judged by no criterion, and the gate that authorises it was moved out by Q-25 into a follow-up bead that has not landed. Reading B: PR 2 is a follow-up too, so criterion 20 describes code this change does not contain and can never go red in it, while the DoD still asks for evidence in a pull request this change does not produce. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-31 (2026-11-24) | — |
| 2a-21 | [AMBIGUITY] | SPEC | base | spec.md criterion 22, Definition of Done (with docs/WORKFLOW.md §4, docs/adr/0017-codex-repairs-taken-findings.md) | "The doctrine" is not named down to files and sentences, and the rule lives in at least three places: `docs/WORKFLOW.md` §4's repair section ("a failed call stops the run without a fallback", line 2110), ADR 0017 decision 2 ("A model call failure stops", line 85), and the AGENTS.md Stage-2 paragraph that cites ADR 0017. Reading A: only `docs/WORKFLOW.md` changes; ADR 0017 decision 2 then still requires the stop criterion 11 forbids, while a document test over WORKFLOW.md is green. Reading B: WORKFLOW.md and ADR 0017 both change, the latter through the new ADR's partial supersession. decisions Q-5 and Q-8 name different sections (§3 and §4); both sentences sit in §4 of the current file. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-32 (2026-11-24) | — |
| 2a-22 | [AMBIGUITY] | SPEC | base | spec.md criteria 5, 6, 14, 21 | The invocation record, the process-id lock and the saved-state index get a schema (criterion 21) but no place and no lifetime, and criterion 5's "record keys scanned" names a term the spec never defines. Reading A: they sit in the state directory beside the worktrees, outside the repository and outside every lane. Reading B: they sit inside each attempt worktree or in the lane's git directory; criterion 14's worktree removal then destroys the lock and the saved-state index that prune and the next route read, and their presence decides whether the lane reads dirty under criteria 3 and 17. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-30 (2026-11-24) | — |
| 2a-23 | MAJOR | SPEC | base | spec.md criterion 18 | Criterion 18 cannot go red as written. It is satisfied by either of two commits joined by "or"; the second, the orchestrator's records commit, happens outside the runner and outside any test this change can write, and a run that leaves the records uncommitted in the lane satisfies neither while being indistinguishable from one whose orchestrator will commit them later. No input and no state refutes it without a defined observable (for example the record present in the tree of the next landing commit). | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-24 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 15, 16 | Criterion 3 requires the lane's files unchanged when an isolated attempt ends, criterion 15 lands the accepted checkpoint on the lane HEAD — which changes the lane's tracked files — and criterion 16 writes lane records immediately after a failed attempt. Nothing fixes the order of the lane check against the landing commit or against those record writes. Reading A: the check runs before landing and covers only the model's damage. Reading B: it runs at the end of the whole lifecycle, exempting the landed checkpoint and the records as runner-owned; criterion 3's red case then includes a landing that carried more than the attempt's tree. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1207 files, 5694 commits, 12 rules.
## Phase 2a — Opus 5.5 (Opus re-check of the fallback review, same round), 2026-11-24

Spec fingerprint: sha256:736f03a2e5598e2099b9e0e22055a3338b6e6d1584622cbc0010089401acebab

Spec review commit: 26b5e7bee4275c6b1aa1b4ee9fdae37349da2acc

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-25 | [AMBIGUITY] | SPEC | base | spec.md criteria 2, 11, 15 | Criterion 2 pins a fall-through worktree "at the saved failed state", and criterion 15 lands "its checkpoint … on the unchanged lane HEAD". Reading A: the saved state is a commit on top of the lane HEAD and becomes the next worktree's detached HEAD. Every comparison the runner makes against HEAD would then see only the new attempt's delta: the cheap-check selection of tests "new or differ from HEAD", the work measurement and the moved-HEAD check. Landing would either fast-forward the lane through the failed attempt's commit or have to squash. Reading B: the next worktree is detached at the lane HEAD with the saved tree applied as uncommitted changes. Comparisons then cover all the accumulated work, and the checkpoint is one commit whose parent is the lane HEAD. The two readings give different lane histories and different test selections, and the Refuted-by lines of 2 and 15 accept both. | Opus | in spec — decided by the maintainer, decisions.md Q-29 (2026-11-24) | — |
| 2a-26 | [AMBIGUITY] | SPEC | base | spec.md criteria 2, 11 | Terms does not define "the clean baseline after a checksum rejection". Reading A: it is the lane HEAD the run's first attempt was pinned to, so a checksum rejection of route three also throws away the saved work of routes one and two. Reading B: it is the rejected attempt's own pinned commit, which is the previous failed attempt's saved state, so only the rejected attempt's work is dropped. A test that rejects the second of three routes for a changed checksum passes under one reading and fails under the other. | Opus | in spec — decided by the maintainer, decisions.md Q-29 (2026-11-24) | — |
| 2a-27 | [AMBIGUITY] | SPEC | base | spec.md criteria 9, 11, 19 | Today a failed draft call "is put back and moves along the same chain", and a failed implement call restores the baseline commit and exits 1 (docs/WORKFLOW.md, the draft and routing sections). Criterion 11 binds every writing model process and criterion 9 every "attempt", yet in PR 1 draft and implement run with isolation disabled. Reading A: in PR 1, non-isolated draft and implement already keep the failed tree for the next route, checksum the lane's own .venv and Pi, and delete and rebuild them on a mismatch. Reading B: these rules apply only where isolation is enabled, and draft keeps its put-back until PR 2. PR 1 changes draft's and implement's behaviour under A and not under B. | Opus | in spec — decided by the maintainer, decisions.md Q-31 (2026-11-24) | — |
| 2a-28 | [AMBIGUITY] | SPEC | base | spec.md criterion 11 | Repair declares three rungs: Codex, then a fresh Codex "after a failed post-run check", then Sonnet 5.5 "after two failed ones". Implement declares GLM 5.3 Flash, with Haiku or Sonnet only by hand through --stage2-off (docs/WORKFLOW.md, the routing section). Reading A: "the next declared route" is the next rung of the existing chain. A Codex usage-limit failure then starts a second Codex call that hits the same limit, Sonnet stays gated on failed post-run checks it never gets, and implement has no next route, so criterion 11 never fires for it. Reading B: a failed call moves to the next rung on a different endpoint, the rung preconditions are rewritten, and implement gains the --stage2-off route automatically. Under A the Q-5 incident (Sonnet started by hand after the Codex usage limit) happens again. | Opus | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |
| 2a-29 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 17 | Q-20 lists findings.md, the plan.md time records and row marks as runner-owned. The spec does not say whether the exemption applies to whole files or only to content the runner wrote. Reading A: findings.md and plan.md are exempt as whole files. A model that reaches the lane through the linked environment's parent (Non-goals) could then rewrite plan.md's ledger or findings.md without detection, although the runner builds the next prompt from them (Q-2). Reading B: only the bytes the runner wrote are exempt, so the runner must keep the expected content of both files and compare against it. A is a path filter, B a content model, and only B detects the tampering. | Opus | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-30 | [AMBIGUITY] | SPEC | base | spec.md criteria 8, 9, 23 | Q-18 limits the missing-Pi refusal to "isolated attempts that link Pi", and criterion 23 says "needs linked tools", but the spec never says which isolated attempts link Pi. Reading A: every isolated attempt links both .venv and Pi, because verification needs Pi (about 110 tests fail without it, Q-3). A lane without Pi then refuses every isolated repair. Reading B: only attempts whose route or checks use Pi link it. A Codex or Sonnet repair then runs without Pi, skips the Pi checksum of 9 and the permission change of 8, and its verification goes red for an environment reason. The readings decide whether criterion 23 ever fires for repair in PR 1. | Opus | in spec — decided by the maintainer, decisions.md Q-28 (2026-11-24) | — |
| 2a-31 | [AMBIGUITY] | SPEC | base | spec.md Definition of Done, Non-goals, criterion 20 | Non-goals defer "the second-rollout evidence gate" to a follow-up change, while the Definition of Done asks for "later rollout evidence" in PR 2, and PR 2 closes the bead. Reading A: only the automated gate is deferred, so PR 2 still waits for Q-18's condition, checked by hand: one night with at least three isolated repair runs and no lane damage or failure caused by isolation. Reading B: PR 2 has no precondition in this change, and "evidence" is whatever runs happened. The spec also does not say what evidence PR 1 records, since no isolated run can exist before it merges. | Opus | in spec — decided by the maintainer, decisions.md Q-31 (2026-11-24) | — |
| 2a-32 | MAJOR | SPEC | base | spec.md criteria 3, 11, 13, 17 | Criterion 3 rejects an attempt that changed the lane, but no criterion says what happens next. It could fall through (criterion 11 names only model failures and red post-run checks), stop the run (13 names other causes) or restore the lane. Once the lane is dirty, criterion 17 refuses every further attempt unless the runner reverts the lane. A revert would also discard edits the runner cannot attribute to the model, such as an orchestrator edit made during a long attempt. Whoever builds this must decide whether the lane is restored, by what means, and whether the run continues. | Opus | in spec — decided by the maintainer, decisions.md Q-27 (2026-11-24) | — |
| 2a-33 | MAJOR | SPEC | base | spec.md criteria 3, 15 | Q-2 says "the lane and every file the runner reads its next prompt from" stay untouched, but criterion 3 checks only tracked and untracked files. Two parts of the lane fall outside that check: ignored files in the lane worktree, and the git directory every linked worktree shares with the lane (hooks, config, and refs such as the refs/stage2/attempts/<change>/ the next route builds on). For example, a hook written there runs when the runner makes its landing commit in the lane, and criterion 15 only covers the lane branch moving. The spec does not say whether these are checked, protected, or stated as a limit like the environment-parent access in Non-goals. | Opus | in spec — decided by the maintainer, decisions.md Q-33 (2026-11-24) | — |
| 2a-34 | MAJOR | SPEC | base | spec.md criteria 2, 15, 16, 17, 18 | The attempt worktree is pinned at the lane HEAD, while the lane may hold uncommitted runner records that criterion 17 permits, including the previous route's failed block, its switch reason (16) and row marks. Verification and held-path put-back run in the worktree (16), where findings.md and plan.md lack those records, and the spec does not say whether the runner copies them in first. At landing the problem runs the other way. The accepted tree's plan.md may carry model edits while the lane's plan.md carries uncommitted time lines (Q-20), and the landing commit must carry both (18). The spec does not say how the two versions are combined or which one wins. | Opus | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-35 | MAJOR | SPEC | base | spec.md criterion 14 | docs/WORKFLOW.md keeps every attempt's full answer as protected evidence "below the worktree's own git directory" (.git/worktrees/<name>/stage2/attempts/<change>/), and the next rung's prompt carries the earlier attempt's diagnostics. For an isolated attempt, that directory belongs to the attempt worktree: removing the worktree under criterion 14 deletes it, and the model can write to it during its run. The spec does not say where the evidence goes instead (the lane's git directory, the attempt ref, or elsewhere). A build that follows the existing rule loses every rejected answer when the worktree is removed. | Opus | in spec — decided by the maintainer, decisions.md Q-29 (2026-11-24) | — |
| 2a-36 | MINOR | SPEC | base | spec.md criteria 7, 8, 9 | Criterion 8 makes the lane's .venv and Pi read-only during an attempt, but no criterion says when write permission comes back. It could be after the attempt, before criterion 9's delete-and-rebuild (deleting a tree whose directories are read-only fails), or at prune after a runner crash. If it is never restored, a crashed run leaves the lane's environment read-only, and make venv, tools/pi/install.sh and the lane's own test runs fail later. | Opus | in spec — decided by the maintainer, decisions.md Q-28 (2026-11-24) | — |
| 2a-37 | MINOR | SPEC | base | spec.md criteria 7, 14 | Criterion 7 prunes the worktree of a dead runner's attempt, but criterion 14 saves state only "when an isolated attempt ends". The builder must decide whether prune first saves the crashed attempt's tree under the attempt refs or discards it. The builder must also decide how "dead" is established when an unrelated process has reused the recorded process id; with a pid-only check the refutation "a dead attempt remains" goes red. | Opus | in spec — decided by the maintainer, decisions.md Q-29 (2026-11-24) | — |
| 2a-38 | MINOR | SPEC | base | spec.md criteria 2, 11, 14 | The spec does not say what the saved state contains: tracked changes only, or also untracked files, ignored files, mode bits and symlinks the model created (Q-2 names symlinks). This matters for the environment links themselves. .gitignore lists `.venv/` and `tools/pi/node_modules/` with a trailing slash, which git matches only against directories, so a symlink at either path shows as untracked in the attempt worktree. Unless excluded, it would be captured into the saved state and carried into the next worktree or the landing commit. | Opus | in spec — decided by the maintainer, decisions.md Q-29 (2026-11-24) | — |
| 2a-39 | MINOR | SPEC | base | spec.md criteria 6, 21 | Criterion 21 requires schema-validated JSON for "attempt records" and "the saved-state index", but the spec defines neither. It does not say what an attempt record holds beyond criterion 6's identifier and lock, what the index maps (route to ref, attempt to base), where it lives (state directory, lane or git directory), or who reads it. Until the builder invents a schema, there is nothing for "a malformed state record" to be malformed against. | Opus | in spec — decided by the maintainer, decisions.md Q-30 (2026-11-24) | — |
| 2a-40 | MINOR | SPEC | base | spec.md criterion 18 | Because "or the orchestrator's records commit" is an alternative, no runner behaviour can refute criterion 18. A runner whose landing commits never include the lane's pending records still passes as long as the orchestrator commits them later, and a test of the runner cannot observe that commit. The criterion does not state which records the landing commit itself must carry. | Opus | in spec — decided by the maintainer, decisions.md Q-26 (2026-11-24) | — |
| 2a-41 | MINOR | SPEC | base | spec.md criterion 22 | The refutation checks only that the doctrine no longer makes every failed writing call stop and still forbids fallback after a leak refusal. Three passages contradict criterion 11's rule that the next route builds on the saved state, and all three would pass criterion 22 unchanged: ADR 0016 decision 4 ("A failed call puts the worktree back and moves on"), docs/WORKFLOW.md's draft sentence ("a failed call is put back") and its implement paragraph ("restores the worktree to the baseline commit … and exits 1"). Q-8's new ADR supersedes only ADR 0017 decision 2. | Opus | in spec — decided by the maintainer, decisions.md Q-32 (2026-11-24) | — |
| 2a-42 | MINOR | SPEC | base | spec.md criterion 4 | The refutation names only the lane and a harness-specific directory. An attempt created under $TMPDIR, the location of the superseded Q-4 that is still in decisions.md, or at any other path outside the XDG directory violates the criterion without matching its Refuted-by line. | Opus | in spec — decided by the maintainer, decisions.md Q-30 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1207 files, 5699 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1207 files, 5700 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-24

Spec fingerprint: sha256:dc29a36d762c62ec8349c8b6a6f3021e96529491a46925484fbcdc0bb9409395

Spec review commit: 837f2127c08576fdfc0ff32124318f09d75fd3e8

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-43 | [AMBIGUITY] | SPEC | base | spec.md criteria 2, 15, 16, 18 | After a checksum rejection, criterion 2 says the next input is "the rejected attempt's own pinned starting state". But criterion 16 writes the rejected attempt's block straight away, and criterion 18 commits it in a records commit before the next attempt. So the lane HEAD has always moved past the rejected attempt's pinned commit. Reading A: the next attempt is detached at that old pinned commit, with the saved state the rejected attempt had applied. That commit is now an intermediate commit, which criterion 2's refutation forbids, and criterion 15 would then see a moved lane at landing and stop. Reading B: the next attempt is detached at the current lane HEAD, with only the saved state the rejected attempt had applied. The two readings give different bases and different landing outcomes. | Opus | in spec — decided by the maintainer, decisions.md Q-34 (2026-11-24) | — |
| 2a-44 | [AMBIGUITY] | SPEC | base | spec.md criteria 2, 7, 11, 14 | "Any saved failed tree is applied" does not say which saved trees count. Reading A: only the saved state of the previous failed attempt in the same runner invocation, so every new run starts from the clean lane HEAD. Reading B: any failed state saved under the change's attempt refs, including trees from earlier invocations and the dead trees prune saves under criterion 7. Under B a new repair or implement run picks up a previous run's failed work. When several trees are saved, the spec also does not say whether all are applied in order or only the latest. | Opus | in spec — decided by the maintainer, decisions.md Q-34 (2026-11-24) | — |
| 2a-45 | MAJOR | SPEC | base | spec.md criteria 2, 11, 14, 18 | The spec does not say how a saved tree is applied "as uncommitted changes" once the lane HEAD has moved since it was saved; the records commit of criterion 18 always comes in between. It also does not say what happens when that application conflicts. Conflicts are ordinary here: draft writes plan.md, and implement's model and its verification edit plan.md, while the runner writes time lines and blocks into the same whole files between attempts. Checking out the whole saved tree would silently undo the records commit's findings.md and plan.md lines inside the attempt and then land that reversal. Applying a diff or a three-way merge can conflict, and the builder is left to decide whether that counts as a model failure (fall through), an internal failure (criterion 13 stop) or something else. | Opus | in spec — decided by the maintainer, decisions.md Q-34 (2026-11-24) | — |
| 2a-46 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 17, 19 | Criterion 19 keeps "lane checks" for non-isolated draft and implement, but criterion 3's after-attempt comparison is stated for isolated attempts only. Reading A: only criterion 17's pre-attempt cleanliness check runs in non-isolated mode. Reading B: criterion 3's comparison runs as well. A non-isolated model writes in the lane itself, so under B every draft or implement attempt that changes a file outside findings.md and plan.md stops the whole run and is not reverted. Under A non-isolated verbs keep working; under B every productive call stops. | Opus | in spec — decided by the maintainer, decisions.md Q-35 (2026-11-24) | — |
| 2a-47 | MAJOR | SPEC | base | spec.md criteria 2, 8, 17, 19, 25; Open decisions | For non-isolated attempts the spec does not say three things. First, how a failed attempt's tree is saved and then removed from the lane so that criterion 17's check passes before the saved state is reapplied; the first Open decision assumes this happens. Second, what removal covers: tracked, untracked or ignored files. Third, how the lane is put back to the rejected attempt's pinned starting state after a checksum rejection. It also leaves open whether criterion 8's read-only protection applies: criterion 8 protects only isolated attempts, criterion 19's list of retained operations names checksums but not protection, and criterion 25 restores permissions after any attempt. | Opus | in spec — decided by the maintainer, decisions.md Q-35 (2026-11-24) | — |
| 2a-48 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 15, 16, 18, 27 | It is open where the accepted attempt's records go. Reading A: they are written into the lane after landing; criterion 3 places both landing and records after the check, and decisions Q-20 says after landing. Then every successful run ends with uncommitted records, which criterion 27 names: the Status marks, the time line and the audit line written during the attempt. The checkpoint carries none of them, unlike today's repair checkpoint. Reading B: criterion 27's "landing commit" carries them. The runner then writes them before the checkpoint commit, so that commit's tree is the attempt's tree plus the lane-side records, and criterion 27 only fires after failed runs. The builds differ, and so does the lane's state after a green run. | Opus | in spec — decided by the maintainer, decisions.md Q-36 (2026-11-24) | — |
| 2a-49 | MAJOR | SPEC | base | spec.md criteria 7, 14, 28 | Criterion 28 stops the run when this change's attempt refs differ from their pre-attempt values. But criterion 14 has the runner itself save the ending attempt's state under those same refs, and criterion 7 has any other runner start save dead attempts' trees there too. The spec neither orders the save after the comparison nor exempts refs the runner wrote. A build that saves first stops after every isolated attempt, and a concurrent runner start that saves a dead attempt of the same change stops a live run. | Opus | in spec — decided by the maintainer, decisions.md Q-37 (2026-11-24) | — |
| 2a-50 | MAJOR | SPEC | base | spec.md criteria 7, 8, 21, 25 | Criteria 7 and 25 restore "the original write permissions", including at the next start after a crash. But the record schema of criterion 21 holds neither the original modes nor the paths of the real environment directories. The spec also does not say whether protection covers every entry under .venv and Pi or only the top directories. Criterion 8's "an ordinary write" fails only with the first, because a read-only directory does not protect the files in it. Nor does it say whether a second invocation may start an attempt on a lane whose environment a live attempt holds read-only. If it may, that invocation records read-only as the original, and criterion 25 then leaves the environment read-only. | Opus | in spec — decided by the maintainer, decisions.md Q-38 (2026-11-24) | — |
| 2a-51 | MAJOR | SPEC | base | spec.md criteria 4, 7, 14, 21 | The layout below the attempts directory and the attempt ref names are unspecified, and that directory is per user, not per repository. Criterion 7 prunes "a dead attempt" at every runner start without saying whether that includes attempts of other repositories or clones sharing the directory, or under whose refs such a tree is saved. The record of criterion 21 carries no repository or lane identity. Attempt refs are keyed by change only, while two worktrees of one repository may hold the same change, so their saved states, indexes and criterion 28 fingerprints would collide. | Opus | in spec — decided by the maintainer, decisions.md Q-39 (2026-11-24) | — |
| 2a-52 | MAJOR | SPEC | base | spec.md criteria 2, 3, 6, 7, 11, 21, 28; Non-goals | The attempt records, locks and saved-state index (criterion 21) and the loop records sit in the state directory beside the attempt worktree, and a model inside the worktree can write to them. The index decides the next attempt's starting state (criteria 2, 11) and the lock decides what prune removes (criterion 7). Yet neither criterion 3 nor criterion 28 covers them, and the Non-goals do not name them as an accepted limit. The builder must decide whether they are checked after an attempt. Criterion 21 says only that malformed JSON is not accepted; it does not say whether a malformed or changed lock or index stops the run, makes the attempt count as unlocked, or is only reported. | Opus | in spec — decided by the maintainer, decisions.md Q-40 (2026-11-24) | — |
| 2a-53 | [AMBIGUITY] | SPEC | base | spec.md criteria 11, 13 | An unstartable check can be read either way. Reading A: criterion 13's "unstartable verification" (missing Makefile, broken runner import) is any check that cannot start, including one the model broke in its own attempt worktree. Then a model that deletes its Makefile or breaks a scripts/ import in its own worktree stops the whole run without fallback. Reading B: only a failure of the runner's own setup stops the run. A check that cannot start because of the attempt's tree is a red post-run check under criterion 11 and falls through, as today's doctrine treats a red, unstartable or over-bound cheap-check command. The same question applies to "no work done" and answer-check rejections, which criterion 11 does not list. | Opus | in spec — decided by the maintainer, decisions.md Q-41 (2026-11-24) | — |
| 2a-54 | [AMBIGUITY] | SPEC | base | spec.md criteria 9, 11, 24 | The spec states neither implement's route chain nor repair's rewritten preconditions. Reading A: Sonnet 5.5 is implement's last rung after any failure, red checks included, and repair's Sonnet rung opens after any two failed Codex attempts. Reading B: Sonnet is reached only after a time or usage limit, under the different-endpoint rule. Failed checks then stay on GLM Flash and end in exit 1, and repair keeps "only after two failed post-run checks" for other failures, so after two Codex exit failures Sonnet is not eligible. The spec also does not state the number of GLM Flash attempts, or which route follows a checksum rejection (not listed in criterion 11): the next declared route or the same route again. Criterion 11's "remaining eligible route" cannot be tested until this is fixed. | Opus | in spec — decided by the maintainer, decisions.md Q-41 (2026-11-24) | — |
| 2a-55 | MAJOR | SPEC | base | spec.md criteria 11, 24 | The spec does not say how a failed writing call is recognised as a usage limit rather than an ordinary exit, for Codex, Claude Code or Pi. This classification decides between a retry on the same endpoint (repair's second Codex rung, draft's second Codex attempt) and the endpoint switch of criterion 24. The builder has to invent the detection rule, and whether criterion 24 passes or fails depends on that invented rule. | Opus | in spec — decided by the maintainer, decisions.md Q-41 (2026-11-24) | — |
| 2a-56 | [AMBIGUITY] | SPEC | base | spec.md criteria 10, 25 | "Recovery" is not defined. Reading A: the existing recovery preflight that restores findings.md and the lifecycle fields; docs/WORKFLOW.md already says it never reads through a linked parent, so today's code already meets criterion 10. Reading B: every runner operation on the attempt worktree after the attempt: state saving, worktree removal, prune, permission restoration and the rebuild of criterion 9. Under B all of these must reach the real directories by a recorded path, never through the link. No refuting test can be written until the set is fixed, and criterion 25's "before recovery or return" depends on the same word. | Opus | in spec — decided by the maintainer, decisions.md Q-42 (2026-11-24) | — |
| 2a-57 | MINOR | SPEC | base | spec.md criterion 20; Definition of Done | The night check is evidence a human gathers, but the spec does not say where or in what form the second pull request records it: findings.md, the PR body or a decisions entry. It also does not say whether "three isolated repair runs" means three runner invocations or three isolated attempts. Without that, the refutation "proceeds without that evidence" has nothing to check against. | Opus | in spec — decided by the maintainer, decisions.md Q-43 (2026-11-24) | — |
| 2a-58 | MINOR | SPEC | base | spec.md criteria 8, 23 | "Pinned Pi is missing" does not say whether an installed Pi of a different version than the pinned one counts as missing. One build refuses only when Pi is absent; the other also refuses an outdated Pi before the model call. | Opus | in spec — decided by the maintainer, decisions.md Q-42 (2026-11-24) | — |
| 2a-59 | MINOR | SPEC | base | spec.md criterion 22; Definition of Done | AGENTS.md says a worktree lives under .claude/worktrees/<name>, branched from origin/main, and docs/WORKFLOW.md's worktree section says the same. Attempt worktrees detached under the state directory contradict both. Decisions Q-11 requires an explicit harness-neutral exception in both documents, but no criterion requires it, and criterion 22 covers only the failure doctrine. | Opus | in spec — decided by the maintainer, decisions.md Q-43 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1207 files, 5714 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1207 files, 5717 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-24

Spec fingerprint: sha256:ce3ad915ad797bf1f1ddcfc88d46d7cab62cadbf1d912666ae1a178409ee8200

Spec review commit: c8a2d0a5f58e36c86d97155fc47869f63684b7ed

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-60 | [AMBIGUITY] | SPEC | base | criteria 3, 15, 17, 30; Terms | findings.md and plan.md are called runner-owned whole files, but the model writes plan.md too: draft writes the plan, and implement and repair rewrite Criterion-ledger entries (prompts/04-implement.md). Meanwhile the runner writes its audit line, time entries and records into the lane's copies (criteria 16, 30). Criterion 15 lands one commit, and the spec does not say whose copy of these files it carries. Reading A, runner-owned means the lane's copies land whole: the attempt's plan.md edits are dropped, so isolated repair loses its ledger entries in PR 1 and isolated draft cannot land its plan in PR 2. Reading B, the attempt's tree lands with the runner's records merged into it: the files are then not runner-owned whole, and the spec gives neither the merge rule nor what a conflict does (fall through, stop or reject). | Opus | in spec — decided by the maintainer, decisions.md Q-44 (2026-11-25) | — |
| 2a-61 | MAJOR | SPEC | base | criteria 2, 16, 18, 19 | Missing: how a non-isolated fall-through treats findings.md and plan.md. These are tracked files the runner writes during and after the attempt (audit line, failed block, switch reason, time entry). Criterion 19 saves all tracked changes and restores all of the pinned tracked state; criterion 2 merges the saved state three-way. If the block is written after the restore and committed by criterion 18, the saved copy (carrying the audit line) and the records commit both append to the end of findings.md. The merge then conflicts, and criterion 13 stops the run on an ordinary fall-through. If the block is written before the save, the restore erases it and the merge brings it back uncommitted, so the next attempt starts with pending records, against criterion 18. The builder must invent whether the runner-owned files are left out of the save, the restore or the merge, and the order of record writes against save and restore. | Opus | in spec — decided by the maintainer, decisions.md Q-44 (2026-11-25) | — |
| 2a-62 | [AMBIGUITY] | SPEC | base | criteria 14, 28, 29 | 'Stops before saving the ending state or landing on a difference' (28), and 29's stop with a changed lock counted as unlocked and not removed, both meet 14: every ending isolated attempt's worktree is removed and its state saved. Reading A: on a 28 or 29 difference, nothing is saved and the worktree stays for inspection. That refutes 14, and under 29 the attempt then counts as unlocked, so prune reports it at every start and never removes it. Reading B: 28 only places the comparison before the save; the runner still saves through git (update-ref runs a reference-transaction hook the model may have planted), removes the worktree and then stops. The two readings give different builds and opposite tests. | Opus | in spec — decided by the maintainer, decisions.md Q-45 (2026-11-25) | — |
| 2a-63 | MAJOR | SPEC | base | criteria 7, 10, 21, 29 | Prune at a runner start acts on what a dead invocation's record says: its worktree path, its real environment paths and its ref key. These are state-directory files the model can write. Criterion 29's in-memory comparison exists only while the owning runner lives, and criterion 10 tells recovery to follow the recorded paths. Missing: what prune checks before it removes a recorded worktree, recursively adds write bits on recorded environment paths, or saves under a recorded key, and what it does with a record that fails the check. A record rewritten before the runner dies (the model can kill its parent) would point the removal at the lane or any other registered worktree, and the chmod at any directory. | Opus | in spec — decided by the maintainer, decisions.md Q-46 (2026-11-25) | — |
| 2a-64 | MAJOR | SPEC | base | criteria 7, 17, 19 | In PR 1, draft and implement keep invocation records and locks without a worktree, so a crash mid-attempt leaves model work uncommitted in the lane itself. Criterion 7 says prune 'saves a dead attempt's tree … before pruning', but does not say what that means when the tree is a lane. Option A: prune saves the lane's state under the dead invocation's refs and restores the lane to its pinned base. Then a start in any lane of the repository resets another lane, including edits made there since the crash. Option B: prune handles only attempt worktrees and drops or reports the record. Then criterion 17 refuses the dirty lane until it is cleaned by hand. The spec picks neither, and the tests differ. | Opus | in spec — decided by the maintainer, decisions.md Q-46 (2026-11-25) | — |
| 2a-65 | MINOR | SPEC | base | criteria 7, 8, 21 | After a crash, the next start restores write bits (7), but criterion 21's record holds no pre-attempt environment checksum. A package or Pi version the dead attempt changed is therefore taken as the next attempt's 'before' value, and criterion 8's 'a change to the recorded versions is missed' happens silently on the crash path. The spec also does not say whether the lock tracks the runner's process or the model's. A model process that outlives a killed runner keeps running while prune saves and removes its worktree and makes the environment writable again. | Opus | in spec — decided by the maintainer, decisions.md Q-47 (2026-11-25) | — |
| 2a-66 | MINOR | SPEC | base | criteria 8, 25 | 'Every entry recursively' does not say whether symlinks inside the real environment directories are followed. .venv/bin/python links to the base interpreter outside the lane (Homebrew or /usr/bin). Following links, protection and write-bit reversal chmod that foreign interpreter: on macOS it is left with a changed mode; on a root-owned target the chmod fails with EPERM, a setup failure that stops the run. Not following leaves link targets untouched. Tests built on either choice diverge. | Opus | in spec — decided by the maintainer, decisions.md Q-47 (2026-11-25) | — |
| 2a-67 | MINOR | SPEC | base | criteria 4, 7, 28 | '<repository-id>' and '<lane-digest>' have no stated derivation, yet 'only its own repository's attempts' (7) and the ref keys (28) depend on them. An id from the common git directory makes every lane of one clone the same repository: a start in lane A prunes lane B's dead attempts, and a second clone is foreign. An id from the origin URL or root commit joins two clones, so one clone prunes the other's attempts. An id from the lane's top-level directory never prunes another lane's dead attempts. | Opus | in spec — decided by the maintainer, decisions.md Q-47 (2026-11-25) | — |
| 2a-68 | MINOR | SPEC | base | criteria 13, 19 | Both Refuted-by lines state requirements as refuting conditions. In 13, 'the saved state remains inspectable' stands among the refutations, so read literally a kept ref refutes the criterion, against Q-34. In 19, everything after the first semicolon ('non-isolated verbs perform only the pre-attempt lane check … without removing ignored files') is correct behaviour listed as a refutation. The refuting states those requirements need are never given: the ref deleted after a merge conflict; a post-attempt lane comparison or read-only protection running without isolation; the pinned state not restored before the next attempt; an ignored file removed. | Opus | in spec — decided by the maintainer, decisions.md Q-47 (2026-11-25) | — |
| 2a-69 | [AMBIGUITY] | SPEC | base | criteria 19, 22 | Criterion 22 is refuted by a draft or implement passage that 'still requires baseline restoration'. Criterion 19, however, requires non-isolated draft and implement in PR 1 to restore the pinned tracked state after every failure. Reading A: 'baseline restoration' means the old restore-and-stop. A WORKFLOW passage stating PR 1's save, restore and fall through then passes. Reading B: any restoration to the pinned commit counts. The same correct passage then turns criterion 22 red, and it can only pass by misdescribing PR 1. | Opus | in spec — decided by the maintainer, decisions.md Q-47 (2026-11-25) | — |

Stage-2 call, 2026-11-25: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1207 files, 5833 commits, 12 rules.

Stage-2 call, 2026-12-02: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1402 files, 6501 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/isolated-writing-attempts/plan.md` +34 -34
> - `scripts/stage2.py` +48 -10
> - `scripts/stage2_attempts.py` +1588 -0
> - `scripts/stage2_research_store.py` +9 -0
> - `tests/test_stage2_attempts.py` +1324 -0
> - `tests/test_stage2_research_store.py` +11 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2_attempts.py`, `scripts/stage2_research_store.py`, `tests/test_stage2_attempts.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> 326 |           parts = field[closing + 2 :].split()
> 327 |           return f"{pid}@{parts[19]}" if len(parts) > 19 else None
> 328 |       done = subprocess.run(
>     |  ____________^
> 329 | |         ["ps", "-o", "lstart=", "-p", str(pid)],
> 330 | |         stdout=subprocess.PIPE,
> 331 | |         stderr=subprocess.PIPE,
> 332 | |         check=False,
> 333 | |     )
>     | |_____^ UP022
> 334 |       return done.stdout.decode("utf-8", "replace").strip() or None
>     |
>     = help: Replace with `capture_output` keyword argument
>
> scripts/stage2_attempts.py:522:9: UP022 Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
>     |
> 520 |       grant_owner_write(pi)
> 521 |       for command in (["make", "venv"], ["bash", "tools/pi/install.sh"]):
> 522 | /         subprocess.run(
> 523 | |             command,
> 524 | |             cwd=str(lane),
> 525 | |             stdout=subprocess.PIPE,
> 526 | |             stderr=subprocess.PIPE,
> 527 | |             check=False,
> 528 | |         )
>     | |_________^ UP022
> 529 |       now = environment_checksum(venv, pi)
> 530 |       if now != expected:
>     |
>     = help: Replace with `capture_output` keyword argument
>
> scripts/stage2_attempts.py:853:9: SIM102 Use a single `if` statement instead of nested `if` statements
>     |
> 851 |           if kill_process_group(int(record["model_pgid"]), record["model_start"]):
> 852 |               reports.append(f"{base_dir}: the surviving model process group {record['model_pgid']} was ended")
> 853 | /         if record["checksum"] and real_venv is not None and real_pi is not None:
> 854 | |             if environment_checksum(real_venv, real_pi) != record["checksum"]:
>     | |______________________________________________________________________________^ SIM102
> 855 |                   recover_environment(lane, real_venv, real_pi, record["checksum"])
> 856 |                   reports.append(f"{base_dir}: the lane environment was recovered to the recorded checksum")
>     |
>     = help: Combine `if` statements using `and`
>
> scripts/stage2_attempts.py:996:75: ARG001 Unused function argument: `change`
>     |
> 996 | def land(lane: Path, pinned: str, worktree: Path, records: list[Path], *, change: str, message: str) -> str:
>     |                                                                           ^^^^^^ ARG001
> 997 |     """Land an accepted isolated attempt as exactly one commit on the unchanged lane HEAD.
>     |
>
> tests/test_stage2_attempts.py:582:16: ARG001 Unused function argument: `ctx`
>     |
> 580 |     checksum = stage2_attempts.environment_checksum(lane / ".venv", lane / "tools" / "pi")
> 581 |
> 582 |     def mutate(ctx: Ctx, _base: str, _number: int) -> None:
>     |                ^^^ ARG001
> 583 |         venv = lane / ".venv"
> 584 |         stage2_attempts.grant_owner_write(venv)
>     |
>
> tests/test_stage2_attempts.py:1080:86: ARG005 Unused lambda argument: `message`
>      |
> 1078 |     """Criterion 27: the last output line fails to name an uncommitted record."""
> 1079 |     lane = make_repo(tmp_path)
> 1080 |     monkeypatch.setattr(stage2_attempts, "commit_records", lambda _target, _records, message="": None)
>      |                                                                                      ^^^^^^^ ARG005
> 1081 |     append_line(lane / "findings.md", "- unwritten record\n")
> 1082 |     append_line(lane / "plan.md", "2026-12-02 10:00-10:05, 5 s — implement · measured by the runner\n")
>      |
>
> tests/test_stage2_attempts.py:1316:23: ARG001 Unused function argument: `tmp_path`
>      |
> 1316 | def test_criterion_37(tmp_path: Path) -> None:
>      |                       ^^^^^^^^ ARG001
> 1317 |     """Criterion 37: recovery starts while the identified model process group survives."""
> 1318 |     proc = subprocess.Popen(["sleep", "30"], start_new_session=True)
>      |
>
> Found 10 errors.
> No fixes available (4 hidden fixes can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-12-02: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1404 files, 6507 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/isolated-writing-attempts/plan.md` +34 -34
> - `scripts/stage2_attempts.py` +20 -28
> - `tests/test_stage2_attempts.py` +10 -17
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2_attempts.py:231:5: PTH105 `os.replace()` should be replaced by `Path.replace()`
>     |
> 229 |     temporary = path.with_name(path.name + ".tmp")
> 230 |     temporary.write_text(json.dumps(data, sort_keys=True, indent=1) + "\n", encoding="utf-8")
> 231 |     os.replace(temporary, path)
>     |     ^^^^^^^^^^ PTH105
>     |
>
> Found 1 error.
> ```

Stage-2 call, 2026-12-02: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1404 files, 6496 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/isolated-writing-attempts/plan.md` +34 -34
> - `scripts/stage2_attempts.py` +1 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>         pinned_holder: list[str] = []
>     
>         def failing(ctx: Ctx, base: str, _number: int) -> None:
>             worktree = Path(ctx.root)
>             pinned_holder.append(base)
>             append_line(worktree / "findings.md", "- attempt wrote findings\n")
>             append_line(worktree / "plan.md", "2026-12-02 10:00-10:01, 1 s — implement · measured by the runner\n")
>             (worktree / "marker.txt").write_text("carried\n", encoding="utf-8")
>             raise Boom("first failed")
>     
>         def second(ctx: Ctx, _base: str, _number: int) -> None:
>             assert "marker.txt" in git_out(Path(ctx.root), "status", "--porcelain")
>             assert git_out(lane, "status", "--porcelain") == ""
>     
>         fake = FakeRunner([failing, second])
> >       run_lifecycle(lane, fake, ("a", "b"))
>
> tests/test_stage2_attempts.py:1228: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> tests/test_stage2_attempts.py:244: in run_lifecycle
>     stage2_attempts.run_attempts(
> scripts/stage2_attempts.py:1282: in run_attempts
>     final_record = _run_isolated(
> scripts/stage2_attempts.py:1540: in _run_isolated
>     save_state(worktree, pinned, ref, records, link_rels)
> scripts/stage2_attempts.py:617: in save_state
>     _git(lane, "add", "-A", "--", ".", *skip, env=env)
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> root = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4791/popen-gw5/test_criterion_330/state/coding-harness/attempts/ce90ac3344ee5d89/c7ffdaed1c322a58/20261202T203359-4d8823c4/wt-1')
> env = {'GIT_INDEX_FILE': '/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/stage2-attempt-save-cfn6xp7h/index'}
> stdin = None
> args = ('add', '-A', '--', '.', ':(exclude)findings.md', ':(exclude)plan.md', ...)
> process_env = {'GIT_AUTHOR_EMAIL': 'stage2@localhost', 'GIT_AUTHOR_NAME': 'stage2 runner', 'GIT_COMMITTER_EMAIL': 'stage2@localhost', 'GIT_COMMITTER_NAME': 'stage2 runner', ...}
>
>     def _git(root: Path, *args: str, env: dict | None = None, stdin: bytes | None = None) -> str:
>         """One git call in `root`; a failure is a runner-internal failure and stops the run."""
>         process_env = {**os.environ, **IDENTITY, **(env or {})}
>         done = subprocess.run(
>             ["git", *args],
>             cwd=str(root),
>             env=process_env,
>             input=stdin,
>             capture_output=True,
>             check=False,
>         )
>         if done.returncode != 0:
> >           raise AttemptStop(f"git {' '.join(args)} failed in {root}: {done.stderr.decode('utf-8', 'replace').strip()}")
> E           stage2_attempts.AttemptStop: git add -A -- . :(exclude)findings.md :(exclude)plan.md :(exclude).venv :(exclude)tools/pi/node_modules failed in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4791/popen-gw5/test_criterion_330/state/coding-harness/attempts/ce90ac3344ee5d89/c7ffdaed1c322a58/20261202T203359-4d8823c4/wt-1: The following paths are ignored by one of your .gitignore files:
> E           .venv
> E           hint: Use -f if you really want to add them.
> E           hint: Disable this message with "git config set advice.addIgnoredFile false"
>
> scripts/stage2_attempts.py:149: AttemptStop
> =========================== short test summary info ============================
> FAILED tests/test_stage2_attempts.py::test_criterion_1 - TypeError: argument ...
> FAILED tests/test_stage2_attempts.py::test_criterion_7 - AssertionError: asse...
> FAILED tests/test_stage2_attempts.py::test_criterion_11 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_6 - stage2_attempts.Atte...
> FAILED tests/test_stage2_attempts.py::test_criterion_2 - stage2_attempts.Atte...
> FAILED tests/test_stage2_attempts.py::test_criterion_4 - stage2_attempts.Atte...
> FAILED tests/test_stage2_attempts.py::test_criterion_9 - stage2_attempts.Atte...
> FAILED tests/test_stage2_attempts.py::test_criterion_8 - stage2_attempts.Atte...
> FAILED tests/test_stage2_attempts.py::test_criterion_23 - Failed: DID NOT RAI...
> FAILED tests/test_stage2_attempts.py::test_criterion_19 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_15 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_16 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_17 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_35 - AssertionError: Pos...
> FAILED tests/test_stage2_attempts.py::test_criterion_18 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_26 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_36 - AssertionError: ass...
> FAILED tests/test_stage2_attempts.py::test_criterion_24 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_25 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_30 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_34 - assert False
> FAILED tests/test_stage2_attempts.py::test_criterion_29 - AssertionError: Reg...
> FAILED tests/test_stage2_attempts.py::test_criterion_28 - stage2_attempts.Att...
> FAILED tests/test_stage2_attempts.py::test_criterion_33 - stage2_attempts.Att...
> 24 failed, 11 passed in 8.35s
> ```
