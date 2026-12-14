---
title: "Spec — implement-stop-report"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, stage-2]
class: bounded
appetite: 3
adr_files: []
---

# Spec — implement-stop-report

An implement attempt that stops without work makes its reason available and ends the run distinctly (bead coding-harness-b46l). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-09, research found that `implement` discards the model's answer, while repair saves a protected answer; no-work diagnostics therefore omit the model's reason (`research.md`, Runner exploration).
- The incidents recorded on 2026-12-07 through 2026-12-09 required manual investigation or another attempt because a stop report was not available (`research.md`, Topic and Pointer).

## Terms

**Complete stop report:** an answer with exactly the ordered labels `expected:`, `found:`, `relevant:` and `proposal:` at the start of their respective lines, spelled as shown. Each field runs until the next label; `proposal:` runs to the end of the answer. Each field has nonblank content, which may span lines.

## Acceptance criteria

1. When any implement call ends, the runner saves its full answer, or its partial answer on a failed call, as protected evidence in the worktree Git directory used for repair answers before post-call checks.
   *Refuted by:* a missing, truncated, unprotected or differently located answer, or a check preceding the save.
2. When evidence is saved for an implement attempt, its absolute path is printed to standard error before another attempt starts or the run ends.
   *Refuted by:* a missing, non-absolute or late path.
3. When a completed implement call returns a complete stop report and the runner measures no model work or cannot measure work, the findings quote the first four lines starting at `expected:` through the existing protected quote path.
   *Refuted by:* different lines, an unprotected secret, or a line not cut by the existing quote path's limit.
4. When a completed implement call returns a complete stop report and the runner measures no model work or cannot measure work, the run ends as stopped with exit code 4, subject to the terminal conditions in criterion 10.
   *Refuted by:* success, ordinary failure, refusal or exit code 3 for a finished review loop instead.
5. When an implement run ends as stopped, it starts no further model attempt and creates no acceptance checkpoint.
   *Refuted by:* another route starts or a checkpoint accepts the stopped attempt.
6. When an implement call fails, even if its partial output resembles a complete stop report, it remains a failed call rather than a stopped run.
   *Refuted by:* partial output produces the stopped outcome.
7. When a completed implement attempt has no work or work cannot be measured and its answer is not a complete stop report, the existing no-work failure and retry behavior applies.
   *Refuted by:* an incomplete or unrelated answer ends the run as stopped.
8. When a completed implement attempt leaves model work, a stop-report-shaped answer alone does not classify it as stopped.
   *Refuted by:* a report overrides the existing work and verification verdict.
9. If evidence cannot be protected or saved, the run fails without an acceptance checkpoint or a further model attempt.
   *Refuted by:* it claims a stop was recorded, accepts work, or retries after the evidence failure.
10. If an existing terminal safety refusal or inability to start verification occurs, that terminal outcome takes precedence over a stop report.
    *Refuted by:* a credential refusal or a failure to start verification returns the stopped outcome.
11. When an implement run ends as stopped, its findings block calls the attempt stopped and does not label it a failed post-run check or include the generic no-work diagnosis.
    *Refuted by:* the block calls the attempt failed or includes the generic no-work diagnosis.
12. When an implement run ends as stopped, the runner restores the run's baseline commit using its existing safe recovery rules while preserving runner records and saved evidence.
    *Refuted by:* edits from an earlier attempt remain, runner records disappear, or unsafe restoration proceeds.
13. When an implement run ends as stopped, standard error identifies the outcome with the prefix `stopped:`.
    *Refuted by:* a missing prefix or a `failed:` prefix.
14. When a later implement attempt stops after earlier attempts left edits, the runner saves those edits, including new files, under a ref in `refs/stage2/attempts/` before restoring the run baseline.
    *Refuted by:* an earlier tracked edit or new file is absent from the saved ref, or restoration happens before the save.
15. When earlier attempts' edits are saved for a stopped run, the stopped message on standard error names the ref and a command to restore selected files from it.
    *Refuted by:* the message omits the ref or a usable restoration command.
16. When earlier attempts' edits are saved for a stopped run, the stopped findings block names the ref and a command to restore selected files from it.
    *Refuted by:* the block omits the ref or a usable restoration command.
17. If earlier attempts' edits cannot be saved before a stopped run restores its baseline, the runner fails without restoring those edits away.
    *Refuted by:* the runner removes the unsaved edits or reports a completed stop.

18. When a completed implement attempt stops after its work could not be measured, the runner saves that attempt’s tree under a ref in `refs/stage2/attempts/` before restoring the run baseline.
    *Refuted by:* a work measurement raises alongside a complete stop report and the stopped attempt’s tracked edit or new file is absent from the saved ref, or restoration happens before the save.
19. When the stopped attempt’s unmeasured tree is saved, the stopped message on standard error names its ref and a command to restore selected files from it.
    *Refuted by:* the message omits the ref or a usable restoration command.
20. When the stopped attempt’s unmeasured tree is saved, the stopped findings block names its ref and a command to restore selected files from it.
    *Refuted by:* the block omits the ref or a usable restoration command.
21. If the stopped attempt’s unmeasured tree cannot be saved, the runner fails without restoring its unsaved edits away.
    *Refuted by:* the runner removes the unsaved edits or reports a completed stop.

## Non-goals

- Judging whether the model's reason is correct, resuming automatically, or changing the implement prompt.
- Changing repair outcomes or resolving the separate issue of a verified tree rejected as no work.

## Protected areas

The model registry, prompts and other maintainer-held paths are outside this change; no policy or model routing change is needed.

## Definition of Done

- `make verify` green; spec, plan, runner, tests and `docs/WORKFLOW.md` move together in the pull request.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes the stop-report bead `coding-harness-b46l`; its last commit carries `Closes-Bead: coding-harness-b46l`.
- Special runs: none.

## Open decisions

[DETAIL] Quote the first four physical lines from `expected:`: this keeps the findings brief and the complete protected answer remains available.

[DETAIL] Use exit code 4 and `stopped:` on standard error: 0, 1, 2 and 3 already have meanings in the runner.

[DETAIL] Print every saved absolute evidence path to standard error immediately: it remains visible across retries and does not mix with normal output.

[DETAIL] Restore the run's baseline using existing safety checks before reporting a stop; a refusal takes precedence if safe restoration is impossible. An unmeasured tree is not presumed clean. A failed snapshot must prevent destructive restoration so the earlier work is not lost (decisions.md Q-7).

[DETAIL] Keep existing terminal safety and verification-start failures ahead of a stop, because the runner cannot safely treat either as an ordinary model stop.

[DETAIL] Update `docs/WORKFLOW.md` to describe the distinct outcome so its existing no-work description remains accurate.

[DETAIL] The implementation appetite is three hours including repairs; it is a reversible stop limit for this bounded change.

[DETAIL] S-11: Reading A. "Exactly" fixes the spelling and the order of the four labels at line starts (decisions.md Q-2). Text may come before the first `expected:` line, and `proposal:` runs to the end of the answer, later label lines included; the report begins at the first `expected:` line that the other three labels follow in order. An opening sentence and a structural-choice block after the stop both leave the report complete, because the change exists to end such a run as stopped, not to spend the retry on it.

[DETAIL] S-12: Reading A. Only the measured line (`no work done: the attempt left no model work …`) is the generic diagnosis that a stopped block drops. The unmeasured line with its measurement error stays in the stopped block: decisions.md Q-5 accepted a tree that is not proven clean, so the record must say that the work was not measured.

[DETAIL] S-14: Reading A. The runner records a stopped run keeps in the tree are the entries of `findings.md` alone. `plan.md` goes back to the baseline commit with every other path, its time entries included, so the next `implement` starts without hand work (decisions.md Q-7); when a ref is saved, the ref holds that `plan.md`.

[DETAIL] S-16: Earlier attempts left edits when the tree differs from the run's baseline commit in any path other than `findings.md` and the runner's own time entries in `plan.md`. A rejected attempt that changed no other file leaves no edit, so no ref is saved and none is named. When that difference cannot be measured, the ref is saved and named: nothing is lost on a doubt.

[DETAIL] S-17: Reading A. "The runner fails" in criteria 17 and 21 ends the run at once with the ordinary failure (exit 1, a `failed:` line that names the save error); no further model attempt starts, on either implement route, and the tree is left as the attempt left it. An attempt that reported a stop does not become a no-work attempt because its tree could not be saved.

[DETAIL] S-18: Reading B. The frontmatter `updated:` stamp the runner sets in `plan.md` before a retry is the runner's own bookkeeping, like its time entries: a difference from the baseline commit that consists of that stamp alone is no earlier edit, so no ref is saved and none is named.

[DETAIL] L1-7: A call that moved HEAD is a failed call whatever its answer says (criterion 6): a complete stop report beside a moved HEAD ends the run failed with exit 1, and the work is not measured for a stop. Criterion 4 applies only to a call the runner did not fail.

[DETAIL] L3-1: The moved-HEAD rule is one rule of the shared attempt loop, not of a route or a verb: a call that moved HEAD is a failed call on every route (Codex or Sonnet), on the completed-call path and on the failed-call path alike, for `implement` and for `repair`. No prompt of either verb lets a model commit, so this changes no outcome a correct call has; a repair's Sonnet route that commits ends failed like its Codex routes.
