---
title: "Research — lane-sync"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-xq5p
class: feature
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-11", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# lane sync — Research

## Topic (bead coding-harness-xq5p)

> Maintainer, 2026-12-10 ~00:00Z Berlin+1 (relayed by the watch session, answer S3: 'Runner-Befehl als Bead, P1 (Empfohlen)'): the runner merges main into a lane itself and gives the conflicts to a model as a repair job, so the orchestrator no longer merges by hand. Changes the runner: starts after the stage2.py module split (bead coding-harness-vg9). Until then the orchestrator merges by hand, only once every slot is busy. Evidence of the cost: night run 2026-12-10-a, hand merges of rerecheck-released-marks, runner-call-time-limits, implement-stop-report and model-registry-routes after PR #540.

> Corrections and later answers (bead notes, 2026-12-11): the answer above was relayed about 23:55Z on 2026-12-10 (UTC, measured by the night session). The maintainer later moved this change before the split ('Ja, vor dem Verschieben von Code (Empfohlen)': the only new `scripts/stage2.py` change before the split, kept small, as a command of its own) and asked for it tonight up to the pull request ('Heute bis zum PR (Empfohlen)'); the pull request waits for him.

## Questions for phase 1

1. Which runner rules does such a command touch? Two are known from night run 2026-12-10-a: `repair` acts only on taken finding rows, and `review` requires a fresh green full `make verify` of the head (`require_fresh_full_verification` in `scripts/stage2.py`). A merge command that gives conflicts to a model as a repair job must either repair on a red or conflicted tree or create finding rows without a review. State, with source paths, which ADRs, which `docs/WORKFLOW.md` rules and which runner checks such a command would have to change, and whether it can work without changing any of them (the class `bounded` holds only if it can).
2. How does the runner start a model on a tree today (implement, repair), what does it require of the tree before the call, and what does it record afterwards?
3. Which hand merges of night run 2026-12-10-a show the conflict kinds the command must handle (both sides append tests at one place; a moved function; a renamed variable; a maintainer-written file such as `AGENTS.md`)?


Stage-2 call, 2026-12-11: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1582 files, 7589 commits, 12 rules.

4. Class raised from `bounded` to `feature` on 2026-12-11 (agreed between the night and the watch session): the Haiku exploration below found that a model-repaired merge touches `AGENTS.md` house rule 9, the repair rule (ADR 0017, `docs/WORKFLOW.md` §4) and the phase-6 gate. Can the whole change live in `scripts/pr_sync.py` (`merge-main`) as a declared parameter of that existing path, without changing `scripts/stage2.py`? If not, what is the smallest `scripts/stage2.py` change?
5. Give two or three options, each with what it changes, for this rule question the maintainer will decide: may the runner, after a merge with main, let a model repair a red or conflicted tree without a finding row from a review? Affected: house rule 9, ADR 0017, `docs/WORKFLOW.md` §4.

## Runner exploration — 2026-12-11

I ran the read-only research for lane-sync. I could not run `prepare-explore` or `explore`: my tools are Read, Grep and Glob only, and the runner and orchestrator run the `stage2.py` commands. Nothing in the repository was edited. The text below is ready to append to `plans/changes/lane-sync/research.md`.

## What exists today

**An existing supported merge command.** `scripts/pr_sync.py merge-main` (`merge_main`, around line 908) already merges the fetched `origin/main` into the current branch and regenerates `plans/INDEX.md`. It refuses a detached HEAD, `main` itself, an in-progress merge or rebase, and a dirty checkout, and it never pushes. On a conflict outside the index it prints the conflicting paths, leaves the branch unchanged and returns 1 (the `except Conflict` branch, around line 938). `docs/WORKFLOW.md` §3, "Pull requests stay mergeable" (around lines 991–1005), documents it as "the supported local merge" for hand merges. The hand merges in the question are therefore the case this command stops at. A new runner command would be a second route next to this one, which `AGENTS.md` house rule 9 forbids unless the variant is a declared parameter of the existing path. Whether it can be one is an open design question.

**The runner's repair verb.** `repair` takes only taken rows of the loop record (`scripts/stage2.py`, `repair` and `_repair_files`, around lines 12001 and 13253; `docs/WORKFLOW.md` §4, the runner-verb list, "every taken finding of the loop record"). Its writable scope is the change folder, `tests/`, and the Where grants of the taken rows (`_repair_files`, around line 13253). An attempt outside that scope is refused (around line 11852).

**The phase-6 verification boundary.** `require_fresh_full_verification` (`scripts/stage2.py`, line 5988) requires a clean tree at HEAD, a fresh green full `make verify`, and an unchanged head across the check. A repair's targeted check does not stand for it. After a merge commit the head changes, so a full check is needed again before review.

**Attempt rules for implement and repair.** An attempt must change at least one Git-visible thing, or it is rejected as `no work done` (`docs/WORKFLOW.md` §4, around line 1175). If the model process fails, the runner restores the worktree to the baseline commit (around line 1171). The runner records each attempt's audit line in `findings.md` (around line 1198). The `.venv` digest is taken before each model run (`scripts/stage2.py`, around line 8347). The checkpoint refuses a dirty worktree (around line 11944).

**ADRs.** `docs/adr/0017-codex-repairs-taken-findings.md`, `0021-review-swarms-until-clean.md` and `0030-focused-review-with-a-shadow-period.md` exist. I did not read their text, so I make no claim about what they say.

**Earlier decomposition.** Several `scripts/stage2_*.py` modules exist (`stage2_research_*`, `stage2_review_*`, `stage2_go`, `stage2_runs`, `stage2_swarm`, among others). Bead `coding-harness-vg9` (the stage2 split, steps M1–M5) is described in the 2026-12-09 handovers as parked. I did not verify how much of it has landed.

## Where it lives

Command: `scripts/pr_sync.py` (`merge_main`). Runner: `scripts/stage2.py`. Rules: `docs/WORKFLOW.md` §3 ("Pull requests stay mergeable") and §4 (the findings process, attempt rules, the verb list). Evidence: `docs/journal/handover/2026-12-10-night-end-claude-run-2026-12-09-a.md` (the "Open work and blockers" table and "Working state").

## Answers to the three questions

**Q1, which rules a merge command touches.** Facts only:
- The conflict path of `merge_main` already exists and refuses. A model-repaired conflict would be a new route next to it (house rule 9).
- A conflict is not a finding row. Giving it to `repair` needs a taken row, which means a finding without a review. `repair` acts only on taken rows.
- `review` requires a fresh full `make verify` on a clean tree at HEAD (`require_fresh_full_verification`). A merge commit made by a repair must therefore pass a full check before phase 6.
- The `no work done` rule and the baseline restore apply to a merge-repair attempt too.

Whether this can be done without changing any of these, and so whether the class `bounded` holds, I could not settle from reading. I did not find a pre-call refusal for a dirty or conflicted tree in the repair path. That may be a gap in my reading and is not a confirmed absence.

**Q2, how the runner starts a model on a tree today.** Implement and repair run in the worktree with a baseline commit recorded. A `.venv` digest is taken first. The writable scope is fixed by the verb. Afterwards the runner checks the work, runs the cheap checks and the full check, writes an audit line, and checkpoints. Details are in "What exists today" above. What I did not read: the full pre-call precondition list of the implement and repair entry points.

**Q3, the hand merges of night run 2026-12-10-a.** Not found in the repository. There is no handover for that run; the newest one covers run 2026-12-09-a. Searches for `rerecheck-released-marks`, `runner-call-time-limits` and `implement-stop-report` found only the research note and the handovers. The evidence I did find, from the 2026-12-10 handover:
- `model-registry-routes`: an aborted `main` merge with real conflicts in `scripts/stage2.py` — the `spec_review` route walk against main's Flash spec round, and the `run_attempts` route walk against `caller_claude_profile`.
- `review-fewer-rounds`: a hand merge resolution in `scripts/stage2.py` and `AGENTS.md`, a maintainer-written file.

Not found: evidence for "both sides append tests at one place", "a moved function" or "a renamed variable" as conflict kinds.

## What is unclear

- Whether the night run's hand merges match the two kinds above, or others.
- Whether `require_fresh_full_verification` and the repair scope allow a merge commit without a new review round.
- Whether the change class is `bounded` or `architectural`.

## Files a change would have to touch (if the change proceeds)

- `scripts/pr_sync.py`: `merge_main` and its conflict branch.
- `scripts/stage2.py`: the repair verb, `_repair_files`, `require_fresh_full_verification` (only if it needs changing).
- `docs/WORKFLOW.md` §3 and §4.
- `tests/test_pr_sync.py` and `tests/test_stage2.py`.

## Header gap

`research.md` has no `neighbours:` header and no class declaration. The runner refuses the swarm without both. Candidate neighbours I found but did not verify as specs: `docs/WORKFLOW.md` §3 and §4, and `plans/changes/lane-sync/` itself. The runner must add the declarations before `prepare-explore` can run.
