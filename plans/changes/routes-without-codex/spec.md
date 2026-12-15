---
title: "Spec — routes-without-codex"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-363r.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-routing]
class: bounded
appetite: 12  # hours of phase 4 across the four slices of plan.md, repair rounds included — a stop, not an estimate
adr_files: []
---

# Spec — routes-without-codex

After this change the runner's `draft`, `implement`, `repair` and `review` verbs run on the Claude subscription alone: Sonnet 5.5 drafts, implements and repairs, Opus 5.5 reviews phase 6, and no route starts Codex or GLM (bead coding-harness-363r.7). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- The only admitted way to Codex, the maintainer's ChatGPT subscription behind the endpoint `openai-codex`, ended on 2026-12-15 (maintainer, in conversation; `research.md`, Topic). The Z.ai subscription behind the GLM routes ended on 2026-12-08 (`model-endpoints.yaml`, `glm-coding-plan`, `valid_until: "2026-12-08"`).
- Read at commit 6cf866d18 (2026-12-15; only `plans/` changed since origin/main 28bcc4735), `scripts/stage2.py` names its routes in code. `draft` tries Codex, Codex, then GLM 5.4, so no draft route can run. `repair` tries Codex, Codex, then Sonnet 5.5, but a failed Codex call stops the run without a fallback (ADR 0017, the `repair` docstring), so only `--stage2-off` reaches Sonnet. `implement` starts with Sonnet 5.5 and falls back to Codex after a failed post-run check. `review` (phase 6) starts only Codex, in four places: the verdict call, the language retry, the loop-marks call and, for a first review, the resume of a recorded Codex phase-2a session (`research.md`, runner exploration; `decisions.md`, Q-2).
- On 2026-12-15 the phase-6 re-check of the change kit-probe-truncated-report failed at 14:01 UTC with "codex call failed: exit 1", after the full `make verify` before it had run for 24 minutes (job 20261215T133718Z-bc11c8; `research.md`, Topic). The job log was not read, so the cause of the exit is not known.
- `model-registry.yaml` already declares Sonnet 5.5 at effort `medium` as the last draft route while the runner still falls back to GLM; the registry parity test carries this as its one declared deferred difference (`tests/test_model_registry_admission.py`, `parity_problems`).
- Phase 6 has no route at all that can run, and the Codex reviewer read the diff itself with git commands in its read-only sandbox: the phase prompt names "the diff" as input without carrying it, and a scoped re-check is told to run `git log -p` (`scripts/stage2.py`, `review_scope`). A Claude Code call with the file tools Read, Grep and Glob cannot run git.

## Terms

**Claude route:** a call through the runner's one Claude Code work-call path (`run_work_model`): `claude -p` in the worktree with `--restricted`, the file tools it is given and no session kept (`--no-session-persistence`).
**Phase-6 calls:** the calls one `review` run makes: the verdict call, at most one language retry, and the loop-marks call when loop rows are released.
**Retry attempt:** the second attempt of `draft`, `implement` or `repair`: a fresh call on the same model whose prompt carries the first attempt's diagnostics.
**Call id:** a random id the runner mints for the verdict call and for a language retry; a verdict block names the id of the call whose answer it records. The loop-marks call needs none. The id names a call, not a session that could be resumed: no Claude route keeps a session.
**Old block:** a phase-6 block written before this change, headed `## Phase 6 — Codex, <date>`, with `Phase 6 verdict: codex <thread>, <date>` and, where written, `Reviewer session: codex <thread> — a fresh session reviewed: <reason>`. One `findings.md` may hold old blocks and new ones; each block is read by its own form.
**Slice:** one of the four pull requests of `plan.md`, "The cut" (`decisions.md#Q-3`): 1 review, 2 draft, 3 repair, 4 implement. A criterion about one verb holds from the merge of that verb's slice on; criteria 1, 16 and 17 hold for each verb from its slice on, and for all four after slice 4. Slices 2, 3 and 4 each begin with a loop restart (`decisions.md#Q-6`).
**Loop restart line:** the line `release-loop --restart` appends to `findings.md`, `Loop restarted: <date> after round <n> — <reason>`, standing at a line start; a line that only quotes it (after `>`) is none.

## Acceptance criteria

1. When `draft`, `implement` or `repair` runs without `--stage2-off`, or `review` runs, none of their attempts or phase-6 calls starts the `codex` program or a Claude Code call against the GLM endpoint, whatever the earlier attempts' outcomes.
   *Refuted by:* a recorded `codex` launch, or a `claude` launch for a GLM model, in a run where every attempt fails or where all three phase-6 calls run. (Reading the stored GLM key only to scan files for it, as `implement` does, is no such launch.)
   *Basis:* `decisions.md#Q-2`.
2. When `draft` runs, its first attempt is Sonnet 5.5 at effort `medium`. When that attempt's model call fails or its post-run check fails, exactly one retry attempt on Sonnet 5.5 at effort `medium` follows, and no third model call is made. A stop that is no failed attempt (a leak-check block, a moved HEAD, an exposed credential, an uncommittable path) ends the run without a retry, as today.
   *Refuted by:* a first attempt or a retry on another model or effort; no retry after a failed call or a failed post-run check; a retry after such a stop; a retry whose prompt lacks the first attempt's diagnostics; or a third model call after two failed attempts.
   *Basis:* `decisions.md#Q-2`.
3. When `repair` runs without `--stage2-off`, its first attempt is Sonnet 5.5 at effort `medium`; only a failed post-run check starts one retry attempt on Sonnet 5.5 at effort `medium`, and no third model call is made.
   *Refuted by:* a first attempt or a retry on another model or effort; no retry after a failed post-run check; a retry after a failed model call or a leak-check block; a retry without the first attempt's diagnostics; or a third model call.
   *Basis:* `decisions.md#Q-2`.
4. When `implement` runs without `--stage2-off`, its first attempt is Sonnet 5.5 at effort `medium`; only a failed post-run check starts one retry attempt on Sonnet 5.5 at effort `medium`, and no third model call is made.
   *Refuted by:* a first attempt or a retry on another model or effort; no retry after a failed post-run check whose attempt gave no stop report (criterion 5); a retry without the first attempt's diagnostics; or a third model call.
   *Basis:* `decisions.md#Q-2`.
5. If an `implement` attempt left no work and answered with a complete stop report, the run ends with exit 4 and no retry attempt starts.
   *Refuted by:* a retry attempt, or another exit code, after such an answer.
   *Basis:* `decisions.md#Q-2`.
6. While `--stage2-off <REASON>` is given, `implement` and `repair` each make exactly one Sonnet 5.5 attempt at effort `medium` on the route `stage-1` and record the reason, as before this change.
   *Refuted by:* a second attempt, another model or another effort, or a missing reason record under `--stage2-off`.
   *Basis:* `decisions.md#Q-2`.
7. When `review` makes a phase-6 call, the call goes through the Claude route to Opus 5.5 at effort `high` with the tools Read, Grep and Glob only, under the minutes of `call_limits.review` in `model-endpoints.yaml`, and resumes no session.
   *Refuted by:* a phase-6 call on another model or effort, with a writing or command tool, with a resume or continue option, or under another limit.
   *Basis:* `decisions.md#Q-2`.
8. When `review` builds the verdict prompt of a whole-change review, the prompt carries the change's whole diff against its merge base with origin/main, research evidence sidecars excluded, without a cut.
   *Refuted by:* a verdict prompt without that diff, or with a cut marker or a missing hunk of it.
   *Basis:* `decisions.md#Q-2`.
9. When `review` builds the verdict prompt of a scoped re-check, the prompt carries, without a cut and with research evidence sidecars excluded, every non-merge commit on the repair's first-parent range as its commit id followed by its diff, with no author name, e-mail address, date or message, and, as a list of its own, the names of every file the whole change touches. Today's range, list of the files the repair changed and addressed rows stay. The prompt tells the reviewer to run no command; today's sentence telling it to run `git log -p` goes.
   *Refuted by:* a scoped prompt that lacks a repair commit's diff or cuts it, lacks a file the change touches, carries a sidecar's diff or name, carries an author name, an e-mail address, a date line or the message of a commit, or tells the reviewer to run `git`.
   *Basis:* `decisions.md#Q-2`.
10. If the verdict call's answer is valid and detected as German, the runner saves it as protected evidence and then makes exactly one fresh language-retry call. Its prompt carries the first answer, the request to write the same findings again in English in the same table form, and the phase-6 answer format. A replacement is valid when it is six-cell findings or exactly `No finding.` and none of its rows breaks the phase-6 mechanism contract (the final `Mechanism:` suffix that `mechanism_problem` checks); a valid replacement is recorded in place of the first verdict. An empty or invalid replacement, or a failed replacement call, leaves the first verdict standing, and its verdict block carries a language notice that names the replacement call's id. The standing first verdict is held to the mechanism contract like any verdict (criterion 13). When the save fails, no retry is asked for and the first verdict stands with its notice, as today.
    *Refuted by:* a retry after a failed save; no retry or two retries after a successful save; a retry prompt without the first answer or the answer format; an empty or invalid replacement (one whose rows break the mechanism contract included) that removes a first verdict keeping the contract; a first verdict recorded after such a replacement without that notice; or a valid replacement that is not recorded.
    *Basis:* `decisions.md#Q-2`.
11. When the review releases rows of the loop record after the verdict, one fresh loop-marks call follows. Its prompt carries the reviewer's recorded verdict answer (its rows or `No finding.`, without the runner's notices and lines), the scope and diff the verdict call read, the mark format and the released rows. The verdict block stays byte-identical. No row of the loop record this review releases stands in the verdict call's prompt, or in a worktree file while that call runs; rows an earlier review released stand in `findings.md` and in the diff, as today.
    *Refuted by:* a marks prompt without the verdict answer, the diff or a released row; a verdict block changed by the marks call; or a row of this review's loop record in the verdict prompt or in a worktree file during the verdict call.
    *Basis:* `decisions.md#Q-2`.
12. When a phase-6 verdict is recorded, its block is headed `## Phase 6 — Opus 5.5, <date>`. Its rows name `Opus` as reviewer, and a `No finding.` verdict reads `Opus reported no finding.`. Its last two lines are `Phase 6 verdict: opus <call id>, <date>` and `Reviewer session: opus <call id> — a fresh session reviewed: <reason>`, in the order of today's block. The call id is that of the call whose answer the block records: after a valid language replacement the replacement call's, with the reason naming the replaced call; otherwise the verdict call's.
    *Refuted by:* a new block that names Codex or a thread, lacks the session line, or carries a verdict line `scripts/enqueue_pr.py` does not recognise; or a block that names the id of another call than the one whose answer it records.
    *Basis:* `decisions.md#Q-2`.
13. If the verdict call's answer is empty or is neither six-cell findings nor exactly `No finding.`, or if the verdict that stands after criterion 10 breaks the phase-6 mechanism contract, no verdict is recorded and nothing is released; an empty or malformed verdict-call answer gets no language retry. A block headed `## Rejected phase-6 answer — Opus 5.5, <date>` keeps the refused answer and names the verdict call's id (`call id: <id>`); an empty answer is said so plainly, and the block names no Codex thread. A replacement's answer is governed by criterion 10: it is never the refused one, because only a valid replacement stands.
    *Refuted by:* a verdict, a release or a retry after such an answer; a missing rejected-answer block; or a rejected-answer block that names Codex, a thread, or another call than the verdict call.
    *Basis:* `decisions.md#Q-2`.
14. When `scripts/enqueue_pr.py`, the findings reader or the re-check scope reads a `findings.md`, an old block reads as before, alone or followed by new blocks in the same file. Its verdict line is recognised, it counts as the preceding phase-6 block of a re-check when it is the last one after the last loop restart line (criterion 20), and its rows keep their per-model attribution.
    *Refuted by:* an old block whose verdict is refused, which the re-check no longer finds as the preceding phase-6 block, or whose per-model counts change, alone or followed by a new block.
    *Basis:* `decisions.md#Q-2`.
15. When phase 6 has run, none of its calls could write, and the repair of its findings runs only as a separate `repair` invocation whose calls are fresh Sonnet 5.5 calls: a reviewer's own session never repairs (ADR 0017).
    *Refuted by:* a phase-6 call given Edit or Write, a `review` run that starts a repair attempt, or a repair call that resumes or continues a session.
    *Basis:* `decisions.md#Q-2`.
16. When the registry parity test runs, the `model-registry.yaml` step of every verb whose slice has merged equals the runner in every field the test compares today. Those fields are endpoint, model, effort, `timeout_seconds`, `attempts`, `retry_pause_seconds`, `data_class`, and whether each later route has a `when`. From slice 2 on, the test declares no exception for the draft.
    *Refuted by:* a passing parity test while one of these fields differs between the registry and the runner for a verb whose slice has merged, or a declared draft exception after slice 2.
    *Basis:* `decisions.md#Q-2`, `decisions.md#Q-3`.
17. When the slice of one of the four verbs has merged, every sentence in the routing files that states which model currently runs that verb names its routes from criteria 2 to 7, and never Codex or GLM. A dated sentence that tells what ran before this change is history, not such a statement (S-9). The routing files are `docs/WORKFLOW.md`; `docs/how-it-works.md` (its "Who does what" table and the sentence on Codex below it); `README.md`; `AGENTS.md`; `prompts/02-spec.md`, `prompts/02a-spec-review.md`, `prompts/02b-design.md`, `prompts/03-plan.md`, `prompts/04-implement.md`, `prompts/04b-review-loop.md` and `prompts/06-review.md`; the line forms of `templates/findings.md`; the remarks of `model-endpoints.yaml`; the header comment of `model-registry.yaml`; `.claude/agents/reviewer.md`; and, in `scripts/stage2.py`, the usage lines, the module docstring, the docstrings of `draft`, `implement`, `repair` and `review`, and the comments, section comments included.
    *Refuted by:* an undated sentence in a routing file, after that verb's slice has merged, that states Codex or GLM as the verb's current model, or a model the runner does not start for it. The doctrine tests pin every such sentence found while building, and phase 6 reads the files for the rest.
    *Basis:* `decisions.md#Q-2`.
18. When a slice's pull request merges, no file under `docs/adr/` has changed.
    *Refuted by:* a path under `docs/adr/` in a slice's pull request file list.
    *Basis:* `decisions.md#Q-1`.
19. From slice 1 on, night-run rule 1 of `docs/WORKFLOW.md` says the following. When the Claude call of a step this change moves (draft, implement, repair or phase 6) fails because the plan's budget window is spent, the lane parks with the reason and goes on when the window renews. No substitute model takes the step, and no question goes to the maintainer. The rule leaves the spec review (phase 2a) as it stands: its declared fallback through Pi stays.
    *Refuted by:* a rule 1 that names a substitute model or a question to the maintainer for this case; a rule 1 that still names Codex at capacity as a current case; or a rule 1 that reaches the spec review or its fallback.
    *Basis:* `decisions.md#Q-5`.
20. When `review` decides whether it is a re-check and which phase-6 block precedes it, it reads `findings.md` only from the last loop restart line on, or the whole file when there is none: the re-check test in `review`, the first-review test in `review_scope`, `_preceding_phase6_block` and the disputed-row check beside it. So the first runner review after a restart is a whole-change first review: it books no re-check, its call line carries no re-check scope note, and its session line gives the first-review reason. Its re-check budget is the fresh run's, as today without a change: the first `review-loop` after the restart starts a run with a new run id, so the earlier run's `phase6.json` and Loop state do not apply. `phase6_budget`, `release-loop` and the restart itself stay unchanged.
    *Refuted by:* a first runner review after a restart line that books a re-check, carries a re-check scope note or the re-check reason, or narrows to a repair; a phase-6 block before the last restart line read as the preceding block; a re-check of the fresh run refused for a budget an earlier run spent; a quoted restart line taken as the boundary; or a `findings.md` without a restart line whose re-check test, scope or preceding block changes.
    *Basis:* `decisions.md#Q-6`.

## Non-goals

- Removing the Codex code path: `run_codex`, `CODEX`, `CODEX_EFFORTS`, the Codex branches of the repair prompt, the `openai-codex` declaration in `model-endpoints.yaml`, its empty `failure_patterns` list and the interactive `session` verb stay; a returning subscription brings a route back by its own change.
- The Ember seat of the review loop (bead coding-harness-gvgw) and every other change to phase 4b.
- A writing Pi route for deepseek-v4.1-flash and the later switch that would use it (`decisions.md`, Q-2).
- Reading routes from the registry at run time (bead coding-harness-psfl).
- Any edit under `docs/adr/`: the wording of ADR 0007, ADR 0016 and ADR 0017 follows in its own decision pull request (bead coding-harness-363r.8, `decisions.md#Q-1`).
- A short reachability probe before the full `make verify` of a review. The failed run of 2026-12-15 spent 24 minutes in that check before the reviewer was called (`research.md`, Topic); the orchestrator opens a follow-up bead.
- A runner mechanism that parks a lane on a spent Claude budget and resumes it when the window renews: night-run rule 1 words the rule for the orchestrator (criterion 19, `decisions.md#Q-5`).
- The attribution of a phase-6 verdict that a language retry replaced: its rows stay unattributed, as a replaced Codex verdict's do today, because the findings reader attributes phase-6 rows only to a `review` call line (`scripts/findings_reader.py`).
- A bound on the size of the phase-6 diff: an oversized prompt fails the call, which records no verdict (Open decisions, S-1).

## Protected areas

- `docs/adr/`: decision records, amended only in bead coding-harness-363r.8.
- The review loop (`review-loop`, `prepare-loop`, `release-loop`, `triage`) and `review_loop` in `model-endpoints.yaml`: phase 4b is not part of this change.
- The spec review (`spec-review`) and its `spec_review` declaration, and the explore routes: they run on Claude or Pi already.
- `scripts/stage2_runs.py`: it measures historical runs through `CODEX` and `GLM`, which stay.
- The `failure_patterns` lists of `model-registry.yaml`: no slice edits them, which each pull request's diff of that file shows.
- Held paths (`model-registry.yaml`, `model-endpoints.yaml`, `AGENTS.md`, `prompts/`, `.claude/`) are edited by the orchestrator, never by an implement or repair attempt.

## Definition of Done

- `make verify` green on the final head of every slice's pull request (`plan.md`, "The cut").
- Moved in the pull request of the slice that changes the verb: its step in `model-registry.yaml` (`review` and the header comment with slice 1, then `draft`, `repair`, `implement`), and the sentences of the routing files of criterion 17 that name that verb's model: `model-endpoints.yaml`, `AGENTS.md`, `docs/WORKFLOW.md`, `docs/how-it-works.md`, `README.md`, `prompts/02-spec.md`, `prompts/02a-spec-review.md`, `prompts/02b-design.md`, `prompts/03-plan.md`, `prompts/04-implement.md`, `prompts/04b-review-loop.md`, `prompts/06-review.md`, `templates/findings.md`, `.claude/agents/reviewer.md` and the named docstrings and comments of `scripts/stage2.py`. Night-run rule 1 (criterion 19) moves with slice 1. No ADR.
- Every slice's pull request is a decision pull request: it changes `model-registry.yaml`, which `provenance.yaml` reserves as `human-decided` (title `decide(routes-without-codex): …`, label `decision`).
- The protected areas untouched and the non-goals unbuilt, shown by each pull request's file list.
- Bead: the last slice's pull request closes coding-harness-363r.7, and its last commit carries the trailer `Closes-Bead: coding-harness-363r.7`; the earlier ones name the bead without closing it.
- Special runs: slice 1's phase 6 is given by the read-only Opus 5.5 `reviewer` agent in a fresh context, because the rebuilt verb cannot judge its own rebuild; the orchestrator records the block by hand and names the route (`decisions.md#Q-4`). Slice 2's phase 6 is the first live run of the runner's Opus 5.5 route; its call lines and verdict block in `findings.md` are the evidence, named with their commit in that pull request's body. Before slices 2, 3 and 4 the orchestrator runs `release-loop routes-without-codex --restart --reason <text>`; `decisions.md#Q-6` is the maintainer's request it needs, and each slice's `findings.md` shows its restart line before its loop rounds (criterion 20).

## Open decisions

None open for the maintainer.

[DETAIL] O-1 (orchestrator, 2026-12-15): the change is the smallest one that runs the workflow without Codex and GLM. The route lists and the phase-6 calls change; `run_codex`, the `openai-codex` entry and the `session` verb stay. Reason: a returning subscription needs them, and the runner split (bead coding-harness-vg9, change runner-modules) argues for a small diff in a file of 19,776 lines.

[DETAIL] O-2 (orchestrator, 2026-12-15): `draft`, `implement` and `repair` each run Sonnet 5.5 at effort `medium` (what `model-registry.yaml` already declares for the last draft route), then one fresh Sonnet 5.5 retry with the first attempt's diagnostics, and no third route. The draft's retry follows any failed attempt, as its second attempt does today; the retry of `implement` and `repair` follows a failed post-run check only, and `implement` keeps its stop rule (exit 4). Reason: the same model a second time with the diagnostics is the retry that is left once both earlier models are gone.

[DETAIL] O-3 (orchestrator, 2026-12-15): phase 6 runs on Opus 5.5 at effort `high`, read-only through the Claude route, under `call_limits.review` (30 minutes on 2026-12-15). Every phase-6 call is fresh; where Codex resumed a thread, the new call's prompt carries what it needs (S-2, S-3). Reason: `high` is what `.claude/agents/reviewer.md` declares for the phase-6 reviewer, and a review limit already exists.

[DETAIL] O-4 (orchestrator, 2026-12-15): "a reviewer's own session never repairs" (ADR 0017) holds by separation: phase-6 calls are read-only Opus calls, a repair is a separate verb on Sonnet, and no Claude route keeps a session to resume (criterion 15).

[DETAIL] O-5 (orchestrator, 2026-12-15): the non-goals above, the reachability probe included with its evidence of 2026-12-15.

[DETAIL] O-6 (orchestrator, 2026-12-15): the routing places of criterion 17 are in scope. Read from `provenance.yaml` on 2026-12-15: `model-registry.yaml` is `human-decided`, so each slice's pull request is a decision pull request; `AGENTS.md`, `prompts/` and `docs/WORKFLOW.md` are `human-written`, so an agent may edit them in this repository, and `AGENTS.md`, `prompts/`, `model-endpoints.yaml` and `.claude/` are held paths that only the orchestrator edits.

[DETAIL] S-1: the runner carries the diff in the phase-6 prompt, whole and uncut (criteria 8 and 9). Reason: a call with Read, Grep and Glob cannot run git, and a cut diff would let a clean verdict cover lines the reviewer never saw — the reason `bounded_review_diff` names its cut and the reason criterion 13 of the archived change review-scoped-recheck refuses a truncated repair diff. Its test (`tests/test_stage2.py::test_scoped_recheck_repair_inputs`) asserted that no diff stands in the prompt, because Codex read the range itself; it now asserts the uncut repair diffs instead. Evidence sidecars stay out of both prompts, their diffs and their names, as in the review loop's lens input: the scoped diffs are filtered commit by commit, and each commit stands as its id and its diff alone (OP-3). A prompt too large for the model fails the call, which records no verdict and releases nothing; the by-hand phase-6 path stays open for such a change.

[DETAIL] S-2: the first phase-6 review no longer resumes a recorded Codex phase-2a session. It needs nothing beyond the verdict prompt: `spec.md` and the 2a rows in `findings.md` lie in the worktree, where the reviewer reads them. `recorded_2a_session` and `SESSION_LINE` lose their only caller and are removed; nothing reads a phase-6 session line.

[DETAIL] S-3: the language retry carries the first answer, `LANGUAGE_REMINDER` and the phase-6 answer format; it needs no diff, because it rewrites findings it is given. The loop-marks call carries the reviewer's recorded verdict answer (it stands and is not changed; the runner's notices and lines stay out), the review scope and diff of the verdict call, `MARK_FORMAT` and the released rows; the reviewer reads the spec and the tree itself.

[DETAIL] S-4: the call id is a random id the runner mints for the verdict call and for a language retry and does not pass to Claude Code; the loop-marks call needs none, because nothing records its answer under an id. Reason: no Claude route keeps a session (`--no-session-persistence`), and passing an id through `--session-id` beside that flag is not measured anywhere in this repository. The id keeps the verdict line's `<reviewer> <session>` form, names the saved language evidence, the language notices and the rejected-answer block, and tells a replaced verdict from its replacement.

[DETAIL] S-5: the reviewer is named `Opus 5.5` in the heading and in the rejected-answer heading, `Opus` in the rows' Reviewer cell and in `Opus reported no finding.`, and `opus` in the session and verdict lines — the forms the phase-2a blocks and the old `codex` lines use. The session line follows the verdict line, as today, and is written on every new block; its reason is `an earlier ## Phase 6 block makes this a re-check` or `no phase-6 call resumes a session`, plus `the language retry replaced call <id>` after a valid replacement.

[DETAIL] S-6: the route labels are `sonnet` for the first attempt and `sonnet-retry` for the retry attempt of `draft`, `implement` and `repair`; `--stage2-off` keeps `stage-1`. Nothing reads a route label beyond the records that print it.

[DETAIL] S-7: an empty answer keeps its rejected-answer record (criterion 13). The Claude route refuses an empty answer for every verb today (`run_work_model`, "the answer is empty"); the review asks it, through one keyword of the same function, to hand an empty answer back instead, so the earlier phase-6 criterion still holds whose refuting case is "an empty one leaves no explicit record" (`tests/test_stage2.py::test_phase6_keeps_rejected_answer_evidence`).

[DETAIL] S-8: the registry's `review` route keeps `timeout_seconds: null`, as the other covered verbs' routes do; the header comment says that the limit of a covered verb is its `call_limits` entry in `model-endpoints.yaml`, which corrects its sentence that `null` means no limit.

[DETAIL] S-9: in the documents, a sentence that tells history (what ran when) stays and gets a dated sentence after it; a sentence that states the current route changes. Night-run rule 1 ("Codex at capacity") becomes the rule of criterion 19 (`decisions.md#Q-5`); its Codex text may stay as a dated sentence of history.

[DETAIL] S-10: the change is carried in four slices, one verb each, one implement attempt and one pull request per slice: review, draft, repair, implement (`plan.md`, "The cut"; the maintainer confirmed four pull requests, `decisions.md#Q-3`). Reason, measured on commit 6cf866d18 (2026-12-15): changing only the route lists of `draft`, `implement` and `repair` turns 556 test cases red that pass without it, and 71 review tests script or assert Codex besides; one Sonnet 5.5 attempt with file tools cannot rewrite that inside its 60-minute limit, and the whole change would exceed the 800 lines after which `docs/WORKFLOW.md` cuts a pull request into slices. Each verb's registry step and runner routes move together, so the parity test holds after every slice.

[DETAIL] S-11: each of slices 2, 3 and 4 runs on a fresh branch from origin/main in a fresh worktree, after the slice before it has merged. Reason, read on a15f16529: the loop record's directory is keyed by the worktree's path (`record_key`), and a release keeps two stores in it, `phase6.json` (keyed by run, so harmless) and `mechanism-links.json` (not keyed by run); phase-6 row ids repeat between reviews (`P6-1`, `F6-1` in the archive), so a reused worktree could carry an earlier slice's mechanism link onto a later slice's repair (`mechanism_link_refusal`). A fresh branch also keeps the earlier slice's reviewed commit off HEAD's first-parent chain. The restart needs no loop record in this worktree and none active in another (`restart_loop`).

[DETAIL] S-12: slice 1's hand-recorded phase-6 block (`decisions.md#Q-4`) is written in the runner's strict form, because the plain `release-loop` that then releases slice 1's loop record refuses without a recognised verdict line after the last release and restart (`_release_locked`): heading `## Phase 6 — Opus 5.5, <date>`, the reviewer agent's rows, exactly one `Reviewed commit: <40 hex>` line and a `Phase 6 verdict: <reviewer> <session>, <date>` line of the form `VERDICT_LINE` reads. It names its route in its own words, never with the runner's `Phase 6 budget route:` key. From slice 2's restart line on, no runner review reads it as a preceding verdict (criterion 20).

[DETAIL] OP-2: Reading B, decided from the code on 2026-12-15 (reversible). Today's order of checks stays: the answer form, then the German check and its one replacement, then the mechanism check on the verdict that stands. Only the replacement's validity widens to include the mechanism contract, so a replacement whose rows lack a valid `Mechanism:` suffix leaves the first verdict standing with its notice (criterion 10). Reason: under today's order such a replacement removes a valid first verdict, and its only trace is the local evidence file, which nothing in `findings.md` names, because the notice that names it stands only in a verdict block. A first answer that breaks the contract is refused whichever replacement follows; its rejected-answer block keeps that first answer and names the verdict call's id (criterion 13).

[DETAIL] OP-3: Reading B, the orchestrator's direction of 2026-12-15 (reversible). A commit in the scoped prompt is its commit id followed by its diff, with no author name, e-mail address, date line or message, so no personal data enters a prompt the leak check has not cleared; its history scan reads messages and patches, never author fields. The runner writes the id line itself and takes each non-merge commit's diff from `git diff-tree -p -r --no-commit-id <commit>`, then drops the sidecars' files with `drop_evidence_files` (criterion 9, S-1).

[DETAIL] OP-6: Reading B, the orchestrator's direction of 2026-12-15 (reversible). Night-run rule 1 covers only the steps this change moves: draft, implement, repair and phase 6. The spec review keeps its declared fallback through Pi on OpenCode Go and stays a protected area; the rule "When Opus fails" of `docs/WORKFLOW.md` governs it as before. This is the reach of `decisions.md#Q-5`, whose context names those four steps; its recorded answer stays as it is (criterion 19).
