---
title: "Research — implement-stop-report"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-09", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# implement stop report — Research

## Topic (bead coding-harness-b46l)

> Measured twice on bead coding-harness-wq1m (2026-12-07 job 3c1296: 50 s and 32 s; 2026-12-08 job f624c4: 52 s and 29 s): Sonnet and then Codex ended an implement attempt without a change, and the runner recorded 'no work done: the attempt left no model work' plus the unwritten ledger tests. Nothing said why. A reproduction on 2026-12-08 that wrapped stage2.run_work_model and kept the answer showed that the model had stopped correctly and written a complete stop report (expected / found / relevant / proposal): the maintainer-held model-registry.yaml lacked entries the plan promised before the attempt, and the attempt may not edit a held file. implement calls run_work_model and discards the answer (scripts/stage2.py, the implement loop); a repair attempt does save its 'protected answer' under <git-dir>/stage2/attempts/. Cost: the top-priority lane stood for most of a day twice, and the orchestrator needed a throwaway worktree to read one answer. Wanted: an implement attempt that leaves no work keeps the model's answer (same place as repair), prints where, and quotes the stop report's first lines in findings.md; a stop report is told apart from a failed call. The captured answer of 2026-12-08 is saved in the run state directory of run 2026-12-07-a (wq1m-implement-stop-report-2026-12-08.md). Related: coding-harness-ytua (a verified tree refused as 'no work done').

## Pointer from the orchestrator (2026-12-09)

- Seen again on 2026-12-09, model-registry-routes (bead coding-harness-psfl): two implement runs in a row (Sonnet 5.5, then gpt-6.1-terra; jobs e51ad9 and 5c1c59) ended "no work done". What the models answered was not kept. By hand the orchestrator found the first time that a ledger entry of another change's plan was red, the second time that nothing was left to do — and then accepted the implementation by hand (commit cfeae4bc1).
- Where to read: the implement loop in `scripts/stage2.py` (the call of `run_work_model` and the "no work done" diagnosis) and the place where a repair attempt keeps its protected answer under `<git-dir>/stage2/attempts/`.
- Wanted (bead text): an implement attempt that leaves no work keeps the model's answer in the same place as a repair, prints where, and quotes the first lines of a stop report in `findings.md`; a stop report is told apart from a failed call. Raised to P1 by the maintainer on 2026-12-09.

Stage-2 call, 2026-12-09: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1505 files, 7228 commits, 12 rules.

## Runner exploration — 2026-12-09

Research for `implement-stop-report`, ready to append to `plans/changes/implement-stop-report/research.md`. I read only this worktree. I did not run any command, so no test was run and nothing was verified by execution.

## What exists today

**The implement route discards the model's answer.** `implement(root, change, stage2_off)` in `scripts/stage2.py` builds two routes (Sonnet on the Claude plan endpoint, then a fresh writable Codex session after a failed post-run check) and hands them to `run_attempts(...)`. It does not pass `retain_answer`, so the parameter keeps its default `False`. In `run_attempts`, the answer from `run_work_model` (Claude) or `run_codex` (Codex) is held in a local variable `answer`. Its only later use is `answer_check(answer)`, and for implement that check is `check` in `implement`, which ignores its argument and only compares `findings.md` with its snapshot. Nothing writes the answer to disk on the implement route.

**"No work done" is produced by the runner, not by the model.** In `run_attempts`, after the call, `attempt_has_work(root, before, worktree_tree(root), ctx.findings, ctx.plan, model_after=after, clearing=clearing)` decides whether the attempt left work. If it did not, the runner sets `work_problems` to `f"{NO_WORK}: the attempt left no model work after runner bookkeeping, derived preparation and formatting; {expected_work}"`, with `expected_work` set to "make the change the plan names" for implement. `NO_WORK = "no work done"` is a module constant. A failed measurement gets a different `NO_WORK` message (`"... could not measure whether the attempt produced work"`). The attempt is rejected "whatever verification said" and the answer check does not run. The problem text is then quoted into `findings.md` through `attempt_block` and `quote_block` and passed back as diagnostics to the next route. The model's own answer appears nowhere in that path.

**A call that fails is a different path.** A `CallFailed` from `run_work_model` or `run_codex` sets `call_error`. Only the `retain_answer` branch saves `call_error.partial_answer` as evidence. Without `retain_answer` the failure text is written with `save_attempt` (a git ref under `refs/stage2/attempts/<change>/`). So today a stop report (a completed call with no edits) and a failed call both reach the diagnostics, but only the failed call's text is ever preserved in the implement path.

**The repair route already keeps the answer.** `repair(root, change, ...)` in `scripts/stage2.py` passes `retain_answer=True` to `run_attempts` (near the `repair` verb, where `verify_mode="targeted"`, `protect_lifecycle=True` and `repair_scope=scope` are also set). In `run_attempts` the branch `if retain_answer:` calls `save_answer_evidence(root, ctx.change, token, attempt, output, key)` before any HEAD check, verification or answer check. `output` is the full answer for a completed call and `call_error.partial_answer` for a failed one. A failure to save raises and stops the run with no checkpoint.

**The storage helper is already general.** `save_answer_evidence(root, change, token, attempt, answer, key)` writes `<git-dir>/stage2/attempts/<change>/attempt-<n>-<token>.md`, where `<git-dir>` is the worktree's own git directory. It creates the file exclusively with mode 0600, passes the body through `protect_diagnostics`, writes `"(no answer was returned)"` for an empty answer, and returns the absolute path. Findings use the neutral locator `<git-dir>/stage2/attempts/...`; the locator is produced by the `neutralize_findings_paths` function used elsewhere in `scripts/stage2.py`. Tests of it are in `tests/test_stage2.py` (for example the locator and write-failure tests near the `save_answer_evidence` calls). The same directory is also the place the prose of `repair`'s docstring names.

**The stop-report shape is defined only in the prompt.** `prompts/04-implement.md` (section "The plan is the contract") tells the implementing model to stop and report in four lines: `expected:`, `found:`, `relevant:`, `proposal:`. A second, longer block for a structural choice follows in the same file, with `proposal:` offering continue, cut, park or drop. Nothing in `scripts/` parses those lines. I searched `scripts/` for "stop report", "stop-report" and "proposal" and found no code that reads them. I did not search `scripts/` for the literal `expected:`, so that absence is only established for the terms named here.

**The existing tests that cover the no-work verdict** are in `tests/test_stage2.py`: the parametrised `NO_WORK_EDITS` cases (around the `NO_WORK_EDITS` definition), the `attempt_has_work` unit tests, and a credential-refusal test that asserts a refusal is not a no-work verdict (around the `stage2.NO_WORK not in audit + error` assertion). None of them, as far as I read them, checks that an answer is kept when no work is done.

**Related rule text.** `docs/WORKFLOW.md` §4 describes the review-loop and the protected answer; `AGENTS.md` and `docs/WORKFLOW.md` (the phase table) list phase 4 as "code + tests" with `make verify` green. The "no work done" wording itself is not in the workflow document.

## Where it lives

- `scripts/stage2.py`: `implement`, `repair`, `run_attempts` (with `retain_answer`, `answer_check`, `call_failure_advice`), `run_work_model`, `run_codex`, `save_answer_evidence`, `save_attempt`, `attempt_has_work`, `attempt_block`, `quote_block`, `NO_WORK`, `implementation_prompt`.
- `prompts/04-implement.md`: the four-line stop report and the appetite stop.
- `tests/test_stage2.py`: attempt, no-work, evidence and locator tests.
- `plans/changes/implement-stop-report/research.md`: the topic (bead `coding-harness-b46l`) and the 2026-12-09 pointer from the orchestrator, which mentions the sibling bead `coding-harness-psfl` (`model-registry-routes`) and the commit `cfeae4bc1` that accepted that change by hand.

## What is unclear

- **The 2026-12-08 captured answer** named in the topic (`wq1m-implement-stop-report-2026-12-08.md` in the run state directory of run `2026-12-07-a`) lies outside this worktree and the git directory, so I did not read it. Its content (whether it really has the four-line shape) is not established here.
- **The sibling incident (`psfl`, jobs `e51ad9` and `5c1c59`)** is cited only from the pointer. I did not read the run record.
- **Whether `attempt_has_work` can return False for a real stop**. I did not read its body (around the `attempt_has_work` definition), so I cannot say which edit classes it discounts beyond the docstring's "formatter reversions, derived rendering and checkpoint stamp restores".
- **Where the `expected_work` message is quoted into `findings.md`**: `attempt_block` and `quote_block` were located but not read, so the exact format of the quoted block is open.
- **Whether a Codex stop is different.** For Codex `run_codex` returns `(answer, _)`; I did not read what the second value is or whether it carries the same text, and the code checks `if not answer.strip()` and raises `CallFailed("codex: the answer is empty")`. A stop report from Codex would therefore be a non-empty answer, and no edit, so it reaches `NO_WORK`.
- **Whether the save-on-`retain_answer` path for a no-work stop would also be quoted into findings** is not settled from the reading: the `if retain_answer and evidence is not None` branches add the locator line only inside the failure listing, and that listing is built after `NO_WORK` is set.
- **Bead class.** The `research.md` header declares no `class:` and no `neighbours:` line. The bead's class is not stated in the file, and the `bd` tracker was not read.

## Neighbours found by the search (not yet decided)

These matched the search terms; their relation to the topic is not verified beyond the match:

- `plans/changes/archive/2026-12-07-guard-no-silencer/research.md` and `findings.md`: match on the stop-hook terms.
- `plans/changes/archive/2026-11-26-detached-job-launcher/research.md` and `findings.md`: match on the stop-hook terms.
- `plans/changes/archive/2026-11-06-workflow-promises/spec.md`, `research.md`, `plan.md`, `findings.md`: match on the stop-hook terms.
- `plans/changes/handover-at-95/research.md` and `plans/changes/ontology-relation-layer/research.md`: active changes that matched the terms.

I did not compare the implement path with these for overlap, so none is named as a neighbour in the header.

## Files a change would have to touch

Read from the code only, and not a recommendation:

- `scripts/stage2.py`: the implement route through `implement` and `run_attempts`, so that an implement attempt with no work keeps its answer (the `retain_answer` path already exists for repair), prints the location, and quotes the first lines of a stop report into `findings.md`. Also the place where a stop report is told apart from a failed call.
- `tests/test_stage2.py`: the no-work and evidence tests, plus cases for the stop-report distinction.
- `prompts/04-implement.md`: only if the four-line shape is to be checked or cited; not needed for the runner path.

The `plans/changes/implement-stop-report/` folder itself carries no spec, design or plan yet.
