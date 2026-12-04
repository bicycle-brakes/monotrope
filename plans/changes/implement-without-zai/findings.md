---
title: "Findings — implement-without-zai"
category: findings
status: draft
implementation_status: none
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — implement-without-zai

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1404 files, 6623 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/implement-without-zai/plan.md` +49 -0
> - `plans/changes/implement-without-zai/spec.md` +69 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-12-04: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1407 files, 6624 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6625 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:f6175c5070605290b0c749f19ee8e26f81b1feb218d645dfbbe092252b905e11

Spec review commit: 2848c4bdeaefbff0940403ffc5a2e454250e4307

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("fails a retryable call or post-run check") | No implement call is retryable today: `run_attempts` restores the tree and stops when a call fails, and docs/WORKFLOW.md §4 says a failed model process "stops instead of silently changing route". Reading A: a failed Sonnet call, such as an exhausted Claude quota or a timeout, now moves on to Codex. The spec does not say which failures count as retryable. Reading B: the existing stop stays and only a failed post-run check reaches Codex, so an exhausted Claude quota ends implement with exit 1. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2 and AC6; Non-goals | Both new fallback authors are also the reviewers of that work. Opus 5.5 would draft the spec that Opus 5.5 reviews in 2a, although ADR 0016 and docs/WORKFLOW.md §4 say no model reviews its own draft. Codex would implement the change that Codex reviews in phase 6, and ADR 0017 accepts the same model only for repairs. Reading A: the reviewers stay and a fresh context is enough. Reading B: a fallback-authored artefact goes to a different reviewer, which needs routing the spec does not mention. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC8; Definition of Done, second bullet; Protected areas | "The route documentation" has two readings. Reading A: only the eight files in the Definition of Done. README.md:246-251 then still says Z.ai explores small changes and implements. Reading B: every current route statement. The `glm-coding-plan` remark (model-endpoints.yaml:144-157) also assigns explore, implement and the draft fallback to Z.ai, but the spec protects that file, so AC8 cannot be met. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("existing … leak checks … and applicable post-run checks"); AC3 | Today normal implement and the last draft attempt scan changed files for the `GLM_KEY` value after the call. `run_attempts` and `draft` skip that scan when no key was read. Reading A: the scan goes away with the Z.ai route, as in `repair`, and AC7 taken literally is refuted. Reading B: the key is still read when present, only for the scan, and its absence does not block. The two build different code. "Applicable" does not say which checks a test must hold. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC2; Open decisions | The spec does not say what a Codex implement attempt may do; research.md ("What is unclear about it") left this for the spec to settle. `run_codex` gives a writing call a shell in the `workspace-write` sandbox, while `implementation_prompt` and prompts/04-implement.md tell the implementer it cannot run commands. The builder must choose between a file-only instruction and repair's rule (may run tests and `make verify`, never commit). Only the effort is decided. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC6; Non-goals, third bullet; Protected areas | ADR 0016 is accepted and in force. Its decision 4 names `glm-5.3` as the last draft attempt, and it rejected an Opus fallback because that spends Claude tokens exactly when Codex fails. AC6 reverses this, while the spec treats ADRs as historical and out of scope. It does not say whether a new or amending ADR records the reversal, so the builder must either invent that or leave an accepted decision contradicting the code. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, AC1, AC4, AC5 and AC7 ("attempt records") | The spec names no route labels or retry reason, and does not say where AC4's reason is recorded. In `run_attempts` the label `stage-1` writes a "Stage-1 route … reason" block into plan.md. If the normal first Sonnet attempt reuses that label, every normal run records "reason: None" as a Stage-1 override. The same choice is open for normal Haiku exploration against `--stage2-off`. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6626 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6629 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:91958f2983f7ce1e40de80a441c7ddeb91a1d58f14b1f9d445802bc74e6143d6

Spec review commit: 6cdf32c82d74058a09220a9c466ecff2ec713c61

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-8 | [AMBIGUITY] | SPEC | fix-r1 | spec.md, Definition of Done, second bullet; Non-goals, first bullet | The Definition of Done says `prompts/02-spec.md` and `prompts/02b-design.md` move with the code. Their only route statement is the draft fallback ("GLM 5.3 after two failed attempts", line 5 of each), which the Non-goals exclude. Reading A: both files are edited anyway, which changes the described draft fallback. Reading B: both stay untouched, and the Definition of Done is not met. The two produce different file lists, and `prompts/` is a held path the plan must assign to the orchestrator. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, Non-goals, third bullet; AC1, AC2 and AC6; header `adr_files: []` | The spec calls the displaced decisions historical, but two accepted ADRs still set these routes. ADR 0007 decision 5 runs explore and implement on GLM 5.3 Flash. ADR 0017 decision 6 says initial implementation and Explore "retain their models". ADR 0017 also accepts Codex as writer, and the same model re-checking its work, for repairs only. Round 1 dropped the draft fallback because it contradicted ADR 0016. The spec does not say whether a new or amending ADR records this reversal, or why none is needed, so the builder must decide. | Opus | in spec | — |
| S-10 | MAJOR | SPEC | base | spec.md, AC2 and AC11; Definition of Done, second bullet | The accepted living spec `plans/specs/implementation-verification/spec.md`, criterion 4, fixes the implement limits as one Flash repair, then one Sonnet fallback. This change replaces that route and cuts three attempts to two. `research.md` names that spec as a neighbour, but this spec neither lists it among the files that move nor states a delta or an exclusion. AC11 covers only the named files, so it stays green while the living contract contradicts the code. | Opus | in spec | — |
| S-11 | MINOR | SPEC | base | spec.md, AC2; Open decisions ("one fresh Codex retry") | No criterion goes red if implement makes a third attempt after Codex fails its post-run check. A `codex-repair` or second Sonnet route, as `repair` has today, would satisfy AC1 to AC11. The bound of two attempts stands only in Open decisions, and no criterion states the end state: exit 1 without a checkpoint commit. | Opus | in spec | — |
| S-12 | MINOR | SPEC | base | spec.md, AC8 | The refuting case matches correct behaviour today. When targeted coverage is unsafe, for example when an attempt touches shared infrastructure, the runner accepts the work on the admitted full `make verify` (`targeted_selection` and `verify_attempt` in `scripts/stage2.py`). That work is "accepted without a passing targeted check". Taken literally, AC8 removes this fallback, and the spec does not say whether it stays. | Opus | in spec | — |
| S-13 | MINOR | SPEC | fix-r1 | spec.md, AC10; Open decisions ("`stage-1` remains exclusive to the explicit override") | This is false for `repair`, which the Non-goals leave unchanged. Its normal third attempt is labelled `stage-1` and writes the Stage-1 route block through the shared `run_attempts`. The refuting case, "a normal attempt is labelled `stage-1`", is therefore already met by a normal repair run. A builder who enforces the exclusivity in the shared loop would change repair's record. | Opus | in spec | — |
| S-14 | MINOR | SPEC | base | spec.md, AC3 and AC5 | The spec does not say what the recovery step is after a failed Sonnet call. Today the runner advises adding `--stage2-off <REASON>` (`restore_baseline` in `scripts/stage2.py`), and docs/WORKFLOW.md §4 names that as the next step. That route now starts the same Sonnet model that just failed. The builder must decide whether the advice and the documented step stay, change or name another route. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6630 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6631 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:399c664b4395980091a261c44e05a47fbf603294ed37d42e8d61516eb156867f

Spec review commit: 7f7daf9df97d4575f584f834bf0ec9ed2954984a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-15 | [AMBIGUITY] | SPEC | base | spec.md, AC10 ("their explicit `--stage2-off` routes use `stage-1` and write the Stage-1 route block") | "Their" covers both implement and small-change explore, but explore writes no such block today. Only `run_attempts` writes it, into plan.md (scripts/stage2.py:12783). `explore --stage2-off` leaves only an audit line with route and reason in research.md (scripts/stage2.py:12159-12170), and plan.md does not exist yet in phase 1 (prompts/03-plan.md:71-74). Reading A: only implement writes the block and explore keeps its audit line, so explore's record does not change. Reading B: `explore --stage2-off` must also write a Stage-1 route block, which is new behaviour in a file the spec does not name. Under B, today's explore fails AC10. | Opus | open | — |
| S-16 | [AMBIGUITY] | SPEC | base | spec.md, AC13 ("the recovery advice tells the user to start implement again") | The runner prints recovery advice only when it restored something. If the Sonnet call fails before any edit, for example on an exhausted quota or a login error, `restore_baseline` returns "the worktree needed no restore." with no advice (scripts/stage2.py:7540-7541). Reading A: every failed normal Sonnet call must tell the user to start implement again, so that early return has to change too. Reading B: only the wording of the existing restore message changes, and a call that fails before editing still prints no next step. The refuting case speaks only of what "the advice" says, so it does not decide between them. | Opus | open | — |
| S-17 | MAJOR | SPEC | base | spec.md, Non-goals, third bullet ("ADR 0007 decision 5 and ADR 0017 decision 6 ... explicitly names both departures") | The list of departures from accepted ADRs is incomplete. ADR 0020 decision 1 sends bounded and spike exploration to GLM Flash (docs/adr/0020-phase-1-research-swarm.md:94-96), which AC6 replaces with Haiku. ADR 0011 decision 2 says "explore and implement stay on GLM 5.3 Flash" (docs/adr/0011-stage-2-reviews-through-opencode-go.md:102-104). Both ADRs are accepted. A pull request that follows the spec would tell the maintainer about two departures and leave out these two, although the maintainer's merge is what accepts them. | Opus | open | — |
| S-18 | MINOR | SPEC | base | spec.md, AC3 and AC13 | The spec does not say what the runner advises when the second attempt's Codex call fails. AC13 covers only the Sonnet call. The shared message would still say "rerun the verb or add --stage2-off <REASON>" (scripts/stage2.py:7570-7573). `--stage2-off` would then start only Sonnet, whose work had just failed its post-run check. The builder must decide whether that advice stays, and what docs/WORKFLOW.md:1117-1119 gives as the next step after a failed model process. | Opus | open | — |
| S-19 | MINOR | SPEC | base | spec.md, Definition of Done, second bullet (living spec `plans/specs/implementation-verification/spec.md`) | Only criterion 4 of the living spec is named to move with the code. Its criterion 1 also describes the displaced route: "A first Flash attempt that creates findings.md passes" (plans/specs/implementation-verification/spec.md:28). After this change no Flash attempt exists in implement, so criterion 1 would describe a case that cannot occur and contradict the updated criterion 4. AC11 cannot go red on it, because only criterion 4 is named. | Opus | open | — |
