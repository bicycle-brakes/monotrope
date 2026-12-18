---
title: "Plan — routes-without-codex"
status: draft
implementation_status: partial
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-363r.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-routing]
---

# Plan — routes-without-codex

```text
For you: The runner drafts, implements and repairs on Sonnet 5.5 and reviews phase 6 on Opus 5.5; no verb waits on Codex or GLM.
Done when: Per slice, the registry parity test and that slice's new tests pass and make verify is green; slice 2's phase 6 is the runner's first Opus review.
Appetite: 12 hours for phase 4 across the four slices, repairs included; stop at the limit.
Not now: Removing the Codex code path, the ADR wording, the Ember seat, a writing Pi route, routes read from the registry, a probe before review.
Pre-mortem: suppose it failed: most likely because slice 3's repair tests (186 red) outran one 60-minute attempt.
Starts unless you say stop.
```

No `design.md`: a `bounded` change never runs phase 2b (`prompts/02b-design.md`, decision D-14). The explore call ran on route `haiku`, endpoint `claude-code-plan`, model `claude-haiku-5-5`, not as a Stage-1 fallback (`research.md`).

## The cut

One attempt cannot carry this change. Measured on commit 6cf866d18 (2026-12-15) in a copy outside the worktree: changing only the route lists of `draft`, `implement` and `repair` turns 556 test cases red that pass without it (repair 186 test functions, implement 82, draft 60, others 15; 195 of them script or assert Codex in their own body, the rest through shared helpers). Phase 6 was not patched; 71 review tests script or assert Codex. An attempt has 60 minutes (`call_limits.implement`) and file tools only.

So the change runs in four slices, one verb each, in this order (`spec.md`, S-10; `decisions.md#Q-3`). Slice 1 takes three `implement` runs and three pull requests, 1a, 1b and 1c (below; `decisions.md#Q-7`), the others one run and one pull request each: six pull requests, each with its own loop and its own phase 6. 1a and slices 2 to 4 are decision pull requests; 1b and 1c touch no human-decided file. The phase 6 of 1a, 1b and 1c is given by the Opus `reviewer` agent and recorded by the orchestrator, from slice 2 on by the runner's `review` verb (`decisions.md#Q-4`):

1. **review** — phase 6 has no route that runs today, and every later slice needs it.
2. **draft** — no draft route runs today; phases 2 to 3 are written by hand meanwhile.
3. **repair** — `repair --stage2-off` runs on Sonnet meanwhile.
4. **implement** — its first route is Sonnet already; only the fallback changes. Until slice 4 has merged, a normal `implement` run still falls back to Codex after a failed post-run check, and that call fails (job 20261215T220015Z-1e066c, 2026-12-15). So every `implement` run of slices 1 to 3 starts as `implement routes-without-codex --stage2-off "Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex"`: the same Sonnet 5.5 attempt at effort `medium`, no Codex call, the reason recorded (`spec.md`, criterion 6). The pull request body names it.

An `implement` run carries out the run or slice whose ledger entries are owed ("The ledger owes only the run about to start" below). The markers in `scripts/stage2.py`: slice 1 `OPUS_REVIEW = (`, slice 2 `(SONNET, "sonnet-retry", "the first draft attempt failed")`, slice 3 `(SONNET, None, "sonnet-retry", "first post-run check failed")`, slice 4 `(SONNET, key, "sonnet-retry", "first implement post-run check failed")`.

**Slice 1 is three runs, not one** (measured on a99503c0b, 2026-12-15). Slice 1 owes 19 new test functions (criteria 1, 7 to 15, 17, 19 and 20). It must also rewrite the review tests that script or name Codex: 54 of the 64 test functions in `tests/test_stage2.py` that run `review` or call its parts. The count is an AST heuristic; the plan's count on 6cf866d18 was 71, by another method. Further work: 11 doctrine tests and three parity tests (seven cases) that the held inputs turn red (read, not run), the phase-6 sentences of `docs/WORKFLOW.md`, and the runner change. The first attempt (job 20261215T220015Z-1e066c) stopped after 5 minutes with 274 changed lines of `scripts/stage2.py`, small test edits and no new test. Its stop report: the runner made it owe every not-yet-written ledger test, slices 2 to 4 included. Every run must end green, so the route switch and the rewrite of the red tests cannot be split. The new criterion tests and the restart boundary can be split: they only add. Slice 1 therefore runs three times, and each run becomes a pull request of its own (`decisions.md#Q-7`):

- **Run A, the route (1a, with the held inputs):** every phase-6 call on Opus 5.5, the diff in the prompt, the new block forms, the rewrite of every red test, and the tests of criteria 1, 7, 8, 9, 12, 15 and 17 for phase 6 (5 functions).
- **Run B, the criterion tests (1b):** the tests of criteria 10, 11, 13, 14 and 19 (10 functions) and night-run rule 1 in `docs/WORKFLOW.md`; any runner fix those tests demand.
- **Run C, the restart boundary (1c):** criterion 20 (4 functions) and its reader helper. It is independent of the route and runs on run B's green tree, so the held inputs need no revert.

Run A stays the largest: of the 54 review tests, 42 test the verdict call, 9 the loop marks and 3 the language retry. If run A stops or runs out of time as well, the one cut left is to move the language retry and the marks call, with their 12 tests, to a run of their own; the verdict call and its 42 tests cannot be split, because the switch turns them red at once.

The held inputs of slice 1 (a99503c0b) stay as committed: run A is the run that turns their red parity and doctrine tests green, and runs B and C start on a green tree. Each run starts from the committed head. The runner has no route that starts an attempt on saved work: `refs/stage2/attempts/` is for recovery by hand (`docs/WORKFLOW.md`, "git restore --source"), and `implement` refuses uncommitted changes other than `findings.md` (`refuse_preexisting`). Committing the saved partial attempt (fc6033cb6) as input would put untested model code into the baseline, so run A starts from a99503c0b plus this plan.

## Rules for every slice

- **Held paths are the orchestrator's.** Before a slice's `implement` run, the orchestrator commits that slice's held edits as input (as in the archived change one-model-registry); the attempt never edits `model-registry.yaml`, `model-endpoints.yaml`, `AGENTS.md`, `README.md`, `prompts/`, `templates/` or `.claude/`. The starting tree then has red parity and doctrine tests; the entry check runs document gates only, and the attempt turns them green.
- **A text the runner requires verbatim moves after the attempt that ends the requirement** (`spec.md`, criterion 17 and O3-1). Today that is one sentence: the three command-boundary lines of `prompts/04-implement.md` (lines 14 to 16 on d586633f1, from "Under the Stage-2 runner an implement attempt has" to "`make verify`, never commit):"), which `implementation_prompt` requires byte-identical, line breaks included, whenever it builds a Codex implement prompt. Every slice's `implement` run starts on the runner as it was before the slice, and `run_attempts` builds every route's prompt before the first call, so a held edit that touches these lines before slice 4's attempt would refuse that run. No held edit of slices 1 to 4 touches them before then; the orchestrator moves the sentence after slice 4's attempt. Text the runner splits on stays as well: the headings `## For the reviewer` and `## For the orchestrator` of `prompts/04b-review-loop.md` (`focused_free_review_body`). A held edit that changes a sentence a test pins is followed by that slice's attempt moving the test.
- **1b, 1c and slices 2 to 4 start with a loop restart** (`decisions.md#Q-6` and `#Q-7`; `spec.md`, criterion 20 and S-11). After the pull request before has merged, the orchestrator cuts the branch `feat/routes-without-codex-<part>` (`1b`, `1c`, `slice-2`, `slice-3`, `slice-4`) from origin/main in the fresh worktree `<main checkout>/.claude/worktrees/routes-without-codex-<part>`, a path no earlier pull request used, so its loop record key is new (`spec.md`, S-11 and O4-4), and, before its held edits, runs `python3 scripts/stage2.py release-loop routes-without-codex --restart --reason "decisions.md#Q-6 and #Q-7: <part> starts its own loop run"`, then commits the restart line with the held edits. 1a runs in `routes-without-codex-1a` on `feat/routes-without-codex-1a`, cut from 2825a4605 with the plan and decision commits of `decisions.md#Q-7`; before `prepare-loop` it archives the loop record of the whole slice, which the worktree `routes-without-codex` holds: `python3 scripts/stage2.py release-loop routes-without-codex --restart --supersedes routes-without-codex@509d394e --reason "decisions.md#Q-7: slice 1 is cut into three pull requests; the run over the whole slice-1 diff is archived, and 1a's loop starts fresh"`. The restart refuses while a loop record stands in this worktree or an active one in another worktree; the slice before released its record in its phase 6. The slice then runs `review-loop` before `review`, so its phase 6 has a fresh run with a budget of its own.
- **The ledger owes only the run about to start.** An `implement` attempt owes every test entry of the ledger, written or not yet written (`scripts/stage2.py`, `cheap_checks`: only `repair` is exempt for unwritten entries). The gate `criterion-ledger` knows three entry forms and none for a later pull request; the archived change model-registry-admission met the same gap (its Q-35) and split folders. Here each test entry of a later run or slice stands in the ledger as a deferral line, `- <n>: not a test — deferred to <run or slice>; it restores: <the entry, quoted>`. The runner skips a not-a-test entry, and the gate accepts it. Before that run or slice, the orchestrator replaces each of its deferral lines with the quoted entry, in the plan commit that precedes its `implement` run; from then on the attempt owes the test. A criterion of a later slice does not hold before that slice merges (`spec.md`, Terms, "Slice"), so the deferral line claims no proof. No deferral line of run A, B or C may stand when that run's phase 6 starts, and none at all when slice 4's phase 6 starts; that phase 6 reads the ledger for it. No gate checks this: an archived plan's not-a-test line passes the gate, so a forgotten deferral line would go unnoticed.
- **Tests first.** Write the slice's new tests (ledger below), then change the runner, then rewrite the shared helpers, then the remaining red tests.
- **Rewrite in place.** Never rename or delete a test function: archived criterion ledgers name them (gate `criterion-ledger`). A test about a route that no longer exists keeps its name and gets a body about the route that replaced it. Only the three draft tests of `tests/test_stage2_zai_terms.py` may be deleted; no `plan.md` names them (checked 2026-12-15).
- **Keep:** `run_codex`, `CODEX`, `CODEX_EFFORTS`, `GLM`, the Codex and GLM branches inside the verbs, `REPAIR_FORMAT`, `MUST_RUN_COMMANDS`, `CODEX_ASK_RULE`, the `session` verb, every `failure_patterns` list, `scripts/stage2_runs.py`, everything under `docs/adr/`.
- **Documents:** a sentence that tells what ran when stays and gets a dated sentence after it; a sentence that states the current route changes (`spec.md`, S-9). `AGENTS.md` stays at 200 lines or fewer (`test_agents_md_names_the_loop_and_the_runner`).

## Slice 1 — phase 6 on Opus 5.5

Orchestrator, before the run (held):

- `model-registry.yaml`: step `review` becomes endpoint `claude-code-plan`, model `claude-opus-5-5`, effort `high`, other fields unchanged; the header comment says a covered verb's limit is its `call_limits` entry in `model-endpoints.yaml` and gains a dated paragraph on this change.
- `prompts/06-review.md`: every sentence that names Codex as phase 6's current model (Model, Scope, the recorded-2a-session sentence, Session, and "on the Codex path the runner does both") names the Opus route, the diff in the prompt and a fresh call each time; "Input: the diff" says the runner puts it into the prompt.
- `prompts/02a-spec-review.md`: the sentence that gives phase 6 to Codex names Opus 5.5 through `review`.
- `prompts/04-implement.md`: the sentence that calls the phase-6 re-check "a fresh read-only Codex session" names Opus 5.5, and "Codex and GLM report findings" names the phase-6 reviewer and the review loop's models; the three command-boundary lines stay byte-identical.
- `AGENTS.md`: "and reviews 6" moves to the Opus sentence (Opus 5.5 reviews 2a and 6), and "a fresh read-only Codex session" becomes a fresh read-only Opus 5.5 call; no new line.
- `model-endpoints.yaml`: the `openai-codex` remark drops phase 6; the `opencode-go` remark's "the review (phase 6) on Codex" names Opus 5.5.
- `.claude/agents/reviewer.md`: the description and body drop "when Codex is not available"; it is the by-hand phase-6 reviewer on the model the runner uses.
- `templates/findings.md`: beside the line form `Reviewer session: codex <id>`, which old blocks keep, the new form `Reviewer session: opus <call id> — a fresh session reviewed: <reason>`.
- `README.md`: "OpenAI Codex (drafts, repairs, final review)" drops the final review, and the sentence names Opus 5.5 for it.

Attempt:

Steps 1 to 6 are run A, except: the tests of criteria 10, 11, 13, 14 and 19 and night-run rule 1 are run B; the re-check boundary and the tests of criterion 20 are run C. Before run B the orchestrator restores run B's deferral lines, before run C run C's.

1. `tests/test_stage2.py`: write the ledger tests the run owes.
2. `scripts/stage2.py`:
   - Add `OPUS_REVIEW = ("claude-code-plan", "claude-opus-5-5", "high")` beside `OPUS`.
   - Give `run_work_model` a keyword `allow_empty: bool = False`; with it, an empty answer is returned instead of failing ("the answer is empty").
   - Add `phase6_call_id()`, a random 12-character hex id (`secrets.token_hex(6)`), minted for the verdict call and for a language retry, not for the loop-marks call.
   - Add `phase6_diff(root, scope)`. Whole change: `drop_evidence_files(change_diff(root))`. Scoped re-check: for each non-merge commit of `git rev-list --first-parent --no-merges <span>`, an id line the runner writes (`Commit <id>`) and `drop_evidence_files` of its diff from `git diff-tree -p -r --no-commit-id <commit>`, with no author, e-mail address, date or message (`spec.md`, OP-3), plus a list of its own, "Files the whole change touches", taken from the filtered whole-change diff, and, under a heading of its own for the guard-test duty, that filtered whole-change diff itself (`spec.md` criterion 9 does not exclude it; findings.md O4-2). Never cut.
   - `review_scope`: drop the sentence that tells the reviewer to run `git log -p`; keep range, "Files the repair changed" and addressed rows; carry the span for `phase6_diff`. The scope sentence says that the repair commits replace the whole diff as the input of the verdict, and the sentence "One part stays whole-change" says that the guard-test instruction reads the whole-change diff given for it (findings.md O4-2).
   - `review` and `_review_verdict`: `preflight` and `begin_call` use `OPUS_REVIEW`; the verdict prompt gains a section `## The diff` with `phase6_diff`; the call is `run_work_model(ctx, prompt, OPUS_REVIEW, writable=False, verb="review", allow_empty=True)` inside the existing `covered_call`, whose route becomes `OPUS_REVIEW[0]`. Delete the `recorded` parameter, `recorded_2a_session` and `SESSION_LINE`.
   - `language_replacement`: the save-failure branch stays (no retry); otherwise one fresh call, same label `review (language retry)`; prompt `LANGUAGE_REMINDER`, the first answer, `PHASE6_MECHANISM_ANSWER_FORMAT`. Evidence token `phase6-language-<call id>-<stamp>`. The malformed and failed notices name the replacement call's id where they named threads; the first verdict and its call id stand. A replacement whose rows break the mechanism contract (`mechanism_problem`) counts as malformed: the first verdict stands with that notice. The mechanism check after the replacement stays where it is and holds the verdict that stands (`spec.md`, OP-2 and O3-2). A refusal of the retry's admission or leak check stays uncaught: the review stops as today and writes nothing after it (`spec.md`, O3-3).
   - Loop marks: one fresh call through `run_work_model` with `allow_empty=True`, as the verdict call, so an empty marks answer leaves `no answer` in every released row (`spec.md`, O4-3); prompt `MARK_FORMAT`, "the verdict below stands and is not changed", the reviewer's recorded verdict answer (no runner notices or lines), the scope instruction with the same diff, the released rows, `READ_REQUEST`. The loop record stays outside the worktree until the verdict is written, as today.
   - Blocks: heading `## Phase 6 — Opus 5.5, <date>`; `answer_block(rows, answer, "Opus")`; then `Phase 6 verdict: opus <call id>, <date>` and after it, on every block, `Reviewer session: opus <call id> — a fresh session reviewed: <reason>` (`spec.md`, S-5); rejected block `## Rejected phase-6 answer — Opus 5.5, <date>` with `(call id: <id>)`.
   - Usage line of `review`, the module docstring and the `review` docstring name Opus 5.5.
   - Run C — re-check boundary (criterion 20, `decisions.md#Q-6`, `spec.md` O3-4): one helper gives the offset of the last `RESTART_LINE` match (`_last_restart`), or 0 without one. The current-run readers ignore every phase-6 heading before it and keep their positions in the whole file: the re-check test in `review`, `review_scope` with `_preceding_phase6_block` and `_disputed_loop_rows`, `origin_refusal` (both branches), `unresolved_phase6_ids` and the guard of `record_phase6_exception`. Unchanged, reading the whole file: `phase6_budget` (bounded by its run id and release), `_release_locked` (restart-aware already), `restart_loop`, both stores beside the record, `resolve_finding_rows`, `returning_mechanism_notices`, `record_mechanism_link`, `scripts/findings_reader.py`, `scripts/enqueue_pr.py`, `scripts/check_finding_duplicates.py` and `scripts/stage2_runs.py`.
3. Rewrite the review helpers (`full_flow`, `_mark_request`, `run_language_review`, `scope_review`, `refused_verification`) to script `claude` answers, then the remaining red review tests. `test_scoped_recheck_repair_inputs` now asserts the uncut repair diff is in the prompt, with its commit id and without an `Author:` or `Date:` line; the "first review resumes the recorded 2a session" test asserts a fresh call.
4. `tests/test_model_registry_admission.py`: in `parity_problems`, a review route's effort is the constant's own third field; the review needle of `test_route_parity_detects_removed_active_route` becomes `begin_call(ctx, "review", OPUS_REVIEW, prompt, reason=scope_note)`.
5. `tests/test_model_endpoints.py`: `_remark_problems` follows the new `openai-codex` remark.
6. `docs/WORKFLOW.md`: every sentence that states Codex as phase 6's current model (§3 table and narrative, the §4 tables "Which change gets what" included, the review bullet, the call settings, the Reads paragraph). Run B: night-run rule 1 becomes the rule of criterion 19: a spent Claude budget in draft, implement, repair or phase 6 parks the lane with the reason, and the lane goes on when the window renews, with no substitute model and no question (`decisions.md#Q-5`); the spec review keeps its Pi fallback under "When Opus fails" (`spec.md`, OP-6). `docs/how-it-works.md`: the "Final review (6)" row of "Who does what" names Opus 5.5. Move the doctrine needles in `tests/test_stage2.py` that read these places and the held files.

Phase 6 of 1a, 1b and 1c: the orchestrator starts the read-only Opus `reviewer` agent in a fresh context on that pull request's diff and records its block by hand, naming the route (`decisions.md#Q-4`), and states the scope in its request and in the block: 1a the route, the held inputs and criteria 1, 7 to 18 for phase 6 (the behaviour of criteria 10, 11, 13 and 14 is built in run A; their tests come with 1b); 1b the tests of criteria 10, 11, 13 and 14 and criterion 19; 1c criterion 20. The block takes the strict form of `spec.md` S-12, with a `Phase 6 verdict:` line the runner recognises; then the plain `release-loop routes-without-codex` releases that pull request's loop record, which it refuses without that line. Before each of them merges, each row of its block is fixed or rejected and each accepted row carries a valid Origin (S-12); slice 1 has merged when 1c has merged (`decisions.md#Q-7`).

## Slice 2 — draft on Sonnet 5.5

Orchestrator, before the run: `model-registry.yaml` step `draft` lists Sonnet 5.5 `medium` twice, the second `when: "the first draft attempt failed"`; the Model lines of `prompts/02-spec.md`, `prompts/02b-design.md` and `prompts/03-plan.md` name Sonnet 5.5 and one Sonnet retry; `AGENTS.md` "Codex drafts spec, design and plan (`draft <change>`; GLM 5.3 after two failed attempts)" becomes "Sonnet 5.5 drafts spec, design and plan (`draft <change>`; one fresh Sonnet 5.5 retry after a failed attempt)"; the drafting sentences of the `openai-codex` and `glm-coding-plan` remarks in `model-endpoints.yaml`; `README.md` drops "drafts" from Codex and names Sonnet 5.5 for them.

Attempt:

1. `tests/test_stage2.py`: write `test_draft_runs_sonnet_twice_and_stops` and `test_routing_places_name_the_draft_route`.
2. `scripts/stage2.py` `draft`: `preflight(root, change, SONNET, bead_file="research.md")`; routes `[(SONNET, "sonnet", None), (SONNET, "sonnet-retry", "the first draft attempt failed")]`; docstring, usage line and module docstring; the comments that state the draft's model, measured on a15f16529: the GLM constant's comment ("the draft's fallback routes here", line 234) and the section comment "The draft - Codex writes phases 2, 2b and 3" (line 16050).
3. Rewrite `passing_draft` and `midnight_draft`, then the red draft tests in `tests/test_stage2.py`, `tests/test_stage2_fail_fast.py` and `tests/test_stage2_preflight_gates.py`; delete the three draft tests of `tests/test_stage2_zai_terms.py`.
4. `tests/test_model_registry_admission.py`: remove the deferred draft clause of `parity_problems`; the needle of `test_draft_parity_detects_removed_active_route` becomes the retry route line.
5. `docs/WORKFLOW.md`: every sentence that states Codex or GLM as the draft's current model (verb list, §3 and §4 tables, "The draft" and its numbered run order), and the draft row of "Who does what" in `docs/how-it-works.md`; move the doctrine needles (`test_the_drafting_prompts_name_the_draft_verb`, `sol_effort_problems` and the like) to the new wording.

## Slice 3 — repair on Sonnet 5.5

Orchestrator, before the run: `model-registry.yaml` step `repair` lists Sonnet 5.5 `medium` twice, the second `when: "first post-run check failed"`; `AGENTS.md` "Codex repairs the findings … then Sonnet 5.5" names Sonnet 5.5 and its one retry and keeps "a reviewer's own session never repairs"; the repair sentences of `prompts/04-implement.md` (its Repair paragraph; the command-boundary sentence with "a Codex repair attempt" waits for slice 4), of `prompts/04b-review-loop.md` and of the `openai-codex` remark; `README.md` drops "repairs" from Codex and names Sonnet 5.5 for them.

Attempt:

1. `tests/test_stage2.py`: write `test_repair_runs_sonnet_twice_and_stops` (also asserts no repair call carries `--resume` or `--continue`) and `test_routing_places_name_the_repair_route`.
2. `scripts/stage2.py` `repair`: `first = SONNET`; routes `[(SONNET, None, "sonnet", None), (SONNET, None, "sonnet-retry", "first post-run check failed")]`; the `--stage2-off` route stays; the comments that name `codex-repair` or state the repair's model, measured on a15f16529: the `CODEX_EFFORTS` comment (lines 245-250), the formatting comment "Codex repair attempts are command-capable workspace-write calls" (line 8400) and "the repair is Codex, then Sonnet" (line 17273); the docstring and the usage line.
3. Rewrite `script_repair` (every step answers as `claude`), `repair_calls`, the repair branch of `script_work` and `held_only_run`, then the red repair tests in `tests/test_stage2.py`, `tests/test_stage2_fail_fast.py` and `tests/test_stage2_preflight_gates.py`. Prompt assertions follow `REPAIR_FORMAT_FILE_TOOLS` and `MUST_RUN_DELEGATED_REPAIR`.
4. `tests/test_model_registry_admission.py`: the repair needle names the retry route line.
5. `docs/WORKFLOW.md`: the repair places (verb list, tables, the repair section and its ADR 0017 exception paragraph, with a dated sentence), and the repair row of "Who does what" in `docs/how-it-works.md`; move `codex_repair_doctrine_problems`, `repair_doctrine_problems` and `repair_prompt_problems` to the new wording (the last requires `gpt-6.1-terra` in `prompts/04-implement.md`, which the held edit of the Repair paragraph removes).

## Slice 4 — implement retry on Sonnet 5.5

Orchestrator, before the run: `model-registry.yaml` step `implement` lists Sonnet 5.5 `medium` twice, the second `when: "the first implement post-run check failed"`; the Model lines of `prompts/04-implement.md`; the implement sentence of `AGENTS.md`; `README.md` drops "implementing" from GLM and no longer names Codex or GLM for any of the four verbs.

Attempt:

1. `tests/test_stage2.py`: write `test_implement_runs_sonnet_twice_and_stops` and `test_routing_places_name_the_implement_route`.
2. `scripts/stage2.py` `implement`: the second route becomes `(SONNET, key, "sonnet-retry", "first implement post-run check failed")`; the stop rule stays; docstring and usage line.
3. Rewrite the implement branch of `script_work`, then the red implement tests in `tests/test_stage2.py` and `tests/test_stage2_fail_fast.py`; `test_codex_implement_refuses_changed_prompt_boundary` and `test_codex_implement_prompt_allows_tests_but_forbids_commits` keep testing the kept Codex branch of `implementation_prompt`; each first writes the old command-boundary sentence into its own world's `prompts/04-implement.md`, so the move after the attempt leaves them green.
4. `tests/test_model_registry_admission.py`: the implement needle names the retry route line.
5. `docs/WORKFLOW.md`: every sentence that states Codex as the implement retry's model (verb list, tables, the §3 sentence "followed by one fresh Codex retry after a failed post-run check"); in `docs/how-it-works.md`, the implement row of "Who does what" and the sentence below it, "Codex is OpenAI's coding model. The runner calls it.", which names the `session` verb as the runner's one remaining Codex call.

Orchestrator, after the attempt (held; `spec.md`, criterion 17 and O3-1): the command-boundary sentence of `prompts/04-implement.md` loses "(a Codex repair attempt may run tests and `make verify`, never commit)" and reads "Under the Stage-2 runner an implement or repair attempt has file tools but no command tool:", which keeps the phrase `file tools but no command tool` that a doctrine test requires; then the full check before phase 6.

## Known limits

- **A failed phase-6 re-check spends its booking** (findings.md O4-1; read on 3777ba6cc). `review` books a re-check in the run's phase-6 store before the verdict call, and no code releases the booking when no verdict follows, although the `review` docstring and `docs/WORKFLOW.md` say it is released. A re-check whose Opus call fails on a spent budget window, times out, is too large for the model, or is refused by its admission or leak check has therefore spent it; the ordinary budget is one re-check (`model-endpoints.yaml`, `phase6_rechecks: 1`). A first review books nothing and loses nothing. Night-run rule 1 (criterion 19) parks the lane and goes on when the window renews, as written; going on, the existing budget rules decide: a re-check left in the budget runs, otherwise only the run's night exception where its evidence holds, or the maintainer's `--authorization`, lets it run. This change builds no release of the booking (`decisions.md#Q-5`: no runner park mechanism is in scope); the orchestrator proposes a follow-up bead, "Release a phase-6 re-check booking when no verdict follows".

## Verification

Each slice's post-run check runs the targeted tests; before its phase 6 the full check runs:

```sh
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_stage2.py::test_phase6_calls_run_opus_read_only_without_codex — a phase-6 call starts `codex`
- 1: not a test — deferred to slice 2; it restores: "not yet written tests/test_stage2.py::test_draft_runs_sonnet_twice_and_stops — a draft attempt starts `codex` or a GLM model"
- 1: not a test — deferred to slice 3; it restores: "not yet written tests/test_stage2.py::test_repair_runs_sonnet_twice_and_stops — a repair attempt starts `codex`"
- 1: not a test — deferred to slice 4; it restores: "not yet written tests/test_stage2.py::test_implement_runs_sonnet_twice_and_stops — the implement retry starts `codex`"
- 2: not a test — deferred to slice 2; it restores: "not yet written tests/test_stage2.py::test_draft_runs_sonnet_twice_and_stops — a retry on another model or effort, no retry after a failed call or post-run check, a third call, a retry after a moved HEAD, a retry without the first diagnostics, or a call line without its route"
- 3: not a test — deferred to slice 3; it restores: "not yet written tests/test_stage2.py::test_repair_runs_sonnet_twice_and_stops — a first attempt or retry on another model or effort, no retry after a failed post-run check, a retry after a failed call or a leak-check block, a call line without its route, or a third call"
- 4: not a test — deferred to slice 4; it restores: "not yet written tests/test_stage2.py::test_implement_runs_sonnet_twice_and_stops — a first attempt or retry on another model or effort, no retry after a failed post-run check, a retry after a failed call or a leak-check block, a call line without its route, or a third call"
- 5: tests/test_stage2.py::test_implement_stop_neither_retries_nor_checkpoints — a second route starts after a stop report
- 5: tests/test_stage2.py::test_implement_stop_has_distinct_exit_code — a stop ends with another exit code
- 6: tests/test_stage2.py::test_stage2_off_implements_with_one_sonnet_attempt_and_records_reason — a second attempt, or another model or effort, under `--stage2-off`
- 6: tests/test_stage2.py::test_stage2_off_repairs_with_one_sonnet_attempt_and_records_the_reason — a second attempt, or another model or effort, under `--stage2-off`
- 7: tests/test_stage2.py::test_phase6_calls_run_opus_read_only_without_codex — another model, effort or limit, a writing or command tool, or Read, Grep or Glob missing
- 8: tests/test_stage2.py::test_phase6_whole_review_prompt_carries_the_uncut_diff — a hunk missing or cut
- 9: tests/test_stage2.py::test_phase6_scoped_recheck_prompt_carries_the_repair_patches — a repair diff or a change file missing, a sidecar kept, the range, the changed-file list or an addressed row missing, a commit's author, e-mail, date line or message in the prompt, an instruction to run a command left, or the whole-change diff for the guard-test duty missing
- 10: tests/test_stage2.py::test_phase6_language_retry_is_one_fresh_call_with_the_first_answer — no first answer in the retry prompt, or a retry after a failed save
- 10: tests/test_stage2.py::test_phase6_replacement_without_mechanism_keeps_the_first_verdict — a replacement without a valid `Mechanism:` suffix removes a first verdict that keeps the contract, or the notice is missing
- 10: tests/test_stage2.py::test_phase6_replacement_repairs_a_first_answer_without_mechanism — a replacement that passes step 4 after a German first answer without valid suffixes is not recorded, or the review refuses
- 10: tests/test_stage2.py::test_phase6_verdict_steps_record_each_failure — a failed verdict call, a malformed answer or a failed retry recorded otherwise than criterion 10 states, or a retry after a failed call
- 10: tests/test_stage2.py::test_phase6_refused_language_retry_writes_nothing — a verdict, a release or a line in findings.md after the retry's leak check refused it
- 11: tests/test_stage2.py::test_phase6_loop_marks_call_is_fresh_and_carries_verdict_and_diff — the verdict block changes, a second marks call, or a prompt without the scope instruction, the mark format or a released row, or with the runner's lines
- 11: tests/test_stage2.py::test_phase6_failed_marks_call_keeps_verdict_and_release — after a refused or failed marks call the verdict or release is undone, or a row is marked otherwise than `—`; an unmarked row, or every row after an empty marks answer, gets no `no answer`
- 11: tests/test_stage2.py::test_no_loop_row_reaches_the_verdict_call — a loop row stands in the worktree during the verdict call
- 12: tests/test_stage2.py::test_phase6_verdict_block_names_opus_and_its_call_id — another heading, Reviewer cell or no-finding sentence, a session line missing or before the verdict line, a reason other than the one for the case, or another call's id
- 13: tests/test_stage2.py::test_phase6_keeps_rejected_answer_evidence — an empty answer leaves no rejected-answer block
- 13: tests/test_stage2.py::test_phase6_first_answer_without_mechanism_is_refused_under_its_call_id — a first answer without a valid suffix is recorded as a verdict after a failed or malformed replacement, or its rejected block names another call
- 14: tests/test_stage2.py::test_old_codex_phase6_records_still_read — an old block followed by a new one loses its verdict or attribution
- 15: tests/test_stage2.py::test_phase6_calls_run_opus_read_only_without_codex — a phase-6 call gets Edit or Write
- 15: not a test — deferred to slice 3; it restores: "not yet written tests/test_stage2.py::test_repair_runs_sonnet_twice_and_stops — a repair call resumes a session"
- 16: tests/test_model_registry_admission.py::test_registry_values_match_active_runner_with_declared_exceptions — a registry step and the runner differ
- 16: tests/test_model_registry_admission.py::test_route_parity_detects_removed_active_route
- 16: tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route
- 17: tests/test_stage2.py::test_routing_places_name_the_phase6_route — a pinned sentence names Codex for phase 6
- 17: not a test — deferred to slice 2; it restores: "not yet written tests/test_stage2.py::test_routing_places_name_the_draft_route — a pinned sentence names Codex or GLM for the draft"
- 17: not a test — deferred to slice 3; it restores: "not yet written tests/test_stage2.py::test_routing_places_name_the_repair_route — a pinned sentence names Codex for the repair"
- 17: not a test — deferred to slice 4; it restores: "not yet written tests/test_stage2.py::test_routing_places_name_the_implement_route — a pinned sentence names Codex for the implement retry"
- 17: not a test — each slice's phase 6 reads its verb's routing files for undated current-model sentences the doctrine tests do not pin
- 17: not a test — the command-boundary sentence of `prompts/04-implement.md` stands unchanged in slices 1 to 3 and moved when slice 4 merges; each slice's pull request diff and phase 6 show it
- 18: not a test — each pull request's file list holds no path under `docs/adr/`; its phase 6 and the orchestrator read it before the merge
- 19: tests/test_stage2.py::test_night_rule_parks_the_lane_on_a_spent_claude_budget — rule 1 missing, or without both the park with the reason and the resume when the window renews, or naming a substitute model, a question or Codex at capacity, or reaching the spec review's Pi fallback
- 20: tests/test_stage2.py::test_phase6_after_a_loop_restart_is_a_first_review — the first review after a restart line books a re-check, carries a scope note or the re-check reason, or narrows to the block before the restart
- 20: tests/test_stage2.py::test_phase6_recheck_after_a_restart_reads_only_its_own_blocks — a re-check of the fresh run takes a block before the restart as its preceding block, is refused for the earlier run's spent budget, or treats a quoted restart line as the boundary
- 20: tests/test_stage2.py::test_scoped_recheck_repair_inputs — without a restart line the scoped re-check reads its preceding block as before
- 20: tests/test_stage2.py::test_current_run_readers_stop_at_the_last_restart — `origin_refusal`, `unresolved_phase6_ids` or the guard of `record_phase6_exception` takes a block before the last restart line
- 20: tests/test_stage2.py::test_history_readers_keep_rows_before_a_restart — repair selection drops a taken row before the restart line, or the returning-mechanism notice loses a mechanism seen before it

## Runner route — 2026-12-15

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-16

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-16

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-16

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-16

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-17

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-17

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-17

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-17

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-18

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-18

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-18

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Time used

2026-12-15 22:20:37–22:34:05 UTC, 808 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-15 22:36:36–23:00:40 UTC, 1444 s — implement · attempt 2 · route orchestrator · model claude-opus-5-5 · accepted · measured by the runner
2026-12-15 23:18:19–23:44:35 UTC, 1577 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-15 23:46:36–23:49:39 UTC, 183 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-15 23:50:50–2026-12-16 00:05:25 UTC, 875 s — implement · attempt 2 · route orchestrator · model claude-opus-5-5 · accepted · measured by the runner
2026-12-16 20:42:18–21:08:42 UTC, 1584 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-16 21:38:14–22:14:47 UTC, 2193 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-16 23:18:43–23:44:12 UTC, 1529 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-16 23:50:55–2026-12-17 00:16:38 UTC, 1543 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-17 17:29:28–17:59:01 UTC, 1773 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-17 18:37:56–19:04:19 UTC, 1582 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-18 00:03:13–00:29:17 UTC, 1565 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-18 17:10:16–17:11:48 UTC, 93 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-18 17:13:45–17:15:10 UTC, 84 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
