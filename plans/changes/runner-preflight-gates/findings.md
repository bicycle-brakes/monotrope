---
title: "Findings — runner-preflight-gates"
category: findings
status: draft
implementation_status: none
date: 2026-11-23
created: 2026-11-23
last_reviewed: 2026-11-23
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.3
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — runner-preflight-gates

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1185 files, 5522 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1188 files, 5526 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-23

Spec fingerprint: sha256:ac6b2318050d927110718707454861a64fbeaa526c4ebffbfa445d96c5a13df6

Spec review commit: e8e79326f4c556afaedde377de95f88b89885d3e

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 2; Problem; header | The header and Problem say the waste to prevent is "a fault the attempt cannot fix", but AC 2 stops the run on any blocking document-gate failure. Reading A: any red blocking document gate refuses, including a document fault inside the change folder that the verb itself would rewrite (a stale `updated:` on this change's `spec.md` or `findings.md`, a `plan.md` line `criterion-ledger` rejects, a `research-handoff` neighbours header mismatch), so a second draft round cannot start until the operator hand-edits the files the draft exists to write; the only tolerance stated is the ADR answer. Reading B: only faults outside the verb's writable scope refuse, which requires a per-verb writable-scope rule the spec never states. Both readings satisfy the stated refutation (a fake model records no call), so the criteria and the planned regressions are identical while operator behaviour for every refusal inside `plans/changes/<change>/` differs. | deepseek-v4.1-flash | in spec — maintainer 2026-11-30 (decisions.md Q-2): reading B | — |
| S-2 | MINOR | SPEC | base | spec.md AC 1 | Cannot go red as written: "non-admitted" selects nothing out. Every gate carrying `subsets: [docs]` is declared `cost: seconds` and none sets `needs_admission`, so `ci_gates.declared_cheap` is true and `gate["admission"]` is false for all of them (`decisions/gates.yaml`; `scripts/ci_gates.py:489-501`), which makes a preflight that also selects admitted gates run exactly the same set. No input the repository presents distinguishes the two, so the qualifier is a statement of intent until a document gate is declared admitted or exempted from the seconds class. The second half of the same criterion's refutation, "uses a separate hand-maintained gate list", is likewise a property of the source and not of any run. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1188 files, 5532 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1188 files, 5536 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-23

Spec fingerprint: sha256:66a178146ee2d1165712c32638edae9fe4690526c6eacc230aae2d2331295bee

Spec review commit: efc52ddf39f5a1c5478324a63827d50ccf466753

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R-1 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 2 and its refutation; `## Open decisions` [DECISION]; decisions.md S-1 | AC 2 and its refutation admit only reading A: any red blocking gate refuses, including a fault in a file the verb itself may write — a stale `updated:` on this change's own `findings.md`, an unrendered `plans/INDEX.md` that the runner's own `prepare_derived` (scripts/stage2.py:7758) would refresh before any gate runs after an attempt, a `research-handoff` neighbours mismatch in `research.md`. The [DECISION] block and decisions.md S-1 leave the scope unresolved and prefer reading B, under which that same input must proceed to a model call — exactly what AC 2's refutation calls a failure, so no criterion can express B. B also needs a per-verb writable-scope rule that the spec never states: the draft's is only implied in decisions.md (which the spec marks as not a maintainer answer), and implement and repair have far wider, undefined scopes (scripts/stage2.py:12276, 12850). Both readings satisfy every refutation and yield the same regressions. | deepseek-v4.1-flash | in spec — maintainer 2026-11-30 (decisions.md Q-2): reading B | — |
| R-2 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 1, AC 2, AC 5; scripts/stage2.py:12300-12303, 12955, 13011-13019 | The spec never fixes the boundary at which the gates run. Reading X: once per verb invocation, on the tree as it stands at entry — so the check excludes the runner's own pre-call writes (a repair writes the hand-step listing into `findings.md` at 12955, and a hand-only repair writes it and exits 0 with no model call at 13019), and implement's Flash repair and Sonnet fallback (12300-12303) and repair's Codex retry (13013-13014) start without a new check. Reading Y: before every attempt or route, since each is "about to make its first model call" — which makes a fault the previous attempt itself introduced stop the retry, and refuses a hand-only run that would make no call at all. Every stated refutation holds under both, and the two differ exactly for the incident's pattern (an attempt that leaves a red document behind). | deepseek-v4.1-flash | in spec — maintainer 2026-11-30 (decisions.md Q-3): once per invocation at entry | — |
| R-3 | MINOR | SPEC | base | spec.md AC 1 vs `## Open decisions` [DETAIL]; scripts/stage2.py:12498-12507 `document_gates()` | The two stated selections differ and no input can tell them apart. AC 1 fixes the set as `subsets: [docs]` intersected with `ci_gates.declared_cheap` (`scripts/ci_gates.py:499`); the [DETAIL] says to use the existing document-gate selection, which is `document_gates()` — job verify, `local_runnable`, placement not hosted, docs subset — with its callers then dropping `gate['admission']`. Today all eleven docs gates are `cost: seconds`, `placement: both` and have a local command (`decisions/gates.yaml:120-310`), so both readings select the same set and no regression distinguishes them; the divergence appears only for a docs gate declared hosted-only or without a local command, where AC 1 would demand it run, `run_gates` could not, and AC 4 would refuse every start. The spec names no input that refutes either selector. | deepseek-v4.1-flash | in spec | — |
| R-4 | MINOR | SPEC | base | spec.md AC 6 and its refutation | "Preserves the tree" has two readings and the refutation covers neither fully. Reading (i): no tracked path changes, so ignored files may appear; reading (ii): nothing appears under the root at all. The gates AC 1 mandates do write outside the refutation's list — the two `needs_tracker` docs gates render the tracker, markdownlint is spawned as `npx --yes markdownlint-cli2` (`scripts/ci_gates.py:314`), and every `python3 scripts/...` gate may leave `__pycache__` — while the refutation names only a stamped document or a written spec, plan or index. A regression written to the refutation passes under both readings and will not notice a check that leaves the tree dirtier than `git status` shows; the spec states no input that separates the readings. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1188 files, 5542 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1188 files, 5543 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-23

Spec fingerprint: sha256:12bceb7b83110c25ed9350a15dd9cac85a7200616bc767fa37f02df5cb221fca

Spec review commit: 485d00ba4c49c4674c5a3368bb6025e00d4fadd4

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| T-1 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 2, its "(provisional pending the decision below)" and `## Open decisions` [DECISION]; decisions.md R-1 | The record contradicts itself. decisions.md R-1 says the [DECISION] block is removed and AC 2 rewritten to Reading B, but the block is still printed with options A and B and an unanswered maintainer question, AC 2 still calls itself provisional pending that block, and the [DETAIL] still says the blocking scope "remains unresolved". Reading (i): B is settled, the block is dead text, the plan card and implementation proceed on B. Reading (ii): the maintainer's A/B answer is still owed, so implementation may not start, and an answer of A would make AC 2's "outside the verb's writable scope" wrong in every regression it names. Both readings pass the same refutations, one stops the change and the other builds it. | deepseek-v4.1-flash | in spec — maintainer 2026-11-30 (decisions.md Q-2): the [DECISION] block is removed, AC 2 settled | — |
| T-2 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 2 ("the verb's writable scope"), AC 1's three verbs; scripts/stage2.py:12380 `draft_keep`, 12281 implement's `allowed` | The spec never defines a verb's writable scope, and the repository's one draft rule contradicts the list the spec inherits. `draft_keep` is every changed path under `plans/changes/<change>/` except `decisions.md` plus a new ADR file, which puts `spec.md`, `plan.md`, `findings.md` and `research.md` inside it, while decisions.md R-1 puts `research.md` outside. Input: a stale `updated:` in `research.md` — under `draft_keep` the fault is inside scope, AC 2 forbids refusing and a model call runs; under the R-1 list it is outside scope and must refuse before any call. Every stated refutation uses `decisions.md`, so no regression separates the two. For implement and repair no scope exists at all: read as the writing sandbox (any tracked file) no fault is ever outside scope and AC 2 refuses nothing for two of the three verbs; read as a keep list (implement's `allowed` is `findings.md` alone) almost every blocking red refuses. | deepseek-v4.1-flash | in spec — orchestrator [DETAIL] (decisions.md): writable scope is the runner's rule per verb | — |
| T-3 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 1, AC 2, AC 5 and `## Open decisions` [DETAIL] ("the check boundary ... remains unresolved"); scripts/stage2.py:12285-12303, 13011-13019 | The spec states the boundary as unresolved and both readings satisfy every refutation. Reading X, once per verb invocation on the tree as it stands at entry: the runner's own pre-call and pre-commit writes are outside the check, so a repair's hand-only run that writes the hand listing and exits with no model call is refused after it has already written, and implement's Flash repair and Sonnet fallback start without a new check. Reading Y, before every attempt or route: a fault the previous attempt itself introduced stops the retry, and the hand-only run that would make no call is refused before it writes anything. No criterion names an input that tells X from Y. | deepseek-v4.1-flash | in spec — maintainer 2026-11-30 (decisions.md Q-3): once per invocation at entry | — |
| T-4 | MAJOR | SPEC | base | spec.md AC 2 and AC 5; `## Open decisions` [DETAIL] | The state the change exists for after the first attempt is covered by no criterion. A blocking gate that is red on a fault inside the verb's scope — this change's own stale `findings.md` or `spec.md` date, an unrendered `plans/INDEX.md` that `prepare_derived` refreshes (scripts/stage2.py:7758) — is not stopped by AC 2, and AC 5 speaks only of the case where every blocking gate passes. So the spec is silent on whether that start becomes a model call with the faults shown to the operator, a call with nothing said, or a refusal. The builder has to invent one of the three, and the operator-visible difference is large for an in-scope red. | deepseek-v4.1-flash | in spec — orchestrator [DETAIL] (decisions.md): in-scope red starts the call and shows the faults | — |
| T-5 | MINOR | SPEC | base | spec.md AC 4 and its refutation; scripts/stage2.py:12556; plan.md line 33 | The empty selection is left to be decided while building. AC 4 refuses when "gate selection ... cannot complete", which one reading stretches to a selector that returns no gate and the other does not, since the selection did complete and only the set is empty; the refutation names only "invalid gate selection". The existing hand-off check refuses on an empty set ("no locally runnable document gates were selected"), plan.md says "empty runnable set" refuses, and the spec says neither, so the same registry state could be built as a refusal in one verb and as a start with nothing checked in another. | deepseek-v4.1-flash | in spec — orchestrator [DETAIL] (decisions.md): empty selection refuses | — |

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1345 files, 6328 commits, 12 rules.

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1345 files, 6330 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:8a24d38cd968f17defc0df7a81fe0586fa83c273b21daf99000134c24e330467

Spec review commit: 88b334276e1f07664e6150b9e417dd53441e4b0c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| U-1 | [AMBIGUITY] MAJOR | SPEC | base | spec.md Terms ("repair uses the frozen scope of its taken, runner-eligible rows"), AC 2 refutation, AC 3; scripts/stage2.py:11133-11146, 13668 | The Terms definition and AC 2's refutation disagree for repair. `repair_scope` always grants the directory `plans/changes/<change>/` and `tests/` (11141), so under the Terms the change's own `research.md` and `decisions.md` are inside a repair's writable scope. Input: a model-backed repair with one eligible taken row, where this change's `research.md` (or `decisions.md`) has a committed stale `updated:`. Reading A (Terms): the fault is inside the writable scope, so AC 3 applies and the repair goes on to its model call with the fault reported. Reading B (AC 2's refutation "stale `research.md` permits an implement or repair call", "a stale `decisions.md` permits a model call", and decisions.md T-2, which says R-1's list names the repair case): the fault is outside the scope and the repair refuses before any call. A regression written to AC 2's refutation fails a build that follows the Terms, and the reverse is also true. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): decisions.md and research.md outside for implement and repair | — |
| U-2 | [AMBIGUITY] MAJOR | SPEC | base | spec.md Terms ("implement uses its runner `allowed` set", "Derived files ... including `plans/INDEX.md`"), AC 2, AC 3; scripts/stage2.py:13009, 13040-13046, 12230, 8218-8230 | Implement's `allowed` set is `{findings.md}` and nothing else (13009, 12230). That is the set `refuse_preexisting` tolerates, and it is also the one file whose model edits implement puts back before checking (13041-13043). The attempt keeps code and document edits everywhere else. Input: implement starts while this change's `plan.md` has a committed stale `updated:`. Reading A (literal `allowed` set, derived fixes limited to the named `plans/INDEX.md`): `plan.md` is outside the scope and implement refuses. Every blocking red outside `findings.md` then refuses, including faults that `prepare_derived` stamps once the runner writes its time line into `plan.md`. Reading B (decisions.md T-2, which equates the implement scope with R-1's list: decisions.md, research.md and paths outside the change folder): `plan.md` and `spec.md` are in scope and implement goes on with the fault reported, but a stale `docs/` file that the plan schedules for change still refuses. The refutations of AC 2 and AC 3 name only `research.md` and `decisions.md`, which both readings treat the same way, so no regression tells them apart. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): implement scope is everything but R-1's list plus derived files | — |
| U-3 | [AMBIGUITY] MAJOR | SPEC | base | spec.md AC 1 refutation ("A selected gate is skipped"), AC 2, AC 3 ("reports the red gate"); scripts/stage2.py:9367-9382; decisions/gates.yaml:143-219 | The spec does not say whether the entry check goes on after the first blocking red. The shared executor `run_gates` returns at the first blocking red (9381-9382), and both existing document checks use it. Input: a draft starts with `frontmatter-current` red only on this change's `spec.md` (the draft can fix it) and `interview-minimums` red on this change's `decisions.md` (the draft cannot fix it). `frontmatter-current` comes earlier in registry order. Reading A: every selected gate runs to the end and every fault is classified, so the draft refuses. Reading B: the existing executor is reused, so the check stops at `frontmatter-current`, classifies its one fault as fixable and starts the model. Every attempt then fails on `decisions.md`, which is the incident pattern this change exists to stop. AC 1's "skipped" can be read as a skip at selection time only, and AC 3's singular "the red gate" fits Reading B. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): every selected gate runs to the end | — |
| U-4 | MAJOR | SPEC | base | spec.md AC 2, AC 3, `## Open decisions` [DETAIL] ("cannot be attributed reliably to fixable files"); scripts/stage2.py:13243-13246, 13311-13316, 9381-9382 | Classifying a fault by its failing file needs each red gate's files. The gates report only an exit code and prose. The existing document checks decide on the exit code alone and never read the output (13245-13246, 13311-13316), and `run_gates` keeps only a bounded tail of the evidence (9382), so part of a long file list can be cut off. The spec names no source for the failing files of each gate and gives no measure for "reliably", so the builder has to invent the attribution. Every refutation of AC 2 and AC 3 uses a stale date (`frontmatter-current`). A build that attributes only that gate and refuses every other blocking red therefore passes all of them. Yet that build refuses a draft for a `criterion-ledger` finding in this change's own `plan.md`, or for a `research-handoff` neighbours mismatch in its `spec.md`, which are faults Q-2 says must not refuse. No criterion names an input from any other gate, so the classification beyond stale dates cannot go red. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): files read from gate output; unreadable counts as fixable | — |
| U-5 | [AMBIGUITY] MINOR | SPEC | base | spec.md AC 9 and its refutation; Non-goals ("Changing gate ... enforcement"); scripts/stage2.py:13701-13721, 13273-13291 | A hand-only repair already runs the same document gates before its commit (`hand_step_gate_problems`) and stops on a red one: "the hand-step listing failed the document gates; nothing was committed" (13716-13721). Input: a hand-only repair while this change's `decisions.md` has a committed stale `updated:`. Reading A: AC 9 only requires that the new entry check does not run. The run still stops at the existing hand-off check, and that already meets the refutation "A red document gate blocks a hand-only repair", so the criterion is red on the intended build. Reading B: a red document gate must not block a hand-only repair at all. That means changing the hand-off check, which the Non-goals exclude. A regression written to the refutation goes red under Reading A. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): AC 9 only forbids the entry check; hand-off check unchanged | — |
| U-6 | MINOR | SPEC | base | spec.md AC 1 refutation ("a retry runs the gates again"); Non-goals ("replacing ... post-attempt verification"); scripts/stage2.py:13473, 13330-13338 | The refutation cannot separate the build it is meant to reject. The draft's post-attempt check `verify_draft` runs the same selected document gates, with the same commands, after every attempt, and the Non-goals keep it. Input: a fake model whose first draft attempt fails. Every build, correct or not, runs the gates again around the retry. Read literally, the clause is red on a correct build. Read as "the entry check runs again", it names no observable that tells the entry check's run from the post-attempt run of the same gates, so a build that repeats the entry check before the retry cannot be caught. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): one preflight: line per invocation | — |
| U-7 | [AMBIGUITY] MINOR | SPEC | base | spec.md `## Open decisions` [DETAIL] ("The existing draft ADR-answer tolerance remains"); scripts/stage2.py:13240-13256 | The tolerance lives in `document_gate_env`, the shared environment of the draft check and the repair hand-off check. Implement's and repair's own post-run checks run without it. Input: implement or a model-backed repair starts on a feature change whose `decisions/answers/<change>/adr.yaml` is missing. Reading A: the tolerance stays draft-only. `adr-answers` is then red on a file no verb may write, and the invocation refuses before any call. Reading B: the entry check uses the existing document-check environment for all three verbs. The gate passes and implement starts its attempts. The spec says only "draft" tolerance, without saying whether implement and repair get it, and no criterion names this input. | Opus | in spec — orchestrator [DETAIL] 2026-11-30 (decisions.md, round 4): ADR-answer tolerance stays draft-only | — |

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1345 files, 6331 commits, 12 rules.

Stage-2 call, 2026-11-30: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1345 files, 6332 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/runner-preflight-gates/plan.md` +9 -9
> - `scripts/stage2.py` +403 -40
> - `tests/test_stage2.py` +15 -3
> - `tests/test_stage2_preflight_gates.py` +321 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2.py:9383:20: F821 Undefined name `notes`
>      |
> 9381 |                 return [
> 9382 |                     protect_diagnostics(f"{TARGETED_LABEL}: {identity} did not run to the end: {error}", key)
> 9383 |                 ], notes
>      |                    ^^^^^ F821
> 9384 |             notes.append(f"`{gate['id']}` did not run to the end")
> 9385 |             continue
>      |
>
> scripts/stage2.py:9384:13: F821 Undefined name `notes`
>      |
> 9382 |                     protect_diagnostics(f"{TARGETED_LABEL}: {identity} did not run to the end: {error}", key)
> 9383 |                 ], notes
> 9384 |             notes.append(f"`{gate['id']}` did not run to the end")
>      |             ^^^^^ F821
> 9385 |             continue
> 9386 |         if done.returncode and blocking:
>      |
>
> scripts/stage2.py:9387:110: F821 Undefined name `notes`
>      |
> 9385 |             continue
> 9386 |         if done.returncode and blocking:
> 9387 |             return [f"{TARGETED_LABEL}: {identity} exited {done.returncode}\n{_cheap_evidence(done, key)}"], notes
>      |                                                                                                              ^^^^^ F821
> 9388 |         if done.returncode:
> 9389 |             notes.append(f"`{gate['id']}` exited {done.returncode}")
>      |
>
> scripts/stage2.py:9389:13: F821 Undefined name `notes`
>      |
> 9387 |             return [f"{TARGETED_LABEL}: {identity} exited {done.returncode}\n{_cheap_evidence(done, key)}"], notes
> 9388 |         if done.returncode:
> 9389 |             notes.append(f"`{gate['id']}` exited {done.returncode}")
>      |             ^^^^^ F821
> 9390 |     return [], notes
>      |
>
> scripts/stage2.py:9390:16: F821 Undefined name `notes`
>      |
> 9388 |         if done.returncode:
> 9389 |             notes.append(f"`{gate['id']}` exited {done.returncode}")
> 9390 |     return [], notes
>      |                ^^^^^ F821
>      |
>
> Found 5 errors.
> ```

Stage-2 call, 2026-11-30: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1346 files, 6338 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/runner-preflight-gates/plan.md` +9 -9
> - `scripts/stage2.py` +1 -0
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 1042 lines of this gate left out …]
>         )
>         assert world.run("repair") == 2
> >       assert world.calls() == []
> E       AssertionError: assert [{'agent_list...ne, ...}, ...] == []
> E         
> E         Left contains 11 more items, first extra item: {'agent_listing': None, 'agent_settings': None, 'argv': ['-c', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn...est_a_leak_in_a_taken_row_sto0/repo/.venv/bin/python3 scripts/plans_registry.py --check'], 'config_listing': None, ...}
> E         Use -v to get more diff
>
> tests/test_stage2.py:15377: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> BLOCK (1):
>   - prompt text prompt:212 - rule 'planted' matches (length 15)
>       The matched text is not shown. Open the place, remove or replace the value, run the check again.
> ----------------------------- Captured stderr call -----------------------------
> preflight: repair · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> refused: the leak check is not clean; the call does not start.
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   /Users/mikypiky/coding-harness/.claude/worktrees/runner-preflight-gates/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=81046) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   /Users/mikypiky/coding-harness/.claude/worktrees/runner-preflight-gates/tests/test_stage2.py:28806: DeprecationWarning: This process (pid=81057) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_full_and_draft_checks_share_before_admission_scheduler
> FAILED tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free
> FAILED tests/test_stage2.py::test_an_unreadable_provenance_fails_the_checkpoint_and_restores_the_edits[paths: [unclosed\n]
> FAILED tests/test_stage2.py::test_an_unreadable_provenance_fails_the_checkpoint_and_restores_the_edits[paths:\n  - just a string\n]
> FAILED tests/test_stage2.py::test_an_unreadable_provenance_fails_the_checkpoint_and_restores_the_edits[paths:\n  - {prefix: 'x/', allowed: 5}\n]
> FAILED tests/test_stage2.py::test_a_stage1_route_line_is_written_only_after_a_clean_leak_check
> FAILED tests/test_stage2.py::test_a_leak_before_the_first_work_call_starts_no_model[implement]
> FAILED tests/test_stage2.py::test_a_missing_glm_key_refuses_the_flash_route[implement]
> FAILED tests/test_stage2.py::test_a_leak_before_a_draft_attempt_stops_the_chain
> FAILED tests/test_stage2.py::test_failed_docs_checks_fail_the_draft_attempt
> FAILED tests/test_stage2.py::test_repair_requires_a_clean_tree_a_spec_and_a_plan_with_its_time_heading
> FAILED tests/test_stage2.py::test_time_safety_refusal_reports_original_failure_and_exit[False-run]
> FAILED tests/test_stage2.py::test_time_safety_refusal_reports_original_failure_and_exit[True-run]
> FAILED tests/test_stage2.py::test_time_safety_refusal_reports_original_failure_and_exit[True-model]
> FAILED tests/test_stage2.py::test_a_missing_codex_executable_stops_the_repair
> FAILED tests/test_stage2_fail_fast.py::test_cheap_green_still_requires_full_verification
> FAILED tests/test_stage2_fail_fast.py::test_unstartable_or_timed_out_cheap_checks_never_pass[missing]
> FAILED tests/test_stage2.py::test_an_absolute_path_inside_the_worktree_counts_and_one_outside_does_not
> FAILED tests/test_stage2.py::test_a_bare_top_level_name_counts_only_if_it_is_a_root_entry
> FAILED tests/test_stage2.py::test_an_exploration_answer_citing_only_a_root_directory_is_accepted[False-tests/]
> FAILED tests/test_stage2.py::test_an_exploration_answer_citing_only_a_root_directory_is_accepted[True-tests/]
> FAILED tests/test_stage2.py::test_a_leak_in_a_taken_row_stops_the_repair_without_fallback
> 22 failed, 7580 passed, 17 skipped, 6 warnings in 976.73s (0:16:16)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 71233 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:71:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:136:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:137:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:138:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:139:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-12-01: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1346 files, 6338 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1346 files, 6347 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1346 files, 6348 commits, 12 rules.

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1346 files, 6349 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +15 -7
> - `tests/test_stage2_preflight_gates.py` +42 -4
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `tests/test_stage2_preflight_gates.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_stage2_preflight_gates.py:329:15: ARG001 Unused function argument: `args`
>     |
> 328 | def test_scope_read_errors_refuse(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
> 329 |     def fail(*args: object, **kwargs: object) -> None:
>     |               ^^^^ ARG001
> 330 |         raise OSError("unreadable")
>     |
>
> tests/test_stage2_preflight_gates.py:329:31: ARG001 Unused function argument: `kwargs`
>     |
> 328 | def test_scope_read_errors_refuse(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
> 329 |     def fail(*args: object, **kwargs: object) -> None:
>     |                               ^^^^^^ ARG001
> 330 |         raise OSError("unreadable")
>     |
>
> Found 2 errors.
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/runner-preflight-gates/stage2/attempts/runner-preflight-gates/attempt-1-20261201T010254431517Z-399d3676.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1346 files, 6349 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_stage2_preflight_gates.py` +13 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L1-1: no fixed line
> - L1-2: no fixed line
> - L1-4: no fixed line
> - L1-12: no fixed line
> - L1-13: no fixed line
> - L1-14: no fixed line
> - L1-15: no fixed line
> - L1-16: no fixed line
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/runner-preflight-gates/stage2/attempts/runner-preflight-gates/attempt-2-20261201T010254431517Z-399d3676.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1346 files, 6349 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1346 files, 6355 commits, 12 rules.

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1346 files, 6355 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/runner-preflight-gates/plan.md` +2 -0
> - `plans/changes/runner-preflight-gates/spec.md` +3 -1
> - `scripts/stage2.py` +28 -18
> - `tests/test_stage2_preflight_gates.py` +43 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-4: no fixed line
> - L2-6: no fixed line
> - L2-8: no fixed line
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/runner-preflight-gates/stage2/attempts/runner-preflight-gates/attempt-1-20261201T024351964903Z-4542d560.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1346 files, 6355 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/runner-preflight-gates/stage2/attempts/runner-preflight-gates/attempt-2-20261201T024351964903Z-4542d560.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1346 files, 6355 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1346 files, 6360 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/runner-preflight-gates/plan.md` +2 -0
> - `plans/changes/runner-preflight-gates/spec.md` +3 -1
> - `scripts/stage2.py` +32 -16
> - `tests/test_stage2_preflight_gates.py` +47 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-4: no fixed line
> - L2-6: no fixed line
> - L2-8: no fixed line
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/runner-preflight-gates/stage2/attempts/runner-preflight-gates/attempt-1-20261201T044212985995Z-958e2000.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1346 files, 6363 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/runner-preflight-gates/stage2/attempts/runner-preflight-gates/attempt-2-20261201T044212985995Z-958e2000.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1346 files, 6367 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/runner-preflight-gates/plan.md, plans/changes/runner-preflight-gates/spec.md — unchanged
