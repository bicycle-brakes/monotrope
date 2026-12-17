---
title: "Findings — routes-without-codex"
category: findings
status: draft
implementation_status: none
date: 2026-12-15
created: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-17
supersedes: null
superseded_by: null
bead: coding-harness-363r.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: pi, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — routes-without-codex

Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8255 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8255 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8255 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8255 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8255 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-15

Flash round record: {"fingerprint": "sha256:7f1fa9319b7f5e351011732a8b5f1f471f27e9b69d10bab370a439c8f880d83e", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F1-7", "F1-8", "F1-9", "F1-10", "F1-11", "F1-12", "F1-13", "F2-1", "F2-2", "F2-3", "F2-4", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F4-6", "F4-7", "F4-8", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5", "F5-6", "F5-7", "F5-8"]}

- pass 1 (ambiguity): 13 rows
- pass 2 (testability): 4 rows
- pass 3 (contradiction): 5 rows
- pass 4 (gap): 8 rows
- pass 5 (role-free): 8 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 2 and O-2 | Criterion 2 says a retry follows "any failed first attempt", while criterion 3 explicitly limits repair's retry to a failed post-run check. Today `draft` continues to its next attempt after a failed call or failed post-run check but stops without retry on a moved HEAD, credential exposure, an uncommittable path or a checkpoint-stamp refusal. Reading A: every failed first draft attempt, including those stoppages, gets the Sonnet retry. Reading B: "failed attempt" means only a failed model call or failed post-run check, as today. Input: the first Sonnet draft attempt moves HEAD or edits a path the draft may not commit. Under A a second Sonnet call is made; under B the run stops with one call. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 2: only a failed model call or a failed post-run check starts the retry; a leak-check block, a moved HEAD, an exposed credential or an uncommittable path stops the run, as the draft loop does today | — |
| F1-2 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criteria 10 and 13 | Criterion 10 says the recording rules for a malformed or failed language replacement stay as they are (today a malformed replacement leaves the first German verdict and a notice standing), while criterion 13 says an answer that is empty or neither six-cell findings nor exactly `No finding.` records no verdict, releases nothing, and writes a rejected-answer block. Input: a valid German verdict whose language-retry answer is empty or malformed. Reading A (criterion 10): the first verdict is recorded with a notice and saved evidence, no rejected block. Reading B (criterion 13): no verdict is recorded and a rejected-answer block keeps the replacement answer. (pass: ambiguity) | deepseek-v4.1-flash | rejected — duplicate of F3-2: criterion 13 now governs only the verdict call's answer, criterion 10 the replacement's | — |
| F1-3 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 11 and S-3 | Criterion 11 says "no loop row reaches the verdict call's prompt or tree" without saying what "tree" is. Reading A: "tree" is the worktree the Claude reviewer reads (spec.md and findings.md), so any previously released block of loop rows already in findings.md on a re-check reaches the verdict call and the criterion is violated unless the runner hides or strips it. Reading B: "tree" means only the rows released after this verdict are kept out of the verdict call and are written into findings.md only after it. Input: a second `review` run on a findings.md that already holds an earlier released-loop block; the two readings differ on whether that run is conforming and whether findings.md must be altered. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 11: the rows kept out are those of the loop record this review releases, out of the prompt and the worktree during the verdict call, as test_no_loop_row_reaches_the_verdict_call checks today; rows an earlier review released stay in findings.md and the diff | — |
| F1-4 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 11 and S-3 | Criterion 11 says the loop-marks prompt carries "the recorded verdict" without defining its extent. Reading A: the whole recorded block (heading, rows, notices such as the language notice, `Reviewed commit:` line, session line and verdict line). Reading B: only the reviewer's recorded verdict answer or table. Input: a verdict block with a language-replacement notice and a `Reviewed commit:` line; the marks prompt is materially different and can include runner notices under A only. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 11 and S-3: the marks prompt carries the reviewer's recorded verdict answer, without the runner's notices and lines | — |
| F1-5 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 13; scripts/stage2.py `rejected_review_block` | Criterion 13 requires a rejected-answer block naming the call id but does not say whether the existing template's reviewer label and "thread" wording change. Reading A: keep `## Rejected phase-6 answer — Codex, <date>` and write the call id beside `(Codex thread: ...)`. Reading B: rename the heading to Opus and replace "Codex thread" with call id wording. Input: an empty or malformed answer from an Opus call; under A the record attributes the rejected answer to Codex, under B to Opus. Criterion 12 covers only verdict blocks and criterion 17 does not list this template. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 13 fixes the heading `## Rejected phase-6 answer — Opus 5.5, <date>` and `call id: <id>`, and refutes a block that names Codex or a thread | — |
| F1-6 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md Terms "Old record" and criterion 14 | "Old record" is defined as a findings.md written before this change whose phase-6 blocks read the Codex form, and criterion 14 says its phase-6 blocks read as before. A findings.md that already has old Codex blocks will receive new Opus blocks when reviewed after this change lands. Reading A: format recognition is per block, so a mixed file's old blocks and new blocks are both read. Reading B: "old record" is a whole-file classification, so a file appended with an Opus block is no longer an old record or a file with old blocks is parsed under the old grammar. Input: old Codex Phase 6 block followed by a new `## Phase 6 — Opus 5.5` block; under B the old verdict, preceding-block lookup or per-model attribution may be lost. (pass: ambiguity) | deepseek-v4.1-flash | taken — Terms "Old block" and criterion 14: each block is read by its own form, also in a findings.md that holds old and new blocks | — |
| F1-7 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 17; prompts/06-review.md "Verdict first"; prompts/04-implement.md body | Criterion 17 enumerates "the routing places" and the passages to change, which reads either as an exhaustive list or as illustrative of places that name a current model. The enumerated list omits current-model statements in the same files: prompts/06-review.md "Verdict first" still says "On the Claude path you run `python3 scripts/stage2.py release-loop <change>` and mark the `Phase 6` cell ... on the Codex path the runner does both", and prompts/04-implement.md's body still says "a Codex repair attempt may run tests and `make verify`". Under reading A (exhaustive) only the listed Model and Session paragraphs change, so a doctrine test passes while the phase-6 prompt tells an Opus call with Read, Grep and Glob only to run commands and the implement prompt promises a command-capable repair attempt that no longer exists. Under reading B (all current statements) those bodies must also change and the test must cover them. (pass: ambiguity) | deepseek-v4.1-flash | rejected — duplicate of F3-1: criterion 17 now covers every current-model sentence of the routing files | — |
| F1-8 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 17 | Criterion 17 names "the Model and Session paragraphs" of prompts/02-spec.md, prompts/02b-design.md, prompts/03-plan.md and prompts/04-implement.md, but only prompts/06-review.md and prompts/02a-spec-review.md have a `**Session:**` paragraph; the other four have only `**Model:**`. Reading A: edit the Model paragraph and any Session paragraph where one exists. Reading B: add a new Session paragraph to each of the four prompts. Input: prompts/02-spec.md after this change; the two readings produce different files and an implementer cannot tell whether new Session text is required. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 17 no longer names Model and Session paragraphs; no prompt gains a Session paragraph | — |
| F1-9 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 9; scripts/stage2.py `review_scope` | Criterion 9 requires "the names of every file the whole change touches, without a cut, besides the range, file list and addressed rows it carries today", but does not say whether that list replaces or supplements today's "Files the repair changed" list, nor whether research evidence sidecars are excluded as in criterion 8's whole-change diff. Reading A: keep today's repair file list and add a separate filtered whole-change file list (sidecars excluded). Reading B: one list of every path in the unfiltered whole-change diff, sidecars included, replacing today's repair list. Input: a scoped re-check on a change that carries a research evidence sidecar and whose repair changed one file; the emitted prompt differs in list count and sidecar presence. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 9: today's list of the files the repair changed stays, the whole change's files are a list of their own, and sidecars are excluded from the patches and both lists (S-1) | — |
| F1-10 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 16 | Criterion 16 says the registry steps "equal the runner's routes, endpoint, model and effort of every route included" without saying whether equality keeps the existing parity comparison's other fields (`timeout_seconds`, `attempts`, `retry_pause_seconds`, `data_class`, presence of `when`) or compares only endpoint, model and effort. Reading A: compare only the named fields, so a registry route with `attempts: 2` or a different timeout passes while the runner has one attempt. Reading B: retain the existing tuple comparison and only remove the draft deferred exception. Input: a registry `implement` route whose endpoint, model and effort match the runner but whose `attempts` or `timeout_seconds` differs. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 16 names every field the parity test compares today: endpoint, model, effort, timeout_seconds, attempts, retry_pause_seconds, data_class and when | — |
| F1-11 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criteria 16 and 17, Definition of Done, S-10 | The change is delivered in four slices, review first then draft, repair and implement, and each slice's PR must pass `make verify`, while the existing parity test carries one declared deferred exception for draft (registry Sonnet, runner GLM). Criteria 16 and 17 are phrased as unconditional ("When the registry parity test runs ... with no declared exception"; "When a routing place names ... it names the routes of criteria 2 to 7"). Reading A: the criteria apply to every slice's PR, so slice 1 cannot satisfy criterion 16 while the draft exception or mismatch remains, and cannot satisfy criterion 17 while draft routing places still name Codex; the parity test cannot be green without a declared exception until slice 2. Reading B: the criteria are final-state only and temporary mismatches and exceptions are allowed on early slices. Input: slice 1's pull request after only the review verb and registry step move. (pass: ambiguity) | deepseek-v4.1-flash | rejected — duplicate of F3-3: Terms "Slice" and criteria 16 and 17 now hold per verb from its slice on | — |
| F1-12 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 12; scripts/stage2.py `_review_verdict` | Criterion 12 says the block "carries `Reviewer session: opus <call id> — a fresh session reviewed: <reason>` and ends with `Phase 6 verdict: opus <call id>, <date>`", but today `_review_verdict` appends the Reviewer session line after the verdict line, so the existing block ends with the session line. Reading A: move the Reviewer session line before the verdict line so the block literally ends with the verdict line. Reading B: keep today's order and read "ends with" as naming the closing verdict line loosely. Input: any new phase-6 verdict block; the last line differs and a test asserting the block's final line distinguishes them. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 12 keeps today's order: the verdict line, then the session line (stage2.py _review_verdict appends the session line after the verdict line) | — |
| F1-13 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/routes-without-codex/spec.md criterion 12 and S-5; scripts/stage2.py `answer_parts` | Criterion 12 and S-5 fix the reviewer name in the heading, rows, session line and verdict line, but not in the `No finding.` block's sentence (`<reviewer> reported no finding.` written by `answer_parts`). Reading A: pass `Opus` so the block reads `Opus reported no finding.` Reading B: the answer is `No finding.` or the runner passes `Opus 5.5`, or the old `Codex` call site is left unchanged, so the block names the reviewer differently from the rows and heading. Input: an Opus verdict of exactly `No finding.`; the emitted block text differs and enqueue_pr accepts any nonblank reviewer before `reported no finding.`. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 12: a `No finding.` verdict reads `Opus reported no finding.` | — |
| F2-1 | [AMBIGUITY] | SPEC | spec | `spec.md:91` (criterion 17), `prompts/06-review.md:22-23,66`, `prompts/04-implement.md:140-145`, `docs/WORKFLOW.md:752-800,1626-1655,1723-1738` | Criterion 17 defines "the routing places" with an apparently exhaustive list, yet current-route statements sit outside it, and `plan.md` slice 1 itself names some of them (Scope and verdict-first paragraphs of `prompts/06-review.md`; call-settings and Reads paragraphs of `docs/WORKFLOW.md`; Repair paragraph of `prompts/04-implement.md`). Reading A: the list is exhaustive, so a doctrine test may pass while those paragraphs still name Codex or GLM as the current route (for example `06-review.md:22-23` still promises a resumed Codex 2a session and `06-review.md:66` says "on the Codex path the runner does both"). Reading B: the list is illustrative and every current-route statement must move. Input: leave those paragraphs unchanged; the doctrine test required by criterion 17 passes under A and fails under B, while the Opus reviewer prompt still carries contradictory Codex instructions. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F3-1: criterion 17 now covers every current-model sentence of the routing files, prompts/06-review.md and prompts/04-implement.md included | — |
| F2-2 | [AMBIGUITY] | SPEC | spec | `spec.md:67` (criterion 9), `spec.md:142` (S-1), `plan.md` slice 1 (`phase6_diff`) | Criterion 9 requires a scoped re-check prompt to carry repair patches and "the names of every file the whole change touches", while S-1 says research evidence sidecars stay out of the phase-6 diff for criteria 8 and 9; the plan drops sidecars only from the whole-change branch (`phase6_diff` uses `drop_evidence_files(change_diff(root))` for whole change, but raw `git log -p` and every `change_diff` path for scoped). Reading A: sidecars are excluded from both scoped patches and the scoped file-name list. Reading B: criterion 9's literal "every file" and every repair commit include sidecar paths and patches. Input: a repair commit touching a research evidence sidecar; under A its patch and filename are absent from the prompt, under B both are present, so a test written from criterion 9's refutation expects opposite results. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-9: sidecars are excluded from the scoped patches and from both file lists | — |
| F2-3 | [AMBIGUITY] | SPEC | spec | `spec.md:70` (criterion 10), `scripts/stage2.py:6064-6097` | Criterion 10 says that if the verdict is detected as German, "exactly one fresh language-retry call follows", with no retry as a refuting case; the existing `language_replacement` deliberately asks for no retry when saving the first answer as protected evidence fails and keeps the first verdict. The spec preserves only the recording rules for a valid, malformed or failed replacement, not this save-failure guard. Reading A: "exactly one" always holds, so the save-failure no-retry branch and its existing test must change. Reading B: the save-failure exception stands, and criterion 10 carries an unnamed exception. Input: a German verdict whose `save_answer_evidence` raises `Refused`; today zero retries occur and the first verdict stands, which refutes the literal criterion but is the existing tested behavior. (pass: testability) | deepseek-v4.1-flash | taken — criterion 10 keeps the save-failure branch of language_replacement: no retry, the first verdict stands with its notice | — |
| F2-4 | MINOR | SPEC | spec | `spec.md:88` (criterion 16) | Criterion 16 requires that `failure_patterns` "is unchanged", but its refutation names only a passing parity test while a registry step and the runner differ, or a remaining deferred draft exception; no failing input or baseline for `failure_patterns is unchanged` is stated. The existing parity test checks endpoint empty lists, evidence shape and sample verdicts, not exact equality of the declared pattern list. Input: add or alter an `opencode-go.failure_patterns` entry with matching evidence (or remove one whose sample lines another pattern still covers); the parity test stays green although the declared list changed from before this change, so the criterion cannot go red on the input its text names. (pass: testability) | deepseek-v4.1-flash | taken — the failure_patterns clause leaves criterion 16 and stands under Protected areas, held by each pull request's diff of model-registry.yaml | — |
| F3-1 | MAJOR | SPEC | base | spec.md criterion 17 and Definition of Done; prompts/04-implement.md lines 15-16 and 140-146; prompts/06-review.md lines 65-67 | Criterion 17's list of routing places is incomplete: it names only the Model and Session paragraphs of prompts/04-implement.md and prompts/06-review.md, omitting the Repair paragraph of prompts/04-implement.md (which names Codex as the repair model and phase-6 re-check), the command-tool sentence in that file ("a Codex repair attempt may run tests"), and the Verdict-first sentence of prompts/06-review.md ("on the Codex path the runner does both"). A doctrine test built to criterion 17 can pass while these current-route instructions still name Codex, so the change can ship with the phase's own prompt telling its reader that Codex repairs and reviews phase 6. Add these passages to the routing places and to the per-slice Definition of Done. (pass: contradiction) | deepseek-v4.1-flash | taken — criterion 17 now covers every sentence of the routing files that states a verb's current model, the Repair paragraph and the command-tool sentence of prompts/04-implement.md and the Codex-path sentence of prompts/06-review.md included; plan.md assigns each to its slice | — |
| F3-2 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criteria 10 and 13 | A malformed or empty language-retry replacement fits two readings. Reading A (criterion 10): the recording rules stay as before, so the first valid verdict stands with a language notice and no rejected-answer block is required; criterion 13 governs only the verdict call's answer. Reading B (criterion 13's "the reviewer's answer"): an empty or malformed retry answer records no verdict, releases nothing and writes a rejected-answer block, so the first verdict is discarded. The readings differ on whether a verdict is recorded, whether rows are released, and which call's id stands in the verdict line. State that criterion 13 applies only to the verdict call's answer, or amend criterion 10's replacement rule. (pass: contradiction) | deepseek-v4.1-flash | taken — criterion 13 governs only the verdict call's answer; criterion 10 keeps today's replacement rules, where a malformed or failed replacement leaves the first verdict standing (stage2.py language_replacement) | — |
| F3-3 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 16; S-10 and Definition of Done | Criterion 16 requires the draft, implement, repair and review steps to equal the runner with no declared exception, while the four-slice order starts with review and leaves the draft's declared deferred difference (registry Sonnet route 3 versus runner GLM route 3) in place until slice 2. Read per slice, slice 1 cannot satisfy criterion 16 and its refutation "a remaining deferred exception for the draft" fails; read as a final-merge criterion, S-10's "the parity test holds after every slice" holds only through the exception criterion 16 forbids. State when criterion 16 is evaluated, or allow the draft exception until the draft slice. (pass: contradiction) | deepseek-v4.1-flash | taken — Terms "Slice": criteria 16 and 17 hold per verb from its slice on, and the declared draft exception may stand until slice 2, as parity_problems declares it today | — |
| F3-4 | [AMBIGUITY] MINOR | SPEC | base | spec.md criterion 9; Open decisions S-1; prompts/06-review.md Scope paragraph | Criterion 9 requires "the names of every file the whole change touches ... besides the range, file list and addressed rows it carries today", while today's file list is the repair file list ("Files the repair changed") and S-1 says evidence sidecars stay out. Reading A keeps the repair file list and adds a second whole-change list, including sidecar paths because criterion 9 says every file the change touches; reading B replaces the repair file list with one whole-change list, or excludes sidecars because S-1 says they stay out. The prompt text and the "lacks a file the change touches" test differ under each reading; say whether the repair list remains and whether sidecar paths are excluded. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-9: today's repair file list stays, the whole-change list is its own, sidecars excluded | — |
| F3-5 | [AMBIGUITY] MINOR | SPEC | base | spec.md criterion 2, O-2 and criterion 3 | Criterion 2 says that after "any failed first attempt" exactly one retry follows, without saying whether pre-call stops count as a failed attempt. Reading A (today's draft loop and O-2's "as its second attempt does today"): a failed model call or failed post-run check starts the retry, while a leak-check block, declaration refusal or moved-HEAD stop ends the run with no retry. Reading B (literal "any failed first attempt"): a leak-check block or moved-HEAD stop also starts the retry, which criterion 3 explicitly forbids for repair. The readings differ on whether a blocked prompt gets a second call and whether the existing stop rules remain; criterion 2's refutation does not distinguish them. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-1: criterion 2 now names which failures start the retry and which stops end the run | — |
| F4-1 | [AMBIGUITY] | SPEC | reviewer | spec.md criterion 1; scripts/stage2.py (implement, `read_secret("GLM_KEY")`); tests/test_stage2.py `test_a_changed_file_with_the_glm_key_is_cleaned_and_refused` | Criterion 1 lists "a read of the GLM key" as a refutation in an implement run where every attempt fails, but `implement` without `--stage2-off` always calls `read_secret("GLM_KEY")` before the call to scan changed files for the stored credential, and existing tests require that scan. Reading A: criterion 1 forbids the read, so `implement` must pass no key and the GLM-credential scan/refusal goes away (which no decision records). Reading B: criterion 1 only forbids starting a GLM call; the scan read stays, and the refuting case as written fails on every implement run. (pass: gap) | deepseek-v4.1-flash | taken — criterion 1 no longer counts a read of the GLM key; implement reads it only to scan files for it (stage2.py implement) | — |
| F4-2 | [AMBIGUITY] | SPEC | reviewer | spec.md criterion 17 and Definition of Done; scripts/stage2.py:9-12, 24, 28-29, 15963, 16793, 17081; prompts/04-implement.md:132-145; prompts/06-review.md:65-66; docs/WORKFLOW.md:785-786 | Criterion 17 closes the list of routing places, but that list omits current-route statements that name Codex: the module docstring prose and the `implement`, `draft` and `repair` docstrings of `scripts/stage2.py` (only the `review` docstring and usage lines are named), the Repair paragraph and the Codex/GLM findings paragraph of `prompts/04-implement.md`, the `on the Codex path the runner does both` sentence of `prompts/06-review.md`, and the §3 implement passage of `docs/WORKFLOW.md` ("followed by one fresh Codex retry"). Reading A: the list is exhaustive, those places stay stale and the doctrine test passes; Reading B: all current-route places must change, and the Definition of Done's "passages of the routing places of criterion 17" does not reach them. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F3-1: criterion 17 now names the module docstring and the draft, implement, repair and review docstrings, and every current-model sentence of docs/WORKFLOW.md | — |
| F4-3 | [AMBIGUITY] | SPEC | reviewer | spec.md criteria 8 and 11; scripts/stage2.py `change_diff`, `drop_evidence_files` | Criterion 8 requires the whole change diff against the merge base with only research evidence sidecars excluded, and `change_diff` includes `plans/changes/<name>/findings.md`, which on a re-check already carries earlier `## Phase 4b — loop rows, released` rows. Criterion 11 refutes with "a loop row visible to the verdict call". Reading A: "loop row" means a row of the loop record released after this verdict, so prior released rows in the `findings.md` hunks of the whole diff are allowed; Reading B: no loop row of any round may reach the prompt, so released blocks (or `findings.md`) must be filtered out of the diff despite criterion 8's whole diff. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-3: rows an earlier review released stay in findings.md and the diff; only this review's loop record is kept out | — |
| F4-4 | [AMBIGUITY] | SPEC | reviewer | spec.md criteria 10 and 12; scripts/stage2.py:6075-6119 | Criterion 10 keeps the recording rules for a malformed or failed language replacement, whose notices and reasons are written in thread terms ("came on thread X; thread Y is used", "the language retry of X started a new thread") and are now reached by always-different fresh call ids, while criterion 12 says after a language retry the verdict line names the replacement call's id and the reason names the replaced one. When the replacement fails or is malformed the first verdict stands. Reading A: criterion 12 applies to any language retry, so the block must name a replacement call that produced no verdict; Reading B: it applies only to a valid replacement, and the wording and call-id handling for failed or malformed replacements remain undefined. (pass: gap) | deepseek-v4.1-flash | taken — criterion 12 names the replacement call's id only after a valid replacement; under criterion 10 a failed or malformed one leaves the first verdict and its id, with a notice naming the replacement call | — |
| F4-5 | MINOR | SPEC | reviewer | spec.md criterion 14; scripts/findings_reader.py:905-908; scripts/stage2.py:6096 | Criterion 14 keeps old records' per-model attribution but no criterion governs a new Opus verdict after a valid language retry: the nearest preceding call line carries verb `review (language retry)`, and `LegacyAttributionSource` attributes phase-6 rows only when the nearest verb is exactly `review`, so the replacement verdict's rows are recorded unattributed unless the reader changes. The spec does not say whether such new rows must attribute to `claude-opus-5-5` or may stay unattributed. (pass: gap) | deepseek-v4.1-flash | taken — named as a non-goal: the rows of a replaced verdict stay unattributed, as a replaced Codex verdict's do today (findings_reader.py attributes phase-6 rows only to a review call line) | — |
| F4-6 | [AMBIGUITY] | SPEC | reviewer | spec.md criteria 12 and 13; scripts/stage2.py:5994-6008 | Criterion 13 requires only that a rejected-answer block "naming the call id keeps the answer"; the existing block is headed `## Rejected phase-6 answer — Codex, <date>` and says `(Codex thread: <id>)`, and neither criterion 12 nor criterion 17 governs rejected blocks. Reading A: the block may keep the Codex heading and thread wording while merely adding the call id; Reading B: it must name Opus 5.5 and the call id with no Codex or thread left. Two different recorded blocks pass the criterion as written. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-5: criterion 13 now fixes the rejected block's heading and call-id wording | — |
| F4-7 | [AMBIGUITY] | SPEC | reviewer | spec.md criterion 9 and Open decisions S-1 | S-1 says evidence sidecars stay out of the phase-6 prompt, but criterion 9 requires the patches of every non-merge commit on the repair's first-parent range and the names of every file the whole change touches, without stating whether research evidence sidecars are excluded there. If a repair commit touches a research-evidence sidecar, Reading A (S-1) omits its patch and possibly its name; Reading B (criterion 9 read literally) includes its patch and name. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-9: criterion 9 and S-1 exclude sidecars from the scoped patches and names | — |
| F4-8 | [AMBIGUITY] | SPEC | reviewer | spec.md criterion 17; Open decisions S-9 | S-9 keeps sentences that tell history and adds a dated sentence, so a place in criterion 17 will still mention Codex or GLM historically, while criterion 17's refutation says "or names a model the runner does not start" without the "as that model" qualifier of its first sentence. Reading A: the doctrine test ignores dated historical mentions and checks only current-route statements; Reading B: any mention of Codex or GLM in a listed place fails, contradicting S-9's preserved history sentences. (pass: gap) | deepseek-v4.1-flash | taken — criterion 17 counts only undated statements of a current model; a dated sentence of history is allowed (S-9) | — |
| F5-1 | [AMBIGUITY] | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criterion 10 and S-3; `scripts/stage2.py::language_replacement` | Criterion 10 says that when a verdict is detected as German exactly one fresh language-retry call follows, refuted by "no retry or two retries", while preserving the recording rules and S-3 keeps the first answer saved before any replacement. Today `language_replacement` asks for no replacement when saving that first answer as protected evidence fails and leaves the first verdict standing. Reading A keeps that save-failure path: no retry call is made. Reading B follows criterion 10 literally: a retry call follows even when the evidence save failed, changing the existing failure behavior and leaving the first answer unsaved. The spec does not decide this case. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F2-3: criterion 10 keeps the save-failure branch | — |
| F5-2 | [AMBIGUITY] | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criterion 12 and S-5; `scripts/stage2.py::_review_verdict` | Criterion 12 says the new verdict block "ends with `Phase 6 verdict: opus <call id>, <date>`" and also carries the `Reviewer session:` line. The current block writes the verdict line and then appends `Reviewer session:` after it. Reading A takes "ends with" literally: the verdict line becomes the block's last line, reordering the block. Reading B treats the verdict line as the closing verdict line in today's position, with the session line after it. Tests of the block tail differ between the two. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-12: criterion 12 keeps today's line order | — |
| F5-3 | [AMBIGUITY] | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criteria 10 and 12; `scripts/stage2.py::_review_verdict`, `language_replacement` | Criterion 12 says "after a language retry the verdict line names the replacement call's id and the reason names the replaced one", while criterion 10 keeps the recording rules for a failed or malformed replacement as they are, where the first verdict and its call id stand. Reading A applies the clause only when a valid replacement is recorded. Reading B applies it to every detected-German retry, so even after a failed or malformed replacement the verdict line and reason must name the replacement call, contradicting the standing first verdict. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F4-4: the replacement call's id stands only after a valid replacement | — |
| F5-4 | [AMBIGUITY] | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criterion 17; `prompts/04-implement.md` Repair paragraph and file-tools paragraph; `prompts/06-review.md` Verdict first paragraph; `docs/WORKFLOW.md` "Which change gets what" table | Criterion 17 gives its routing places as a closed list of paragraphs yet omits places that state Codex as the current model: `prompts/04-implement.md` says repair is Codex then Codex then Sonnet and that the phase-6 re-check is a read-only Codex session, and its file-tools paragraph says "a Codex repair attempt may run tests"; `prompts/06-review.md` tells the reviewer "On the Claude path you run release-loop ... on the Codex path the runner does both"; the §4 "Which change gets what" table routes phase 6 to "Codex, a fresh session". Reading A edits only the listed places, so these statements stay stale and contradict criteria 2 to 7. Reading B edits every place naming the current model, a larger edit than the list names. A doctrine test over only the listed places passes under either reading. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F3-1: criterion 17 now covers every current-model sentence, the "Which change gets what" table included | — |
| F5-5 | [AMBIGUITY] | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criterion 9; `scripts/stage2.py::review_scope` | Criterion 9 requires the scoped verdict prompt to carry the repair patches besides the range, file list and addressed rows, but does not say what happens to the existing instruction that tells the reviewer "Read the non-merge commits on its first-parent chain (`git log -p --first-parent --no-merges <span>`)". A Claude route with Read, Grep and Glob cannot run git. Reading A adds the patches and leaves the git instruction in the prompt, so the reviewer is still told to run a command it cannot run. Reading B replaces the git instruction with the supplied patches, changing the prompt text beyond the additions criterion 9 names. (pass: role-free) | deepseek-v4.1-flash | taken — criterion 9: the prompt tells the reviewer to run no command, and today's `git log -p` sentence goes | — |
| F5-6 | [AMBIGUITY] | SPEC | base | `plans/changes/routes-without-codex/spec.md`, Terms "Call id" and criterion 11 | Terms say the runner mints a call id "for each phase-6 call and writes into the verdict block", and Terms define three phase-6 calls including the loop-marks call, which runs after the verdict block is written and must leave it byte-identical under criterion 11. Reading A mints an id per call but records only the id of the call whose answer the block records (the verdict or its replacement). Reading B writes every phase-6 call's id into the verdict block, so the marks call would edit the block and refute criterion 11. (pass: role-free) | deepseek-v4.1-flash | taken — Terms "Call id" and S-4: ids are minted for the verdict call and a language retry; the marks call needs none and writes nothing into the block | — |
| F5-7 | MINOR | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criterion 4 | Criterion 4 states the first implement attempt is Sonnet 5.5 at effort medium, but its refuting case names only "a retry on another model, a retry without the first attempt's diagnostics, or a third model call"; unlike criterion 3 it omits a first attempt on another model or effort. Input: a run whose first attempt is Codex at medium and succeeds, or fails into a Sonnet retry. No listed refuting case fires, so the first-attempt half of the criterion cannot go red. (pass: role-free) | deepseek-v4.1-flash | taken — criterion 4's refutation now names a first attempt on another model or effort | — |
| F5-8 | MINOR | SPEC | base | `plans/changes/routes-without-codex/spec.md`, criterion 16 | Criterion 16 adds "and `failure_patterns` is unchanged" with no baseline and no refuting case. Input: a registry edit that changes a failure_patterns entry while the parity test stays green. No listed refutation fires and a running test cannot reconstruct the prior committed value, so the clause is a statement of intent that cannot go red; it is also unstated whether it means the registry section or the parity test's failure-pattern comparison. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F2-4: the failure_patterns clause moved to Protected areas | — |

Stage-2 call, 2026-12-15: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8257 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-15

Spec fingerprint: sha256:66d436bc181ab39d17723261cf517201a309656c223585a963b31d2e94a40df0

Spec review commit: a15f1652982eb434c133ae6c13dd9ee46b332f8f

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| OP-1 | MAJOR | SPEC | base | spec.md Terms "Slice" and Definition of Done "Special runs"; scripts/stage2.py `review` (`recheck = any(line.startswith("## Phase 6") …)`), `review_scope`, `_preceding_phase6_block`, `phase6_budget`; model-endpoints.yaml `phase6_rechecks: 1` | All four slices write into one `findings.md`. `review` treats any `## Phase 6` line already in that file as making the run a re-check. So the first runner review of slice 2, and of slices 3 and 4, starts as a re-check of the previous slice's block. The spec does not say whether that is intended. Input: slice 2's first `review` after slice 1's hand-recorded block, which holds only `MINOR` rows and a `Reviewed commit:` line. Three things follow that someone would have to decide while building. (a) The session line gives the reason `an earlier ## Phase 6 block makes this a re-check` for a slice nobody has reviewed. (b) Suppose slice 2 continues on the branch after merging main, so slice 1's reviewed commit is on HEAD's first-parent chain. Then `review_scope` cuts the verdict prompt down to "the repair only". It lists slice 1's fixed and taken rows as the rows this repair addressed. On a fresh branch from main the same review reads the whole change instead. (c) In a focused run the runner books this first review as the one ordinary re-check. With `phase6_rechecks: 1`, the re-check after the slice's own repair is then refused unless `--night` or a maintainer `--authorization` is given. Reading A: each slice's first review is a first review (whole change, no budget spent), which needs a rule the runner does not have. Reading B: it is a re-check of the previous slice, with the scope and budget effects above. | Opus | taken — Basis decisions.md#Q-6 (maintainer, restart per slice): spec.md criterion 20, the term Loop restart line, criterion 14, S-11, S-12 and the Definition of Done; slices 2 to 4 start with `release-loop --restart`, and phase 6 reads findings.md only from the last restart line; plan.md rules for every slice, slice 1 and ledger | — |
| OP-2 | [AMBIGUITY] | SPEC | base | spec.md criteria 10 and 13; scripts/stage2.py `_review_verdict` (`mechanism_problem` after `language_replacement`), `mechanism_problem` | The runner refuses six-cell rows that lack a valid `Mechanism:` suffix as "malformed finding output". It then writes a rejected-answer block and records no verdict, and it runs this check after the language retry. Criterion 10 says a "malformed" replacement leaves the first verdict standing, and that a valid one is recorded "under the same contract". Criterion 13 covers only verdict-call answers that are empty or not six-cell. Input 1: a German first answer whose suffixes are correct, and an English replacement in six-cell rows with no suffix. Reading A (today's order): no verdict is recorded, a rejected block keeps the replacement, and the first verdict is gone. If the replacement counts as "malformed", that refutes criterion 10. Reading B: the replacement counts as malformed and the first verdict stands. Input 2: a German first answer without suffixes, and an empty or malformed replacement. Criterion 10 says the first verdict stands, but today's mechanism check then refuses it. Neither criterion says which call id the rejected block names in these cases. | Opus | taken — spec.md criteria 10 and 13 and [DETAIL] OP-2: today's order of checks stays; a replacement that breaks the mechanism contract is invalid, the first verdict stands with its notice, and a refused first answer is named by the verdict call's id; plan.md slice 1 and ledger | — |
| OP-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 9 and S-1; plan.md slice 1 `phase6_diff` ("its header"); scripts/leakcheck.py history scan `--format=commit%x00%H%n%B%n%x00patch` | Criterion 9 has the scoped prompt carry "the patch of every non-merge commit" but does not say what a commit's patch includes. Reading A (`git log -p` form, as in the plan's "its header"): each commit's Author line, with the author's name and e-mail address, plus its date and message, goes into the prompt. Reading B: only the commit id and the diff go in. Under A, the prompt carries personal data that the leak check has never cleared. Its history scan reads only messages and patches, never author fields. A denylist rule for the author's name or address has therefore never matched any file or commit, yet it would now block every scoped re-check before the call, so no verdict is recorded. For the same range the two readings give different prompts and different leak-check results. | Opus | taken — reading B, the orchestrator's direction: spec.md criterion 9, S-1 and [DETAIL] OP-3; a commit enters the prompt as its id and its diff only, no author, e-mail, date or message; plan.md slice 1 `phase6_diff` and ledger | — |
| OP-4 | MINOR | SPEC | base | spec.md criteria 2, 3, 4 and 6, "Refuted by" | The refutations do not cover the retry's model and effort, or a retry that never happens in repair and implement. No listed refutation catches these runs. A draft whose retry runs on Opus 5.5, or on Sonnet 5.5 at `high`: criterion 2 names only the first attempt's model and effort. A repair whose first post-run check fails and which ends without a retry, retries on another model or effort, or makes its first attempt at another effort: criterion 3 lists none of these. An implement run that ends without a retry after a failed post-run check, or retries at another effort: not in criterion 4. A `--stage2-off` attempt at another effort: not in criterion 6. Criterion 1 catches only Codex and GLM. Criterion 16's parity test compares the static route lists, not the calls a run actually makes. So these parts of criteria 2, 3, 4 and 6 cannot fail at run time. | Opus | taken — spec.md criteria 2, 3, 4 and 6: each refutation now names the retry's model and effort, a missing retry and a first attempt at another effort; plan.md ledger | — |
| OP-5 | MINOR | SPEC | base | spec.md criterion 17 (the closed list of routing files); docs/how-it-works.md:74-81; README.md:246-251; scripts/stage2.py:16050 section comment | Criterion 17's closed list leaves out `docs/how-it-works.md`. Its "Who does what" table marks these as active on main: drafting by "Codex, OpenAI"; implement "with one fresh Codex retry"; repair by "Codex; Sonnet 5.5 after two failed checks"; and the final review (6) by "Codex, in a fresh read-only session". The list also leaves out `README.md`, which says Codex does "drafts, repairs, final review", and the `scripts/stage2.py` section comment "The draft - Codex writes phases 2, 2b and 3". After slice 4 these places still name Codex as the current model of every verb. No criterion fails, because criterion 17 checks only the files it lists. | Opus | taken — spec.md criterion 17 and Definition of Done add docs/how-it-works.md, README.md, the line forms of templates/findings.md and the runner's comments; plan.md names each place in the slice of its verb | — |
| OP-6 | [AMBIGUITY] | SPEC | base | spec.md criterion 19 and Protected areas (spec review); docs/WORKFLOW.md:1904-1912 "When Opus fails"; decisions.md Q-5 | Criterion 19 writes rule 1 for "a step's Claude call" that fails because the budget is spent: the lane parks and "no substitute model takes the step". The spec review is also a Claude step. Its runner retries a failed Opus call once, then lets the declared fallback review through Pi on OpenCode Go, and it cannot tell a spent budget from any other nonzero exit. The spec also lists `spec-review` and its declaration as protected. Reading A: rule 1 binds every Claude step, so on a spent budget the spec review must not fall back to Pi, which contradicts the protected spec-review path. Reading B: rule 1 covers only the steps this change moves (draft, implement, repair, phase 6), and the spec review keeps its Pi fallback. Q-5 names only those four steps, but criterion 19 does not limit itself to them, and the two readings give different rule texts. | Opus | taken — reading B, the orchestrator's direction: spec.md criterion 19 and [DETAIL] OP-6; rule 1 covers draft, implement, repair and phase 6, and the spec review keeps its Pi fallback; decisions.md Q-5 unchanged | — |

Stage-2 call, 2026-12-15: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8263 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-15

Spec fingerprint: sha256:65d22c842070f39c4e6cc588a2eba9cbe005d07effea62611c5186cf06195e66

Spec review commit: d586633f14645ab9ce252ee14c06829ba6d52b0a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O3-1 | MAJOR | SPEC | base | spec.md criterion 17, Definition of Done ("Moved in the pull request of the slice that changes the verb") and Non-goals (the Codex branches stay); prompts/04-implement.md:15-17; scripts/stage2.py `implementation_prompt` (`old_boundary`, 14349-14356), `run_attempts` (14886-14889), `implement` routes (15988-15991); tests/test_stage2.py:856 (the test world copies `prompts/`); plan.md slice 3 | Criterion 17 and the Definition of Done move the sentence "(a Codex repair attempt may run tests and `make verify`, never commit)" in `prompts/04-implement.md` with the repair slice, slice 3 (see F3-1 and plan.md slice 3). The runner depends on that exact text. For the Codex endpoint, `implementation_prompt` requires the old sentence exactly once. If it is missing it raises `Refused` "implement prompt command boundary is missing or repeated". `run_attempts` builds the base prompt of every route before the first call, and `implement` keeps its Codex retry route until slice 4. Input: the plan commits slice 3's held edit before slice 3's own `implement` run. Result: from that commit until slice 4's runner change merges, every `implement` without `--stage2-off` is refused before any model call. That includes the implement runs of slice 3 and slice 4. Every implement test that builds the Codex route from the copied `prompts/` also goes red inside slice 3, whose verb is repair. The spec does not choose a way out. The sentence could move with slice 4, but criterion 17 forbids that for a repair sentence. Slice 3 could edit the Codex branch of `implementation_prompt`, but the kept Codex branches and the one-verb slices argue against it. Or slices 3 and 4 could run `implement --stage2-off`. | Opus | taken — the orchestrator's direction, decided from the code: the command-boundary sentence of prompts/04-implement.md stays byte-identical until slice 4's implement attempt and moves after it, with no runner change; spec.md criterion 17, Definition of Done, Non-goals and [DETAIL] O3-1 (the dependency check found no other verbatim runner dependency); plan.md rules, slices 1, 3 and 4 and ledger | — |
| O3-2 | [AMBIGUITY] | SPEC | base | spec.md criteria 10 and 13; [DETAIL] OP-2, last sentence; scripts/stage2.py `_review_verdict` (German check before `mechanism_problem`); plan.md ledger, criterion 13 | Input: the verdict call answers in six-cell rows that are detected as German, and its rows lack a valid `Mechanism:` suffix. An English replacement follows whose rows all carry valid suffixes. Reading A follows criterion 10 ("a valid replacement is recorded in place of the first verdict"), criterion 13 (the mechanism check holds "the verdict that stands after criterion 10") and OP-2's "Today's order of checks stays". Under A the retry runs, the replacement is recorded under the replacement call's id, and the loop rows are released. Reading B follows OP-2's last sentence: "A first answer that breaks the contract is refused whichever replacement follows; its rejected-answer block keeps that first answer". Under B no verdict is recorded, a rejected-answer block keeps the first answer under the verdict call's id, and nothing is released. A third reading applies criterion 10's definition of "valid" to the first answer as well. Then a first answer that breaks the contract is not "valid and detected as German", no retry is asked, and the answer is refused at once. The three readings differ in the number of calls, in whether a verdict exists and in whether the loop is released. | Opus | taken — Reading A, today's order, decided from the code: spec.md criterion 10 is one ordered list of six steps with the outcome of each, criterion 13 holds the rejected block's form, and the last sentence of [DETAIL] OP-2 is corrected; [DETAIL] O3-2; plan.md ledger | — |
| O3-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 10 and S-3; scripts/stage2.py `language_replacement` docstring ("a leak-check block (`Refused`) is not caught here"), `begin_call` and `checked_prompt`; scripts/leakcheck.py:26-38 and 417-419 (prompt text is scanned with every rule, with no `tests/` exemption) | Today the language retry resumes the Codex thread with the constant `LANGUAGE_REMINDER`, so its leak check practically never blocks. After this change the retry prompt carries the reviewer's first answer. `checked_prompt` scans prompt text with every secret rule, because the `tests/` exemption does not apply to prompt text. Input: a valid German verdict with a finding that quotes an invented key from a test fixture. The leak check blocks the retry before it starts. Criterion 10 names three outcomes: an empty replacement, an invalid one, or "a failed replacement call". Reading A: the blocked retry counts as a failed replacement call. The valid first verdict stands with a notice naming the retry's call id, and the loop is released. Reading B, today's code: the `Refused` propagates and the review stops after its full `make verify`. No verdict is recorded and nothing is released. The first answer survives only as local evidence that `findings.md` does not name, which is the trace OP-2 set out to avoid. | Opus | taken — Reading B, today's behaviour: recording the first answer would write the matched text into findings.md, which every later leak check scans; spec.md criterion 10 step 4 says what is and is not recorded; [DETAIL] O3-3; plan.md slice 1 and ledger | — |
| O3-4 | MINOR | SPEC | base | spec.md criterion 20; decisions.md Q-6 ("a loop restart becomes the boundary of the phase-6 history, for every change"); scripts/stage2.py `origin_refusal` (newest `## Phase 6` heading of the whole file; `review` calls it before any call), `record_phase6_exception` (`PHASE6_HEADING.search(text)`, "phase 6 has not reviewed this run yet"), `unresolved_phase6_ids`; scripts/stage2_review_lenses.py commands `authorize` and `night` | Criterion 20 makes four readers stop at the last restart line and leaves three unchanged. Other readers of the newest phase-6 block are on neither list. Input: after slice 2's restart line and before slice 2's first runner review, the orchestrator runs `stage2_review_lenses.py authorize` or `night`. `record_phase6_exception` finds slice 1's block in the whole file, so its guard "phase 6 has not reviewed this run yet" passes. It then records an authorization in the fresh run's budget, and `night` takes `unresolved_phase6_ids` from slice 1's verdict. In the same state, `origin_refusal` can hold slice 2's first review because of an accepted row in slice 1's block. Under Q-6's general rule these readers also stop at the restart line. Under criterion 20's closed list they keep reading the whole file. The spec does not say which. | Opus | taken — the orchestrator's direction, one rule: current-run readers read from the last restart line on, history readers read the whole file, the budget is bounded by its run, the merge gate judges the head; spec.md criterion 20 names every reader found and why; [DETAIL] O3-4; plan.md slice 1 and ledger | — |
| O3-5 | MINOR | SPEC | base | spec.md criterion 12, "Refuted by"; plan.md ledger, criterion 12 | The refutation catches a block that names Codex or a thread, lacks the session line, carries a verdict line enqueue_pr does not recognise, or names the wrong call. None of these catches the following cases: a heading `## Phase 6 — Claude, <date>` or `## Phase 6 — Sonnet 5.5, <date>`, a Reviewer cell other than `Opus`, a no-finding sentence such as `Claude reported no finding.`, a session line placed before the verdict line, or a first review outside a restart whose session line gives the re-check reason. Each of these passes every listed refutation, and `scripts/enqueue_pr.py` still reads the block. So the heading, the Reviewer cell, the no-finding sentence, the line order and the reason required by criterion 12 cannot go red. Only the ledger's test wording ("without its session line after the verdict line") reaches the order. | Opus | taken — spec.md criterion 12 states the session reasons and its refutation names another heading, Reviewer cell or no-finding sentence, the line order and a wrong reason; plan.md ledger | — |
| O3-6 | MINOR | SPEC | base | spec.md criterion 19, "Refuted by"; plan.md ledger `test_night_rule_parks_the_lane_on_a_spent_claude_budget` | Criterion 19 requires rule 1 to say that the lane parks with the reason and goes on when the budget window renews. The refutations name only a substitute model, a question to the maintainer, Codex at capacity as a current case, and reaching the spec review. Input: rule 1 reads "When a Claude call fails on a spent budget, the night run ends and reports", or rule 1 is removed. Neither names a substitute, a question, Codex or the spec review, so both pass every listed refutation and the planned test. Neither parks the lane or resumes it when the window renews. The positive half of the criterion, the rule the maintainer chose in Q-5, cannot go red. | Opus | taken — spec.md criterion 19 is refuted by a missing rule 1 or one without both the park with the reason and the resume when the window renews; plan.md ledger | — |

Stage-2 call, 2026-12-15: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8268 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-15

Spec fingerprint: sha256:43ca551c5ff7a71e00bba7d58288f56d69055692225ffe796c4eb089efc1b579

Spec review commit: 3777ba6cce2432ad2077aec62db0c283dd08fb76

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O4-1 | MAJOR | SPEC | base | spec.md criterion 19 and Non-goals (the runner park mechanism); scripts/stage2.py `review` (the re-check is booked through `record_phase6_review` and `save_phase6_budget` before `_review_verdict`); scripts/stage2_review_lenses.py `phase6_refusal`; docs/WORKFLOW.md:2087 | Criterion 19 says that when phase 6's Claude call fails on a spent budget, the lane parks and goes on once the window renews. It also says no substitute model takes the step and no question goes to the maintainer. A re-check cannot do both. `review` books the re-check in the run's phase-6 store before the verdict call. Nothing releases that booking when the call fails: no handler surrounds `_review_verdict`, and no code backs WORKFLOW's "released when no verdict follows". Input: a focused run with `phase6_rechecks: 1`. The first review and the repair are done, and the re-check's Opus call exits on the spent window. When the lane goes on, `review` refuses before any call: "the ordinary re-check budget of 1 is spent; stop with unresolved rows and a concrete proposal, or ask the maintainer". Only `--night` evidence or a maintainer `--authorization` lets it run. Three other failures spend the booking the same way: a leak-check refusal of the new prompt that carries the diff, a timeout, and a prompt too large for the model (S-1). The spec does not say which of these holds: the runner releases a booking whose call recorded no verdict; rule 1 spends the night exception; or this case parks for the maintainer after all. Each choice needs a different rule text and different runner code. | Opus | taken — a known limit, not a fix: plan.md "Known limits" names the spent booking, the budget of one, and what decides when the lane goes on; criterion 19 stays as written; follow-up bead proposed (Release a phase-6 re-check booking when no verdict follows). MAJOR, so no [DETAIL] in spec.md: an ineligible detail line would end the exception that releases O4-3 and O4-4 | — |
| O4-2 | MAJOR | SPEC | base | spec.md criterion 9 and S-1; scripts/stage2.py `review_scope` ("One part stays whole-change: the guard-test instruction below covers every guard test of the change"), `PHASE6_GUARD_INSTRUCTION`, `PHASE6_GUARD_EVIDENCE` | A scoped re-check keeps the whole-change guard-test duty. The call must read every guard test the change adds or changes "from the test's source and the implementation diff" and write one `Guard evidence:` line for each. Criterion 9 gives the call only two inputs for this: the repair commits' diffs and the bare names of the files the whole change touches. The Opus call cannot run git, whereas Codex ran `git diff` itself. Input: a change whose first commits add two guard tests to tests/test_stage2.py, which already mentions `STAGE2_PLANT_FAULT` 49 times, followed by a MINOR-only repair in another file. The reviewer sees `tests/test_stage2.py` in the list but cannot tell which of its guard tests the change added or changed, and it has no implementation diff for them. It either writes evidence for every guard test in the file or misses the two new ones. Nothing checks the evidence lines against the change, so the gap goes unnoticed. The spec does not decide what the scoped prompt carries for this duty: the whole-change hunks of the test files, the whole diff, or a guard duty narrowed to the repair. | Opus | taken — Reading b, decided from the code: plan.md slice 1 gives a scoped re-check the filtered whole-change diff under its own heading for the guard-test duty, which stays whole-change (review_scope); criterion 9 does not exclude it; ledger entry of criterion 9 extended. MAJOR, so no [DETAIL] in spec.md | — |
| O4-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 11 and S-7; scripts/stage2.py `run_work_model` ("the answer is empty"), the loop-marks call in `review`, `parse_marks`, `fill_marks` | Criterion 11 gives two outcomes: if the marks call fails, every released row keeps `—`; a row the marks answer does not mark gets `no answer`, "as today". It does not say where an empty marks answer belongs. Today `run_codex` hands an empty answer back, and `fill_marks` writes `no answer` into every row. `run_work_model` treats an empty answer as a failed call unless the caller passes the keyword of S-7, and S-7 names that keyword only for the review's rejected-answer record. Reading A: the marks call passes the keyword too, so every row reads `no answer`, as today. Reading B: the marks call keeps the default, the empty answer counts as a failed call, and every row keeps `—`. Input: one released loop row and an empty marks answer. A test of criterion 11 expects `no answer` under A and `—` under B. | Opus | answered — [DETAIL] O4-3 in spec.md: Reading A, an empty marks answer leaves `no answer` in every released row, as today; plan.md slice 1 and ledger | — |
| O4-4 | [AMBIGUITY] | SPEC | base | spec.md S-11 and Definition of Done "Special runs"; scripts/stage2.py `record_key` (a digest of `root.resolve()`), `remove_loop_record` (keeps `phase6.json` and `mechanism-links.json`), `mechanism_link_refusal`; AGENTS.md:153-155 and docs/WORKFLOW.md:1953 (`<main checkout>/.claude/worktrees/<change>`) | S-11 keeps slice 1's `mechanism-links.json` away from slices 2 to 4 by running each of them in "a fresh worktree". The record directory is keyed only by the change name and a digest of the worktree's resolved path. By the repository's convention a change's worktree sits at `.claude/worktrees/<change>` and is removed after the merge, and the `session` verb accepts no other root. Reading A: a fresh worktree is a new checkout at the conventional path `.claude/worktrees/routes-without-codex`, made after slice 1's checkout there is removed. Its record key is then slice 1's, so slice 1's `mechanism-links.json` and `phase6.json` stand in the slice's record directory. A repeated phase-6 row id such as `P6-1` can then meet slice 1's link in `mechanism_link_refusal`, which is exactly the hazard S-11 names. Reading B: each slice's worktree sits at a path no earlier slice used, so its key is new and no store carries over. The spec does not say which reading holds, and only B gives the isolation S-11 relies on. | Opus | answered — [DETAIL] O4-4 in spec.md: Reading B, slice n runs in .claude/worktrees/routes-without-codex-slice-n, a path no earlier slice used, so its record key is new; plan.md rules | — |

Stage-2 call, 2026-12-15: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1731 files, 8277 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +159 -119
> - `tests/test_model_endpoints.py` +5 -7
> - `tests/test_model_registry_admission.py` +2 -2
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> failed: malformed finding output: expected six-cell findings or exactly 'No finding.'
> ______________________ test_scoped_recheck_repair_inputs _______________________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7410/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def test_scoped_recheck_repair_inputs(world: World) -> None:
>         """Criterion 13. Planted fault: the range or a file is missing, a rejected, moved or older row is given, or a
>         diff is written into the prompt."""
>         older = scope_block([scope_row("F-0", finding="DROP-OLDER Mechanism: older")], "1" * 40)
>         base = scope_world(
>             world,
>             [
>                 scope_row("F-1", finding="KEEP-FIXED Mechanism: one"),
>                 scope_row("F-2", status="taken — test_a", finding="KEEP-TAKEN Mechanism: two"),
>                 scope_row("F-3", status="rejected — not a defect", finding="DROP-REJECTED Mechanism: three"),
>                 scope_row("F-4", status="rejected — moved to bead demo-a1", finding="DROP-MOVED Mechanism: four"),
>             ],
>             before=(older,),
>         )
>         head = scope_commit(world, "src/second.py", "SECOND = 1\n")
> >       prompt, _line = scope_review(world)
>
> tests/test_stage2.py:40075: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7410/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> answers = (), seen = 0
> @py_assert1 = <bound method World.run of World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mi...--|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')>
>
>     def scope_review(world: World, *answers: str) -> tuple[str, str]:
>         """Run `review`; returns the verdict call's prompt and its call line."""
>         seen = len(world.calls("codex"))
>         world.script(codex=[codex_ok("T9", answer) for answer in answers or ("No finding.",)])
>         commit_review_findings(world)
> >       assert world.run("review") == 0
> E       AssertionError: assert 1 == 0
> E        +  where 1 = run('review')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7410/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:39832: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> review: full `make verify` green on b0ada8814b97 before the reviewer starts
> review: scoped re-check of 86d85cd230e4e4a00eb1aa5cbcd9dae82c0cbb97..b0ada8814b97585fea8a328a11afb8e1db820812; files: `plans/changes/demo/findings.md`, `src/app.py`, `src/second.py`
> INFO  (1):
>   - leak check clean: 35 files, 6 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] free disk 174.6 GiB at or above the 0.0 GiB floor; starting
> failed: malformed finding output: expected six-cell findings or exactly 'No finding.'
> __________________ test_no_loop_row_reaches_the_verdict_call ___________________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7410/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def test_no_loop_row_reaches_the_verdict_call(world: World) -> None:
>         world.write_record([("L1-1", "taken — test_a", "no")], finding="LOOPMARK-7")
>         world.script(marker="LOOPMARK-7", codex=[codex_ok("T1", rows(1)), codex_ok("T1", "L1-1: agree")])
>         commit_review_findings(world)
> >       assert world.run("review") == 0
> E       AssertionError: assert 1 == 0
> E        +  where 1 = run('review')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7410/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:11819: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> review: full `make verify` green on 980d15a58b22 before the reviewer starts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] free disk 174.6 GiB at or above the 0.0 GiB floor; starting
> failed: malformed finding output: expected six-cell findings or exactly 'No finding.'
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_phase6_keeps_rejected_answer_evidence - Ass...
> FAILED tests/test_stage2.py::test_scoped_recheck_repair_inputs - AssertionErr...
> FAILED tests/test_stage2.py::test_no_loop_row_reaches_the_verdict_call - Asse...
> 3 failed, 13 passed in 11.86s
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_stage2.py::test_current_run_readers_stop_at_the_last_restart` (not yet written)
> `tests/test_stage2.py::test_draft_runs_sonnet_twice_and_stops` (not yet written)
> `tests/test_stage2.py::test_history_readers_keep_rows_before_a_restart` (not yet written)
> `tests/test_stage2.py::test_implement_runs_sonnet_twice_and_stops` (not yet written)
> `tests/test_stage2.py::test_night_rule_parks_the_lane_on_a_spent_claude_budget` (not yet written)
> `tests/test_stage2.py::test_old_codex_phase6_records_still_read` (not yet written)
> `tests/test_stage2.py::test_phase6_after_a_loop_restart_is_a_first_review` (not yet written)
> `tests/test_stage2.py::test_phase6_calls_run_opus_read_only_without_codex` (not yet written)
> `tests/test_stage2.py::test_phase6_failed_marks_call_keeps_verdict_and_release` (not yet written)
> `tests/test_stage2.py::test_phase6_first_answer_without_mechanism_is_refused_under_its_call_id` (not yet written)
> `tests/test_stage2.py::test_phase6_language_retry_is_one_fresh_call_with_the_first_answer` (not yet written)
> `tests/test_stage2.py::test_phase6_loop_marks_call_is_fresh_and_carries_verdict_and_diff` (not yet written)
> `tests/test_stage2.py::test_phase6_recheck_after_a_restart_reads_only_its_own_blocks` (not yet written)
> `tests/test_stage2.py::test_phase6_refused_language_retry_writes_nothing` (not yet written)
> `tests/test_stage2.py::test_phase6_replacement_repairs_a_first_answer_without_mechanism` (not yet written)
> `tests/test_stage2.py::test_phase6_replacement_without_mechanism_keeps_the_first_verdict` (not yet written)
> `tests/test_stage2.py::test_phase6_scoped_recheck_prompt_carries_the_repair_patches` (not yet written)
> `tests/test_stage2.py::test_phase6_verdict_block_names_opus_and_its_call_id` (not yet written)
> `tests/test_stage2.py::test_phase6_verdict_steps_record_each_failure` (not yet written)
> `tests/test_stage2.py::test_phase6_whole_review_prompt_carries_the_uncut_diff` (not yet written)
> `tests/test_stage2.py::test_repair_runs_sonnet_twice_and_stops` (not yet written)
> `tests/test_stage2.py::test_routing_places_name_the_draft_route` (not yet written)
> `tests/test_stage2.py::test_routing_places_name_the_implement_route` (not yet written)
> `tests/test_stage2.py::test_routing_places_name_the_phase6_route` (not yet written)
> `tests/test_stage2.py::test_routing_places_name_the_repair_route` (not yet written)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/routes-without-codex/attempt-1-20261215T220115896697Z-8ff50a4f.md
> ```

Stage-2 call, 2026-12-15: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1731 files, 8279 commits, 12 rules.

Stage-2 call, 2026-12-15: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1731 files, 8280 commits, 12 rules.

> Attempt 1 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +48 -43
> - `docs/how-it-works.md` +1 -1
> - `plans/changes/routes-without-codex/plan.md` +7 -7
> - `scripts/stage2.py` +127 -113
> - `tests/test_model_endpoints.py` +3 -6
> - `tests/test_model_registry_admission.py` +2 -2
> - `tests/test_stage2.py` +471 -362
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_stage2.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7432/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x106a5a1e0>
> capsys = <_pytest.capture.CaptureFixture object at 0x106a12c30>
> case = 'language-retry'
>
>     @pytest.mark.parametrize(
>         "case", ["implement", "implement-off", "repair", "draft", "explore", "review", "language-retry", "loop-marks"]
>     )
>     def test_work_call_timeout_restores_and_retries(
>         world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], case: str
>     ) -> None:
>         """Criterion 9. Planted fault: edits stay, draft skips a route, implement continues, or a retry loses the verdict."""
>         head = git(world.root, "rev-parse", "HEAD")
>         if case in ("implement", "implement-off", "repair"):
>             verb = "repair" if case == "repair" else "implement"
>             covered_world(world, verb)
>             head = git(world.root, "rev-parse", "HEAD")
>             spy = LaunchSpy(monkeypatch, stop=lambda _n: True, before=plant_stray_edits(world))
>             options = ("--stage2-off", "maintainer decided") if case == "implement-off" else ()
>             assert world.run(verb, "demo", *options) == 1
>             error = capsys.readouterr().err
>             # Restart advice only where today's failed-call path gives it: a normal route.
>             assert (stage2.RESTART_IMPLEMENT_ADVICE in error) == (case == "implement")
>             assert (world.root / "src" / "app.py").read_text(encoding="utf-8") == "value = 1\n"
>             assert not (world.root / "src" / "stray.py").exists()
>             assert git(world.root, "rev-parse", "HEAD") == head
>             assert len(spy.of(COVERED_PROGRAM[verb])) == 1, "another route started"
>         elif case == "draft":
>             covered_world(world, "draft")
>             head = git(world.root, "rev-parse", "HEAD")
>             spy = LaunchSpy(monkeypatch, stop=lambda n: n == 1, before=plant_stray_edits(world))
>             assert world.run("draft") == 0
>             assert len(spy.of("codex")) == 2, "the next route was skipped"
>             assert (world.root / "src" / "app.py").read_text(encoding="utf-8") == "value = 1\n"
>             assert not (world.root / "src" / "stray.py").exists()
>             assert git(world.root, "rev-list", "--count", f"{head}..HEAD") == "1"
>         elif case == "explore":
>             covered_world(world, "explore")
>             LaunchSpy(monkeypatch, stop=lambda _n: True)
>             assert world.run("explore") == 1
>             assert "## Runner exploration" not in world.research.read_text(encoding="utf-8")
>         elif case == "review":
>             covered_world(world, "review")
>             LaunchSpy(monkeypatch, stop=lambda _n: True)
>             assert world.run("review") == 1
>             text = world.text()
>             assert "## Phase 6" not in text and "Phase 6 verdict:" not in text
>         elif case == "language-retry":
>             spy = LaunchSpy(monkeypatch, stop=lambda n: n == 2)
>             steps = [opus(GERMAN_ANSWER), opus("L1-1: agree")]
>             assert run_language_review(world, steps, record=True) == 0
>             text = world.text()
>             block = verdict_block(text)
>             assert GERMAN_FINDING[0][:30] in block, "the first verdict was lost"
>             notice = next(line for line in block.splitlines() if line.startswith("Language notice:"))
> >           assert "replacement call failed" in notice and "the review call limit of 30 minutes" in notice
> E           AssertionError: assert ('replacement call failed' in 'Language notice: the first verdict was detected as non-English; the replacement call 3b1d8f3211e5 failed (claude was ...ted local evidence at `<git-dir>/stage2/attempts/demo/attempt-1-phase6-language-fbcb7f4e1799-2026-12-15T22-34-03Z.md`.')
>
> tests/test_stage2.py:43570: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> review: full `make verify` green on 7caf651c0a0a before the reviewer starts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> review: verdict appended to plans/changes/demo/findings.md; call opus fbcb7f4e1799
> release-loop: 1 loop rows appended to plans/changes/demo/findings.md
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> review: 1 of 1 loop rows marked
> ----------------------------- Captured stderr call -----------------------------
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] free disk 174.5 GiB at or above the 0.0 GiB floor; starting
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_codex_repair_doctrine_and_endpoint_remarks_agree
> FAILED tests/test_stage2.py::test_work_call_timeout_restores_and_retries[language-retry]
> 2 failed, 202 passed in 40.30s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/routes-without-codex/attempt-1-20261215T222000741348Z-7c56e9b8.md
> ```

Loop restarted: 2026-12-16 after round 0 — superseded record routes-without-codex@509d394e (rounds 0, archived at ${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2-superseded/routes-without-codex@ce04225b@2026-12-16T10-10-55Z/routes-without-codex@509d394e), audit calls 0 — decisions.md#Q-7: slice 1 is cut into three pull requests; the run over the whole slice-1 diff is archived, and 1a's loop starts fresh

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8319 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8320 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8320 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8320 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8324 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8324 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8324 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8324 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8325 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8326 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8342 commits, 12 rules.

Loop attempt: 2026-12-16 — no round was written; the review-loop calls above consumed no stage; audit calls: 4

deepseek-v4.1-flash failed: pi call failed: exit 1 (terminated: read ETIMEDOUT); retried once on the same input

mimo-v2.6-pro failed: pi call failed: exit 1 (terminated: read ETIMEDOUT); retried once on the same input

mimo-v2.6-pro failed: /Users/mikypiky/coding-harness/.claude/worktrees/routes-without-codex-1a/tools/pi/pi was stopped by the round time limit of 45 minutes (728 seconds were left for this call); the round time limit expired; no substitute starts

mimo-v2.6-pro failed: /Users/mikypiky/coding-harness/.claude/worktrees/routes-without-codex-1a/tools/pi/pi was stopped by the round time limit of 45 minutes (728 seconds were left for this call); no eligible substitute answered

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-1: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-2: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gpt-6-luna-decision: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/jev-1.14: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

The answers of deepseek-v4.1-flash are saved with the run; the next call resumes this round on the same input without calling them again.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8342 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8343 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1736 files, 8354 commits, 12 rules.

> Attempt 1 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/routes-without-codex/plan.md` +2 -0
> - `scripts/stage2.py` +64 -27
> - `tests/test_stage2.py` +173 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/routes-without-codex/plan.md, plans/changes/routes-without-codex/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 163 lines of this gate left out …]
> E       AssertionError: a launched re-check must remain spent even without a verdict
> E       assert 0 == 2
> E        +  where 0 = run('review')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-n541qe0k/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:40495: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> review: full `make verify` green on 80e8c0494ead before the reviewer starts
> INFO  (1):
>   - leak check clean: 35 files, 4 commits, 1 rules, 1 prompt texts
> review: verdict appended to plans/changes/demo/findings.md; call opus fe107fe6de42
> release-loop: 1 loop rows appended to plans/changes/demo/findings.md
> INFO  (1):
>   - leak check clean: 35 files, 4 commits, 1 rules, 1 prompt texts
> review: 1 of 1 loop rows marked
> review: full `make verify` green on 17d4a72b98ea before the reviewer starts
> review: whole change, the re-check could not be narrowed: the preceding round has a row that is not exactly MINOR or is an ambiguity: X1
> INFO  (1):
>   - leak check clean: 35 files, 5 commits, 1 rules, 1 prompt texts
> review: returning mechanism: x1-mechanism (first seen in X1)
> review: full `make verify` green on 17d4a72b98ea before the reviewer starts
> review: whole change, the re-check could not be narrowed: the preceding round has a row that is not exactly MINOR or is an ambiguity: X1
> INFO  (1):
>   - leak check clean: 35 files, 5 commits, 1 rules, 1 prompt texts
> review: returning mechanism: x1-mechanism (first seen in X1)
> review: verdict appended to plans/changes/demo/findings.md; call opus 7108557a5340
> ----------------------------- Captured stderr call -----------------------------
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] free disk 170.0 GiB at or above the 0.0 GiB floor; starting
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] free disk 170.0 GiB at or above the 0.0 GiB floor; starting
> failed: the head or working tree changed during phase 6 review; no verdict was recorded
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] free disk 170.0 GiB at or above the 0.0 GiB floor; starting
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=19980) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30484: DeprecationWarning: This process (pid=19979) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_lost_phase6_verdict_spends_recheck - Assert...
> 1 failed, 9767 passed, 17 skipped, 6 warnings in 1273.23s (0:21:13)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 151965 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/routes-without-codex/attempt-1-20261216T204147861346Z-1751f3ef.md
> ```

Stage-2 call, 2026-12-16: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1736 files, 8356 commits, 12 rules.

Runner restoration, 2026-12-16: repair · attempt 1 · route stage-1 — lifecycle fields: plans/changes/routes-without-codex/plan.md, plans/changes/routes-without-codex/spec.md — unchanged

## Phase 6 — Opus 5.5 reviewer agent, 2026-12-17

Reviewer: Claude Opus 5.5 through Claude Code's read-only `reviewer` agent, started by the orchestrating session in a fresh context without the author's reasoning, in place of the runner's Codex review (the Codex subscription ended on 2026-12-15; until piece 1a of this change is merged, phase 6 runs through this agent); it ran no tests, and its review ended on 2026-12-17 by the local date (Europe/Berlin), the date form the runner writes. Recorded here by hand by the orchestrating sub-agent from the findings the orchestrating session relayed; the reviewer's three findings are rows R1a-1 to R1a-3, and row R1a-4 comes from a side note of the reviewer.

What it found: piece 1a at the reviewed commit below, after the full `make verify` of job 20261216T222431Z-806be6 on that commit (green: 9768 passed, 17 skipped). No BLOCKER and no MAJOR. It agreed with the rejection of L2-4 and L4-1 (criterion 9 binds the prompt; `listed` against `shown` at `scripts/stage2.py:6561-6566`). It noted, as no row, that `drop_evidence_files` is shared with the review loop's `lens_input` and `paid_review_diff`, with an effect only toward dropping more sidecars; and, as a side note in its by-hand-path section, that the `review` docstring at `scripts/stage2.py:6629-6631` still says a booked re-check is "released when no verdict follows", against `plan.md` ("A failed phase-6 re-check spends its booking"); that note is row R1a-4.

Measured for R1a-1 by the recording sub-agent on 2026-12-17, git 2.56.0, in a scratch repository: under `diff.noprefix=true` the header `diff --git a/f.txt b/f.txt` of `git diff <base>` reads `diff --git f.txt f.txt`, under `diff.mnemonicPrefix=true` it reads `diff --git c/f.txt w/f.txt` (`1/` and `2/` for `git diff --no-index`), and under `diff.srcPrefix=x/` with `diff.dstPrefix=y/` it reads `diff --git x/f.txt y/f.txt`; the `+++` line changes the same way. `git diff-tree -p` keeps `a/` and `b/` under all three. With `--src-prefix=a/ --dst-prefix=b/`, `git diff <base>` and `git diff --no-index` keep `a/` and `b/` under all three. This repository sets no `diff.*` key (`git config --get-regexp '^diff\.'`, same day).

Correction, 2026-12-17, by the recording sub-agent on the orchestrating session's decision: the first recording of this block gave R1a-1 a fifth Where place, `scripts/stage2.py:6629`, which the reviewer did not name, carried the docstring fix in R1a-1's remedy, wrote single lines for the reviewer's ranges `scripts/stage2.py:8420-8422` and `scripts/stage2.py:6605-6608`, and named three configs as R1a-1's test cases; repair attempt 1 (job 20261216T231715Z-54625f) then failed the runner's rule of one failing case per listed place (3 cases, 5 places). R1a-1 now lists exactly the reviewer's four places, its Status names one failing case per listed place, and the docstring is its own row R1a-4.

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R1a-1 | MINOR | MAINT | base | scripts/stage2.py:8360, scripts/stage2.py:8403, scripts/stage2.py:8420-8422, scripts/stage2.py:6605-6608 | A user git config that changes the diff prefixes (`diff.noprefix`, `diff.mnemonicPrefix`, `diff.srcPrefix` and `diff.dstPrefix`) takes the `a/` and `b/` prefixes off the headers of `change_diff`'s porcelain `git diff`, so `_diff_header_paths` returns no path and the filter fails open: `drop_evidence_files` keeps an evidence sidecar's section, and `phase6_diff`'s list of the files the whole change touches silently omits the file; `_changed_paths` reads the same headers through `diff_header_path` (by reading). The measurement above confirms the header change for all three configs. Remedy: add `--src-prefix=a/ --dst-prefix=b/` to `change_diff`'s flags and to any other diff whose headers feed `_diff_header_paths` or `diff_header_path`, with a test that sets such a config in its repository and fails without the flags. Mechanism: diff-prefix-config-fails-open; Choke point: scripts/stage2.py:8360 | opus-5.5-reviewer-agent | fixed — tests/test_stage2.py::test_phase6_diff_headers_survive_a_user_prefix_config |  |
| R1a-2 | MINOR | SPEC | base | docs/WORKFLOW.md:797, docs/WORKFLOW.md:799 | In "The spec review improves the spec first", the sentence "It measures the code against the revised spec and first checks that its 2a rows arrived there." now follows "A recorded Codex 2a session (…) is no longer resumed since 2026-12-15 (§4).", so its subject reads as that Codex session and Codex as phase 6's reviewer; the check it states is also already stated at line 797. Remedy: make the subject "The phase-6 call", or delete the repeated sentence. Mechanism: stale-subject-after-edit; Choke point: docs/WORKFLOW.md:799 | opus-5.5-reviewer-agent | fixed — not a test — `docs/WORKFLOW.md` now names the phase-6 call as the subject, and the repeated 2a-rows sentence is gone, so the check is stated once. |  |
| R1a-3 | MINOR | MAINT | base | plans/changes/routes-without-codex/spec.md:4, plans/changes/routes-without-codex/plan.md:4 | `spec.md` and `plan.md` still declare `implementation_status: none` although piece 1a is built. Remedy: set both to `partial` by hand as the last step after the runner's final attempt, regenerate `plans/INDEX.md`, and check `plans_registry.py --check`. Mechanism: lifecycle-field-stale | opus-5.5-reviewer-agent | fixed — not a test — I changed no lifecycle field; as the row decides, the orchestrator still has to set `implementation_status: partial` in `spec.md` and `plan.md` by hand after the runner's last attempt, then regenerate `plans/INDEX.md` and run `plans_registry.py --check`. |  |
| R1a-4 | MINOR | MAINT | base | scripts/stage2.py:6629-6631 | Source: the reviewer's side note in its by-hand-path section, not one of its three findings. The `review` docstring says the route of a re-check "is booked before the call, released when no verdict follows", but no code releases the booking, and `plan.md` ("A failed phase-6 re-check spends its booking") keeps it spent. Remedy: correct that sentence so a booking stays spent when no verdict follows. Mechanism: docstring-says-booking-released | opus-5.5-reviewer-agent | fixed — not a test — the `review` docstring now says a booked re-check stays spent when no verdict follows. |  |

Reviewed commit: 9daa02b96d8f03f9a6c92f356d513dcc10677ec1

Phase 6 verdict: Opus 5.5 reviewer agent, 2026-12-17

Stage-2 call, 2026-12-17: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1741 files, 8364 commits, 12 rules.

> Attempt 1 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +3 -3
> - `scripts/check_review_formalities.py` +2 -1
> - `scripts/stage2.py` +11 -6
> - `tests/test_stage2.py` +23 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/routes-without-codex/plan.md, plans/changes/routes-without-codex/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - R1a-1: the anchors' runs show 3 distinct failing case(s), but the Where cell lists 5 places; every place needs its own failing case on the baseline or planted run
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/routes-without-codex/attempt-1-20261216T231815781713Z-93790a6d.md
> ```

Stage-2 call, 2026-12-17: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1741 files, 8371 commits, 12 rules.

Runner restoration, 2026-12-17: repair · attempt 1 · route stage-1 — lifecycle fields: plans/changes/routes-without-codex/plan.md, plans/changes/routes-without-codex/spec.md — unchanged

Note, 2026-12-17, for re-check row N2: R1a-3's Status above says the orchestrator "still has to set" `implementation_status: partial` in `spec.md` and `plan.md`; commit 70f9e81da set it by hand after the runner's last attempt and regenerated `plans/INDEX.md`. The Status cell stays as the runner booked it.

## Phase 6 — Opus 5.5 reviewer agent, 2026-12-17

Reviewer: Claude Opus 5.5 through Claude Code's read-only `reviewer` agent, started by the orchestrating session in a fresh context as the re-check after the first phase-6 block of this day; it ran no tests and had no git access. Scope: rows R1a-1 to R1a-4 and the diff 9daa02b96..70f9e81da. Recorded here by hand by the orchestrating sub-agent from the result the orchestrating session relayed; the reviewer's two new notes are rows N1 and N2 below. The reviewer labelled N1 `TEST` and N2 `DOC`; the table uses the template's two dimensions.

What it found: R1a-1 to R1a-4 resolved, and the change to `scripts/check_review_formalities.py` correct and in scope; no BLOCKER and no MAJOR, two MINOR notes.

- R1a-1: every producer that feeds `_diff_header_paths` or `diff_header_path` is pinned (`change_diff` at `scripts/stage2.py:8364`, its `--no-index` branch included; `phase6_diff`'s `diff-tree` at `scripts/stage2.py:6605`; `scripts/check_review_formalities.py:186`; `free_diff` for consistency), and each of the four test cases would fail without the flags (reasoned, not run). `_diff_header_paths` still returns no path silently (`scripts/stage2.py:8409-8410`), reachable only through a `focused_input` stored before the fix by a user with such a config: defence in depth, optional hardening. That the flags override the three config keys it reasoned from git's documented behaviour, not measured; the measurement in the first block of this day (git 2.56.0) agrees.
- R1a-2 resolved at `docs/WORKFLOW.md:799-800`; R1a-3 at `spec.md:4`, `plan.md:4` and `plans/INDEX.md:1118` and `:1120`; R1a-4 at `scripts/stage2.py:6633-6634`, which matches `plan.md:143`.
- Noted, not rows: the new test's docstring says "Planted fault" although it is no guard test (`tests/test_stage2.py:40233`), and the wording stays by the orchestrating session's decision; `scripts/check_review_formalities.py:186` lacks `--no-color` and `--no-ext-diff` (there before this change, another mechanism, not measured).

Settled together by the orchestrating session on 2026-12-17, as MINOR rows: N1 is not repaired in 1a and goes to bead coding-harness-mwzv.18 ("check_review_formalities: test that the diff prefix flags hold under user git config", created 2026-12-17), which also carries the `--no-color` note and the sentence at `docs/WORKFLOW.md:2088` that a re-check is "released when no verdict follows". N2 is settled by the dated note above this block, without rewriting R1a-3's Status cell. The Origin `fix-r2` of both rows is the recording sub-agent's reading: the second accepted repair, 6a09928d4, wrote the flags at `scripts/check_review_formalities.py:186` and R1a-3's Status. This settlement stands here and not in `decisions.md`, because after the reviewed commit only record-only commits to this file or `plans/INDEX.md` may follow (`scripts/enqueue_pr.py`, `commit_problems`).

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| N1 | MINOR | MAINT | fix-r2 | scripts/check_review_formalities.py:186 | No test sets a diff-prefix config for this gate or fails without its `--src-prefix=a/ --dst-prefix=b/` flags. Mechanism: gate-prefix-flags-untested | opus-5.5-reviewer-agent | rejected — follow-up: bead coding-harness-mwzv.18, a test that the diff prefix flags of check_review_formalities hold under user git config; not repaired in 1a by the orchestrating session's decision of 2026-12-17 |  |
| N2 | MINOR | MAINT | fix-r2 | plans/changes/routes-without-codex/findings.md:658 | R1a-3's Status still says the orchestrator "still has to set" `implementation_status: partial`, although commit 70f9e81da did it. Mechanism: stale-booking-text | opus-5.5-reviewer-agent | fixed — not a test — a dated note of 2026-12-17 above this block records that 70f9e81da set the field by hand; R1a-3's Status cell stays as the runner booked it |  |

Reviewed commit: 70f9e81da7b6708139ee97fc6d4dc332cb7b39f5

Phase 6 verdict: Opus 5.5 reviewer agent, 2026-12-17
