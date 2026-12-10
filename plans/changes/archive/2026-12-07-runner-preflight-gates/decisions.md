---
title: "Decisions — runner-preflight-gates"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-23
created: 2026-11-23
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.3
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner-preflight]
---

# runner-preflight-gates — Decisions

Class: bounded (bead coding-harness-yv9i.3).

## Q-1 · Build this layer now, as its own bounded change

asked: 2026-11-23
answer: 'A — two small bounded P1 beads beside coding-harness-7ftj (maintainer, 2026-11-23, dialog in session c820a13d); this one: before the first model call of draft, implement and repair the runner runs the fast document gates on the starting tree and refuses with the gate's fix command, spending no call.'
answered_by: maintainer
status: answered
context: |
  Topic: preventing the failure of 2026-11-23, when an orchestrator hand edit of plans/changes/isolated-attempts/decisions.md left updated: stale and a draft spent three model attempts on a starting tree no draft may change.
  Intention: the fault should not depend on the orchestrator's care.
  Today: the runner runs the document gates only after a model attempt; a red starting tree fails every attempt.
  Repository change: a preflight step in scripts/stage2.py before the first model call; tests with a fake model that records calls.
  Architecture change: none.

In the context of a stale document date that cost three model attempts, facing a choice between two bounded layers, one note in bead coding-harness-7ftj, or the hook layer alone, we decided on two bounded P1 changes, of which this is one, to achieve a fix that holds for every harness and saves model calls, accepting two small changes instead of one larger feature — 2026-11-23

## Provisional agent decisions on the spec review (2026-11-23, night run 2026-11-23-a)

Decided by the orchestrator by its recommendation, marked provisional; the plan card lists them for the maintainer.

- [DETAIL] **S-1 (provisional agent decision):** Reading B — the preflight refuses only for a blocking document gate whose failing file the attempt may not change (decisions.md, research.md, files outside the change folder, as the runner's draft_keep/held rules define); a gate the attempt can fix does not refuse.
- [DETAIL] **S-2 (provisional agent decision):** drop 'non-admitted' from the criterion; the selection is every gate with subsets [docs] that ci_gates.declared_cheap admits, and the criterion is refuted by a gate in that set that does not run.

- [DETAIL] **R-1 (provisional agent decision, night run 2026-11-23-a):** Reading B, as S-1 decided: the preflight refuses only for a red blocking document gate whose failing file the verb may not write (decisions.md, research.md and paths outside the change folder under the runner's keep/held rules); a fault the verb or the runner's own `prepare_derived` fixes (this change's findings.md, plans/INDEX.md) does not refuse. AC 2 and its refutation are rewritten to that reading; the spec's [DECISION] block is removed.

## Q-2 · Provisional decisions S-1, S-2 and R-1 confirmed

asked: 2026-11-30
answer: "Confirmed — the maintainer confirmed S-1, S-2 and R-1 (reading B) above on 2026-11-30 in the Claude Code session (\"ja, bestätigt, vierte Runde frei\"): the preflight refuses only for a red blocking document gate whose failing file the verb may not write; S-2's gate selection stands. The spec's [DECISION] block on the blocking scope is removed and AC 2 is no longer provisional (round-3 row T-1)."
answered_by: maintainer
status: answered
context: |
  Topic: the blocking scope of the runner's preflight document gates (S-1, R-1, T-1) and the gate selection (S-2).
  Intention: the preflight stops only a start no attempt can repair, and saves the model calls.
  Today: the spec keeps the [DECISION] block open and calls AC 2 provisional; implement refuses on the open rows.
  Repository change: plans/changes/runner-preflight-gates/spec.md AC 2 and the Open decisions section in the final draft.
  Architecture change: none.

In the context of a preflight that may refuse a start, facing provisional decisions the drafter would not treat as answers, we decided that the maintainer confirms reading B and the selection, to achieve a settled AC 2, accepting that a red gate inside the verb's scope does not stop the start — 2026-11-30

## Q-3 · Ambiguity R-2 and T-3 (when the preflight runs)

asked: 2026-11-30
answer: "Once per verb invocation, at entry, before the runner writes anything; the fallback routes within the invocation (implement's Flash repair and Sonnet fallback, repair's Codex retry) do not check again, since the runner restores the baseline between attempts; a hand-only repair that makes no model call skips the preflight. The maintainer chose the orchestrator's recommendation on 2026-11-30 in the Claude Code session."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review rows R-2 and T-3 of runner-preflight-gates.
  Intention: one cheap check before the first model call of an invocation.
  Today: the spec leaves the check boundary unresolved.
  Repository change: plans/changes/runner-preflight-gates/spec.md AC 1, AC 2 and AC 5 in the final draft; scripts/stage2.py verb entry.
  Architecture change: none.

In the context of verbs that try several routes, facing a choice between one check at entry and one per attempt, we decided on one check per invocation at entry, to achieve the saving at the lowest cost, accepting that a fallback route starts without a new check — 2026-11-30

## Q-4 · Fourth spec-review round

asked: 2026-11-30
answer: "authorized — the maintainer answered on 2026-11-30 in the Claude Code session (\"ja, bestätigt, vierte Runde frei\"): one fourth spec-review round of the final draft that writes Q-2 and Q-3 into the criteria."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left ambiguities that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-30

## Orchestrator [DETAIL] decisions on spec review round 3 (2026-11-30, night run)

- [DETAIL] **T-2:** a verb's writable scope is the runner's own rule for that verb (draft: `draft_keep`; implement: its `allowed` set; repair: the repair scope of the taken rows); R-1's list (decisions.md, research.md, paths outside the change folder) names the implement and repair case. A stale research.md therefore does not stop a draft, and stops implement and repair.
- [DETAIL] **T-4:** a red blocking gate inside the verb's scope does not refuse; the runner starts the model call and prints the red gates and their failing files on standard error and in the attempt's prompt, so the attempt can fix them.
- [DETAIL] **T-5:** an empty runnable gate selection refuses, as the existing hand-off check does ("no locally runnable document gates were selected"); AC 4's refutation names it.

## Orchestrator [DETAIL] decisions on spec review round 4 (2026-11-30, night run)

The maintainer asked on 2026-11-30 (~23:05 CET, chat) for no further questions until the night run ends (2026-12-01 14:00); the orchestrator settles round 4 by its recommendations, each within the maintainer's answers Q-2 and Q-3. The pull request lists them for the maintainer.

- [DETAIL] **U-1:** for implement and repair the change's own decisions.md and research.md are outside the writable scope, as Q-2 (reading B, R-1) states; the Terms entry for repair reads "the frozen scope of its taken, runner-eligible rows, without the change's decisions.md and research.md". A stale research.md stops a model-backed repair before its call.
- [DETAIL] **U-2:** implement's writable scope for the entry check is not its `allowed` set: it is every path except the change's decisions.md and research.md and held documents outside the change folder (R-1's list), plus the derived files `prepare_derived` refreshes. A stale plan.md does not stop implement.
- [DETAIL] **U-3:** the entry check runs every selected gate to the end and does not stop at the first blocking red, so it sees every fault before it classifies; it does not use `run_gates`' early return.
- [DETAIL] **U-4:** the failing files of a red gate are read from the gate's own output; a red gate whose failing files cannot be read from it counts as fixable (the call starts and the red gate is reported on standard error), so the entry check never refuses on a guess. AC 2's refutations use gates that name their files.
- [DETAIL] **U-5:** AC 9 requires only that the new entry check does not run for a hand-only repair; the existing hand-off check (`hand_step_gate_problems`) stays as it is, and AC 9's refutation is reworded to "the entry check runs for a hand-only repair".
- [DETAIL] **U-6:** AC 1's retry refutation is reworded to the entry check alone: it prints one `preflight:` line per invocation, and a second such line within one invocation refutes AC 1; the post-attempt checks are unchanged.
- [DETAIL] **U-7:** the draft-only ADR-answer tolerance stays draft-only; for implement and repair a missing `decisions/answers/<change>/adr.yaml` is a red gate on a file no verb may write, so the invocation refuses before any call.
