---
title: "Research — routes-without-codex"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-363r.7
class: bounded
neighbours: [plans/changes/archive/2026-11-06-codex-drafts/spec.md, plans/changes/archive/2026-11-06-codex-repairs/spec.md, plans/changes/archive/2026-09-30-stage-2-codex-glm/spec.md, plans/changes/archive/2026-12-08-model-registry-core/spec.md, plans/changes/archive/2026-12-13-model-registry-admission/spec.md, plans/changes/archive/2026-12-13-review-scoped-recheck/spec.md]
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# routes without codex — Research

## Topic (bead coding-harness-363r.7)

> Class: feature with an ADR amendment (it changes the phase routing that ADR 0007, ADR 0016 and ADR 0017 state: Codex drafts, repairs and reviews phase 6). The full workflow applies.
>
> Why: the maintainer's ChatGPT subscription, the only admitted way to Codex (endpoint `openai-codex`, model gpt-6.1-terra), has ended (maintainer, 2026-12-15, in conversation: "mein codex abo ist abgelaufen"). The Z.ai subscription behind the GLM route ended on 2026-12-08. Read on origin/main 28bcc4735 (2026-12-15): the runner (scripts/stage2.py) names its routes in code, not from model-registry.yaml:
> - `draft` tries Codex, Codex, then GLM (routes list near line 16819) - no route of the three can run today, although model-registry.yaml already declares Sonnet 5.5 as the last draft route;
> - `repair` tries Codex, Codex, then Sonnet 5.5 (near line 17277); only `--stage2-off` reaches Sonnet directly;
> - `implement` starts with Sonnet 5.5 and falls back to a fresh Codex session after a failed post-run check (near line 15990);
> - `review` (phase 6) starts only Codex (`review`, `_review_verdict`, the loop-marks call and the language retry all call `run_codex`).
> Observed: the phase-6 re-check of kit-probe-truncated-report failed on 2026-12-15 14:01 UTC after 24 minutes with "codex call failed: exit 1" (job 20261215T133718Z-bc11c8); the same review had passed at 07:48 UTC. The cause was not readable from the log.
>
> What the maintainer decided on 2026-12-15 (in conversation, this session):
> 1. Sonnet 5.5 implements (unchanged first route).
> 2. Phase 6 goes to Opus 5.5.
> 3. Drafting and repairing go to Sonnet 5.5.
> 4. The review loop (phase 4b) runs with muse-ember-1.1-free and deepseek-v4.1-flash; the Ember seat is bead coding-harness-gvgw and is not part of this bead. deepseek-v4.1-flash is already the fixed first lens seat (`review_loop.seat1_model`).
> 5. A later switch - deepseek-v4.1-flash implements through a writing Pi route and kimi-k3.1-pro takes its lens seat - happens only when the Claude budget actually runs out in a night run; a spike prepares it and is not part of this bead.
>
> What: `draft`, `repair`, the `implement` fallback and `review` (first review, re-check, loop marks, language retry) run without Codex and without GLM: drafting and repairing on Sonnet 5.5, phase 6 on Opus 5.5 in a fresh read-only session (a reviewer's own session still never repairs). model-registry.yaml (human-decided, so a decision pull request), model-endpoints.yaml remarks, AGENTS.md, docs/WORKFLOW.md and the ADR amendment say the same as the code; the test that holds registry and runner constants equal stays green.
>
> Open for the interview (not decided): whether the Codex route is removed or kept as a declared, switched-off route for a later subscription; what the second attempt of each verb is now that both attempts are Claude; Opus effort and time limit for phase 6; how a phase-6 re-check keeps its "fresh session" property and the recorded thread of the first review without Codex thread ids; whether a short reachability probe runs before the full `make verify` of a review (the failed run spent 24 minutes before the reviewer was called).
>
> Related: coding-harness-psfl (routes read from the registry, parked 2026-12-09) would make this a declaration change but is too large to wait for; coding-harness-duue (an alternative phase-6 reviewer through Pi) and coding-harness-mwzv.5 (Opus as a second phase-6 reader) stay open as they are; coding-harness-m98e (name a Codex capacity failure and retry) loses its subject while no Codex route runs.

Stage-2 call, 2026-12-15: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1728 files, 8253 commits, 12 rules.

## Runner exploration — 2026-12-15

## Research: routes-without-codex (explorer report, 2026-12-15)

I am the phase-1 explorer. My tools are read-only, so I did not run `prepare-explore` or `explore`. Those steps belong to the orchestrating session. This report is prose for `research.md`. It records what is in the repository and marks what I did not read.

### What exists today

**The change folder.** `plans/changes/routes-without-codex/` holds `research.md` (topic and bead text, empty of findings) and `decisions.md`. The index (`plans/INDEX.md`, the row for `changes/routes-without-codex/research.md`) lists the change as draft with bead coding-harness-363r.7. Two maintainer answers are recorded in `decisions.md`:
- **Q-1 (answered 2026-12-15):** the change runs as `bounded`, not `feature`. The ADR wording follows in a separate decision pull request (bead coding-harness-363r.8).
- **Q-2 (answered 2026-12-15):** Sonnet 5.5 implements, drafts and repairs. Opus 5.5 takes phase 6. The review loop (phase 4b) keeps OpenCode Go seats (Ember, DeepSeek). Out of scope: bead coding-harness-gvgw (Ember seat) and the writing-Pi spike for deepseek-v4.1-flash.

**Runner routes in `scripts/stage2.py`.** I confirmed the route lists by reading the code:
- `draft` (symbol: the draft verb, route list near the start of its loop) tries `CODEX`, then `codex-repair`, then `GLM`. `GLM` is the Z.ai route, which ended 2026-12-08.
- `implement` (route list in the implement verb) starts with `SONNET` (`sonnet`) and falls back to `CODEX` after a failed post-run check.
- `repair` (route list in the repair verb, when `stage2_off` is None) tries `CODEX`, then `codex-repair`, then `SONNET` (`stage-1`) after two failed Codex post-run checks. With `--stage2-off` it uses `SONNET` only.
- `review` (phase 6) calls `run_codex` in four places: the first review, the re-check, the loop-marks call and the language-retry call. The verdict line writes `Reviewer session: codex <thread>`.
- The constants are `CODEX = ("openai-codex", "gpt-6.1-terra", None)` and `CODEX_EFFORTS` (per verb), defined near the start of `stage2.py`. `run_codex` is defined around the `run_codex(` definition and reads its effort from `CODEX_EFFORTS[verb]`.
- A bare-`codex` ask rule is defined as `CODEX_ASK_RULE` with a checker `codex_rule_problems`. Other Codex references in `stage2.py` are the session-line regex `SESSION_LINE` and the producer map near the header-producer check.

**Registry.** `model-registry.yaml` (human-decided; a change is a decision pull request) declares the same routes:
- `steps.draft` lists Codex, Codex, then `claude-sonnet-5-5` (medium) when two Codex attempts failed. The registry header says the Sonnet fallback replaced GLM on 2026-12-08.
- `steps.implement` lists Sonnet first, then Codex.
- `steps.repair` lists Codex, Codex, then Sonnet.
- `steps.review` lists only `openai-codex` `gpt-6.1-terra` (high). Phase 6 has no other route.
- `stage1` has Sonnet for `implement` and `repair` and Haiku for `explore`, with no foreign model.
- `steps.spec_review` and the research roles (`topic_author`, `finder_merge`, `judge`) run on Claude. They are outside this change.

**Endpoints.** `model-endpoints.yaml` declares `openai-codex` (around line 161). Its remarks mention the ChatGPT subscription from 2026-09-30 (around line 870).

**Documentation.** `docs/WORKFLOW.md` mentions Codex 72 times. `AGENTS.md` mentions it 2 times. Both are in scope for the change per its bead text.

**Tests.** `tests/test_model_registry_admission.py` holds the registry reader tests. It compares registry values to the files and includes an assertion that `registry.failure_patterns("openai-codex") == []`. `tests/test_stage2.py` and roughly 30 other test files also mention Codex or the registry.

### What is unclear

1. **The test the bead calls "the test that holds registry and runner constants equal."** I did not find a test that imports `CODEX`, `CODEX_EFFORTS` or `SONNET` from `stage2` and compares them to the registry. The nearest candidate is `tests/test_model_registry_admission.py` (its comparison block around the agent-frontmatter test). I did not read it in full. The exact test name is not confirmed.
2. **The class declaration.** `research.md` declares `class: bounded` in its header. The quoted bead text inside the topic still says "Class: feature with an ADR amendment". `decisions.md` Q-1 changes the class to `bounded`. The runner refuses when declarations disagree, so the bead text should not be read as the class declaration. The stored class is `bounded` (per Q-1).
3. **The `neighbours:` header.** It lists six archived or living specs. I did not open them, so I cannot say whether the paths exist.
4. **The reason the phase-6 re-check failed.** The bead records job `20261215T133718Z-bc11c8` failing with "codex call failed: exit 1" after 24 minutes. I did not read the job log, so the cause is not known.
5. **The `review` verb's "fresh session" property.** The code uses Codex thread ids (`SESSION_LINE`, the verdict line `Reviewer session: codex ...`). How a Claude reviewer keeps a fresh read-only session is not established by anything I read.
6. **Whether `repair` and `draft` keep a second attempt.** `draft` and `repair` each contain a second route entry with a `when` reason. What the second attempt is once both are Claude is an open question in the bead.

### Files a change would have to touch (from the reads above)

- `scripts/stage2.py`: `CODEX`, `CODEX_EFFORTS`, `CODEX_ASK_RULE` and `codex_rule_problems`, the draft/implement/repair route lists, the review verb and its `run_codex` calls, `SESSION_LINE` and the producer map.
- `model-registry.yaml`: `steps.draft`, `steps.implement`, `steps.repair` and `steps.review`. This is a human-decided file, so the registry edit needs a decision pull request.
- `model-endpoints.yaml`: the `openai-codex` entry and its remarks.
- `AGENTS.md` and `docs/WORKFLOW.md`: the workflow table and the Stage-2 paragraph that names Codex.
- `tests/test_model_registry_admission.py` and the stage-2 test files listed above. The constant-equality test is among them and is not yet confirmed.
- The ADR wording of 0007, 0016 and 0017 is out of this change's files; per Q-1 it goes to bead coding-harness-363r.8.

### Not read

I did not read the full text of `docs/WORKFLOW.md`, `AGENTS.md`, `model-endpoints.yaml` or any of the test files named above. I did not open the six `neighbours:` specs or the ADR files. The job log for `20261215T133718Z-bc11c8` is not in the repository and was not read.
