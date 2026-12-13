---
title: "Findings — model-registry-admission"
category: findings
status: accepted
implementation_status: done
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-13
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

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7211 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/model_admission.py `_reading_problem` | A paid model’s terms record with `quelle: "   "` or `quelle: [1]` passes the source check because the value is truthy. The call can therefore be admitted without a usable source for its terms reading; an invalid record must be refused before dispatch. This affects both OpenCode Go model terms and the Z.ai subscription terms. Mechanism: invalid-terms-source; Choke point: `_reading_problem` (criterion 6) | Codex | fixed — tests/test_model_registry_admission.py::test_terms_refuse_unusable_source | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two — catches without switch: yes, the assertion compares the runner value with the required size of three.

Reviewed commit: 9da4201512f4c25647d45dceb6a6a6bd22fdebaa

Phase 6 verdict: codex 01a25ae3-c54e-70b3-9e7e-1f1421dadcc2, 2026-12-09
Reviewer session: codex 01a25ae3-c54e-70b3-9e7e-1f1421dadcc2 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | SPEC | base | plans/changes/model-registry-admission/spec.md criterion 2 (Refuted by); scripts/model_registry.py `_route_step` | The refutation of criterion 2 states the opposite of the criterion body for the reserved `spec_review.first_round`: it says an absent or mapping-valued block is refused and a non-mapping value accepted, while the body and `_route_step` accept an absent block, load any mapping and refuse a non-mapping value. A test written from the refutation would reject the committed registry, which has no `first_round`, or accept `first_round: "x"`. Mechanism: inverted-first-round-refutation; Choke point: plans/changes/model-registry-admission/spec.md criterion 2 | deepseek-v4.1-flash | fixed — not a test — the refutation of criterion 2 now agrees with its body and the code | no — not a test (spec wording) | agree |
| L1-2 | MAJOR | SPEC | base | docs/adr/0027-one-model-registry.md decision 3; model-endpoints.yaml `opencode-go` central-list comment (lines 221-225); plans/changes/model-registry-admission/spec.md criterion 13 and Open decisions S-10 | The amended ADR and the endpoint comment say a record marked `uebersprungen` is in no purpose subgroup, but criterion 13 and `scripts/model_admission.py` keep skipped records as members for reporting and for the named skip refusal, removing them only from selection: `members` returns them, and `ladder` and `skipped_models` filter on the terms problem. A maintainer implementing the ADR wording would drop skipped models from the paid list and lose the skipped-models report and its reasons. Mechanism: skipped-membership-contradiction; Choke point: docs/adr/0027-one-model-registry.md decision 3 | deepseek-v4.1-flash | fixed — not a test — ADR 0027 decision 3 and the comment above modelle_terms say that a skipped record stays a member and is never selected (held files, by the orchestrator) | no — not a test (held text) | agree |
| L1-3 | MINOR | MAINT | base | docs/adr/0027-one-model-registry.md frontmatter and Status line | The amended ADR carries `status: accepted` and `provenance: human-decided` while its own Status line says the decision is proposed until the carrying pull request merges and `review: {status: pending}`. A reader or gate that trusts the header treats a decision as in force before the merge that the text names as approval. Mechanism: adr-status-before-merge; Choke point: docs/adr/0027-one-model-registry.md frontmatter | deepseek-v4.1-flash | fixed — not a test — ADR 0027 carries status proposed until the merge its text names (held file, by the orchestrator) | no — not a test (held text) | agree |
| L1-4 | MINOR | MAINT | base | docs/adr/0027-one-model-registry.md decision 3; plans/changes/model-registry-admission/spec.md criterion 15 and Open decisions S-14; scripts/model_admission.py `purpose_problem` | The ADR says the `flash` and `review_ladder` tag equality is enforced at load time, but nothing in `scripts/model_registry.py` `load` reads the endpoint declaration's purpose tags and a Codex or Claude call never invokes the purpose reader; a mismatched tag passes registry validation and a Codex draft still dispatches, and only a Go purpose reader refuses it. A maintainer would expect the new blocking reader to catch the mismatch. Mechanism: tag-equality-not-at-load; Choke point: docs/adr/0027-one-model-registry.md decision 3 | deepseek-v4.1-flash | fixed — not a test — ADR 0027 decision 3 names where the tag equality is enforced: the purpose reader, before a Go call is admitted (held file, by the orchestrator) | no — not a test (held text) | agree |
| L1-5 | MAJOR | SPEC | base | scripts/stage2.py `free_admission_problem`; scripts/stage2_swarm.py `invocation_problem`; plans/changes/model-registry-admission/spec.md criterion 14 | The review loop's free admission trusts the frozen selection and never compares the id with the current `opencode-go.free_stage.exclude`; it re-validates the rule's shape only, while the research free caller re-reads the exclude list on every call. An exclusion added after discovery is honored by one caller of the one shared rule and ignored by the other, so the review loop keeps calling the excluded free model. Mechanism: review-free-ignores-current-exclude; Choke point: scripts/stage2.py `free_admission_problem` | deepseek-v4.1-flash | fixed — tests/test_model_registry_admission.py::test_review_free_admission_honours_current_exclusion | yes — the new test fails on ae1c72635 (measured in a throwaway worktree, 2026-12-09) | agree |
| L1-6 | MINOR | MAINT | base | plans/changes/model-registry-admission/plan.md criterion ledger entry 19; tests/test_model_registry_admission.py `test_failure_pattern_evidence_and_empty_endpoint_lists`; plans/changes/model-registry-admission/spec.md Open decisions S-30 | The ledger's criterion-19 line says its test refuses a pattern lacking its excerpt in `research.md` and an empty endpoint unreported there, but the test reads only `model-registry.yaml` and never opens `research.md`; S-30 moves that check to phase 6. A repair round reading the ledger would treat the excerpt and the empty-list report as test-proven when only a manual read covers them. Mechanism: ledger-claims-excerpt-test; Choke point: plans/changes/model-registry-admission/plan.md criterion ledger entry 19 | deepseek-v4.1-flash | fixed — not a test — ledger entry 19 names what its test reads; the excerpt check is phase 6 (S-30) | no — not a test (ledger wording) | agree |
| L1-7 | MINOR | SPEC | base | plans/changes/model-registry-admission/spec.md criterion 2 (rule text) and Open decisions S-24; scripts/model_registry.py `_steps` | Criterion 2 requires `data_class` on every step, but `steps.explore` carries only `by_class`; only detail S-24 exempts it, and `_steps` and the committed registry follow S-24. A test written from the rule text would reject the committed registry at load, and a maintainer adding `data_class` to `explore` to satisfy the rule would break the loader. Mechanism: explore-data-class-contradiction; Choke point: plans/changes/model-registry-admission/spec.md criterion 2 | deepseek-v4.1-flash | fixed — not a test — criterion 2 names the exemption of steps.explore (S-24) | no — not a test (spec wording) | agree |
| L1-8 | MINOR | SPEC | base | scripts/model_admission.py | For a non-`opencode-go` endpoint that has no `modelle` list, `declared_ids` falls back to the keys of its `modelle_terms`, so the endpoint still declares members through its terms records although criterion 13 says non-Go endpoints use their `modelle` list. Removing `modelle` from such an endpoint, or a typo that removes it, silently widens membership instead of failing closed for the registry route check and paid admission. Mechanism: non-go-membership-fallback; Choke point: scripts/model_admission.py `declared_ids` | deepseek-v4.1-flash | fixed — tests/test_model_registry_admission.py::test_non_go_terms_do_not_declare_members | yes — the new test fails on ae1c72635 (measured in a throwaway worktree, 2026-12-09) | agree |
| L1-9 | MAJOR | SPEC | base | model-endpoints.yaml:192-230 | The change promises the orchestrator's held cleanup removing `opencode-go.modelle` and `research_swarm.online_free` from `model-endpoints.yaml` in this pull request after the accepted implement attempt, but both are still present at the reviewed head together with comments that keep presenting them as governing: research_swarm says "`opencode-go.modelle` stays the review ladder" and "Until one central exclusion list exists, an exclusion added above is added here as well", spec_review says the fallback "must be a model the endpoint's `modelle` admits", and the central-list comment assigns `modelle`'s removal to part 2 while the spec assigns it to this slice. No code reads either key any more (criteria 13 and 14, detail S-29), and `modelle` omits longcat-2.0, which the central list admits for research, so a maintainer who follows the comments edits lists nothing reads and the divergence stays silent. Mechanism: retired-declaration-left-as-live-guidance; Choke point: the held cleanup edit of model-endpoints.yaml (spec.md Definition of Done) | mimo-v2.6-flash | rejected — The held cleanup (opencode-go.modelle, research_swarm.online_free and their comments) is the orchestrator step of the plan, taken by hand before the next loop round; a repair attempt may not edit the held file. |  | agree |
| L1-10 | MINOR | MAINT | base | docs/adr/0027-one-model-registry.md:6-9 and :17 | The new ADR's frontmatter says `status: accepted` beside `review: {status: pending, approved_by: null, approved_at: null}`, while its own body says the decision is accepted only "by the merge of the pull request that carries this file; until then the decision is proposed". The file also declares "Amends ADRs 0007, 0011, 0016, 0017, 0020 and 0021" although this diff touches none of the six (the spec's non-goals assign the amendments to part 2), so a reader or any tool that trusts the frontmatter takes an unmerged decision with absent amendments as already in force. Mechanism: adr-status-claims-unshipped-adoption | mimo-v2.6-flash | rejected — duplicate of L1-3: the same header fault. |  | agree |
| L1-11 | MINOR | MAINT | base | model-registry.yaml:1-27 | At this head nothing in the runner resolves a route, effort, timeout, attempt count, retry pause, probe limit, swarm role, seat policy or failure pattern from `model-registry.yaml`; only tests load it, while every verb still takes these values from its own constants (spec criterion 20 "while runner constants remain active in this slice", non-goals). The file is headed "which model each workflow step uses, in one place" and nowhere states that it is not yet read by the runner, so an edit to `steps.*`, `review_loop.reviewer_timeout_seconds`, `availability_probes` or `research_swarm.roles` changes no call and its only visible effect is the parity test turning red. Mechanism: registry-declared-but-unread-by-runner | mimo-v2.6-flash | rejected — By design of this slice: criterion 20 keeps the runner constants active, and the second slice (bead coding-harness-psfl) moves the verbs onto the registry. |  | agree |
| L1-12 | MINOR | SPEC | base | docs/adr/0027-one-model-registry.md | The merged decision text and the held declaration comment say a `uebersprungen` mark puts a record in no subgroup, but the purpose reader deliberately keeps skipped records in every subgroup so their skip reason is reported and their refusal names the skip (the slice's settled detail; the subgroup proof asserts a skipped record stays a member and the session refusal carries the skip reason). A maintainer later aligning the code with the merged ADR wording would silently lose the skip reporting and change refusal texts. Mechanism: uebersprungen-subgroup-wording; Choke point: docs/adr/0027-one-model-registry.md | glm-5.3-flash | rejected — duplicate of L1-2: the same wording fault (ADR decision 3 and the comment above opencode-go.modelle_terms). |  | agree |
| L1-13 | MINOR | MAINT | base | tests/test_model_registry_admission.py | The Flash proof overwrites the runner's own Flash-size constant with the shared module's value before exercising the unprepared selection, so a planted divergence in the runner constant cannot turn the proof red; the decisions record states the criterion-20 parity test pins that value, but the parity comparison has no Flash-size counterpart at all. The unprepared run's declared three-model size rests on an assertion about the shared module only. Mechanism: monkeypatch-masks-pinned-constant; Choke point: tests/test_model_registry_admission.py (parity_problems) | glm-5.3-flash | fixed — guard test — tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order | no — guard test (passes on ae1c72635; the planted divergence was not measured by hand) | agree |
| L1-14 | MINOR | MAINT | base | scripts/model_registry.py `load` | The registry reader validates section-by-section but never detects duplicate YAML keys: two `steps:` or two `manual:` blocks in the human-held file load silently with the last value, and every record of the earlier block vanishes without the by-name refusal the validation promises — a maintainer appending a section to add one entry loses the others without notice. Mechanism: duplicate-yaml-keys-silent; Choke point: scripts/model_registry.py | glm-5.3-flash | fixed — tests/test_model_registry_admission.py::test_registry_refuses_duplicate_top_level_keys | yes — the new test fails on ae1c72635 (measured in a throwaway worktree, 2026-12-09) | agree |
| L2-1 | MAJOR | SPEC | base | docs/adr/0027-one-model-registry.md | This pull request carries ADR 0027, which declares itself "accepted by the merge of the pull request that carries this file", yet the maintainer-answered Q-35 the same folder carries assigns "ADR 0027 and the routing-ADR amendments" to part 2 (bead coding-harness-1nuy); the move into part 1 rests only on orchestrator details S-3/S-4. Merging therefore accepts decisions 2-4 as effective while the spec's own Non-goals defer them: the registry's limits are not read (`REVIEWER_MINUTES`, `PROBE_SECONDS` and the `spec_review` block still govern; the draft's live fallback is still GLM at `glm-coding-plan`, whose subscription ended 2026-12-08), and limit/unreachable route-skipping does not exist yet; the ADR additionally claims the six routing ADRs stay unamended, so ADR 0021 still reads "`flash_swarm` is a hand-kept list" and "the paid ladder is a set (`modelle`)" while this diff deletes `opencode-go.modelle` and retires every read of `flash_swarm`. Mechanism: adr-adopted-before-delivery; Choke point: plans/changes/model-registry-admission/spec.md (Definition of Done first bullet) | qwen3.8-flash | fixed — not a test — the status line of ADR 0027 says which decisions take effect with which slice; until the later slices merge the runner constants stay active (held file, by the orchestrator). That the ADR travels with part 1 although the maintainer answer Q-35 named part 2 is reported to the maintainer in the handover | no — not a test (held text) | agree |
| L2-2 | MINOR | SPEC | fix-r1 | docs/adr/0027-one-model-registry.md | ADR 0027 states "(the registry's own load does not read the endpoint declaration)". It is false: `model_registry.load` reads `model-endpoints.yaml` through `model_admission.read(root)`, refuses the whole registry when it is unreadable, and validates every route endpoint, model and data class against it (only the `flash`/`review_ladder` tag equality is not enforced there). A maintainer who reads the sentence and edits `model-registry.yaml` alone - e.g. after removing an endpoint - will expect the load to stand and get a refusal they were told cannot happen. Mechanism: registry-load-claim-false | qwen3.8-flash | fixed — not a test — the sentence now says what the registry load checks against the endpoint declaration and what it does not (held file, by the orchestrator) | no — not a test (held text) | agree |
| L2-3 | MINOR | MAINT | base | model-endpoints.yaml | Comments in the blocks this diff edits still state the pre-slice membership rules: the opencode-go remark calls round 2 "the parallel `flash_swarm`" ten lines under its own "The `flash_swarm` list is legacy configuration only", although the list is now unread and round 2 derives from the `flash` subgroup (`new_state`: `flash = ladder_ids[:FLASH_SIZE]`); the research comment says "A `modelle_terms` record alone admits a Go model for research", although membership now also requires the `research` purpose (`members(entry, "research")` in `invocation_problem` and `_go_outcome`); the spec_review comment requires only "`modelle_terms` admits with a current terms reading", although the fallback call additionally refuses a record without the `spec_review_fallback` purpose. Mechanism: stale-membership-rule-comments | qwen3.8-flash | fixed — not a test — the three comments name the flash subgroup, the research purpose and the spec_review_fallback purpose (held file, by the orchestrator) | no — not a test (held text) | agree |
| L2-4 | MINOR | MAINT | fix-r1 | tests/test_stage2.py:13043-13056 | This PR removes `opencode-go.modelle` and makes `flash_swarm` unread, yet blocking tests pin those very names in the live documents: WORKFLOW.md's loop sections must contain "modelle" and "flash_swarm" (so "then the `modelle` set ordered by `anfragen_5h`" at docs/WORKFLOW.md:1049 keeps naming a list that no longer exists in the declaration), the 4b routing row must name both, the opencode-go `bemerkung` must keep "flash_swarm", and prompt 04b must name it. Correcting the live docs to the purpose-subgroup rule turns these tests red until part 2 rewrites docs and needles together; a maintainer fixing only the prose is stopped without a named owner. Mechanism: tests-pin-retired-list-names | qwen3.8-flash | fixed — not a test — the doctrine needles and docs/WORKFLOW.md name the review_ladder and flash subgroups; attempt 3 of the repair, accepted by hand (its full check was red only on five tests that were red on this branch before, rows L2-5 to L2-9) | no — not a test (doctrine text and its needles) | agree |
| L2-5 | MAJOR | SPEC | base | scripts/kit/manifest.yaml | `model-registry.yaml` falls under no rule of the kit manifest, so `tests/test_kit.py::test_every_tracked_file_has_a_role` and `::test_the_role_check_goes_red_when_a_rule_is_removed` are red on this branch since the implement attempt. The file needs a role with its reason; the kit registry skeleton itself is part 2 (bead coding-harness-1nuy). Mechanism: tracked-file-without-role; Choke point: scripts/kit/manifest.yaml | orchestrator (full check of 2026-12-09) | fixed — not a test — scripts/kit/manifest.yaml gives model-registry.yaml the role bestand; tests/test_kit.py::test_every_tracked_file_has_a_role is green again | no — not a test (the two kit tests were red before and are green now) | agree |
| L2-6 | MAJOR | SPEC | base | scripts/stage2_runs.py | A declaration of the wrong shape (a YAML list) is reported as "model-endpoints.yaml cannot be read" instead of "has a shape the declaration check cannot read"; `tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised` is red since the shared reader replaced the local one. Mechanism: lost-distinction-of-fault; Choke point: the declaration read of the run report | orchestrator (full check of 2026-12-09) | fixed — tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised | yes — the named test was red at ae1c72635 and is green with the fix | agree |
| L2-7 | MAJOR | SPEC | base | scripts/stage2_free.py | For the research caller the paid-admission reason no longer wins over a declaration exclusion: `tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]` gets no reason for `beam-free`, and `tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults` (research bypasses the shared selection) is red with it. Mechanism: reason-order; Choke point: the shared free selection for research | orchestrator (full check of 2026-12-09) | fixed — tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion | yes — red at ae1c72635; the fixture now declares the exclusion together with the paid record, and the planted-fault test patches the research selection at its own seam | agree |
| L2-8 | MAJOR | SPEC | base | scripts/stage2.py | An excluded paid model stays in the review ladder: `tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named` finds `mimo-v2.6-pro` still listed. The ladder must drop a model that a class-scoped exclusion denies and name it. Mechanism: exclusion-not-applied; Choke point: ladder / paid_problem | orchestrator (full check of 2026-12-09) | fixed — tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named | yes — red at ae1c72635. The row misread the test: the excluded model is mimo-v2.6-flash and it is absent; Flash now derives from the ladder (ADR 0027 decision 3), so the expectation names both ladder members | agree |
| L3-1 | [AMBIGUITY] | SPEC | base | model-registry.yaml:267 | The agents section lists model family names (`claude-sonnet-5`, `claude-opus-5-5`, `claude-haiku-5-5`) without the final version digit. Criterion 21's blocking test compares agent frontmatter to registry entries. If agent frontmatter declares specific versions (e.g., `claude-sonnet-5-5`), the test fails because the registry uses family names. The registry must match what agents actually declare, but the diff does not include agent frontmatter to verify alignment. | qwen3.7-plus | rejected — Measured on this branch 2026-12-09: the nine files under .claude/agents declare exactly the names the registry lists (seven claude-sonnet-5, one claude-opus-5-5, one claude-haiku-5-5); the blocking comparison is green in the full verify of repair attempt 2. |  | disagree — The agent files are available to inspect, and the blocking test compares their actual frontmatter with the registry; the stated uncertainty is not an ambiguity in the spec. |
| L3-2 | MAJOR | MAINT | base | model-registry.yaml:231 | The repository seat declares `endpoint: opencode-go` with `policy: cost_filled` but has `preferred` models on `endpoint: claude-code-plan`. The semantics of mixing endpoints between the seat declaration and its preferred models is unclear: either the preferred list should contain models on the same endpoint, or the seat endpoint field should permit multiple endpoints. A maintainer editing this configuration cannot determine whether `claude-haiku-5-5` on `claude-code-plan` is an eligible candidate for a seat whose endpoint is `opencode-go`. Mechanism: mixed-endpoint-preference | qwen3.7-plus | fixed — not a test — a comment above the seats says that a preferred entry names its own endpoint and takes a seat first, while the seat endpoint names where the remaining seats are filled from (held file, by the orchestrator; the reader accepts exactly this shape, spec detail S-28) | no — not a test (comment in a held file) | disagree — The preferred models are explicitly listed with their own endpoints, so the record does not require the reader to infer that they share the cost-filled endpoint. |
| L3-3 | [AMBIGUITY] | SPEC | base | model-registry.yaml:287 | Criterion 28 requires each pattern to have "its run identifier, date and matched log line recorded beside it." The evidence provides `change: review-verdict-validated`, `round: 1`, `model: longcat-2.5-preview-free`, `date: 2026-10-24`, `time: about 02:40-02:50 UTC` as a composite identifier rather than a single run identifier (such as a job ID or run hash). The criterion does not define whether a composite of change+round+model+date+time satisfies "run identifier," leaving phase-6 review to interpret whether this evidence format meets the requirement. | qwen3.7-plus | rejected — Criterion 19 of the spec admits change, round and model in place of a run identifier when none was recorded at the time (spec detail on the 2026-10-24 opencode-go failure); the evidence has exactly these. |  | disagree — The current spec explicitly accepts change, round and model when no run identifier was recorded. |
| L4-1 | MINOR | MAINT | base | scripts/model_admission.py | The declaration now carries a `flash` purpose on every ladder model and both the workflow table and ADR 0027 present the Flash round's membership as "the `flash` subgroup", but no production code selects on that tag: both Flash paths take the first three models of the *ladder* (`review_ladder` subgroup) — `new_state` uses `ladder_ids[:FLASH_SIZE]`, `prepare` uses `admitted[: rule["flash_size"]]`. The `flash` tag's only effect is the equality check in `_record_purpose_problem`, so a maintainer who drops `flash` from one record to shrink the swarm does not get a smaller swarm: `purpose_problem` refuses the whole Go declaration and every paid Go call, the ladder and the research preparation stop with "must carry flash and review_ladder together". Nothing in the declaration, the docs or the ADR says the tag is decorative. Mechanism: flash-tag-never-read | minimax-m3.1-flash | rejected — Deliberate in this slice: ADR 0027 decision 3 derives Flash membership from the review_ladder subgroup and enforces flash/review_ladder tag equality; the tag is a check, not a selector. Making it a selector is a routing setting of the second slice (noted on bead coding-harness-psfl). |  | disagree — The spec explicitly requires Flash membership to derive from the review ladder and requires the two tags to match; the described refusal is intended. |
| L4-2 | MINOR | MAINT | base | scripts/model_admission.py | The Flash swarm's size has two sources. A prepared run reads `flash_size` from the declaration (any whole number 1..3 is accepted by `rule_problem`), an unprepared run reads the module constant `FLASH_SIZE = 3` in `scripts/model_admission.py`, because `flash_size` lives inside the `availability_preflight` block the unprepared path does not have. Lowering the declared `flash_size` to 2 therefore leaves the unprepared run with three members and the prepared one with two, with no notice; criterion 20's parity list names no Flash size, and the criterion-16 test only pins today's value of 3, so nothing detects the divergence. Mechanism: flash-size-two-sources | minimax-m3.1-flash | rejected — Belongs to the second slice: sizes and limits move into the registry there and get one source (noted on bead coding-harness-psfl). This slice changes no Flash size. |  | agree |
| L4-3 | MINOR | MAINT | base | scripts/stage2_swarm.py:45 | The free rule now lives in one place, `opencode-go.free_stage`, and `model_admission.free_rule_problems` accepts any `id_suffix` string. The research swarm nevertheless validates the rule against hardcoded literals: `validate_research_free_policy` refuses any policy whose provider is not "opencode-go" or whose suffix is not "-free", and `research_slot_plan` builds its own policy with those two literals instead of reading the rule. A maintainer who changes `free_stage.id_suffix` gets the research swarm refusing the run with "invalid free provider or suffix" (exit 2) although the shared rule validator accepted the new rule, while the plan check keeps validating the old suffix silently — the suffix of the one shared rule is written twice and the second copy decides. Mechanism: free-rule-suffix-written-twice; Choke point: scripts/stage2_swarm.py::validate_research_free_policy | minimax-m3.1-flash | rejected — Not introduced here: the two literals stand on main (scripts/stage2_swarm.py lines 45 to 51 at 368b87043). Reading them from the rule is noted on bead coding-harness-psfl. |  | agree |
| L4-4 | MINOR | SPEC | base | plans/changes/model-registry-admission/decisions.md | Detail S-22 keeps "the research swarm's limiting include" in a list of its own ("the research swarm's limiting include goes with its separate list"), while criterion 14 forbids any code to read `research_swarm.online_free`. The change resolves the contradiction by deleting that block outright and giving the research swarm the shared `free_stage.include` with the *adding* meaning, so the research swarm can no longer narrow its free seats to a named set — only exclude ids through the shared `exclude` list — and the only narrowing the spec still names for it, `--seats`, belongs to the later routes slice. The two statements of one requirement disagree and the implementation follows one of them without recording which. Mechanism: research-free-include-dropped; Choke point: plans/changes/model-registry-admission/spec.md | minimax-m3.1-flash | fixed — not a test — decisions.md says how S-22 is read after criterion 14: the shared free rule, narrowing per run with --seats in the second slice | no — not a test (decision record) | agree |
| L4-5 | MINOR | MAINT | base | plans/changes/model-registry-admission/research.md:37 | The plan carries the same section three times under one heading — "## Runner route — 2026-12-09 / Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed." — so a reader cannot tell how many repair attempts the change really had, and the plan's own "Time used" list names three repair attempts on 2026-12-09 with the routes codex, codex-repair and stage-1, only one of them the stage-1 Sonnet route the three sections report. The research note of the same folder cites "criterion 28" for the failure-pattern evidence, a number this change's spec does not have (its failure-pattern criterion is 19); the number belongs to the archived `model-registry-core` spec. Mechanism: plan-file-repeated-sections | minimax-m3.1-flash | fixed — not a test — research.md and the registry comment cite criterion 19 (by the orchestrator; the registry is a held file). The three equal Runner route sections of plan.md are the runner own record of three repair runs of that day and stay | no — not a test (text) | agree |
| L5-1 | MINOR | SPEC | base | scripts/model_registry.py | The failure-pattern evidence validator never type-checks the optional `time` field: any YAML value loads — a planted `time: 5` or `time: {a: 1}` in an evidence mapping validates fine — although criterion 2 declares `time` free text and every sibling field of these closed records is typed and refused when malformed (`date` must be ISO, `line` non-empty text, `round` a whole number). A malformed `time` therefore passes the load and reaches an evidence reader with no refusal naming it. Mechanism: evidence-time-untyped; Choke point: scripts/model_registry.py::_evidence | mimo-v2.6-pro | fixed — tests/test_model_registry_admission.py::test_evidence_time_requires_nonempty_text | yes — tests/test_model_registry_admission.py::test_evidence_time_requires_nonempty_text | agree |
| L5-2 | MINOR | SPEC | base | scripts/model_registry.py | The by-class target check refuses the target `explore` ("names no declared step") although criterion 2 lets each class target a declared step and `steps.explore` is one of the enumerated steps, while it accepts `review_loop` — a policy record with no route list — as a dispatch target. The validator's target set is neither the set the criterion states nor the set of routable steps: a registry reading the criterion literally is refused with a wrong message, and a class dispatch naming `review_loop` is accepted here and handed to the part-2 router. Mechanism: by-class-target-set-mismatch; Choke point: scripts/model_registry.py::_steps | mimo-v2.6-pro | fixed — tests/test_model_registry_admission.py::test_class_target_requires_route_step_or_research | yes — tests/test_model_registry_admission.py::test_class_target_requires_route_step_or_research | agree |
| L6-1 | MINOR | SPEC | base | model-endpoints.yaml:493 | The change gives the research swarm's free seats the review loop's free rule (criterion 14 drops `research_swarm.online_free`), so this one rule's prose note is now the only statement of the unread-terms exemption the research free seats depend on (criterion 8). The note still says the acceptance "covers the diff-only review purpose alone", while those seats send public-web topic requests, not the diff, and the shared decision admits them only because `membership: free` skips the terms check. The declaration therefore states a narrower scope than the code applies: a reader of the rule sees one covered purpose where two call paths rely on it. Either the note names both callers or the research swarm keeps its own note. Mechanism: shared-free-rule-note-narrows-its-scope | minimax-m3 | rejected — Not introduced here: on main the research free seats ran on the same free ids under a block of their own that carried no acceptance text (model-endpoints.yaml at 368b87043, research_swarm.online_free). The wording of an acceptance of data terms is the maintainer own; filed as bead coding-harness-2nsp. |  | agree |
| L6-2 | MINOR | MAINT | base | scripts/stage2.py | The unprepared path (a declaration without `availability_preflight`) now takes its Flash swarm from the three cost-cheapest ladder records, and the hand-kept list it replaces is read by nobody. In this repository's own declaration the two models the comments record as unusable carry the highest cost values — `mimo-v2.5` ("prepare-loop got 410, deprecated") and `mimo-v2.6-flash` ("OpenCode Go answers it with `[model_coming_soon]` ... on every call") — so the legacy Flash swarm becomes `deepseek-v4.1-flash` plus two models that cannot answer, where the list it replaces named two working ones. The prepared path probes them away; the unprepared path has no probe, so on a legacy declaration the paid second round is spent on calls that fail. The cost values and skip marks in the declaration, not the ordering rule, are where the correction belongs. Mechanism: cost-order-selects-unreachable-models; Choke point: model-endpoints.yaml `modelle_terms.mimo-v2.5` and `modelle_terms.mimo-v2.6-flash` | minimax-m3 | rejected — This repository declares availability_preflight and every fresh run is prepared, so the unprepared path does not run here; the two records noted as unusable are data the maintainer marks (noted on bead coding-harness-2nsp). |  | agree |
| L6-3 | MINOR | MAINT | base | docs/adr/0027-one-model-registry.md | The new ADR is the only file under docs/adr/ whose header reads `status: proposed` — every other ADR reads `accepted` (or `superseded`) — while the file's own body states "accepted by the merge of the pull request that carries this file; until then the decision is proposed", so header and body give two different decision states for the same file. It is also the only ADR whose `owner:` is not the role `framework-architect`: it carries the change-folder role `Data Architect`, so a reader looking for the role that owns the decisions finds none recorded for this file. Mechanism: adr-header-diverges-from-peers | minimax-m3 | fixed — not a test — the header reads status accepted and owner framework-architect like its peers; the body keeps the sentence that the decision is proposed until the pull request that carries the file is merged (held file, by the orchestrator) | no — not a test (held text) | disagree — A proposed header agrees with the body’s statement that acceptance occurs on merge; differences from peer headers alone do not establish a fault. |
| L7-1 | MAJOR | SPEC | base | scripts/model_admission.py:380 | When `decide` receives `entry`, it skips looking up that endpoint in the current declaration entirely. A previously loaded endpoint record can therefore authorize a paid model after that endpoint has been removed or its current declaration changed. The supplied entry must be checked against the current endpoint declaration rather than trusted as an alternative to it. Mechanism: stale-endpoint-override; Choke point: `scripts/model_admission.py::decide` (criterion 6) | step-5-preview | fixed — tests/test_model_registry_admission.py::test_supplied_endpoint_cannot_override_current_declaration | yes — tests/test_model_registry_admission.py::test_supplied_endpoint_cannot_override_current_declaration | agree |
| L7-2 | MAJOR | MAINT | base | scripts/stage2_availability.py:997 | `probe_free_research` reads the declaration once before its retry loop and closes over that mapping in the admission callback. Both the preliminary check and the final dispatch consequently reuse stale exclusions, free policy and paid-model membership. A free model excluded or reclassified as paid between the timed-out probe and its retry can still dispatch. Re-read the declaration for each admission decision, as the research launch boundary does. Mechanism: stale-free-probe-admission; Choke point: `scripts/stage2_availability.py::probe_free_research` (criteria 5 and 14) | step-5-preview | fixed — tests/test_model_registry_admission.py::test_free_research_probe_rechecks_declaration_on_retry | yes — tests/test_model_registry_admission.py::test_free_research_probe_rechecks_declaration_on_retry | agree |
| L7-3 | MINOR | SPEC | base | scripts/model_admission.py:128 | `request_value` rejects booleans and non-positive values but accepts non-finite YAML numbers. A NaN cost passes the comparison and makes sorting order undefined; an infinite cost sorts ahead of every finite cost. Such unusable values must be treated as unvalued so the ladder, Flash selection and research pool retain descending cost order with unvalued models last. Mechanism: non-finite-cost-ordering; Choke point: `scripts/model_admission.py::request_value` (criterion 11) | step-5-preview | fixed — tests/test_model_registry_admission.py::test_nonfinite_costs_are_unvalued_and_sort_last | yes — tests/test_model_registry_admission.py::test_nonfinite_costs_are_unvalued_and_sort_last | agree |

Rounds run: 7

Record digest: sha256:90cef135ecffddb269341b29d9420fa3b2779ce4027003d7baf960a0ddf1908d

Record identity: sha256:da17c3dc0d763448d16c413642a1169da997e4867412c87c36a11fc5493bbb41

Cut rounds: 1, 2, 3, 4, 5, 6, 7

Loop state: {"availability": {"checked_at": "2026-12-08T21:34:52+00:00", "failed": {"mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "deepseek-v4-pro": "not admitted; data terms have not been read", "glm-5.2": "absent from the fresh provider catalog", "glm-5.3": "not admitted; data terms have not been read", "grok-4.7": "not admitted; data terms have not been read", "hy3": "not admitted; data terms have not been read", "hy4": "not admitted; data terms have not been read", "hy4-preview": "not admitted; data terms have not been read", "kimi-k2.7-code": "not admitted; data terms have not been read", "kimi-k3": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen3.8-max": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": ["the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left)", "the data terms of longcat-2.0 expire on 2026-12-14 (6 days left)", "the data terms of glm-5.2 expire on 2026-12-14 (6 days left)", "the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left)", "the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left)", "the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left)", "the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left)", "the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left)", "the data terms of gemini-4-argon expire on 2026-12-14 (6 days left)", "the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left)", "the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left)", "the data terms of step-5-preview expire on 2026-12-14 (6 days left)", "the data terms of beam-free expire on 2026-12-14 (6 days left)"]}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus", "rung:minimax-m3.1-flash", "rung:mimo-v2.6-pro", "rung:minimax-m3", "rung:step-5-preview"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-08T21:27:38+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796765257224, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-12-06", "id": "hy4-flash-free", "reason": "Answered 400 \"isn't included in OpenCode Go\" when the runner probed it on 2026-12-05 (prepare-loop, model-catalog-catch-up research.md); maintainer answer Q-3 of model-catalog-catch-up (2026-12-06): both free rules exclude it."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: deepseek-v4-pro, glm-5.3, grok-4.7, hy3, hy4, hy4-preview, kimi-k2.7-code, kimi-k3, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen3.8-max, qwen4-max.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (6 days left).
> deepseek-v4.1-flash was asked again with the format reminder: the first answer was malformed
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 128506 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From deepseek-v4.1-flash:
> deepseek-v4.1-flash's first answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | ID | Severity | Dimension | Origin | Where | Finding |
> |---|---|---|---|---|---|
> | F-1 | MAJOR | SPEC | round-1 | scripts/model_admission.py:289-312 (`free_rule_problems`); scripts/stage2_swarm.py:41-55 (`validate_research_free_policy`); scripts/stage2_availability.py:691-700 | The review loop accepts any non-empty `id_suffix` in `free_stage`, because `free_rule_problems` checks only that it is a string; the research swarm's `validate_research_free_policy` refuses every rule whose suffix is not exactly `-free`. A maintainer who edits `id_suffix` (or trusts criterion 14's one shared rule) gets a review loop that selects free ids but a research swarm that refuses the whole declaration, so the two readers of the same rule disagree. Mechanism: shared-free-rule-suffix-divergence; Choke point: validate `id_suffix` once in `free_rule_problems` and let the research reader use the rule's value instead of a hard-coded `-free`. |
> | F-2 | MAJOR | SPEC | round-1 | scripts/model_admission.py:68-74 (`declared_ids`); scripts/model_registry.py:86-90 (`_Declaration.model`); scripts/stage2_session.py:145-150 | `declared_ids` falls back to `modelle_terms` whenever an endpoint has no `modelle` key, although criterion 13 keeps purpose membership to `opencode-go` and lets every other endpoint use its declared `modelle` list. Dropping or renaming `modelle` on `claude-code-plan` or `openai-codex` therefore does not fail closed: `model_registry` route validation and `stage2_session.resolve_endpoint` admit models from that endpoint's `modelle_terms` instead of refusing the malformed endpoint. Mechanism: non-go-endpoint-terms-fallback; Choke point: return the `modelle` list only in `declared_ids` and refuse an endpoint without it. |
> | F-3 | MINOR | SPEC | round-1 | scripts/model_registry.py:153-155 (`_steps` `by_class` loop); plans/changes/model-registry-admission/spec.md criterion 2 | `_steps` refuses a `by_class` target named `explore` (`target == "explore"`) even though criterion 2 permits any declared step and `explore` is declared. A registry whose `feature` class targets `explore` is rejected at load, and the refusal claims the target “names no declared step”, which is false. Mechanism: class-target-explore-refused; Choke point: drop the dedicated `explore` exclusion and keep the `target not in STEPS` check. |
> | F-4 | MINOR | MAINT | round-1 | model-endpoints.yaml:225; docs/adr/0027-one-model-registry.md decision 3; plans/changes/model-registry-admission/spec.md criterion 13; scripts/model_admission.py:115-125 (`members`) | The declaration comment and ADR 0027 decision 3 say a record marked `uebersprungen` is in no subgroup, while criterion 13 and `model_admission.members` keep it in every subgroup so it can be reported and refused by its terms; the new test asserts a skipped record is a `review_ladder` member. A maintainer reading the declaration cannot tell which membership the code implements. Mechanism: skipped-record-subgroup-contradiction; Choke point: state one rule in the declaration comment and the ADR (membership retained, selection excluded). |
> 
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 128982 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From qwen3.8-flash:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | R2-5 | MINOR | MAINT | base | model-registry.yaml (bootstrap header "criterion 18, decisions.md S-29"; agents section "criterion 21, decisions.md Q-31"; failure_patterns section "criterion 16" and "criterion 28"); plans/changes/model-registry-admission/spec.md (criteria 12, 16, 19, 20; Non-goals first bullet) | The held registry's comments cite the superseded change's criterion numbers, not this change's ledger: the agent-frontmatter rule is criterion 12 here (not 21), failure-pattern evidence is criterion 19 (not 28, which does not exist in this spec), the "criterion 16" named for failure patterns is Flash candidate selection here, and "criterion 18" for the Sonnet draft fallback does not exist in this ledger at all - the fallback switch is a Non-goal deferred to `model-registry-routes`, while the bootstrap comment states Sonnet is already "replacing GLM 5.4". A reviewer resolving these citations lands on the wrong criterion or none, which breaks the registry file's own audit trail to the blocking checks it claims. Mechanism: stale-criterion-citations
> 
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 129520 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 129525 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 129532 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 129574 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 129576 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.

<!-- End of released loop record -->

Stage-2 call, 2026-12-09: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7212 commits, 12 rules.

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7218 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7237 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/model_admission.py:decide; scripts/stage2_swarm.py:invocation_problem | A direct paid admission decision for an `opencode-go` model with expired or missing terms can return no refusal because `terms` defaults to false. The shared boundary must enforce applicable terms before admitting a paid call; callers should not have to opt into that protection. Mechanism: optional-terms-enforcement; Choke point: model_admission.decide (criteria 5–6) | Codex | fixed — tests/test_model_registry_admission.py::test_paid_go_decision_checks_expired_terms_without_opt_in, tests/test_model_registry_admission.py::test_paid_go_swarm_invocation_checks_expired_terms | — |
| F-2 | MAJOR | SPEC | base | scripts/model_registry.py:_manual; model-registry.yaml:manual | A manual phase declared as an integer, such as `phase: 42`, loads instead of being refused and resolves as the string `"42"` rather than the declared value. Manual phases require non-empty strings, and resolution must return the exact declared record. Mechanism: manual-phase-coercion; Choke point: model_registry._manual (criteria 2–3) | Codex | fixed — tests/test_model_registry_admission.py::test_registry_validation_refuses_missing_and_malformed_records, tests/test_model_registry_admission.py::test_registry_resolution_returns_declared_records_without_dispatch | — |
| F-3 | MINOR | SPEC | base | tests/test_model_registry_admission.py:parity_problems | Adding a non-empty `when` condition to the first route of a step passes the registry parity test: it compares condition presence only on routes after the first. The promised comparison therefore cannot detect this undeclared condition on the primary route. Mechanism: primary-condition-parity-gap; Choke point: parity_problems (criterion 20) | Codex | rejected — the parity test goes with the runner constants it compares in the second slice (model-registry-routes, spec detail S-12, already implemented there); tightening it here is work that slice deletes | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash selection size from three to two — catches without switch: yes; the unconditional assertion requires both Flash size constants to equal three.

Reviewed commit: 72f3f00616de5e9ccc55f7bb309eda95356a6017

Phase 6 verdict: codex 01a25b65-1fbb-7710-ab08-7c441bce3909, 2026-12-09
Reviewer session: codex 01a25b65-1fbb-7710-ab08-7c441bce3909 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

## Hand steps for the orchestrator — 2026-12-09

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- F-2 — `model-registry.yaml:manual` — runner-held path

Each row's Status and `Broke a test` cells live in: F-2 in findings.md.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7243 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/model_admission.py` +5 -2
> - `tests/test_model_registry_admission.py` +14 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6178/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10a3c9790>
> boundary = 'dispatch', cross_during_scan = False
>
>     @pytest.mark.parametrize("boundary", ["probe", "selected-probe", "dispatch"])
>     @pytest.mark.parametrize("cross_during_scan", [False, True])
>     def test_research_probes_and_dispatch_recheck_expiry(
>         world: World, monkeypatch: pytest.MonkeyPatch, boundary: str, cross_during_scan: bool
>     ) -> None:
>         """Criterion 5: saved research admission cannot outlive paid terms, even across a leak scan."""
>         from types import SimpleNamespace
>     
>         import stage2_research_run as research
>         from stage2_research_dispatch import Slot
>     
>         model = TEST_LADDER[0]
>         set_terms(world, model, valid_until="2026-10-31")
>         day = dt.date(2026, 10, 31)
>         monkeypatch.setattr(stage2, "terms_today", lambda: day)
>         launches = []
>     
>         def launch(*args, **_kwargs):
>             launches.append(args)
>             return SimpleNamespace(returncode=0, stdout="OK", stderr="")
>     
>         def scan(*_args, **_kwargs):
>             nonlocal day
>             if cross_during_scan and expire:
>                 day = dt.date(2026, 11, 1)
>             return SimpleNamespace(
>                 verdict=SimpleNamespace(render=lambda: "clean", exit_code=lambda: 0),
>                 files=1,
>                 commits=0,
>                 rules=1,
>             )
>     
>         monkeypatch.setattr(stage2, "launch", launch)
>         monkeypatch.setattr(stage2.leakcheck, "check", scan)
>         entry = {"role": "repository", "endpoint": availability.GO, "model": model}
>         run = SimpleNamespace(root=world.root, runner=stage2, change="demo", free=[], entries={"saved": entry})
>         slot = Slot("saved", availability.GO, True, (0,), 60, {}, "research prompt")
>         audit = []
>         expire = False
>     
>         def probe():
>             if boundary == "selected-probe":
>                 selection = SimpleNamespace(
>                     runner=stage2,
>                     root=world.root,
>                     change="demo",
>                     key="test-key",
>                     audit=audit,
>                     models_store=go_store(model),
>                     probed={},
>                     models={f"{availability.GO}/{model}": {"state": "not-probed", "admitted": True}},
>                 )
>                 return availability._Selection.reachable(selection, availability.GO, model, "framework")
>             return availability.probe_go(stage2, world.root, "demo", model, "test-key", audit, go_store(model))
>     
>         if boundary != "dispatch":
>             probe()
>             assert len(launches) == 1
>         else:
> >           assert not research.Run.gate(run, slot).blocked
> E           assert not True
> E            +  where True = GateVerdict(blocked=True, record={'clean': False, 'refused': "the model deepseek-v4.1-flash's data terms expired on 2026-10-31; the reading admits no further call"}, skip_reason=None).blocked
> E            +    where GateVerdict(blocked=True, record={'clean': False, 'refused': "the model deepseek-v4.1-flash's data terms expired on 2026-10-31; the reading admits no further call"}, skip_reason=None) = <function Run.gate at 0x1097e2700>(namespace(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6178/pope...='demo', free=[], entries={'saved': {'role': 'repository', 'endpoint': 'opencode-go', 'model': 'deepseek-v4.1-flash'}}), Slot(slot_id= [… 132 characters left out …]
> E            +      where <function Run.gate at 0x1097e2700> = <class 'stage2_research_run.Run'>.gate
> E            +        where <class 'stage2_research_run.Run'> = <module 'stage2_research_run' from '<repo>/scripts/stage2_research_run.py'>.Run
>
> tests/test_stage2_terms_expiry.py:872: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2_declaration.py::test_warm_cache_preserves_live_research_admission
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-11-04-research-run]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-10-31-research-run]
> FAILED tests/test_stage2_terms_expiry.py::test_research_probes_and_dispatch_recheck_expiry[True-dispatch]
> FAILED tests/test_stage2_terms_expiry.py::test_research_probes_and_dispatch_recheck_expiry[False-dispatch]
> 5 failed, 1256 passed in 671.02s (0:11:11)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-1-20261209T153432938614Z-da30f38c.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1513 files, 7245 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7287 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/model_admission.py:decide; scripts/stage2_availability.py:research_declaration_problem | A direct admission decision for `glm-coding-plan/glm-5.3-flash` returns no refusal when its subscription has expired, because subscription terms are checked only when the caller opts in. An endpoint with no named terms rule can likewise pass when `terms` is false. The shared boundary must enforce the applicable rule itself. Mechanism: optional-endpoint-terms; Choke point: model_admission.decide (criteria 5–6) | Codex | fixed — tests/test_model_registry_admission.py::test_endpoint_terms_are_enforced_without_caller_opt_in, tests/test_model_registry_admission.py::test_research_declaration_enforces_subscription_terms | — |
| F-2 | BLOCKER | SPEC | base | plans/changes/model-registry-admission/spec.md criterion 2 and Open decisions S-25; scripts/model_registry.py:_manual | [DIVERGENT] Criterion 2 requires every manual `phase` to be a non-empty string, while detail S-25 says a whole number is accepted and read as text. For `phase: 5`, the current implementation refuses the value, satisfying the criterion but contradicting the recorded detail. Mechanism: contradictory-manual-phase-contract | Codex | fixed — not a test — detail S-25 is amended in spec.md and decisions.md: `phase` is a non-empty string as criterion 2 says, the committed registry quotes its phases (c8ccf070b), and the refusal is pinned by tests/test_model_registry_admission.py::test_registry_validation_refuses_missing_and_malformed_records | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash selection size from three to two — catches without switch: yes; the unconditional assertion requires both Flash size constants to equal three.

Reviewed commit: c8ccf070b5ad83f4dfefee632cc89e6779ff2418

Phase 6 verdict: codex 01a25c36-a37b-7611-ba41-4af75cff4164, 2026-12-09
Reviewer session: codex 01a25c36-a37b-7611-ba41-4af75cff4164 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7290 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7300 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | tests/test_model_registry_admission.py::parity_problems; scripts/stage2.py | The registry parity check ignores `exit_status` when comparing failure patterns. Adding a restrictive status list such as `[999]` to the valid `opencode-go` pattern still passes the check, although the registry would reject a matching rate-limit line at exit status 1 while the active runner recognizes it. Mechanism: failure-pattern-parity; Choke point: parity_problems (criterion 20) | Codex | fixed — guard test — tests/test_model_registry_failure_parity.py::test_failure_pattern_parity_detects_restrictive_exit_status | yes — measured by the orchestrator on 2026-12-09: with the `exit_status` clause removed from `parity_problems` the test fails ("exit status divergence passed"), with it 45 tests pass |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash selection size from three to two — catches without switch: yes, because the test restores the production constant captured at import and asserts that it equals three.

Reviewed commit: 468da4aa57ca451455947f85008a1f2440bdd28e

Phase 6 verdict: codex 01a25c84-db3a-7930-b855-d100eb744731, 2026-12-09
Reviewer session: codex 01a25c84-db3a-7930-b855-d100eb744731 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1513 files, 7305 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_model_registry_admission.py` +17 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - F-1: tests/test_model_registry_admission.py::test_failure_pattern_parity_detects_restrictive_exit_status: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-1-20261209T215610128227Z-5a470a6b.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1513 files, 7309 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_model_registry_admission.py` +0 -7
> - `tests/test_model_registry_failure_parity.py` +10 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_failure_parity.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `leerprobe` (block) did not run to the end: sh was stopped by the runner's tool limit after 5 minutes
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-2-20261209T215610128227Z-5a470a6b.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1514 files, 7309 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_failure_parity.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner targeted checks: gate `leerprobe` (block) did not run to the end: sh was stopped by the runner's tool limit after 5 minutes
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-admission/attempt-3-20261209T215610128227Z-5a470a6b.md
> ```

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7320 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/model_registry.py:_steps | An `explore.by_class` target of `review_loop` is refused even though it names a declared step. The registry reader must accept declared steps as targets. Mechanism: restricted-class-targets; Choke point: model_registry._steps (criterion 2) | Codex | fixed — tests/test_model_registry_admission.py::test_class_target_accepts_every_declared_step | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two — catches without switch: yes, the unconditional assertion checks the runner’s size against three.

Reviewed commit: 19118701a44d3ebe73dc93c112233dc4a0dd39c4

Phase 6 verdict: codex 01a25d05-0555-75f2-bec1-9cc3164ca14e, 2026-12-09
Reviewer session: codex 01a25d05-0555-75f2-bec1-9cc3164ca14e — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7323 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7333 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | `scripts/model_registry.py::_steps` | If an `explore.by_class` target is a YAML list or mapping, loading the registry raises `TypeError: unhashable type` instead of a named `RegistryError`. The malformed target is refused without identifying its section or record. Mechanism: unvalidated-dispatch-target; Choke point: `scripts/model_registry.py::_steps` (criterion 2) | Codex | fixed — tests/test_model_registry_admission.py::test_class_target_refuses_non_string_with_named_error | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two. — catches without switch: yes; a two-model runner constant fails the assertion that both constants equal three.

Reviewed commit: ada057295525129cc716faaf9c7e1d4c1e55dcbc

Phase 6 verdict: codex 01a25d82-9ac1-7f81-a820-d2f50c2ff5c5, 2026-12-10
Reviewer session: codex 01a25d82-9ac1-7f81-a820-d2f50c2ff5c5 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7335 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7338 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | tests/test_model_registry_admission.py::parity_problems; scripts/stage2.py::draft | The parity test constructs the expected draft route list itself instead of reading the active route list. If the runner removes one of its two Codex attempts, the registry still declares two and the parity test passes. The required comparison therefore cannot detect that route divergence. Mechanism: hardcoded-route-parity (criterion 20) | Codex | fixed — guard test — tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s unprepared Flash selection size from three to two — catches without switch: yes, if the same faulty constant is present without the switch.

Reviewed commit: 347a5e4ea68227662071fa48f26432246c1370bd

Phase 6 verdict: codex 01a25db2-5943-79e2-b0bf-7eb4850371a3, 2026-12-10
Reviewer session: codex 01a25db2-5943-79e2-b0bf-7eb4850371a3 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7339 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7346 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | tests/test_model_registry_admission.py:729 | The parity check constructs the expected implement and repair routes from constants instead of reading the routes those verbs execute. Removing the Codex fallback from `implement`, or removing one Codex attempt from `repair`, leaves the registry unchanged and the parity check green despite a route mismatch. Mechanism: hardcoded-route-parity; Choke point: parity_problems (criterion 20) | Codex | fixed — guard test — tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route, tests/test_model_registry_admission.py::test_route_parity_detects_removed_active_route | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two — catches without switch: yes; the assertion compares the actual runner value with three.
> Guard evidence: tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route — fault: removes the first Codex retry from the draft route source presented to the parity check — catches without switch: yes; the parity check reads the draft function’s source and compares its routes with the registry.

returning mechanism: hardcoded-route-parity (first seen in F-1)

Reviewed commit: b13cfcafc22814006bf24321a4d958dbc11c452b

Phase 6 verdict: codex 01a25dec-3a59-73a1-a6fd-824249d7114d, 2026-12-10
Reviewer session: codex 01a25dec-3a59-73a1-a6fd-824249d7114d — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7349 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7351 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/stage2_session.py | A plain Codex model ID is checked against every endpoint before the session selects `openai-codex`. If an unrelated `opencode-go` record has mismatched `flash` and `review_ladder` tags, `_members` raises and the Codex session is refused. Unrelated Codex calls must remain usable when Go purpose tags are malformed. Mechanism: unrelated-purpose-validation; Choke point: `resolve_endpoint` (criterion 15) | Codex | fixed — tests/test_stage2_session.py::test_codex_session_ignores_unrelated_go_purpose_mismatch | — |
| F-2 | MAJOR | SPEC | base | tests/test_model_registry_admission.py | The parity check reads route-list assignments but does not check whether the runner actually executes each listed route. For example, adding `if attempt == 2: continue` inside the draft loop removes the second attempt while leaving the assignment unchanged, so the parity check still passes. This is new evidence beyond the earlier removed-route finding: it changes route execution without removing an assignment entry. Mechanism: route-execution-parity; Choke point: `parity_problems` (criterion 20) | Codex | rejected — criterion 20 asks for a comparison of every registry value with its runner counterpart, and the check now reads those counterparts from each verb's own code; that the runner executes each listed route is the subject of the verbs' own route tests, not of the parity check, which no static comparison could prove; the parity test is transitional and leaves with the runner constants in model-registry-routes | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two — catches without switch: yes.
> Guard evidence: tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route — fault: removes the second Codex draft route from the source presented to the parity check — catches without switch: yes, if that route is removed from the runner source.
> Guard evidence: tests/test_model_registry_admission.py::test_route_parity_detects_removed_active_route — fault: removes an active explore, spec-review, review, implement or repair route from the source presented to the parity check — catches without switch: yes, if the corresponding route is removed from the runner source.

Reviewed commit: d6c2bdefc6144474f858ad027a1b4ce16447fc4f

Phase 6 verdict: codex 01a25e1e-8a45-78e1-95d3-0f7f507c1dfd, 2026-12-10
Reviewer session: codex 01a25e1e-8a45-78e1-95d3-0f7f507c1dfd — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7353 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7355 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/model_admission.py:60 | If `model-endpoints.yaml` contains `endpunkte: 5`, admission and registry loading raise an uncaught `TypeError` while iterating the endpoint declaration. They should refuse the malformed declaration with a named error before dispatch. Mechanism: malformed-endpoint-list (criteria 2, 6) | Codex | fixed — tests/test_model_registry_admission.py::test_malformed_endpoint_shapes_are_named_before_admission_and_registry | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two — catches without switch: yes.
> Guard evidence: tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route — fault: removes the Codex repair route from the source presented to the parity check — catches without switch: yes, when that route is removed from the runner source.
> Guard evidence: tests/test_model_registry_admission.py::test_route_parity_detects_removed_active_route — fault: removes an active route from the source presented to the parity check for each of explore, spec review, review, implement and repair — catches without switch: yes, when the corresponding route is removed from the runner source.

Reviewed commit: 9f23f02d7f3dc0d97367123b7a4cb0a2e30cdcb3

Phase 6 verdict: codex 01a25e41-7739-7b31-885b-7641c725318b, 2026-12-10
Reviewer session: codex 01a25e41-7739-7b31-885b-7641c725318b — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7356 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-admission/design.md, plans/changes/model-registry-admission/plan.md, plans/changes/model-registry-admission/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1514 files, 7361 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: sets the runner’s Flash swarm size to two instead of three — catches without switch: yes.
> 
> Guard evidence: tests/test_model_registry_admission.py::test_draft_parity_detects_removed_active_route — fault: presents the parity check with draft source missing its Codex repair route — catches without switch: yes, if that route is removed from the actual source.
> 
> Guard evidence: tests/test_model_registry_admission.py::test_route_parity_detects_removed_active_route — fault: presents the parity check with a removed active route in each parametrized verb: explore, spec review, review, implement and repair — catches without switch: yes, if the corresponding route is removed from the actual source.

Reviewed commit: 2cf65c8530e80b760aa3a66c9cdbac09d17039ca

Phase 6 verdict: codex 01a25e77-0b8e-79e1-a15d-fb753765285b, 2026-12-10
Reviewer session: codex 01a25e77-0b8e-79e1-a15d-fb753765285b — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
