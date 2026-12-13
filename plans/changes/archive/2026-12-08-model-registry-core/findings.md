---
title: "Findings — model-registry-core"
category: findings
status: superseded
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — model-registry-core

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1487 files, 6936 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1491 files, 6939 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:745d6a0be8d3ceccb7db9774fec76a137bc25009d28c61fd95437fb79010aeb7

Spec review commit: fdba13564324be28270360a7c0c2f1930148f9d3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 16; criterion 6 | Criterion 16 says only a "recognized usage limit" skips later routes of the same endpoint. For an unreachable provider it says only "tries the next declared route", yet one set of declared patterns identifies both failures. Reading A: an unreachable provider is treated like a limit and skips the endpoint's later routes. A repair whose first Codex call finds the provider unreachable goes straight to Sonnet, and a draft does the same. Each endpoint keeps one pattern list. Reading B: the runner must tell the two kinds apart, with separate patterns or exit statuses per kind. An unreachable first Codex call then moves to the second Codex route, and only a limit skips it. Each endpoint needs two pattern classes, and each class needs its own evidence. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 16; Open decisions (third [DETAIL], retry intervals) | "Skips later routes of the same endpoint" does not say whether a recognized limit also cancels the remaining attempts inside one route entry. Example: the spec review's Opus route has two attempts with a 30-second pause. Reading A: after a limit on the first Opus attempt, the second attempt is skipped and the `opencode-go` fallback runs at once. Reading B: only later route entries are skipped, so the second Opus attempt still runs after the pause, then the fallback. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 1; Open decisions third [DETAIL] ("retain their values when declared") | The spec does not settle which existing limits move into the registry. Reading A follows Q-42 ("reads time limits, attempt counts and retry pauses from it only"). Under it, these become registry values and their constants are deleted: the review-loop reviewer limit (`REVIEWER_MINUTES` = 45 in `scripts/stage2.py`), and the availability-probe limits and retry waits (`PROBE_SECONDS`, `PROBE_RETRY_SECONDS`, `FREE_PROBE_SECONDS`, `FREE_PROBE_RETRY_SECONDS` in `scripts/stage2_availability.py`). That needs a held edit the bootstrapped registry does not contain. Reading B: only limits of steps with a declared route move. This follows criterion 1's "has a declared route", and its refutation names only a step, judge or spec-review fallback. Under it the reviewer and probe limits stay code constants with their current values, and no test may flag them. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 1 (manual phases) | The manual-phase clause cannot go red. The refutation names only a step, judge or spec-review fallback that takes a value from an independent declaration. A manual phase missing from the registry, or one carrying a timeout or attempt count, refutes nothing. The spec also never says which phases are manual. The bootstrapped registry lists interview, verify and commit, but not the by-hand spike path, where Opus runs phase 2a and phase 6 in a session. Q-22 brings hand steps under the registry. With no refuting input, that coverage is left to the implementer's choice. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criteria 26 and 27 | The Flash round has two memberships today. One is the legacy `flash_swarm` list of three named models, read by `new_state` in `scripts/stage2.py`, which refuses to start without it. The other, for availability-prepared runs, is the three cheapest reachable admitted paid models. Reading A: the Flash purpose subgroup names exactly the three legacy members. `new_state` keeps that fixed set, and the availability path stays derived from the ladder. Reading B: the Flash subgroup marks every ladder model as eligible, and the stage takes the three cheapest of them. `new_state` without a preflight then produces a different set from today's. Criterion 26's refutation ("the pre-existing purpose membership changes") does not say which of the two memberships must stay unchanged. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 26 | Free-round and free-research membership is not declared today. Each run discovers it from the live catalog by the `-free` suffix, plus `include`, minus `exclude`. Two hand-synced exclusion lists also exist: `free_stage.exclude` and `research_swarm.online_free.exclude`. Reading A: the central list carries the suffix rule as its free subgroup, live discovery stays, and the two exclusion lists merge into one. Reading B: free ids are listed one by one in the central list. That turns a live set into a fixed one, which criterion 26 itself counts as a refutation. Under B the two exclusion lists stay per purpose, and they then count as the "independent purpose lists" criterion 26 forbids. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 28 | Criterion 28 cannot be refuted by the check named for it. The evidence ("a retained run log and its run identifier") lives in the runner's state outside the repository (`~/.local/state/coding-harness/stage2`; job logs are kept 14 days). The spec does not say where the evidence is to be recorded or how long it is kept. The phase-6 review that the ledger assigns ("not a test") reads only the worktree. It cannot confirm that a run id exists or that its log contains the pattern, so a pattern with an invented run id passes. "Is reported" names no place either: a runner notice on each call, a line in findings or the pull request, or a registry comment. An empty list that is never reported anywhere therefore leaves no state that could refute the criterion. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md Definition of Done second bullet; Non-goals fourth bullet | The Definition of Done requires "planted-fault tests [that] demonstrate drift and admission failures". The Non-goals move "runner and documentation drift gates" to part 2. Reading A: part 1 owes a planted-fault drift test between registry and runner. That is part 2's runner drift gate in all but name, and it is the kind of out-of-scope test that stopped the earlier attempts (Q-34, Q-35). Reading B: "drift" here means only the agent-frontmatter comparison of criterion 21, and no runner drift test is owed in part 1. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md criterion 14; Open decisions third [DETAIL] | The spec does not say what "the implementation diff" counts. Reading A: everything in the pull request except tests and generated files counts. That includes the orchestrator's held edits: the `model-endpoints.yaml` restructured into one list with purpose subgroups, the registry limit patterns and the three prompts. It also includes the change-folder documents (findings rows, plan). Reading B: only the code the implement attempt writes counts. Reading A crosses 800 lines much sooner, so the same work is one pull request under one reading and two under the other. | Opus | in spec | — |
| S-10 | MINOR | SPEC | spec-review-1 | plans/changes/model-registry-core/spec.md Open decisions third [DETAIL] (split boundary); criterion 26 | The split puts the registry reader and shared admission in the first pull request and the runner routes in the second. It does not say which pull request carries the restructured `model-endpoints.yaml` (one list with purpose subgroups). Shared admission in the first pull request reads that list. Its existing readers (`ladder`, `skipped_models`, `new_state`, the free stage, research preparation) only change in the second. Someone splitting must decide alone whether the first pull request keeps the old declaration shape, reads both shapes, or already moves the readers. Each choice leaves a different first pull request that must pass `make verify` on its own. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1491 files, 6951 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1491 files, 6952 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:04674f6a22c56f80b2968660e197bcbbe8b2b3de1f467c7ac0458286ec74a61d

Spec review commit: fabb583ae4a5f03b926dde5ba175a15434dc02c0

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-11 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-core/spec.md criteria 15 and 16; model-registry.yaml `review_loop` and `research_swarm.seats` | Criterion 16 says a recognized limit or unreachable failure "skips later routes of the same endpoint", but does not say whether this covers cost-filled stages, whose members all sit on `opencode-go`. Reading A: it covers every model call. One recognized failure of any member in the free round, the Flash round or a ladder rung skips every later `opencode-go` stage, which ends the loop. The same happens to the remaining Go research seats. The declared `opencode-go` pattern also matches `unavailable`, so one model's "Model is unavailable" (the `step-5-preview-free` exclusion reason) would count as the whole endpoint being unreachable. Today a free round whose members are all rate-limited is dropped, and the Flash stage on the same endpoint takes the round (`scripts/stage2.py:16128`, `:16402`). Reading B: it covers only steps with a declared `routes` list (draft, spec review, implement, repair, review, bounded explore). Review-loop and research seats keep today's per-model drop and replacement. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-core/spec.md criterion 1 (refutation "a runner limit, attempt count or retry pause outside research-swarm limits remains outside the registry"); Open decisions third [DETAIL] | The spec names reviewer, availability-probe and spec-review limits, but it does not say whether that list is closed. Reading A: every limit constant of the runner moves into the registry. That includes ones that bound no model call: `GIT_SECONDS`, `VERIFY_SECONDS`, `TOOL_SECONDS`, `ENTRY_SECONDS`, `PI_VERSION_SECONDS`, `PI_DISCOVERY_SECONDS`, `RED_FIRST_MINUTES`, `KILL_DRAIN_SECONDS` (`scripts/stage2.py`), `CATALOG_SECONDS` and `INTELLIGENCE_SECONDS` (`scripts/stage2_availability.py`), `CLI_TIMEOUT` and `OSASCRIPT_TIMEOUT` (`scripts/stage2_session.py`), `PREPARATION_SECONDS` (`scripts/stage2_research_run.py`), `PER_PROVIDER_LIMIT` (`scripts/stage2_research_dispatch.py`), and the receipt `max_age_seconds` in `model-endpoints.yaml`. Reading B: only limits that bound a model call move: `REVIEWER_MINUTES`, all four probe constants including `FREE_PROBE_SECONDS` and `FREE_PROBE_RETRY_SECONDS`, and the spec-review limit and pause. Under B, `GIT_SECONDS` staying in code is correct, yet the refutation as written turns red on it. The two readings differ by a dozen constants and by the 800-line count in criterion 14. | Opus | in spec | — |
| S-13 | MAJOR | SPEC | spec-review-2 | plans/changes/model-registry-core/spec.md criteria 1, 26, 27, 28; Definition of Done third bullet; Open decisions third [DETAIL] | Several criteria hold only after edits to files that a stage-2 attempt cannot commit. `model-registry.yaml` is human-decided (`provenance.yaml:158`), and `model-endpoints.yaml` is in `RUNNER_HELD` (`scripts/stage2.py:10628`). Criterion 1 needs the spike's hand-run spec-review and review paths under `manual:`, plus the reviewer and probe limits as registry values; the bootstrapped registry has none of these. Criterion 28 needs the Codex and Claude patterns with their evidence. Criterion 26 needs the endpoint list restructured into purpose subgroups with one exclusion list. Q-42 removes the `spec_review` keys. Q-45 says who edits only the three prompt lines. The spec does not say who makes the other held edits. Nor does it say whether they land before implement, so code and tests are written against the new shape, or whether the attempt must code against a declaration shape it cannot write. It also does not say whether the duplicate `research_swarm` model fields (`topic_author`, `judge`, seats) and the `spec_review` block in `model-endpoints.yaml` are deleted in part 1 or left unread like `flash_swarm` (criterion 27). Q-35 records that earlier attempts stopped on owed tests that needed held edits. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-core/spec.md criterion 26 (Flash subgroup); decisions.md round-1 detail S-5 | The spec does not say which models belong to the Flash subgroup. Reading A: every review-ladder model is a Flash member. A prepared run stays as it is today: the three cheapest reachable of all admitted paid models (`scripts/stage2_availability.py:1537`). An unprepared run then takes the first three by `anfragen_5h` (deepseek-v4.1-flash, glm-5.3-flash, qwen3.8-flash) instead of today's mimo-v2.6-pro (`scripts/stage2.py:6207`). Reading B: following Q-40 ("which models serve which purpose does not change"), the subgroup marks the three legacy members. An unprepared run is unchanged. A prepared run can then choose only among those three, so an unreachable member leaves a smaller Flash round instead of being filled by the next cheapest model. Under B the subgroup is also the legacy list in another form, which the refutation ("uses a fixed legacy list") may or may not forbid. | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-core/spec.md criterion 28; criterion 16 | Criterion 16 needs declared exit-status and output patterns for both a usage limit and an unreachable provider. Criterion 28's evidence rule speaks only of "limit patterns", while the registry keeps both kinds in one `limit_or_unreachable` list per endpoint. Reading A: every Codex and Claude entry needs a run identifier, date and matched log line, unreachable patterns and exit statuses included. Where no retained log shows an outage, unreachable Codex and Claude failures stay unrecognized and follow the existing retries, so criterion 16's unreachable rule never fires on draft, implement and repair. Reading B: only limit patterns need log evidence. Unreachable patterns or exit statuses may be declared from documented CLI behaviour without a run, and criterion 28 does not check them. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1491 files, 6961 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1491 files, 6964 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:2695d66a36cc19c08e4cdb96ca6534df193387b3a86e67abcfbf1734b7c4c1ba

Spec review commit: 9acfe296b51747c4478b669737f19729c0c9489a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-16 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-core/spec.md criteria 1 and 6; scripts/stage2.py:13001-13008, :14572-14573, :15834-15835, :16807; model-registry.yaml `steps` | The spec does not mention the runner's second route set. Under `--stage2-off`, implement and repair each run a single Sonnet route labelled `stage-1`, and explore runs Haiku. These routes come from the `SONNET` and `HAIKU` constants, and the registry declares nothing for them. Reading A: they are runner steps with a declared route under criterion 1. Each then needs a registry entry, which is a held edit the bootstrapped registry lacks, and the runner reads the routes from there. Reading B: they stay in code as an off-switch outside the registry. Criterion 1's refutation ("selects one of those values from an independent declaration") then goes red on the `SONNET` constant. Under either reading, criterion 6's refutation ("Either work verb uses a different route order or count") goes red on `implement --stage2-off` and `repair --stage2-off`, because each uses one Sonnet route. As written, criterion 6 either forbids a feature that exists today or requires removing it. | Opus | in spec | — |
| S-17 | MINOR | SPEC | spec-review-3 | plans/changes/model-registry-core/spec.md criterion 6 (Refuted by); criterion 16 | Criterion 6's refutation exempts only "a recognized usage limit" from the fixed route order. Criterion 16, and round-1 detail S-1, also make a recognized unreachable-provider failure skip the endpoint. Input: a repair whose first Codex call fails with a declared unreachable pattern. Criterion 16 requires going straight to Sonnet, so the run is one Codex route and then Sonnet. Criterion 6 counts that as "a different route order or count" and is refuted. The same behaviour turns one of the two criteria red whichever way it is built. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-core/spec.md criteria 3 and 26; model-endpoints.yaml `spec_review` comment ("a model the endpoint's `modelle` admits"); scripts/stage2_session.py:66-69, :173 | Criterion 26 names four purposes for the central endpoint list: research, review ladder, free and Flash. Two other readers admit Go models today by membership in `modelle`. One is the spec-review fallback, whose route Q-42 moves into the registry. The other is the `session` verb, which checks `modelle` for `opencode-go` and `openai-codex`. Once `modelle` becomes one list with purpose subgroups, the spec does not say which subgroup admits these calls. Reading A: they read the review-ladder subgroup, and admission stays as today. Reading B: any model in the central list with valid terms qualifies, which is the research rule. Then `longcat-2.0`, which has a terms record but is off the ladder, becomes admissible as the spec-review fallback and as a session model. Reading C: each gets a new purpose of its own, which criterion 26's list does not name. A criterion-3 test that sets `longcat-2.0` as the spec-review fallback is refused under A and admitted under B. | Opus | in spec | — |
| S-19 | MINOR | SPEC | spec-review-3 | plans/changes/model-registry-core/research.md ("Added on 2026-12-08 by other changes"); spec.md criteria 1 and 16; model-registry.yaml `steps.spec_review` | research.md records that coding-harness-1ajx (flash-spec-round Q-9) already declared "the spec review's first-round model and its reviewer roles" in the registry. This branch's registry and the spec know only the Opus → `deepseek-v4.1-flash` route list for the spec review, and round-2 detail S-11 classes the spec review as a route list. After the rebase, the implementer must decide two things alone. First, whether that first round is a route list or a cost-filled stage, which under criterion 16 means endpoint skipping or per-member replacement. Second, whether its reviewer roles are runner steps that criterion 1 requires the registry to specify. The spec settles neither. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1491 files, 6970 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1491 files, 6982 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:5a3a2e63bf97317c6c99dd7699fb46a765ea67c9cd75880326e0242c145bc6e8

Spec review commit: cad4aaffc43c8dae9d5ab45955f5d43069b7f5a7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-20 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-core/spec.md criterion 1 (Refuted by); scripts/stage2_swarm.py:398, :499-502; scripts/stage2.py:4237-4242; scripts/stage2_research_judge.py:24-41 | Criterion 1 is refuted only when a step, judge or spec-review fallback "selects" a value from an independent declaration. Some code does not select a model but limits which model the registry may name, and the spec does not say what happens to it. `OPUS_ROLES` refuses a topic author, finder merge or judge that is not `claude-opus*` on `claude-code-plan`. `invocation_problem` refuses online seats that are not on `opencode-go`. The spec-review fallback is refused on any endpoint except `opencode-go`. The judge's capacity policy names `claude-opus-5-5` and sizes the judge packet for that model. Reading A: these checks stay. A registry edit that makes the judge `claude-sonnet-5-5`, or moves the spec-review fallback to `openai-codex`, is then refused at run time until the code changes too, and the judge packet stays sized for Opus. Criterion 1 still passes, because nothing selects a value from code. Reading B: they count as independent declarations and are removed or derived from the registry. The same registry edit then takes effect on its own. A test that sets the registry judge to Sonnet is refused under A and dispatched under B. | Opus | open | — |
| S-21 | MINOR | SPEC | spec-review-4 | plans/changes/model-registry-core/spec.md criteria 16 and 28; Open decisions third [DETAIL] ("Endpoint-specific failure patterns use exit status and output"); model-registry.yaml `failure_patterns` | Criterion 16 recognizes failures "using declared exit-status and output patterns". The registry's `failure_patterns` holds only output regexes under `limit_or_unreachable`. The spec does not say where an exit status is declared, or whether it must match together with an output pattern or can match alone. It also does not say which output is matched: stdout, stderr or both. research.md records that a Codex limit left only "codex call failed: exit 1" in the runner's output, with the reason only in Codex's own session files. Criterion 28 requires a matched log line as evidence and has no equivalent for an exit status. The implementer has to invent the form of an exit-status pattern and choose the matched stream, and a planted-fault test for criterion 16 has no declared shape for an exit-status case. | Opus | open | — |
| S-22 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-core/spec.md criterion 26 (free subgroup); model-endpoints.yaml `free_stage.include`, `research_swarm.online_free.include`; scripts/stage2.py:2885-2893; scripts/stage2_swarm.py:318-326, :488-489; scripts/stage2_free.py:71-72 | Criterion 26 merges the two free exclusion lists into one, and its refutation forbids independent purpose lists that decide membership. It says nothing about the two `include` lists, which mean opposite things today. The review loop's `free_stage.include` adds ids beyond the `-free` suffix (`include_adds=True`). The research swarm's `online_free.include`, when not empty, limits the suffix's ids to the ones listed (`include_adds=False`, and `invocation_problem` refuses an online-free model outside it). Reading A: each purpose keeps its own include list with today's meaning. An id planted in `online_free.include` then decides research free membership on its own, which the refutation counts against the criterion. Reading B: one shared include list, with one meaning for both. If it adds, the research swarm can no longer narrow its free seats. If it limits, a non-empty list ends the review loop's live discovery of every other `-free` id. Both lists are empty today, so every reading passes the current declaration and they differ from the first include anyone adds. | Opus | open | — |
| S-23 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-core/spec.md criterion 26; Open decisions [DETAIL] S-18; model-endpoints.yaml `opencode-go` `modelle` and `modelle_terms.beam-free`; scripts/stage2_free.py:44-64; scripts/stage2.py:2846; scripts/stage2_availability.py:1211; scripts/stage2_swarm.py:491 | Both free selections refuse an id the endpoint admits as paid, and they read "paid" from `modelle` (`stage2_free.model_veto`). Detail S-18 says no reader keeps its own model list, and criterion 26 refutes independent purpose lists. The spec does not say which part of the central list takes over this check. The held declaration already contains a model that separates the readings. `beam-free` ends in `-free`, stands in `modelle`, has every purpose, and is marked `uebersprungen`, and the declaration says a marked record belongs to no subgroup. Reading A: every record of the central list counts as paid, whatever its purposes or mark. `beam-free` stays out of both free rounds, as it is today. Reading B: only the `review_ladder` subgroup counts as paid. While the mark stands, `beam-free` is in no subgroup and is not refused. Once the live catalog lists it again, it joins the review loop's free round and the research free seats under the free class's exemption from reading terms. | Opus | open | — |
| S-24 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-core/spec.md criterion 26 (Flash subgroup); Open decisions [DETAIL] S-14; model-endpoints.yaml `modelle_terms.*.purposes` | Criterion 26 says two things about the Flash round: memberships come from the central list's purpose subgroups, and the Flash subgroup contains every admitted paid ladder model. The held declaration writes a separate `flash` tag on each record next to `review_ladder`, and the spec does not say which governs when the two differ. Reading A: the `flash` tag is the membership. A ladder model without the tag stays out of the Flash round, and a model tagged `flash` without `review_ladder` (for example `longcat-2.0` tagged `[research, flash]`) can be picked for it. Reading B: Flash membership is derived from the admitted `review_ladder` subgroup, and the `flash` tag is ignored or only checked for agreement. Input that separates them: a planted record tagged `[review_ladder]` alone, with the highest `anfragen_5h`. A prepared run leaves it out of the Flash round under A and picks it first under B. Today every record carries the two tags together, so both readings pass the current declaration. | Opus | open | — |

Stage-2 call, 2026-12-08: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1491 files, 6988 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry.py::test_agent_frontmatter_matches_registry` (not yet written)
> `tests/test_model_registry.py::test_all_call_paths_use_shared_admission` (not yet written)
> `tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry` (not yet written)
> `tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models` (not yet written)
> `tests/test_model_registry.py::test_every_attempt_runs_leak_check` (not yet written)
> `tests/test_model_registry.py::test_flash_swarm_block_is_not_read` (not yet written)
> `tests/test_model_registry.py::test_implement_and_repair_fallback_order` (not yet written)
> `tests/test_model_registry.py::test_last_draft_fallback_is_sonnet` (not yet written)
> `tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries` (not yet written)
> `tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes` (not yet written)
> `tests/test_model_registry.py::test_purpose_membership_uses_one_endpoint_list` (not yet written)
> `tests/test_model_registry.py::test_refusal_notifies_and_advances` (not yet written)
> `tests/test_model_registry.py::test_registry_is_human_decided` (not yet written)
> `tests/test_model_registry.py::test_review_ladder_uses_declared_cost` (not yet written)
> `tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted` (not yet written)
> ```

Stage-2 call, 2026-12-08: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1491 files, 6990 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry.py::test_agent_frontmatter_matches_registry` (not yet written)
> `tests/test_model_registry.py::test_all_call_paths_use_shared_admission` (not yet written)
> `tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry` (not yet written)
> `tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models` (not yet written)
> `tests/test_model_registry.py::test_every_attempt_runs_leak_check` (not yet written)
> `tests/test_model_registry.py::test_flash_swarm_block_is_not_read` (not yet written)
> `tests/test_model_registry.py::test_implement_and_repair_fallback_order` (not yet written)
> `tests/test_model_registry.py::test_last_draft_fallback_is_sonnet` (not yet written)
> `tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries` (not yet written)
> `tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes` (not yet written)
> `tests/test_model_registry.py::test_purpose_membership_uses_one_endpoint_list` (not yet written)
> `tests/test_model_registry.py::test_refusal_notifies_and_advances` (not yet written)
> `tests/test_model_registry.py::test_registry_is_human_decided` (not yet written)
> `tests/test_model_registry.py::test_review_ladder_uses_declared_cost` (not yet written)
> `tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted` (not yet written)
> ```

Stage-2 call, 2026-12-08: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1491 files, 6998 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry.py::test_agent_frontmatter_matches_registry` (not yet written)
> `tests/test_model_registry.py::test_all_call_paths_use_shared_admission` (not yet written)
> `tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry` (not yet written)
> `tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models` (not yet written)
> `tests/test_model_registry.py::test_every_attempt_runs_leak_check` (not yet written)
> `tests/test_model_registry.py::test_flash_swarm_block_is_not_read` (not yet written)
> `tests/test_model_registry.py::test_implement_and_repair_fallback_order` (not yet written)
> `tests/test_model_registry.py::test_last_draft_fallback_is_sonnet` (not yet written)
> `tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries` (not yet written)
> `tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes` (not yet written)
> `tests/test_model_registry.py::test_purpose_membership_uses_one_endpoint_list` (not yet written)
> `tests/test_model_registry.py::test_refusal_notifies_and_advances` (not yet written)
> `tests/test_model_registry.py::test_registry_is_human_decided` (not yet written)
> `tests/test_model_registry.py::test_review_ladder_uses_declared_cost` (not yet written)
> `tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted` (not yet written)
> ```

Stage-2 call, 2026-12-08: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1491 files, 6998 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry.py::test_agent_frontmatter_matches_registry` (not yet written)
> `tests/test_model_registry.py::test_all_call_paths_use_shared_admission` (not yet written)
> `tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry` (not yet written)
> `tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models` (not yet written)
> `tests/test_model_registry.py::test_every_attempt_runs_leak_check` (not yet written)
> `tests/test_model_registry.py::test_flash_swarm_block_is_not_read` (not yet written)
> `tests/test_model_registry.py::test_implement_and_repair_fallback_order` (not yet written)
> `tests/test_model_registry.py::test_last_draft_fallback_is_sonnet` (not yet written)
> `tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries` (not yet written)
> `tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes` (not yet written)
> `tests/test_model_registry.py::test_purpose_membership_uses_one_endpoint_list` (not yet written)
> `tests/test_model_registry.py::test_refusal_notifies_and_advances` (not yet written)
> `tests/test_model_registry.py::test_registry_is_human_decided` (not yet written)
> `tests/test_model_registry.py::test_review_ladder_uses_declared_cost` (not yet written)
> `tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted` (not yet written)
> ```
