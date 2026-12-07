---
title: "Findings — model-catalog-catch-up"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-xzjs
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — model-catalog-catch-up

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6707 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-catalog-catch-up/plan.md` +51 -0
> - `plans/changes/model-catalog-catch-up/spec.md` +67 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-12-05: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1414 files, 6707 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6709 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:564fba26704723d1d9539555cb7b849b84b4e839439c273d494afc8674383405

Spec review commit: e59b3d6f7d20e61a1ea43d708f76d7500d703f19

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC2 and AC4; decisions.md Q-1; model-endpoints.yaml:202, 206-207 | glm-5.2, mimo-v2.5 and mimo-v2.5-pro are still declared, with a mark, because the maintainer answered kimi-admission Q-3 with "Markieren, behalten" (plans/changes/archive/2026-11-06-kimi-admission/decisions.md:65). The reason given there is "a return of the model needs no new admission". Q-1's answer names neither glm-5.2 nor deprecation, and it does not say it supersedes Q-3. The spec does not mention Q-3. Reading A: Q-1 supersedes Q-3, so a still-disabled glm-5.2 and still-deprecated mimo ids are removed (AC2, AC4). Reading B: Q-1 covers only the four ids its context names (glm-5.3, grok-4.7, qwen3.8-max, kimi-k3) and Q-3 still holds. The three then stay declared with a refreshed mark, AC4 falls away, and glm-5.2 leaves AC1 and AC2. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1 (list of six) and AC7; model-endpoints.yaml:266-268, 417-419 | gpt-6-luna and gpt-5.6-luna are recorded as 403 "Model access is disabled" (dated skips of 2026-11-06). AC1 leaves them out, and AC7 keeps gpt-6-luna for a terms re-read. Reading A: Q-1's "the models with disabled access" means AC1's six, so both stay declared and skipped, and only gpt-6-luna's terms are re-read. Reading B: it means every Go model recorded as access-disabled, so both are re-measured and removed if still disabled. Reading B also needs a measuring path the spec does not name: the probe calls only `ladder`, which drops dated skips (scripts/stage2.py:2233, 2501, 15734). | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("fresh"), AC2 ("freshly confirmed"); decisions.md Q-1 context | "Fresh" has no bound. Q-1's context cites a prepare-loop 403 for glm-5.3, grok-4.7, qwen3.8-max and kimi-k3 "on 2026-12-05", a day after the 2026-12-04 answer. The topic dates the same 403 list 2026-11-12, and research.md (unclear, item 6) found no record of the 2026-12-05 run. Reading A: the 2026-12-05 measurement is the re-measurement Q-1 asked for, so those four are removed on it, and only glm-5.2, deepseek-v4-pro and the mimo ids are measured again. Reading B: fresh means a new recorded measurement at the special-run commit, so every named id is measured again and the 2026-12-05 statement counts for nothing. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC2, AC3 and AC4 | Nothing defines the evidence for "confirmed disabled access" or "confirmed deprecated", so the implementer would have to decide: (a) whether any 403 confirms disabled access, or only one whose text reads "Model access is disabled" (the probe records only the error text, scripts/stage2.py:15708); (b) whether only 410 ModelDeprecated confirms deprecation, or also a 404 or unknown-model answer, or absence from the live catalog; (c) whether one call is enough or a repeat is needed; (d) what happens to a mimo id that answers or fails with something other than 410, or to one of AC1's six that now returns 410. AC3 covers only the six, and AC4 covers only a confirmed deprecation. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC1 to AC4; model-endpoints.yaml:307-416 | The terms readings of glm-5.3, grok-4.7, qwen3.8-max, kimi-k3, glm-5.2, mimo-v2.5 and mimo-v2.5-pro all end on 2026-12-14. From 2026-12-15, `terms_problem` takes them out of `ladder` (scripts/stage2.py:2501), so the probe no longer calls them and AC1 cannot be met. The spec sets no deadline for the measurement. It also does not say whether terms of a model about to be removed are re-read just so it can be measured, or whether a model that cannot be measured is kept or removed. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("the free rule"); model-endpoints.yaml:499-540, 724-734 | There are two free rules. The review loop's `free_stage` excludes both longcat-2.5-free and longcat-2.5-preview-free. The research swarm's `online_free` excludes only longcat-2.5-free, although the yaml says an exclusion added above "is added here as well". Reading A: AC6 means `free_stage`, so it is green as the file stands. Reading B: AC6 means both rules. Then, if the live catalog lists longcat-2.5-preview-free, `online_free` admits it, AC6 is red, and the change must add it to `online_free`. The third non-goal ("broadening the free exclusion policy beyond the catalog check") may or may not allow that addition. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md, AC6; Non-goals, third bullet | The exclude lists match exact ids (scripts/stage2_free.py:130, 146). The topic's risk is a live longcat spelling that no exclude entry names. Such an id is admitted, yet AC6 stays green: its refutation fires only if the evidence omits an id or if an id that is already excluded gets admitted. So AC6 cannot go red for the case it exists for. The spec also does not say what to do about it. It is silent on whether a live longcat id with no exclude entry is added (the maintainer took longcat out "for good", yaml:503). It is also silent on whether an exclude entry that is absent from the catalog is kept or removed. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md, AC7; Problem, second bullet | AC7's six ids are the topic's list for the 2026-11-16 expiry, while the Problem says "most relevant models" are valid only until 2026-12-14. Reading A: only those six are re-read. Then hy3, hy4-preview, mimo-v2.6-pro, mimo-v2.6-flash, qwen3.7-plus, kimi-k2.7-code, minimax-m3.1-flash, step-5-preview, and any of AC1's six kept on an inconclusive result, all expire on 2026-12-14. The paid ladder is left with the two DeepSeek models plus AC7's re-read ids. Reading B: every retained Go model with a 2026-12-14 reading is re-read or dropped. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("remains declared"); model-endpoints.yaml:194, 239-247, 706 | longcat-2.0 is not in `modelle` (it left on 2026-11-13) but still has a `modelle_terms` record, and "a modelle_terms record alone admits a Go model for research". Reading A: longcat-2.0 is not declared, so AC7 does not apply and its record lapses on 2026-12-14. Reading B: the terms record counts as a declaration, so it is re-read and keeps longcat-2.0 admitted for the research swarm, against the maintainer's removal. The alternative, deleting the record, is named by no criterion. | Opus | in spec | — |
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, AC7; model-endpoints.yaml:123-142 | AC7 names no provider, unlike AC1, AC2 and AC4. glm-5.3-flash is also declared under `glm-coding-plan` (Z.ai), where its reading is the subscription end, 2026-12-08. Reading A: AC7 covers the opencode-go records only. Reading B: the Z.ai glm-5.3-flash also "remains declared", so after 2026-12-08 AC7 is red unless that reading is renewed, and only the maintainer can supply the renewal. | Opus | in spec | — |
| S-11 | MAJOR | SPEC | base | spec.md, AC7 ("valid at verification") | Every opencode-go reading among AC7's six is valid through 2026-12-14 (model-endpoints.yaml:239-296). Any verification before 2026-12-15 finds them valid with no work done, so AC7 cannot go red in the window where this change will most likely be verified, while the merged readings lapse days later. "Verification" is also not fixed to a point: `make verify`, phase 6, or the merge. | Opus | in spec | — |
| S-12 | MAJOR | SPEC | base | spec.md, AC7; Non-goals, second bullet | The spec is silent on a re-read that changes the terms: a longer retention period (the maintainer admitted the 30-day models explicitly, yaml:652-656), training no longer "Not used", or a model the privacy table no longer lists. The implementer would have to choose on their own between recording the new terms and keeping the model, dropping it, or stopping for the maintainer. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("associated explanatory text", "described as available") | Reading A: only present-tense text in model-endpoints.yaml changes. Reading B: dated history counts too, so these get edited, which rewrites quoted sources and dated measurement records: the `bemerkung` sentence saying `qwen3.8-max` and `grok-4.7` "run" (yaml:615-616), the Responses-API `quelle` naming grok-4.7 and gpt-6-luna (yaml:570), the gpt-6-luna and gpt-5.6-luna `grund` naming grok-4.7 as the measured model (yaml:268, 419), and dated docs such as docs/research/2026-11-06-go-wire-apis.md. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6712 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6714 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:3ec3f8ea2ad23600c1337e23ec132eaa8e281b85eb3f75cf30e2ff0c00dd4a0c

Spec review commit: e14891f42086f1e66aee195642479602e38f5389

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-14 | MAJOR | SPEC | base | spec.md, AC1 (gpt-6-luna, gpt-5.6-luna); Non-goals, third bullet; scripts/stage2.py:2233-2235, 15734 | AC1 needs one measurement of gpt-6-luna and gpt-5.6-luna before 2026-12-15, but the spec names no way to take it, and the existing paths refuse both models. The checked call path rejects any model with an `uebersprungen` record (`_reading_problem`, stage2.py:2233), and the probe's paid loop calls only `ladder`, which drops those models (stage2.py:15734). The implementer has to choose between three different changes. (a) Lift the skip in model-endpoints.yaml before the evidence exists. That is a decision-file edit, and it makes both models selectable for every run in the meantime. (b) Call outside the checked path, without its admission and leak checks. (c) Add new calling code. The non-goals rule out only changes to how the probe records calls, so none of the three is excluded or chosen. | Opus | in spec | — |
| S-15 | MAJOR | SPEC | base | spec.md, AC3 and AC4; decisions.md S-1, S-4; model-endpoints.yaml:266-268, 417-419 | AC3 says only that a model is "retained on that evidence". It does not say what the yaml records for a retained model afterwards. Case 1: gpt-6-luna or gpt-5.6-luna now answers. Either its `uebersprungen`/`grund` stays, still citing the 2026-11-06 403, and the model stays unselectable while AC7 renews its terms; or the skip is lifted and the model enters the paid ladder. Case 2: one of the seven returns 410 `ModelDeprecated` or times out. Either it gets an unreachable mark like glm-5.2 and the mimo ids (S-1: deprecated models stay declared with their mark), or it stays unmarked and selectable. AC4 covers only the three models already marked. No criterion can go red for either case. | Opus | in spec | — |
| S-16 | MAJOR | SPEC | base | spec.md, AC1 (first four) and AC2; scripts/jobs.py:220-223, 621-640; research.md "What is unclear" item 6; decisions.md S-3 | The evidence for glm-5.3, grok-4.7, qwen3.8-max and kimi-k3 is fixed to jobs `20261205T060144Z-be26a0` and `20261205T061649Z-014d81`. Job records live outside the repository, in `${XDG_STATE_HOME:-~/.local/state}/coding-harness/jobs`, and are deleted 14 days after they end, around 2026-12-19. decisions.md S-3 says research.md records the jobs. research.md does not name them, and its item 6 found no record of a measurement for these four. The spec is silent on three cases: the records are gone or unreadable; they show a 403 without the text `Model access is disabled` that AC2 requires; or they do not show a model's result at all. It does not say whether those models are then measured again before 2026-12-15, like the other three, or kept. In each case AC1 stays red and nothing leads to green. | Opus | in spec | — |
| S-17 | MAJOR | SPEC | base | spec.md, AC6; research.md "What is unclear" item 4; model-endpoints.yaml:597-601, 730-734 | AC6 relies on "the 2026-12-05 live catalog", but no read of that catalog exists; research item 4 says it was not read. The catalog comes from a forced live refresh, so it cannot be fetched again after that date. The spec does not say who reads and records it, or what applies if implementation reads it later: that day's catalog, or a stop. The test checks recorded fixtures with exact-id matching. A live longcat-2.5 id the implementer never recorded therefore cannot make AC6 red, which is the case the criterion exists to catch. The spec also does not define "longcat-2.5 spelling" or "matching catalog ID". Example: is `longcat-2.5-flash-free` covered, i.e. does every id starting `longcat-2.5` count, or only variants of the same model? | Opus | in spec | — |
| S-18 | MINOR | SPEC | base | spec.md, AC4 ("refreshed if evidence warrants it"); model-endpoints.yaml:202, 206-207, 306, 343, 353 | AC1 does not measure glm-5.2, mimo-v2.5 or mimo-v2.5-pro, and AC4 names no evidence or condition that "warrants" a refresh. The implementer has to decide alone whether a 2026-12-05 job result, if the jobs include these ids, replaces "not reachable since 2026-10-30". The refutation covers only removal and loss of the mark, so the "refreshed" half of AC4 cannot go red. | Opus | in spec | — |
| S-19 | MINOR | SPEC | base | spec.md, AC5 refutation; Non-goals, third bullet; decisions.md S-13; model-endpoints.yaml:612, 615-616 | AC5's refutation turns red on a state the decisions want to keep. If qwen3.8-max or grok-4.7 is removed, the dated sentence "On 2026-11-06 … `qwen3.8-max` … and `grok-4.7` run" is present-tense text describing them as available, so AC5 is refuted. If gpt-6-luna is removed, "`gpt-6-luna` uses openai-responses" refutes it in the same way. The third non-goal and S-13 keep exactly these dated measurement records unchanged, and S-13 named yaml:615-616 as dated history. AC5 and the non-goal cannot both hold for these lines. | Opus | in spec | — |
| S-20 | MINOR | SPEC | base | spec.md, AC9 and AC2 | AC9 cannot go red against the delivered change. AC2 removes the terms record of every removed model, so no delivered state can contain renewed terms for a removed model. The refutation, "completion requires renewing", is a requirement on the process, not an input or state of the change that a check could find. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6715 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6718 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:c6d59e0ae7e21aa9eeb67560df8ae5e478ecdbe3ec2ebfe96ec04fa70ed0c753

Spec review commit: d4b62de7d7eaa280b9f38879beffd096204a55aa

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-21 | [AMBIGUITY] | SPEC | base | spec.md, AC2 and AC5; decisions.md S-16; model-endpoints.yaml:192-219, 495-541, 730-734; scripts/stage2_free.py:141-173 | `hy4-flash-free` has no `modelle` entry and no `modelle_terms` record under `opencode-go`. It reaches runs as a free member: both free rules admit every fresh catalog id ending `-free` that no exclude list names, and the handovers of 2026-11-26 to 2026-11-30 show it as the free swarm. So AC2's "its OpenCode Go model and terms declarations are removed" has nothing to act on for this model. Reading A: there is no declaration to remove, so AC2 holds as the file stands and nothing changes. While Pi's catalog lists the id, both free rules keep selecting it, and prepare-loop probes it and reports it unavailable on every run. AC5 ("a removed model remains selectable") is then either not about it or already red. Reading B: "removed" means it is no longer selectable, so the change adds dated `free_stage` and `online_free` exclude entries for it. No criterion names that edit to the free rules, and the entries would stay after the catalog drops the id. | Opus | in spec | — |
| S-22 | [AMBIGUITY] | SPEC | base | spec.md, Definition of Done, second bullet; decisions.md S-14, S-16; docs/WORKFLOW.md:1419-1423; scripts/stage2.py:15668-15752 | The Definition of Done asks the pull request to record a "special-run commit". It also says "failed or inconclusive measurements remain visible and prevent an unsupported removal". Yet no criterion takes a measurement: after S-14 and S-16, the evidence for every assessed model is the 2026-12-05 record. Reading A: the change runs `stage2.py probe` once after the yaml edit, as its declared special run. That is one paid call per remaining ladder rung and one per free member, with call lines in this change's findings.md, and the pull request records that commit and any failures. Reading B: no call runs. "Special-run commit" names the commit the two 2026-12-05 prepare-loop jobs ran at. research.md does not record that commit, and the job records are deleted after 14 days. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md, AC6 and AC7; decisions.md S-6; model-endpoints.yaml:533-540, 724-734 | decisions.md S-6 says both free rules exclude both spellings. AC6 requires only the ids that the implementation-day catalog lists. AC7 requires both spellings only while the catalog cannot be read. Today `online_free` lacks `longcat-2.5-preview-free`. Reading A (S-6): the id is added to `online_free` whatever the catalog shows. Reading B (AC6 as written): it is added only if that day's catalog lists it. Otherwise `online_free` stays `[iceman-contributor-free, longcat-2.5-free]` and AC6 is green. If the id returns to the catalog later, the research swarm's free seats admit it. The yaml rule "an exclusion added above is added here as well" (line 729) points to A, but no criterion goes red under B. | Opus | in spec | — |
| S-24 | MINOR | SPEC | base | spec.md, AC1; Protected areas; research.md:81-99 and "What is unclear" item 3; model-endpoints.yaml:125, 203 | AC1 requires "provider-specific" evidence, but its refutation tests only for an attributable result, so the provider half of the criterion cannot go red. Of the nine recorded lines, only grok-4.7's names a provider ("opencode-go API error"). The record nowhere says that prepare-loop probes only `opencode-go`. research.md item 3 still says it is unknown whether the 403 for `glm-5.3` came from Z.ai or OpenCode Go, and `glm-5.3` is declared under both. A record that leaves this open passes AC1, although the protected area forbids inferring one provider's declarations from another provider's results. | Opus | in spec | — |

Stage-2 call, 2026-12-06: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6760 commits, 12 rules.

Stage-2 call, 2026-12-06: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6799 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +4 -2
> - `tests/test_model_endpoints.py` +288 -3
> - `tests/test_stage2_research_catalog.py` +121 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse; ruff format exited 2.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_model_endpoints.py:1147:30: SyntaxError: Boolean expression cannot be used here
>      |
> 1145 |     for model in sorted(REMOVED_UNAVAILABLE):
> 1146 |         entry = _assessment_entry()
> 1147 |         entry["modelle"] = [*entry.get("modelle") or [], model]
>      |                              ^
> 1148 |         assert unavailable_removal_problems(entry), f"{model}: a planted modelle remainder passed"
> 1149 |         entry = _assessment_entry()
>      |
>
> tests/test_model_endpoints.py:1290:30: SyntaxError: Boolean expression cannot be used here
>      |
> 1288 |     planted = copy.deepcopy(loaded)
> 1289 |     entry = next(item for item in planted["endpunkte"] if item.get("name") == "opencode-go")
> 1290 |     entry["flash_swarm"] = [*entry.get("flash_swarm") or [], "grok-4.7"]
>      |                              ^
> 1291 |     found = selection_removal_problems(planted)
> 1292 |     assert any("flash_swarm" in problem for problem in found), found
>      |
>
> Found 2 errors.
> ```

Stage-2 call, 2026-12-06: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1414 files, 6807 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +1 -1
> - `tests/test_model_endpoints.py` +2 -2
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_model_endpoints.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> __________________ test_unavailable_models_removed_with_terms __________________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_unavailable_models_removed_with_terms() -> None:
>         """Criterion 2: the 403-disabled and not-included ids hold no OpenCode Go model or terms declaration.
>     
>         Only the two confirming responses remove; a timeout or a 410 authorizes nothing (criterion 3),
>         so this names exactly the eight ids the measurement records with those responses, nothing else.
>         """
>         problems = unavailable_removal_problems(_assessment_entry())
> >       assert problems == [], "; ".join(problems)
> E       AssertionError: deepseek-v4-pro (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle; deepseek-v4-pro (403 "Model access is disabled", 2026-12-05) keeps its opencode-go modelle_terms record; glm-5.3 (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle; glm-5.3 (403 "Model access is disabled", 2026-12-05) keeps its opencode-go modelle_terms record; grok-4.7 (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle; grok-4.7 ( [… 1028 characters left out …]
> E       assert ['deepseek-v4... record', ...] == []
> E         
> E         Left contains 16 more items, first extra item: 'deepseek-v4-pro (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle'
> E         Use -v to get more diff
>
> tests/test_model_endpoints.py:1143: AssertionError
> _________________________ test_hy4_flash_free_excluded _________________________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_hy4_flash_free_excluded():
>         """Criterion 11: from a fresh catalog, neither rule admits `hy4-flash-free` (400 not included, 2026-12-05)."""
>         loaded = declaration()
>         entry = go_entry(loaded)
>         online = (loaded.get("research_swarm") or {}).get("online_free") or {}
>         excluded_free = {str(record["id"]) for record in (entry.get("free_stage") or {}).get("exclude") or []}
>         excluded_online = {str(item) for item in online.get("exclude") or []}
> >       assert HY4_FLASH_FREE in excluded_free, "the free_stage rule does not name hy4-flash-free"
> E       AssertionError: the free_stage rule does not name hy4-flash-free
> E       assert 'hy4-flash-free' in {'cat-jam-free', 'iceman-contributor-free', 'longcat-2.5-free', 'longcat-2.5-preview-free', 'step-5-preview-free'}
>
> tests/test_stage2_research_catalog.py:1484: AssertionError
> ________________________ test_known_longcat_exclusions _________________________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_known_longcat_exclusions():
>         """Criterion 7: both rules name and enforce both known longcat spellings, whatever the catalog holds."""
>         loaded = declaration()
>         entry = go_entry(loaded)
>         online = (loaded.get("research_swarm") or {}).get("online_free") or {}
>         excluded_free = {str(record["id"]) for record in (entry.get("free_stage") or {}).get("exclude") or []}
>         excluded_online = {str(item) for item in online.get("exclude") or []}
>         assert set(KNOWN_LONGCAT) <= excluded_free, "the free_stage rule does not name both known longcat spellings"
> >       assert set(KNOWN_LONGCAT) <= excluded_online, "the online_free rule does not name both known longcat spellings"
> E       AssertionError: the online_free rule does not name both known longcat spellings
> E       assert {'longcat-2.5...preview-free'} <= {'iceman-cont...cat-2.5-free'}
> E         
> E         Extra items in the left set:
> E         'longcat-2.5-preview-free'
>
> tests/test_stage2_research_catalog.py:1467: AssertionError
> __________________ test_longcat_exclusions_match_catalog_ids ___________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_longcat_exclusions_match_catalog_ids():
>         """Criterion 6: fixture catalog ids under the `longcat-2.5` prefix are admitted by neither rule.
>     
>         The fixture carries the two spellings the dated record names; a longer implementation-day
>         catalog read adds further ids to the exclusions and is reviewed in research.md (criterion
>         ledger row 6), never parsed here.
>         """
>         loaded = declaration()
>         catalog = list(KNOWN_LONGCAT)
> >       assert free_rule_admissions(loaded, catalog) == {"free_stage": [], "online_free": []}
> E       AssertionError: assert {'free_stage'...review-free']} == {'free_stage'...ine_free': []}
> E         
> E         Omitting 1 identical items, use -vv to show
> E         Differing items:
> E         {'online_free': ['longcat-2.5-preview-free']} != {'online_free': []}
> E         Use -v to get more diff
>
> tests/test_stage2_research_catalog.py:1501: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_endpoints.py::test_retained_models_have_reread_terms
> FAILED tests/test_model_endpoints.py::test_unavailable_models_removed_with_terms
> FAILED tests/test_stage2_research_catalog.py::test_hy4_flash_free_excluded - ...
> FAILED tests/test_stage2_research_catalog.py::test_known_longcat_exclusions
> FAILED tests/test_stage2_research_catalog.py::test_longcat_exclusions_match_catalog_ids
> 5 failed, 4 passed in 1.77s
> ```

Stage-2 call, 2026-12-06: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1414 files, 6807 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> __________________ test_unavailable_models_removed_with_terms __________________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_unavailable_models_removed_with_terms() -> None:
>         """Criterion 2: the 403-disabled and not-included ids hold no OpenCode Go model or terms declaration.
>     
>         Only the two confirming responses remove; a timeout or a 410 authorizes nothing (criterion 3),
>         so this names exactly the eight ids the measurement records with those responses, nothing else.
>         """
>         problems = unavailable_removal_problems(_assessment_entry())
> >       assert problems == [], "; ".join(problems)
> E       AssertionError: deepseek-v4-pro (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle; deepseek-v4-pro (403 "Model access is disabled", 2026-12-05) keeps its opencode-go modelle_terms record; glm-5.3 (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle; glm-5.3 (403 "Model access is disabled", 2026-12-05) keeps its opencode-go modelle_terms record; grok-4.7 (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle; grok-4.7 ( [… 1028 characters left out …]
> E       assert ['deepseek-v4... record', ...] == []
> E         
> E         Left contains 16 more items, first extra item: 'deepseek-v4-pro (403 "Model access is disabled", 2026-12-05) remains in opencode-go modelle'
> E         Use -v to get more diff
>
> tests/test_model_endpoints.py:1143: AssertionError
> _________________________ test_hy4_flash_free_excluded _________________________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_hy4_flash_free_excluded():
>         """Criterion 11: from a fresh catalog, neither rule admits `hy4-flash-free` (400 not included, 2026-12-05)."""
>         loaded = declaration()
>         entry = go_entry(loaded)
>         online = (loaded.get("research_swarm") or {}).get("online_free") or {}
>         excluded_free = {str(record["id"]) for record in (entry.get("free_stage") or {}).get("exclude") or []}
>         excluded_online = {str(item) for item in online.get("exclude") or []}
> >       assert HY4_FLASH_FREE in excluded_free, "the free_stage rule does not name hy4-flash-free"
> E       AssertionError: the free_stage rule does not name hy4-flash-free
> E       assert 'hy4-flash-free' in {'cat-jam-free', 'iceman-contributor-free', 'longcat-2.5-free', 'longcat-2.5-preview-free', 'step-5-preview-free'}
>
> tests/test_stage2_research_catalog.py:1484: AssertionError
> ________________________ test_known_longcat_exclusions _________________________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_known_longcat_exclusions():
>         """Criterion 7: both rules name and enforce both known longcat spellings, whatever the catalog holds."""
>         loaded = declaration()
>         entry = go_entry(loaded)
>         online = (loaded.get("research_swarm") or {}).get("online_free") or {}
>         excluded_free = {str(record["id"]) for record in (entry.get("free_stage") or {}).get("exclude") or []}
>         excluded_online = {str(item) for item in online.get("exclude") or []}
>         assert set(KNOWN_LONGCAT) <= excluded_free, "the free_stage rule does not name both known longcat spellings"
> >       assert set(KNOWN_LONGCAT) <= excluded_online, "the online_free rule does not name both known longcat spellings"
> E       AssertionError: the online_free rule does not name both known longcat spellings
> E       assert {'longcat-2.5...preview-free'} <= {'iceman-cont...cat-2.5-free'}
> E         
> E         Extra items in the left set:
> E         'longcat-2.5-preview-free'
>
> tests/test_stage2_research_catalog.py:1467: AssertionError
> __________________ test_longcat_exclusions_match_catalog_ids ___________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_longcat_exclusions_match_catalog_ids():
>         """Criterion 6: fixture catalog ids under the `longcat-2.5` prefix are admitted by neither rule.
>     
>         The fixture carries the two spellings the dated record names; a longer implementation-day
>         catalog read adds further ids to the exclusions and is reviewed in research.md (criterion
>         ledger row 6), never parsed here.
>         """
>         loaded = declaration()
>         catalog = list(KNOWN_LONGCAT)
> >       assert free_rule_admissions(loaded, catalog) == {"free_stage": [], "online_free": []}
> E       AssertionError: assert {'free_stage'...review-free']} == {'free_stage'...ine_free': []}
> E         
> E         Omitting 1 identical items, use -vv to show
> E         Differing items:
> E         {'online_free': ['longcat-2.5-preview-free']} != {'online_free': []}
> E         Use -v to get more diff
>
> tests/test_stage2_research_catalog.py:1501: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_endpoints.py::test_retained_models_have_reread_terms
> FAILED tests/test_model_endpoints.py::test_unavailable_models_removed_with_terms
> FAILED tests/test_stage2_research_catalog.py::test_hy4_flash_free_excluded - ...
> FAILED tests/test_stage2_research_catalog.py::test_known_longcat_exclusions
> FAILED tests/test_stage2_research_catalog.py::test_longcat_exclusions_match_catalog_ids
> 5 failed, 4 passed in 2.11s
> ```

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6827 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6828 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-07

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-2 — `model-endpoints.yaml` — runner-held path
- L1-14 — `model-endpoints.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-2, L1-14 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/model-catalog-catch-up@ef9ec9be/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6833 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +1 -1
> - `tests/test_model_endpoints.py` +11 -13
> - `tests/test_pi_contract.py` +1 -1
> - `tests/test_stage2_go_access.py` +7 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-catalog-catch-up/plan.md, plans/changes/model-catalog-catch-up/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 126 lines of this gate left out …]
>         assert set(terms) >= set(entry["modelle"]), "a declared paid model has no terms record at all"
>         deepseek = {"deepseek-v4.1-flash", "deepseek-v4-pro"}
>         for model, record in terms.items():
>             if model in deepseek:
>                 continue
>             assert isinstance(record.get("gelesen"), str) and record["gelesen"], model
>             assert isinstance(record.get("valid_until"), str), f"{model}: the expiry is not the quoted string"
>             expected = (dt.date.fromisoformat(record["gelesen"]) + dt.timedelta(days=30)).isoformat()
>             stated = f"valid through {record['valid_until']}" in str(record.get("aufbewahrung", ""))
> >           assert record["valid_until"] == expected or stated, (
>                 f"{model}: {record['valid_until']} is neither the reading plus 30 days nor an end date the record states"
>             )
> E           AssertionError: glm-5.3-flash: 2027-01-06 is neither the reading plus 30 days nor an end date the record states
> E           assert ('2027-01-06' == '2027-01-05'
> E             
> E             - 2027-01-05
> E             ?          ^
> E             + 2027-01-06
> E             ?          ^ or False)
>
> tests/test_stage2_terms_expiry.py:499: AssertionError
> _____________ test_both_deepseek_records_use_the_documented_expiry _____________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_both_deepseek_records_use_the_documented_expiry() -> None:
>         """Criterion 7: both DeepSeek records carry the source's own end date, after the reading, and the prose.
>     
>         The 2026-10-25 re-read set 2026-10-31; a monthly renewal moves both
>         dates, so the test pins the rule rather than those dates (review loop row L1-3).
>         """
>         terms = stage2.endpoint_entry(REPO_ROOT)["modelle_terms"]
>         for model in ("deepseek-v4.1-flash", "deepseek-v4-pro"):
> >           record = terms[model]
> E           KeyError: 'deepseek-v4-pro'
>
> tests/test_stage2_terms_expiry.py:512: KeyError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=40251) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29119: DeprecationWarning: This process (pid=40201) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2_terms_expiry.py::test_non_deepseek_records_receive_reading_plus_thirty_days
> FAILED tests/test_stage2_terms_expiry.py::test_both_deepseek_records_use_the_documented_expiry
> 2 failed, 7910 passed, 17 skipped, 6 warnings in 1099.91s (0:18:19)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76391 earlier lines left out …]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-catalog-catch-up/attempt-1-20261207T021114150094Z-fae918f8.md
> ````

Stage-2 call, 2026-12-07: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 6834 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-catalog-catch-up/plan.md, plans/changes/model-catalog-catch-up/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .....FF......                                                            [100%]
> =================================== FAILURES ===================================
> _____________ test_both_deepseek_records_use_the_documented_expiry _____________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_both_deepseek_records_use_the_documented_expiry() -> None:
>         """Criterion 7: both DeepSeek records carry the source's own end date, after the reading, and the prose.
>     
>         The 2026-10-25 re-read set 2026-10-31; a monthly renewal moves both
>         dates, so the test pins the rule rather than those dates (review loop row L1-3).
>         """
>         terms = stage2.endpoint_entry(REPO_ROOT)["modelle_terms"]
>         for model in ("deepseek-v4.1-flash", "deepseek-v4-pro"):
> >           record = terms[model]
> E           KeyError: 'deepseek-v4-pro'
>
> tests/test_stage2_terms_expiry.py:512: KeyError
> __________ test_non_deepseek_records_receive_reading_plus_thirty_days __________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_non_deepseek_records_receive_reading_plus_thirty_days() -> None:
>         """Criterion 6: every non-DeepSeek record expires `gelesen` plus 30 days, or on the end date its prose states.
>     
>         The rule, not a date, is pinned: a documented renewal re-reads a record
>         and moves both dates, and must not need a test edit (review loop row L1-3).
>         """
>         entry = stage2.endpoint_entry(REPO_ROOT)
>         terms = entry["modelle_terms"]
>         assert set(terms) >= set(entry["modelle"]), "a declared paid model has no terms record at all"
>         deepseek = {"deepseek-v4.1-flash", "deepseek-v4-pro"}
>         for model, record in terms.items():
>             if model in deepseek:
>                 continue
>             assert isinstance(record.get("gelesen"), str) and record["gelesen"], model
>             assert isinstance(record.get("valid_until"), str), f"{model}: the expiry is not the quoted string"
>             expected = (dt.date.fromisoformat(record["gelesen"]) + dt.timedelta(days=30)).isoformat()
>             stated = f"valid through {record['valid_until']}" in str(record.get("aufbewahrung", ""))
> >           assert record["valid_until"] == expected or stated, (
>                 f"{model}: {record['valid_until']} is neither the reading plus 30 days nor an end date the record states"
>             )
> E           AssertionError: glm-5.3-flash: 2027-01-06 is neither the reading plus 30 days nor an end date the record states
> E           assert ('2027-01-06' == '2027-01-05'
> E             
> E             - 2027-01-05
> E             ?          ^
> E             + 2027-01-06
> E             ?          ^ or False)
>
> tests/test_stage2_terms_expiry.py:499: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2_terms_expiry.py::test_both_deepseek_records_use_the_documented_expiry
> FAILED tests/test_stage2_terms_expiry.py::test_non_deepseek_records_receive_reading_plus_thirty_days
> 2 failed, 11 passed in 6.96s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-catalog-catch-up/attempt-2-20261207T021114150094Z-fae918f8.md
> ```

Stage-2 call, 2026-12-07: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1414 files, 6834 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_stage2_terms_expiry.py` +7 -3
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-catalog-catch-up/plan.md, plans/changes/model-catalog-catch-up/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [leerprobe] $ python3 scripts/kit/probe.py --strict
> BLOCK (1):
>   - 4 red case(s) without a declared reason
>       tests.test_model_endpoints::test_inconclusive_results_do_not_authorize_removal
>       tests.test_model_endpoints::test_marked_models_remain_declared
>       tests.test_model_endpoints::test_removed_models_absent_from_selection_declarations
>       tests.test_model_endpoints::test_retained_models_have_reread_terms
>       
>       Add them with: python3 scripts/kit/probe.py --messen
>
> INFO  (1):
>   - 1664 of 1714 cases carry into a foreign repository (97 %)
>       mechanismus 129 · bestand 1285 file(s)
>
> BLOCK (1), repeated last:
>   - 4 red case(s) without a declared reason
> ── [leerprobe] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76464 earlier lines left out …]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-catalog-catch-up/attempt-3-20261207T021114150094Z-fae918f8.md
> ````

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1443 files, 6839 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-07

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L2-7 — `model-endpoints.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L2-7 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/model-catalog-catch-up@ef9ec9be/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1443 files, 6842 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +1 -2
> - `plans/changes/archive/2026-11-06-terms-expiry/plan.md` +1 -1
> - `tests/test_stage2_go_access.py` +8 -0
> - `tests/test_stage2_terms_expiry.py` +16 -17
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-catalog-catch-up/plan.md, plans/changes/model-catalog-catch-up/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L2-6: the anchors' runs show 1 distinct failing case(s), but the Where cell lists 2 places; every place needs its own failing case on the baseline or planted run
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-catalog-catch-up/attempt-1-20261207T034445162601Z-9ddf1ffb.md
> ```

Stage-2 call, 2026-12-07: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1443 files, 6845 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/model-catalog-catch-up/plan.md, plans/changes/model-catalog-catch-up/spec.md — unchanged

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1443 files, 6851 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1443 files, 6851 commits, 12 rules.
