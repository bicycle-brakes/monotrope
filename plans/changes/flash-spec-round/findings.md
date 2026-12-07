---
title: "Findings — flash-spec-round"
category: findings
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — flash-spec-round

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1479 files, 6985 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1483 files, 6923 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:a3f9380bcb152916a97bfc10084034c035f306df1ad15c8eb5e08bd642f4bef3

Spec review commit: 36346d729079a73398e3daf506e091c73cc94406

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC 1, 7, 8, 9 | It is unclear whether the Flash round runs once per change or on every spec-review call before the first Opus review. Reading A: once a Flash record (rows or a recorded skip) exists, the next call goes straight to Opus. A skip caused by a short outage then leaves the change without any Flash round. Reading B: every call that would start the first Opus review runs a fresh five-pass round, after triage and redraft as well. As long as any pass raises a row, which the role-free pass makes likely, Opus never starts. "Eligible" in AC 1 is not defined: it could mean "no qualifying round yet" or something else, for example a change that is already mid-review when this merges. The spec also does not rule whether a clean or skipped Flash round lets Opus start in the same call or only on the next one. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md AC 10 (substitute reviewer) | The fallback is chosen only after the Opus call has failed twice (scripts/stage2.py:5197). By then the Flash round has already run. Reading A: no new Flash round starts between the Opus failure and the fallback call. That is always true, so this half can never go red. Reading B: no Flash round runs on a call that ends in a fallback, or on the Opus re-check after a fallback block. That needs the route known in advance or a re-check rule the spec does not state. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md AC 2 vs AC 4 | Reading A: the code fixes exactly the four named roles. Central configuration changes only their wording and the model, and a configuration naming a different set is refused. Reading B: the four roles are only the shipped default, and the configuration may add, remove or rename roles. Then any such change refutes AC 2 by design. The spec also does not say what a role is in the configuration (a name, a prompt text, a file under prompts/). Nor does it say whether editing a prompt file counts as the "code edit" that AC 4 rules out. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md AC 2, AC 4; decisions.md Q-6 vs Q-9 | Q-6 says one declared selection, the review loop's Flash swarm, with "no second list". Q-9 says one specified model, declared centrally in "the model registry". Reading A: a new single-model entry, for example in the spec_review block of model-endpoints.yaml. Changing the review loop's swarm then leaves the Flash round unchanged. Reading B: the model is taken from the review loop's declared Flash swarm, so changing the swarm also changes the spec round. The spec names neither the configuration location nor the model set at merge (Q-9 names DeepSeek v4.1 Flash). | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md AC 2, 3, 5 | The spec says each pass gets the entire spec, but not what else it gets. Missing: whether it also gets decisions.md, research.md, the ADRs in adr_files and the neighbour specs, or read-only tools as the Opus review has. The contradiction role checks against "an earlier decision, an ADR or itself" (Q-9), and Q-8 adds the neighbour specs. It cannot do that from the spec body alone. Also missing: whether a role pass gets prompts/02a-spec-review.md plus a role text, or the role text alone. What instructions the fifth, role-free pass gets is unsaid: the unchanged 02a prompt, or only the spec and the answer format. Also unsaid: whether "entire spec" means the fingerprinted body or the file including its front matter. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md AC 7, 8 | The spec does not say how a Flash row gets triaged or how the runner reads that. The triage verb takes only loop ids such as L1-1 and writes the loop record, not findings.md (scripts/stage2.py:12749). Not named: which Status values count as triaged (taken, rejected, a [DETAIL] answer), who writes them, and whether an [AMBIGUITY] Flash row must go to the maintainer before Opus starts. AC 8 also lacks a test for "redrafted": for example, a body fingerprint stored with the Flash record that differs from the current body, or a draft commit after the record. Without these, neither AC 7 nor AC 8 has a state the runner can check to refute it. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md AC 9, 13 | AC 9 only covers the case where "the configured model is unreachable". The spec does not say how that is established: a prepare-loop availability receipt as in Q-2, a probe, or a failed call. It also does not cover failures that are not "unreachable" and come after earlier passes succeeded: a pass times out, a pass's answer is neither readable six-cell rows nor exactly "No finding.", or a leak-check BLOCK stops a pass (AC 13). It does not say whether to retry as Opus does, record a partial round, skip with a reason, or refuse the verb. Also unnamed: the time limit for each pass, and whether the five passes run one after another or in parallel. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md AC 6 | Five passes answering independently will each number their rows from the same start, so row ids will collide within one Flash record. Triage and a "[DETAIL] <row id>:" answer name a row by id alone. The spec does not say how ids stay unique across passes. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md AC 1, 7 | The spec does not say what spec-review returns when it stops after a Flash round that produced rows. Nor does it say what it returns when it refuses the Opus review because Flash rows are untriaged or a taken row is unrepaired. Exit code and standard output are open: a refusal (exit 2), success (exit 0), or a "next:" line like the review loop prints. The orchestrator and night runs branch on this, so whoever builds it would have to make it up. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md AC 10 (stage 2 off) | spec-review refuses --stage2-off on every call (scripts/stage2.py:16807; decisions.md Q-3 "Today"), and the spec does not change that. No input exists where stage 2 is off and spec-review runs, so this half of AC 10 cannot go red. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 6929 commits, 12 rules.
