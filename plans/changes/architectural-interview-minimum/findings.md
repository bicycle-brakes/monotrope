---
title: "Findings — architectural-interview-minimum"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-hg6w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — architectural-interview-minimum

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6718 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6719 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:c9cc77058614282e605f3ff8de5dccf927df7e6f27c7374bc3db2098158c4eca

Spec review commit: 726fd55df4476e0e24c1f1a4ac8df369ead9e2c1

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC6 and AC7 | AC6 and AC7 cannot both hold when the new adoption entry is missing or invalid. Reading A (AC6 wins): the whole run reports "cannot measure" (exit 3) whenever the entry is absent. Then every feature, spike, bounded change and ADR owner in a repository without the entry loses its verdict solely because of the new class rule, which AC7's refutation names. That includes every repository that takes the kit, since `decisions/adoption.yaml` stays home (ADR 0014 point 5). Reading B (AC7 wins): only architectural changes go unmeasured, and the other classes keep their verdicts. Then a run with no architectural subject succeeds with the entry missing, which AC6's refutation names. A run that holds both findings and an unmeasured architectural change needs one exit code, and the spec does not choose it. | Opus | in spec | — |
| S-2 | MINOR | SPEC | base | spec.md, AC1 | AC1's When-clause holds no answer count. As written, the gate "reports fewer than five counted answers" for every architectural change dated after the day without a changed ADR, including one with five answers, which contradicts AC2. Only the Refuted-by line ("Four counted answers pass") shows the intended condition (fewer than five counted answers → a finding). | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md, AC8 | The prospective-scope half of AC8 has no refuting case. The refutation names only "five owed only with an ADR" and "omits the architectural minimum". A text that states the five but leaves out the scope, or dates it from the gate's day 2026-10-08 rather than the separate entry, passes. The spec also does not say whether the texts must name the new day. Per Open decisions that day is fixed only at the decision pull request's preparation, so the texts and the record could disagree with nothing to show it. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md, Open decisions; Protected areas | The spec gives no key for the separate adoption entry. The adoption record maps gate ids of `decisions/gates.yaml` to days (`scripts/adoption.py` docstring; ADR 0014 consequences, "with its own id"), and the spec keeps the registration unchanged, so the key can be no gate id. The implementer has to invent a name that the human-decided record and every kit repository must then match exactly. It is also unstated which rule holds where a repository's architectural day is earlier than its `interview-minimums` day: an architectural change dated between the two is either subject to five, or exempt as stock of the gate. | Opus | in spec | — |
| S-5 | MINOR | SPEC | base | spec.md, AC4; `scripts/check_interview_minimums.py:505-516`, `:535-539` | The spec does not say what the gate reports for `--change <name>` when the architectural day exempts an architectural change dated after the gate's day: "measured, green" or the exemption line. That exemption line today names only the gate's own day, and so does the success line. The runner's spec gate reads this output, and the implementer must choose it. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6722 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6724 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:67319ec823cadf35d3a20a343833edb340b375d9b5eb39ad3409cdcdc0e4dca2

Spec review commit: 4a5bb0fd428de0f17b30177de71a5e19b5166ac3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC4, AC11; Open decisions | The spec does not say what happens to a change dated exactly on the gate's day when the architectural day is on or before it. Then the effective day is the gate's day. This is the usual case for a repository that adopts both entries on the same day. Reading A: AC1's "on or after the effective adoption day" applies as written, so an architectural change dated on the gate's day owes five. But the gate (`scripts/check_interview_minimums.py:465`, subject only when the date is later) and ADR 0014 point 5 ("a change begun on or before that day is exempt from the class minimums") treat that change as stock, exempt from every other class minimum. Reading B: only the architectural day counts the day itself. On the gate's day the existing rule still applies (subject only when the date is later), so that change is exempt and AC1 as written is false for it. AC11's refutation ("dated between an earlier architectural day and the gate day") leaves the gate's day itself undecided. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC9; `docs/how-it-works.md:248`, `:250-251` | The words "states that an ADR is required" in AC9's refutation can be read two ways. Reading A: only a text that makes the five answers depend on an ADR refutes AC9, which is how AC10's refutation words it. The class table's "it comes with its decision record (ADR)" and "an `architectural` change always has one" stay. Reading B: any statement that an architectural change requires an ADR refutes AC9. Those lines would then have to go. That changes the definition of the class and contradicts `docs/WORKFLOW.md:86`, which requires an ADR draft in the design phase of an architectural change. A documentation test written to Reading B fails on today's class table without anyone editing it. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md, AC10 | The spec does not say what the proposed AGENTS.md cell must state. It only says the cell is "exact" and must not make the five answers depend on an ADR. A cell can give architectural ≥ 3, leave out the rule that it applies only from its adoption day onward, or drop the existing feature, ADR-change, spike or bounded entries, and AC10's refutation still passes. AC9 refutes those same omissions in the other texts. "Exact" refers to no text in the spec, so phase 6 has nothing in the spec to compare the pull request body with. | Opus | in spec | — |
| S-9 | MINOR | SPEC | base | spec.md, AC6; `scripts/check_interview_minimums.py:530-539` | AC6 does not say on which runs the "not adopted" report appears. It could appear on every run in a repository without the entry, including each `make verify` and every `--change` for a feature or bounded change. Or it could appear only on runs that measure an architectural change. AC6 also does not say whether the report appears next to the findings list on exit 1 or only on the success line. The implementer has to choose, and the output in a kit repository differs depending on that choice. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6725 commits, 12 rules.
