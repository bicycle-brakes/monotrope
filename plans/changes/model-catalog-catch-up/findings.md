---
title: "Findings — model-catalog-catch-up"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC2 and AC4; decisions.md Q-1; model-endpoints.yaml:202, 206-207 | glm-5.2, mimo-v2.5 and mimo-v2.5-pro are still declared, with a mark, because the maintainer answered kimi-admission Q-3 with "Markieren, behalten" (plans/changes/archive/2026-11-06-kimi-admission/decisions.md:65). The reason given there is "a return of the model needs no new admission". Q-1's answer names neither glm-5.2 nor deprecation, and it does not say it supersedes Q-3. The spec does not mention Q-3. Reading A: Q-1 supersedes Q-3, so a still-disabled glm-5.2 and still-deprecated mimo ids are removed (AC2, AC4). Reading B: Q-1 covers only the four ids its context names (glm-5.3, grok-4.7, qwen3.8-max, kimi-k3) and Q-3 still holds. The three then stay declared with a refreshed mark, AC4 falls away, and glm-5.2 leaves AC1 and AC2. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1 (list of six) and AC7; model-endpoints.yaml:266-268, 417-419 | gpt-6-luna and gpt-5.6-luna are recorded as 403 "Model access is disabled" (dated skips of 2026-11-06). AC1 leaves them out, and AC7 keeps gpt-6-luna for a terms re-read. Reading A: Q-1's "the models with disabled access" means AC1's six, so both stay declared and skipped, and only gpt-6-luna's terms are re-read. Reading B: it means every Go model recorded as access-disabled, so both are re-measured and removed if still disabled. Reading B also needs a measuring path the spec does not name: the probe calls only `ladder`, which drops dated skips (scripts/stage2.py:2233, 2501, 15734). | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("fresh"), AC2 ("freshly confirmed"); decisions.md Q-1 context | "Fresh" has no bound. Q-1's context cites a prepare-loop 403 for glm-5.3, grok-4.7, qwen3.8-max and kimi-k3 "on 2026-12-05", a day after the 2026-12-04 answer. The topic dates the same 403 list 2026-11-12, and research.md (unclear, item 6) found no record of the 2026-12-05 run. Reading A: the 2026-12-05 measurement is the re-measurement Q-1 asked for, so those four are removed on it, and only glm-5.2, deepseek-v4-pro and the mimo ids are measured again. Reading B: fresh means a new recorded measurement at the special-run commit, so every named id is measured again and the 2026-12-05 statement counts for nothing. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC2, AC3 and AC4 | Nothing defines the evidence for "confirmed disabled access" or "confirmed deprecated", so the implementer would have to decide: (a) whether any 403 confirms disabled access, or only one whose text reads "Model access is disabled" (the probe records only the error text, scripts/stage2.py:15708); (b) whether only 410 ModelDeprecated confirms deprecation, or also a 404 or unknown-model answer, or absence from the live catalog; (c) whether one call is enough or a repeat is needed; (d) what happens to a mimo id that answers or fails with something other than 410, or to one of AC1's six that now returns 410. AC3 covers only the six, and AC4 covers only a confirmed deprecation. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC1 to AC4; model-endpoints.yaml:307-416 | The terms readings of glm-5.3, grok-4.7, qwen3.8-max, kimi-k3, glm-5.2, mimo-v2.5 and mimo-v2.5-pro all end on 2026-12-14. From 2026-12-15, `terms_problem` takes them out of `ladder` (scripts/stage2.py:2501), so the probe no longer calls them and AC1 cannot be met. The spec sets no deadline for the measurement. It also does not say whether terms of a model about to be removed are re-read just so it can be measured, or whether a model that cannot be measured is kept or removed. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("the free rule"); model-endpoints.yaml:499-540, 724-734 | There are two free rules. The review loop's `free_stage` excludes both longcat-2.5-free and longcat-2.5-preview-free. The research swarm's `online_free` excludes only longcat-2.5-free, although the yaml says an exclusion added above "is added here as well". Reading A: AC6 means `free_stage`, so it is green as the file stands. Reading B: AC6 means both rules. Then, if the live catalog lists longcat-2.5-preview-free, `online_free` admits it, AC6 is red, and the change must add it to `online_free`. The third non-goal ("broadening the free exclusion policy beyond the catalog check") may or may not allow that addition. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-7 | MAJOR | SPEC | base | spec.md, AC6; Non-goals, third bullet | The exclude lists match exact ids (scripts/stage2_free.py:130, 146). The topic's risk is a live longcat spelling that no exclude entry names. Such an id is admitted, yet AC6 stays green: its refutation fires only if the evidence omits an id or if an id that is already excluded gets admitted. So AC6 cannot go red for the case it exists for. The spec also does not say what to do about it. It is silent on whether a live longcat id with no exclude entry is added (the maintainer took longcat out "for good", yaml:503). It is also silent on whether an exclude entry that is absent from the catalog is kept or removed. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md, AC7; Problem, second bullet | AC7's six ids are the topic's list for the 2026-11-16 expiry, while the Problem says "most relevant models" are valid only until 2026-12-14. Reading A: only those six are re-read. Then hy3, hy4-preview, mimo-v2.6-pro, mimo-v2.6-flash, qwen3.7-plus, kimi-k2.7-code, minimax-m3.1-flash, step-5-preview, and any of AC1's six kept on an inconclusive result, all expire on 2026-12-14. The paid ladder is left with the two DeepSeek models plus AC7's re-read ids. Reading B: every retained Go model with a 2026-12-14 reading is re-read or dropped. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("remains declared"); model-endpoints.yaml:194, 239-247, 706 | longcat-2.0 is not in `modelle` (it left on 2026-11-13) but still has a `modelle_terms` record, and "a modelle_terms record alone admits a Go model for research". Reading A: longcat-2.0 is not declared, so AC7 does not apply and its record lapses on 2026-12-14. Reading B: the terms record counts as a declaration, so it is re-read and keeps longcat-2.0 admitted for the research swarm, against the maintainer's removal. The alternative, deleting the record, is named by no criterion. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, AC7; model-endpoints.yaml:123-142 | AC7 names no provider, unlike AC1, AC2 and AC4. glm-5.3-flash is also declared under `glm-coding-plan` (Z.ai), where its reading is the subscription end, 2026-12-08. Reading A: AC7 covers the opencode-go records only. Reading B: the Z.ai glm-5.3-flash also "remains declared", so after 2026-12-08 AC7 is red unless that reading is renewed, and only the maintainer can supply the renewal. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-11 | MAJOR | SPEC | base | spec.md, AC7 ("valid at verification") | Every opencode-go reading among AC7's six is valid through 2026-12-14 (model-endpoints.yaml:239-296). Any verification before 2026-12-15 finds them valid with no work done, so AC7 cannot go red in the window where this change will most likely be verified, while the merged readings lapse days later. "Verification" is also not fixed to a point: `make verify`, phase 6, or the merge. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-12 | MAJOR | SPEC | base | spec.md, AC7; Non-goals, second bullet | The spec is silent on a re-read that changes the terms: a longer retention period (the maintainer admitted the 30-day models explicitly, yaml:652-656), training no longer "Not used", or a model the privacy table no longer lists. The implementer would have to choose on their own between recording the new terms and keeping the model, dropping it, or stopping for the maintainer. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("associated explanatory text", "described as available") | Reading A: only present-tense text in model-endpoints.yaml changes. Reading B: dated history counts too, so these get edited, which rewrites quoted sources and dated measurement records: the `bemerkung` sentence saying `qwen3.8-max` and `grok-4.7` "run" (yaml:615-616), the Responses-API `quelle` naming grok-4.7 and gpt-6-luna (yaml:570), the gpt-6-luna and gpt-5.6-luna `grund` naming grok-4.7 as the measured model (yaml:268, 419), and dated docs such as docs/research/2026-11-06-go-wire-apis.md. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
