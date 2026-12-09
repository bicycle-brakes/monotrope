---
title: "Findings — model-registry-admission"
category: findings
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — model-registry-admission

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1493 files, 7002 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0028-model-admission-boundary.md` +46 -0
> - `plans/changes/model-registry-admission/design.md` +64 -0
> - `plans/changes/model-registry-admission/plan.md` +59 -0
> - `plans/changes/model-registry-admission/spec.md` +128 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-model-registry.md`, `docs/adr/0028-model-admission-boundary.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1498 files, 7006 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-model-registry.md`, `docs/adr/0028-model-admission-boundary.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.4 · reason two Codex draft attempts failed · leak check clean over 1498 files, 7007 commits, 12 rules.

> Attempt 3 (glm) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-model-registry.md`, `docs/adr/0028-model-admission-boundary.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1494 files, 7013 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0028-model-admission-boundary.md` +46 -0
> - `plans/changes/model-registry-admission/design.md` +58 -0
> - `plans/changes/model-registry-admission/plan.md` +63 -0
> - `plans/changes/model-registry-admission/spec.md` +133 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-model-registry.md`, `docs/adr/0028-model-admission-boundary.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1498 files, 7013 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-model-registry.md`, `docs/adr/0028-model-admission-boundary.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.4 · reason two Codex draft attempts failed · leak check clean over 1498 files, 7013 commits, 12 rules.

> Attempt 3 (glm) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0027-one-model-registry.md` +23 -15
> - `plans/changes/model-registry-admission/design.md` +30 -15
> - `plans/changes/model-registry-admission/plan.md` +54 -36
> - `plans/changes/model-registry-admission/spec.md` +78 -71
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-model-registry.md`, `docs/adr/0028-model-admission-boundary.md`
> ```

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1497 files, 7018 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:46d0b8eb10da702ff8c82050068f197e2dc8a348959c1bf9b90c8ae3ae741baa

Spec review commit: e1890613d61376c98259c67dcfad041e371eb8f6

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-5 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criteria 2, 19 and 20; model-registry.yaml:289; scripts/stage2.py:15928, :15935-15944 | Criterion 2 makes a failure pattern "a valid non-empty regular expression over standard output and standard error together". It does not say whether the pattern is matched with or without regard to case. The committed `opencode-go` entry is the text of the runner's `_RATE_LIMITED`. The runner compiles that text with `re.IGNORECASE` and searches the `CallFailed` message, not the raw streams. Reading A: a registry pattern is compiled exactly as written, so case matters. It still matches the recorded line (criterion 19). It does not match `Too Many Requests`, `Rate limit` or `Unavailable`, which `_RATE_LIMITED` matches today. Reading B: registry patterns ignore case, like the runner's, and both behave the same. Criterion 20's parity test is green under A only if it compares pattern text and ignores the flag. A parity test that feeds both sides `429 Too Many Requests` is green under B and red under A. The routes slice inherits whichever choice is made here. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 2 (Refuted by: "a malformed route"); model-registry.yaml `steps`, `stage1`, `research_swarm.seats`, `agents` | Criterion 2 refuses a "malformed" route or record but never defines one. The committed routes use `endpoint`, `model`, `effort`, `timeout_seconds`, `attempts`, `when` and `retry_pause_seconds`. `review_loop` and the seats use `policy`, `endpoint` and `preferred` instead, and agents are bare strings. The implementer has to invent four things. (1) Which keys each kind of record requires, and whether an unknown key (a misspelt `effrot`) is refused. (2) Which `effort` values are allowed: the file has null, medium, high and xhigh, and the runner also uses `max`. (3) Whether `attempts: 0`, a negative timeout, or a later route without `when` is malformed. (4) Whether a route's endpoint and model, or an agent's model, must be declared in `model-endpoints.yaml`. Until these are fixed, a planted "malformed route" is defined by rules the implementer chooses, so this refutation cannot be stated before building. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 2 ("optional reserved `first_round`" and its Refuted by); decisions.md round-3 detail S-19 | Criterion 2 is refuted when "an optional `spec_review.first_round` block is mishandled". The spec does not say what correct handling is, and the block's content belongs to bead `coding-harness-1ajx`, which has not landed. Reading A: the block is reserved and opaque; any content is accepted when present, and its absence is fine. Reading B: the block is validated now, like a route list (endpoint, model, effort and so on). Reading C: the block is reserved but unfilled, so its presence is refused until 1ajx lands. A planted `first_round: {foo: 1}` loads under A and is refused under B and C. A well-formed route list in the block loads under A and B and is refused under C. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 4 (file list), criterion 14 ("both callers"), Definition of Done (held cleanup of `opencode-go.modelle`); scripts/stage2_research_run.py:1243-1265, :1980-1988; scripts/research_capture.py:825-835 | Criterion 4 limits delegation to five files. Two more files make admission decisions or read declarations this change retires. (1) `scripts/stage2_research_run.py` launches the research calls. At :1251 and :1262 it decides by itself that `online_free` skips the terms check. `substitute_admission_problem` (:1980-1988) combines two checks on its own. The free-class exemption (criterion 8) would therefore still be decided outside `model_admission.py`, and criterion 4 as worded would still be met. (2) `scripts/research_capture.py:834` passes `paid=entry["modelle"]` from `opencode-go` and builds its own free policy. It is not one of criterion 14's "both callers". Once the held cleanup in the Definition of Done removes `opencode-go.modelle`, it raises KeyError. The spec does not say whether these files are in scope. Neither the implementer nor the phase-6 reviewer can tell whether leaving them unchanged satisfies the criteria. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 4 ("keeping existing callers' refusal texts" and its Refuted by); scripts/stage2.py:2061-2098; scripts/stage2_availability.py:265-286; scripts/stage2_swarm.py:450-516 | The checks being merged test the same faults in different orders. `declaration_problem` checks the endpoint, then exclusion, listing, terms, `darf_sehen` and residency. `research_declaration_problem` checks exclusion before the endpoint. `invocation_problem` checks role, launcher and exclusion first. So an input with two faults, such as an excluded model on an undeclared endpoint, gets a different first refusal depending on the caller. Reading A: "refusal texts unchanged" holds for every input. The shared decision then needs a per-caller check order, or each caller must re-sort the problems. Reading B: only single-fault texts must stay the same. One fixed order is then enough, and some multi-fault refusals change their wording. The refutation names only bypassing the shared module and changing a route, so the refusal-text clause cannot go red under either reading as written. | Opus | in spec | — |
| S-10 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criteria 4, 13 and 18; scripts/stage2.py:2432-2436 (`_reading_problem`), :2713-2722 (`skipped_models`), :16030-16032; scripts/stage2_session.py:173-174, :189 | Criterion 13 takes records marked `uebersprungen` out of membership, while criterion 4 keeps refusal texts unchanged. Today a skipped model is still a declared member. The terms check refuses it with "the model X was skipped on DATE: reason", and `review-loop` prints it under "paid models skipped:" for the handover (ADR 0021, decision 5). Reading A: membership is filtered first. `session` then refuses `opencode-go/claude-haiku-5-5` as "no declared endpoint opencode-go lists claude-haiku-5-5". `gpt-6-luna`, `gpt-5.6-luna`, `gemini-4-argon`, `kimi-k3.1-pro`, `claude-haiku-5-5` and `beam-free` drop out of the skipped-models notice together with their reasons. Reading B: skipped records stay members for reporting and refusal, and the terms check refuses them with today's text. A test that asks `session` for `opencode-go/claude-haiku-5-5` and checks the refusal text passes under exactly one reading. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 5 ("residency for `framework`", "data-class clearance (`framework` or `public-web`)") and criterion 9 ("applicable endpoint rules"); scripts/stage2_availability.py:265-286, :923; scripts/stage2_swarm.py:509-516; model-endpoints.yaml `opencode-go.darf_sehen` | Criterion 5 requires a stated residency "for framework". Criterion 9 keeps the public-web exemption "while still enforcing public-web exclusions and applicable endpoint rules" but never lists those rules. The existing paths disagree. The availability probe (`research_declaration_problem`) refuses an online seat on a `nicht-erklaert` residency whatever the data class. The launch check (`invocation_problem`) checks residency only for private roles. Reading A: residency binds framework calls only, so an online probe on an endpoint without a stated residency is admitted where today it is refused. Reading B: residency binds public-web calls too, so the launch path gains a refusal it does not have today. A related open point: does "data-class clearance" for public-web require `public-web` in `darf_sehen`? `opencode-go` lists only `[framework]`, so requiring it would refuse every online seat. A planted endpoint with `residenz: nicht-erklaert` serving an online seat is admitted under A and refused under B. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 6 ("an applicable model terms record") and criterion 7; scripts/stage2.py:2083-2090; model-endpoints.yaml `anthropic-api`, `bedrock-claude` | The spec gives a terms rule for `opencode-go`, a subscription rule for `glm-coding-plan`, and a no-terms exemption for `openai-codex` and `claude-code-plan` (criterion 7). It says nothing about any other declared endpoint: `anthropic-api` and `bedrock-claude` today, or a provider added later, which the Problem section gives as the reason for the change. Reading A: an endpoint without a named rule needs no terms record, as `declaration_problem` behaves today. A framework call on `anthropic-api` is then admitted on `darf_sehen` and residency alone. Reading B: the boundary fails closed (Q-3), and criterion 7's two endpoints are the complete list of exemptions. The same call is then refused until that endpoint gets a terms rule. A test that admits `anthropic-api/claude-sonnet-5-5` for framework data is green under A and red under B. | Opus | in spec | — |
| S-13 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criteria 13 and 15; model-endpoints.yaml `opencode-go.modelle_terms.*.purposes` | Criteria 13 and 15 build membership from `purposes`, but the spec does not say what happens when that value is malformed. The implementer must decide each case for an `opencode-go` record: no `purposes` key, an empty list, a non-list value, or a name outside `research`, `review_ladder`, `flash` and `spec_review_fallback` (for example `review-ladder`). Each could be refused, silently placed in no subgroup, or treated as all purposes. The spec also does not say what switches an endpoint to purpose-based membership: the endpoint name `opencode-go`, or `purposes` appearing in its records. Criterion 13 names the endpoints without purposes, so `purposes` added to a `glm-coding-plan` record has no defined effect. None of these cases has a refuting input, and the misspelt-purpose case would silently drop a model from the ladder. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 15 ("refused when the declaration is read"); scripts/stage2.py:2061-2098, :2180-2186, :16018-16029; scripts/stage2_session.py:189 | Criterion 15 refuses a record whose `flash` and `review_ladder` tags differ "when the declaration is read". Almost every verb reads `model-endpoints.yaml` during admission, including draft, implement and repair on Codex and Claude. Reading A: every read of the declaration refuses, so one mistagged Go record stops every verb, including those that never call `opencode-go`. Reading B: only the readers that derive Go purpose subgroups refuse: the review loop and its preparation, research, the spec-review fallback and session. A Codex draft then still runs. A planted mismatch on `minimax-m3`, followed by `stage2.py draft`, is refused under A and dispatched under B. | Opus | in spec | — |
| S-15 | MINOR | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 16 ("an unprepared run (`new_state`) selects the first `flash_size` (three)"); scripts/stage2.py:16023-16029; scripts/stage2_availability.py:1377-1386; model-endpoints.yaml `opencode-go.availability_preflight.flash_size` | `new_state` runs only when the `opencode-go` entry has no `availability_preflight` block (`settings` returns None). `flash_size` lives in that block. On the unprepared path, the size criterion 16 names therefore has no declared source. The implementer has to choose between a constant 3, a default, and refusing the run. The criterion's refuting input must be a declaration with that block removed, which the spec does not say. Against the committed declaration the unprepared branch never runs. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 20 (When clause against Refuted by); model-registry.yaml `steps`, `stage1`, `research_swarm.seats`; model-endpoints.yaml `research_swarm.repository_seats` | The When clause lists what the parity test compares: routes, efforts, timeouts, retry pauses, probe limits, research-swarm roles and the Go failure pattern. The refutation instead says "any undeclared divergence" from the runner constants or the `spec_review` and `research_swarm` declarations. Several registry values have runner counterparts but fall clearly under neither list. These are `attempts`, the `when` conditions, `data_class`, `explore.by_class` against `SWARM_CLASSES`, the seat `policy` and the `preferred` Haiku repository seat against `repository_seats`, and the `stage1` set. Reading A: only the listed kinds are compared, so setting `steps.spec_review` route 1 `attempts: 3` passes. Reading B: every value with a runner counterpart is compared, so the same edit fails. | Opus | in spec | — |
| S-17 | MINOR | SPEC | spec-review-1 | plans/changes/model-registry-admission/spec.md criterion 19 ("appear beside it in `model-registry.yaml`"); Open decisions [DETAIL] on failure-pattern entry syntax; model-registry.yaml:280-299 | Under the accepted entry syntax, a failure pattern is a bare string or `{pattern, exit_status?}`, with no evidence fields. The run context, date and matched log line can therefore live only in YAML comments, which `yaml.safe_load` drops. The spec does not say how a test ties comment lines to a pattern: the comment block directly above the list item, or anywhere under the endpoint key. It also does not say which labels mark each part. The committed text uses `Run:`, `Date:` and `Matched log line:`, with the log line on the following comment line. A planted fault such as "pattern without its date" can only be caught by a comment-parsing convention the implementer invents. With two patterns under one endpoint, which evidence belongs to which pattern is undefined. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1497 files, 7022 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1497 files, 7025 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:d326e7cb97f8467638b367fc84289154e274bfcf1d8fa9de67371b45297c0c5e

Spec review commit: fa81304dc3d7ee0501de04c72218977d2e58c4b7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-18 | BLOCKER | SPEC | spec-review-2 | plans/changes/model-registry-admission/spec.md criteria 2 and 19, Protected areas, Definition of Done; model-registry.yaml:280-289 | Criterion 2 accepts a failure-pattern entry only as a mapping `{pattern, exit_status?, evidence: {run, date, line}}`. Criterion 19 requires that evidence mapping inside `model-registry.yaml`. The committed `opencode-go` entry is still a bare string, with its evidence only in YAML comments. The file is held: Protected areas forbid implement and repair attempts to edit it. The Definition of Done names one held edit only: the `model-endpoints.yaml` cleanup after the accepted attempt. It names no held edit of `model-registry.yaml` before the attempt, and no one who would make it. The attempt then has three choices, and each breaks the spec. (1) Accept bare strings: criterion 2 goes red. (2) Refuse the real registry: every test that loads it goes red (criteria 3, 12, 19 and 20). (3) Edit a held path. Earlier attempts of this lineage stopped for missing held entries that were due before the attempt (decisions.md, "Held inputs completed after a stopped implement attempt"). | Opus | in spec | — |
| S-19 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-admission/spec.md criterion 2 ("A policy record requires `policy` and `endpoint`, permits only those and `preferred`"); model-registry.yaml:131-137, :222-232 | The committed policy records carry keys outside the closed set. `review_loop` has `data_class` and `reviewer_timeout_seconds`, and both seats have `data_class`. Criterion 2 itself validates `review_loop` "with `reviewer_timeout_seconds`". Reading A: the closed set covers the whole mapping. The committed `review_loop` and both seats are then refused, and the real registry does not load. Reading B: `data_class` and `reviewer_timeout_seconds` are step-level keys outside the policy set. The spec then does not say which step-level keys are allowed or required. A test that loads the committed registry passes only under B. Under B, a planted `review_loop` key `reviewer_timout_seconds` has no defined outcome. | Opus | in spec | — |
| S-20 | MAJOR | SPEC | spec-review-2 | plans/changes/model-registry-admission/spec.md criterion 2 (validated sections and the three record rules); model-registry.yaml:37-43, :187-193, :199-232, :238-255, :280-299 | Criterion 2 gives rules for three record kinds only: route, policy record and agent entry. Several sections it validates fit none of them, so a "malformed" record there cannot be defined before building. (1) A `research_swarm.roles` entry is `{data_class, endpoint, model, effort}`. It lacks `timeout_seconds` and `attempts`, so it is not a route under the route rule. Nothing says which keys a role requires, which effort values it may take, or whether its endpoint and model must be declared. (2) `data_class` on steps, `stage1`, roles and seats: the spec does not say whether it is required or whether it must name a `datenklassen` key, so a planted `data_class: kundendaten` has no defined outcome. (3) `availability_probes`: there is no rule for the four values. (4) `explore.by_class`: the spec does not say which classes must appear or which targets are allowed. (5) `manual`: the spec does not say which keys an entry requires, beyond carrying no time limit or attempt count. (6) `failure_patterns`: the spec does not say whether the endpoint key must be a declared endpoint, or whether `limit_or_unreachable` is the only allowed sub-key. For each of these, the refutation "a malformed record loads" rests on rules the implementer invents. | Opus | in spec | — |
| S-21 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-admission/spec.md criterion 2 (`evidence: {run, date, line}`), criterion 19 ("run identifier, or change, round and model when no run identifier was recorded"), Open decisions third [DETAIL]; research.md "Evidence for the `opencode-go` failure pattern" | Criterion 2 fixes three evidence keys. Criterion 19 allows the run context to be either a run identifier or change, round and model, and the `opencode-go` entry has no run identifier. Reading A: `run` is one free-text field. Any non-empty string satisfies it, such as `run: "review-verdict-validated, round 1, longcat-2.5-preview-free"`, so a context without its round cannot be refused. Reading B: evidence carries either `run` or the keys `change`, `round` and `model`. A mapping with those three keys and no `run` loads under B and is refused under A. The spec also does not say whether `date` must be an ISO date; the committed evidence reads "2026-10-24, about 02:40-02:50 UTC". The planted fault "pattern without its run context" goes red only under the reading the implementer picks. | Opus | in spec | — |
| S-22 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-admission/spec.md criterion 2 ("its endpoint and model must be declared in `model-endpoints.yaml`"), criterion 13, Definition of Done (held removal of `opencode-go.modelle`); model-registry.yaml:86-91; model-endpoints.yaml:192-211, :231-430 | For a registry route on `opencode-go`, such as `spec_review` route 2 (`deepseek-v4.1-flash`), "declared" has three readings. Reading A: the model is listed in `opencode-go.modelle`. The registry then stops loading after the Definition of Done's cleanup removes that list, and the check is the membership read criterion 13 forbids. Reading B: the model is any key of `opencode-go.modelle_terms`, whatever its purposes, `uebersprungen` mark or expiry. Reading C: the model is an admitted member of the purpose the step needs (`spec_review_fallback`), with current terms. A planted route `opencode-go/claude-haiku-5-5`, a skipped record, loads under B and is refused under C. Under C the whole registry refuses to load from the day the named model's terms expire, which also stops verbs that never call `opencode-go`. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-admission/spec.md criterion 4 ("first refusal in the fixed shared order: endpoint, exclusion, membership, terms, data-class clearance, residency"); decisions.md round-4 detail S-20; scripts/stage2_swarm.py:465-502 | `invocation_problem` also checks things outside the six named faults: the role and its data class, the launcher, Opus-only roles, online seats on `opencode-go`, the `-free` suffix and the frozen free selection. Detail S-20 keeps the role checks in code. Today, role and launcher run before exclusion (:465-474), and the Opus and online checks run after exclusion but before the endpoint (:499-502). Criterion 4 does not say where these caller-kept checks stand relative to the shared order. Reading A: they all run before the shared decision. Reading B: the shared decision runs first and they follow. Planted input: role `judge` on `opencode-go` with an excluded model. Under A it gets "the judge role is Opus on claude-code-plan"; under B and today it gets the exclusion refusal. Planted input: an unknown role on an undeclared endpoint. Under A and today it gets "unknown research role"; under B it gets the endpoint refusal. A multi-fault test for criterion 4 passes under only one reading, and neither reading keeps all of today's first refusals. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1497 files, 7030 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1497 files, 7031 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:51e501a6c68171d526e77a3318a20814af6260bff960680f99d511d6382f0b44

Spec review commit: 84c942e95018ecdfea05bb2492216b6e6471ae6b

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-24 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 2 ("Every step, `stage1` entry, research role and seat requires `data_class`"; `steps` "including `explore.by_class`"); model-registry.yaml:37-43 | Criterion 2 lists `explore` among the steps and says that every step requires `data_class`. The committed `steps.explore` holds only `by_class`, without `data_class`, and the attempt may not edit the file. Reading A: `explore` is a step like the others. The real registry is then refused at load, so every test that loads it goes red (criteria 3, 12, 19 and 20). Reading B: `explore` is a class dispatch and needs no `data_class`. The spec then does not say which keys it may carry, so a planted `steps.explore.data_class: kundendaten` or `steps.explore.routes` has no defined outcome. The refutation "a correctly structured committed record is refused" fits only Reading B. The rule text fits only Reading A. | Opus | open | — |
| S-25 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 2 ("Each manual entry has exactly non-empty string `phase` and `model`", "ISO date `date`", "all of `change`, `round`, `model`"); model-registry.yaml:243, :246, :254, :288, :290; scripts/stage2.py `yaml.safe_load` (e.g. :2072) | The runner reads YAML with `yaml.safe_load`. Under it the committed `phase: 5`, `phase: 7` and `phase: 6` load as integers, `date: 2026-10-24` as a `datetime.date`, and `round: 1` as an integer. Only `phase: 1a` and `phase: 2a` load as strings. Reading A: the types are strict, so `phase` must be a `str` and `date` a `YYYY-MM-DD` string. Three committed manual entries are then refused, and so is the evidence date. The attempt may not edit the file, so every test that loads the real registry goes red. Reading B: values are normalised. Either `str(phase)` is taken, or a date object and an ISO string are both accepted. The committed file then loads, but a planted `phase: 5` is no longer malformed. The refutation "malformed manual entry loads" then cannot be built from a phase that is not a string. The spec gives `round` no type at all. | Opus | open | — |
| S-26 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 2 ("permits only those keys", "no other policy record permits it", "Unknown keys in these closed records are refused"); model-registry.yaml:45-147, :153-177 | Criterion 2 closes three kinds of record: the route, the policy record, and the records in its third paragraph. It does not close the mapping of a route step itself: `bounded_explore`, `draft`, `spec_review`, `implement`, `repair`, `review` and the `stage1` entries. That mapping holds `data_class` and `routes`, plus `first_round` on `spec_review`. The spec also says nothing about step names beyond the listed ones, top-level keys beside the eight sections, or an empty `routes` list. `reviewer_timeout_seconds` is forbidden only on other policy records, so the spec is silent about it on a route step. Reading A: these mappings are closed too. A planted `steps.draft.reviewer_timeout_seconds: 60`, an extra step `steps.drafts`, or a top-level `stage_1:` is then refused. Reading B: only the named records are closed, and the same inputs load silently. | Opus | open | — |
| S-27 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 2 ("An agent entry is a non-empty declared model name"), criterion 12; model-registry.yaml:261-270; model-endpoints.yaml `endpunkte` | An agent entry names a model but no endpoint, so "declared" has no fixed scope. Reading A: any endpoint may declare the model, through any `modelle` list or, on `opencode-go`, any `modelle_terms` key. Reading B: only `claude-code-plan` counts, the endpoint that runs `.claude/agents/`. A planted `agents.reviewer: gpt-6.1-terra` or `agents.explorer: deepseek-v4.1-flash` loads under A and is refused under B. Criterion 12 does not decide this. Its test compares frontmatter with the registry, so it stays green when both name the same undeclared or foreign model. | Opus | open | — |
| S-28 | MINOR | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 2 ("A policy record requires `policy`, `endpoint` and `data_class`, permits `preferred`"); model-registry.yaml:131-137, :216-232 | Criterion 2 names the keys of a policy record but not their values. It does not say which `policy` values exist; the file uses only `cost_filled`. It does not say what shape `preferred` has; the file has a list of `{endpoint, model}` mappings. It also does not say whether each `preferred` item is closed. The implementer therefore invents the outcome for three planted inputs: a `policy: costfilled`, a bare-string `preferred: claude-haiku-5-5`, and a `preferred` item carrying an extra `effort`. No refuting case in criterion 2 covers them. | Opus | open | — |
| S-29 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 13 ("no code reads `opencode-go.modelle` ... as a membership list"; Refuted by "depends on `opencode-go.modelle` for membership"), Definition of Done (held removal of `opencode-go.modelle`); scripts/stage2.py:2034, :16018, :16532; scripts/stage2_availability.py:1446 | `entry_problem` does not test whether a model is a member. It refuses the whole endpoint when `modelle` is missing or empty ("the endpoint opencode-go lists no model"). `review-loop` and `prepare-loop` call it for `opencode-go` before anything else. Reading A: criterion 13 covers membership tests only, so this structural read may stay. Every test passes while the held `modelle` is still in place during the attempt. Then the Definition of Done's held cleanup removes the key, and from that commit on `review-loop` and `prepare-loop` refuse `opencode-go` entirely. Reading B: no code may read `opencode-go.modelle` in any form. A test that runs every Go path against a declaration without the key then goes red on this code. No criterion says the runner must work with the declaration after the cleanup. Under Reading A, nothing goes red before the cleanup lands. | Opus | open | — |
| S-30 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-admission/spec.md criterion 19 ("its excerpt appears in `research.md`", "are reported in `research.md`"), Definition of Done (planted-fault test for failure-pattern evidence); scripts/archive_closed_changes.py; model-registry.yaml:276-278, :286-292 | Criterion 19 binds every declared pattern, including later ones that a decision pull request adds (the registry's own comment, model-registry.yaml:276-278). It does not say which `research.md` must hold the excerpt, or whether the check is a standing test. Reading A: a standing test reads `plans/changes/model-registry-admission/research.md`. It goes red once the folder moves to `plans/changes/archive/<date>-model-registry-admission/` after the bead closes. Every later pattern would also have to be excerpted into this change's file. Reading B: the excerpt is checked once, for this change, at phase 6. The registry's evidence mapping is then the only standing check, and a later pattern without an excerpt anywhere passes. Under either reading, an entry cannot point a test at its research file. Its `change` field names the change where the failure was observed, not the folder that holds the excerpt. "Reported" for the two empty endpoints has no form a test can check beyond the endpoint name appearing in the file, and research.md:43 already satisfies that. | Opus | open | — |

Stage-2 call, 2026-12-08: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1497 files, 7042 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-admission/plan.md` +20 -20
> - `scripts/ci_gates.py` +9 -0
> - `scripts/model_admission.py` +415 -0
> - `scripts/model_registry.py` +332 -0
> - `scripts/research_capture.py` +3 -2
> - `scripts/stage2.py` +96 -265
> - `scripts/stage2_availability.py` +28 -32
> - `scripts/stage2_free.py` +5 -5
> - `scripts/stage2_session.py` +16 -6
> - `scripts/stage2_swarm.py` +35 -81
> - `tests/terms_fixtures.py` +2 -0
> - `tests/test_model_endpoints.py` +31 -74
> - `tests/test_model_registry_admission.py` +785 -0
> - `tests/test_pi_contract.py` +3 -3
> - `tests/test_stage2.py` +46 -54
> - `tests/test_stage2_availability.py` +3 -3
> - `tests/test_stage2_free.py` +13 -9
> - `tests/test_stage2_research_availability.py` +9 -4
> - `tests/test_stage2_research_catalog.py` +36 -52
> - `tests/test_stage2_swarm.py` +38 -16
> - `tests/test_stage2_terms_expiry.py` +1 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_stage2_availability.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/model_admission.py:407:5: SIM102 Use a single `if` statement instead of nested `if` statements
>     |
> 405 |           if allowed != ["public-web"]:
> 406 |               return f"the endpoint {endpoint} is not cleared for public-web data only"
> 407 | /     elif clearance and data_class != "public-web":
> 408 | |         # A list, not a string: `"framework" in "not-framework"` would be true.
> 409 | |         if not isinstance(allowed, list) or data_class not in allowed:
>     | |______________________________________________________________________^ SIM102
> 410 |               return f"the endpoint {endpoint} may not see {data_class} content"
> 411 |       if residency:
>     |
>     = help: Combine `if` statements using `and`
>
> Found 1 error.
> ```

Stage-2 call, 2026-12-08: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1500 files, 7044 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/model_admission.py:407:5: SIM102 Use a single `if` statement instead of nested `if` statements
>     |
> 405 |           if allowed != ["public-web"]:
> 406 |               return f"the endpoint {endpoint} is not cleared for public-web data only"
> 407 | /     elif clearance and data_class != "public-web":
> 408 | |         # A list, not a string: `"framework" in "not-framework"` would be true.
> 409 | |         if not isinstance(allowed, list) or data_class not in allowed:
>     | |______________________________________________________________________^ SIM102
> 410 |               return f"the endpoint {endpoint} may not see {data_class} content"
> 411 |       if residency:
>     |
>     = help: Combine `if` statements using `and`
>
> Found 1 error.
> ```

## Orchestrator hand acceptance after implement attempt 1 — 2026-12-08

The runner rejected implement attempt 1 (route codex) for one ruff finding, `scripts/model_admission.py:407:5: SIM102` (nested `if`), and attempt 2 left no work. The orchestrator (Claude Code, Fable 5.2, session `session_01Jh36RHLiv5EWpHkzMoQvVm`) joined the two conditions into one `elif` with the same meaning and changed nothing else of attempt 1; no model was called for this edit, so no leak check applies. At the commit that carries this note: `ruff check scripts tests` clean, and `tests/test_model_registry_admission.py` with `tests/test_model_endpoints.py` green (86 passed). The full `make verify` runs on that commit as a job; its result is recorded below when it is read.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1500 files, 7054 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1500 files, 7054 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1500 files, 7054 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1500 files, 7055 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1500 files, 7056 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1500 files, 7064 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1500 files, 7065 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1500 files, 7065 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1500 files, 7065 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1500 files, 7067 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1500 files, 7069 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1500 files, 7069 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1500 files, 7071 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1500 files, 7071 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1500 files, 7072 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1500 files, 7072 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1500 files, 7080 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1500 files, 7081 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1500 files, 7082 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1500 files, 7083 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1500 files, 7083 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1500 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1500 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1500 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1500 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1500 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1500 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1500 files, 7086 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1500 files, 7086 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1500 files, 7087 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1500 files, 7100 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-09

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-2 — `docs/adr/0027-one-model-registry.md`, `model-endpoints.yaml` — runner-held path
- L1-3 — `docs/adr/0027-one-model-registry.md` — runner-held path
- L1-4 — `docs/adr/0027-one-model-registry.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-2, L1-3, L1-4 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/model-registry-admission@8eab44d2/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1500 files, 7109 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-admission/plan.md` +1 -1
> - `plans/changes/model-registry-admission/spec.md` +2 -2
> - `scripts/model_admission.py` +1 -1
> - `scripts/model_registry.py` +13 -1
> - `scripts/stage2.py` +2 -0
> - `tests/test_model_registry_admission.py` +42 -2
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [ruleset] $ RULESET_ASSERT=1 python3 -m pytest tests/test_repo_settings.py -q -rs
> ........................................................................ [ 45%]
> ....................................................F................... [ 90%]
> ...............                                                          [100%]
> =================================== FAILURES ===================================
> ____________ test_recent_commits_carry_a_real_identity_and_trailers ____________
>
>     def test_recent_commits_carry_a_real_identity_and_trailers() -> None:
>         """Criterion 1: the reserved live check passes on the actual in-scope history.
>     
>         The window stands in `decisions/adoption.yaml` under `commit_identity_anchor`
>         (decisions.md#Q-3); until the maintainer records the first anchor value the case
>         skips with the record's own reason. Every skip names why the window is not
>         checked; a git fault fails instead (criterion 9).
>         """
>         reason, findings = history_findings(REPO_ROOT)
>         if reason is not None:
>             pytest.skip(reason)
> >       assert findings == [], "\n".join(findings)
> E       AssertionError: 8d3fc5439314: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         3bdf8ff93a41: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         56ab88adca39: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         372d69d9dd7f: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E       assert ['8d3fc543931...Assisted-by)'] == []
> E         
> E         Left contains 4 more items, first extra item: '8d3fc5439314: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)'
> E         Use -v to get more diff
>
> tests/test_repo_settings.py:2269: AssertionError
> 1 failed, 158 passed in 45.93s
> ── [ruleset] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 95835 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-1-20261208T232021051288Z-dd917976.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1500 files, 7114 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-admission/plan.md` +1 -1
> - `plans/changes/model-registry-admission/spec.md` +2 -2
> - `tests/test_model_registry_admission.py` +4 -2
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [ruleset] $ RULESET_ASSERT=1 python3 -m pytest tests/test_repo_settings.py -q -rs
> ........................................................................ [ 45%]
> ....................................................F................... [ 90%]
> ...............                                                          [100%]
> =================================== FAILURES ===================================
> ____________ test_recent_commits_carry_a_real_identity_and_trailers ____________
>
>     def test_recent_commits_carry_a_real_identity_and_trailers() -> None:
>         """Criterion 1: the reserved live check passes on the actual in-scope history.
>     
>         The window stands in `decisions/adoption.yaml` under `commit_identity_anchor`
>         (decisions.md#Q-3); until the maintainer records the first anchor value the case
>         skips with the record's own reason. Every skip names why the window is not
>         checked; a git fault fails instead (criterion 9).
>         """
>         reason, findings = history_findings(REPO_ROOT)
>         if reason is not None:
>             pytest.skip(reason)
> >       assert findings == [], "\n".join(findings)
> E       AssertionError: 8d3fc5439314: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         3bdf8ff93a41: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         56ab88adca39: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         372d69d9dd7f: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E       assert ['8d3fc543931...Assisted-by)'] == []
> E         
> E         Left contains 4 more items, first extra item: '8d3fc5439314: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)'
> E         Use -v to get more diff
>
> tests/test_repo_settings.py:2269: AssertionError
> 1 failed, 158 passed in 32.58s
> ── [ruleset] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 95890 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-2-20261208T232021051288Z-dd917976.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1500 files, 7116 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-admission/plan.md` +1 -1
> - `plans/changes/model-registry-admission/spec.md` +3 -3
> - `scripts/model_registry.py` +5 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [ruleset] $ RULESET_ASSERT=1 python3 -m pytest tests/test_repo_settings.py -q -rs
> ........................................................................ [ 45%]
> ....................................................F................... [ 90%]
> ...............                                                          [100%]
> =================================== FAILURES ===================================
> ____________ test_recent_commits_carry_a_real_identity_and_trailers ____________
>
>     def test_recent_commits_carry_a_real_identity_and_trailers() -> None:
>         """Criterion 1: the reserved live check passes on the actual in-scope history.
>     
>         The window stands in `decisions/adoption.yaml` under `commit_identity_anchor`
>         (decisions.md#Q-3); until the maintainer records the first anchor value the case
>         skips with the record's own reason. Every skip names why the window is not
>         checked; a git fault fails instead (criterion 9).
>         """
>         reason, findings = history_findings(REPO_ROOT)
>         if reason is not None:
>             pytest.skip(reason)
> >       assert findings == [], "\n".join(findings)
> E       AssertionError: 8d3fc5439314: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         3bdf8ff93a41: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         56ab88adca39: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E         372d69d9dd7f: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)
> E       assert ['8d3fc543931...Assisted-by)'] == []
> E         
> E         Left contains 4 more items, first extra item: '8d3fc5439314: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)'
> E         Use -v to get more diff
>
> tests/test_repo_settings.py:2269: AssertionError
> 1 failed, 158 passed in 26.25s
> ── [ruleset] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 95946 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-3-20261208T232021051288Z-dd917976.md
> ````

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1513 files, 7130 commits, 12 rules.

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7147 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-1-20261209T005541838670Z-f4116d50.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1513 files, 7149 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-2-20261209T005541838670Z-f4116d50.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1513 files, 7150 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +10 -9
> - `tests/test_stage2.py` +12 -5
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 477 lines of this gate left out …]
> Designated spare (repository): opencode-go/longcat-2.0
> Designated spare (online): opencode-go/glm-5.3-flash
> Intelligence: Artificial Analysis Intelligence Index, https://artificialanalysis.ai/ - not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
> Candidates (reachable; requests per 5 hours, more is cheaper; intelligence index):
>   opencode-go/deepseek-v4.1-flash: requests 34670, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/glm-5.3-flash: requests 6320, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/longcat-2.0: requests 11400, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/mimo-v2.6-flash: requests 30100, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   claude-code-plan/claude-haiku-5-5: requests subscription, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
> Recommendation: the seats above - per trio the cheapest reachable admitted models; intelligence was not read, so cost alone decides.
> Recommendation caveat: intelligence was not weighed for deepseek-v4.1-flash, glm-5.3-flash, longcat-2.0, mimo-v2.6-flash, claude-haiku-5-5; cost alone decides for these candidates.
> Free selection: alpha-free, beta-free
> Models:
>   opencode-go/absent-model: skipped - not-in-fresh-pi; raw {"api": {"present": false}, "baseUrl": {"present": false}, "input": {"present": false}, "provider": {"present": false}, "type": {"present": false}}
>   opencode-go/anthropic-model: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/baseline-only-model: skipped - baseline-only; raw {"api": {"present": false}, "baseUrl": {"present": false}, "input": {"present": false}, "provider": {"present": false}, "type": {"present": false}}
>   opencode-go/deepseek-v4.1-flash: selected - reachable
>   opencode-go/embed-model: skipped - not-chat; raw {"api": {"present": true, "value": "openai-completions"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": true, "value": "classifier"}}
>   opencode-go/glm-5.3-flash: selected - reachable
>   opencode-go/longcat-2.0: selected - reachable
>   opencode-go/mimo-v2.6-flash: selected - reachable
>   opencode-go/mimo-v2.6-pro: not probed
>   opencode-go/nocost-model: skipped - no admitted cost value (anfragen_5h missing or not positive)
>   opencode-go/noterms-model: skipped - the model noterms-model has no dated reading of its data terms (gelesen is not an ISO date YYYY-MM-DD)
>   opencode-go/notool-model: not probed - no-tool-support: not in the substitute pool
>   opencode-go/qwen3.8-flash: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/skipped-model: skipped - the model skipped-model was skipped on 2026-10-17: wire API not measured
>   opencode-go/zz-tie-model: not probed
>   claude-code-plan/claude-haiku-5-5: selected - reachable
> Unread (no data-terms record, never used): noterms-model
> Reachability is a point-in-time result, not a billing or research-quality measurement.
> Ask the maintainer in the main conversation which models to use, with this recommendation and its reason (intelligence against cost). To use a different choice, run prepare-explore demo --seats repository=<go models> --seats online=<go models>; to use this one, run explore demo --availability-reported b446a3646076a9641dd96f178157f7cefd69496c9cd814a36d92c325db8937b8
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=28531) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29292: DeprecationWarning: This process (pid=28543) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_kit.py::test_every_tracked_file_has_a_role - AssertionError...
> FAILED tests/test_kit.py::test_the_role_check_goes_red_when_a_rule_is_removed
> FAILED tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults[research bypasses the shared selection-the research preparation refused the shipped Go catalog-refused: beam-free is a paid model; the free class does not admit it]
> FAILED tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named
> FAILED tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised[- a\n- b\n]
> FAILED tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]
> 6 failed, 8612 passed, 17 skipped, 6 warnings in 1333.07s (0:22:13)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 96773 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-3-20261209T005541838670Z-f4116d50.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7155 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/kit/manifest.yaml` +3 -0
> - `scripts/stage2_runs.py` +9 -1
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/kit/manifest.yaml` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 413 lines of this gate left out …]
> online seat 2: opencode-go/mimo-v2.6-flash (preferred)
> online seat 3: opencode-go/longcat-2.0 (substitute for 3)
> Pool, cheapest first: deepseek-v4.1-flash (34670), mimo-v2.6-flash (30100), longcat-2.0 (11400), glm-5.3-flash (6320), zz-tie-model (6320), mimo-v2.6-pro (3250)
> Designated spare (repository): opencode-go/longcat-2.0
> Designated spare (online): opencode-go/glm-5.3-flash
> Intelligence: Artificial Analysis Intelligence Index, https://artificialanalysis.ai/ - not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
> Candidates (reachable; requests per 5 hours, more is cheaper; intelligence index):
>   opencode-go/deepseek-v4.1-flash: requests 34670, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/glm-5.3-flash: requests 6320, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/longcat-2.0: requests 11400, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/mimo-v2.6-flash: requests 30100, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   claude-code-plan/claude-haiku-5-5: requests subscription, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
> Recommendation: the seats above - per trio the cheapest reachable admitted models; intelligence was not read, so cost alone decides.
> Recommendation caveat: intelligence was not weighed for deepseek-v4.1-flash, glm-5.3-flash, longcat-2.0, mimo-v2.6-flash, claude-haiku-5-5; cost alone decides for these candidates.
> Free selection: alpha-free, beta-free
> Models:
>   opencode-go/absent-model: skipped - not-in-fresh-pi; raw {"api": {"present": false}, "baseUrl": {"present": false}, "input": {"present": false}, "provider": {"present": false}, "type": {"present": false}}
>   opencode-go/anthropic-model: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/baseline-only-model: skipped - baseline-only; raw {"api": {"present": false}, "baseUrl": {"present": false}, "input": {"present": false}, "provider": {"present": false}, "type": {"present": false}}
>   opencode-go/deepseek-v4.1-flash: selected - reachable
>   opencode-go/embed-model: skipped - not-chat; raw {"api": {"present": true, "value": "openai-completions"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": true, "value": "classifier"}}
>   opencode-go/glm-5.3-flash: selected - reachable
>   opencode-go/longcat-2.0: selected - reachable
>   opencode-go/mimo-v2.6-flash: selected - reachable
>   opencode-go/mimo-v2.6-pro: not probed
>   opencode-go/nocost-model: skipped - no admitted cost value (anfragen_5h missing or not positive)
>   opencode-go/noterms-model: skipped - the model noterms-model has no dated reading of its data terms (gelesen is not an ISO date YYYY-MM-DD)
>   opencode-go/notool-model: not probed - no-tool-support: not in the substitute pool
>   opencode-go/qwen3.8-flash: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/skipped-model: skipped - the model skipped-model was skipped on 2026-10-17: wire API not measured
>   opencode-go/zz-tie-model: not probed
>   claude-code-plan/claude-haiku-5-5: selected - reachable
> Unread (no data-terms record, never used): noterms-model
> Reachability is a point-in-time result, not a billing or research-quality measurement.
> Ask the maintainer in the main conversation which models to use, with this recommendation and its reason (intelligence against cost). To use a different choice, run prepare-explore demo --seats repository=<go models> --seats online=<go models>; to use this one, run explore demo --availability-reported 505590c89564733a1552e10cfd427f9a9a44f813a9e1addd7a917b84fd74e7fe
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=9246) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29292: DeprecationWarning: This process (pid=9337) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults[research bypasses the shared selection-the research preparation refused the shipped Go catalog-refused: beam-free is a paid model; the free class does not admit it]
> FAILED tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named
> FAILED tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]
> 3 failed, 8615 passed, 17 skipped, 6 warnings in 1232.86s (0:20:32)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 96842 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-1-20261209T015457266314Z-a4136c4b.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1513 files, 7160 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_pi_contract.py` +11 -5
> - `tests/test_stage2.py` +4 -1
> - `tests/test_stage2_free.py` +1 -4
> - `tests/test_stage2_research_availability.py` +3 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/kit/manifest.yaml` is an input kind the targeted selector does not cover
> - L2-7: no fixed line
> - L2-8: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-2-20261209T015457266314Z-a4136c4b.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1513 files, 7162 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/kit/manifest.yaml` is an input kind the targeted selector does not cover
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-3-20261209T015457266314Z-a4136c4b.md
> ```

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1513 files, 7166 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1513 files, 7169 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1513 files, 7173 commits, 12 rules.

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7174 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1513 files, 7180 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1513 files, 7188 commits, 12 rules.

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7191 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
