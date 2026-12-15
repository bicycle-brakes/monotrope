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
provenance: human-written
tags: [research]
---

# routes without codex — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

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
