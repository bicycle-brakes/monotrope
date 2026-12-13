---
title: "Plan — handoff-gate-legacy"
category: plan
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-in27
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, research]
---

# Plan — handoff-gate-legacy

```text
For you:     New feature and architectural changes need research swarm evidence or a visible exception.
Done when:   The gate tests the date, evidence and exception, and the instructions state the rule.
Appetite:    3 hours for phase 4, including repairs; then stop.
Not now:     Retroactive exceptions or changes to the research swarm.
Pre-mortem:  suppose it failed: most likely because an old change is charged with the new duty.
Starts unless you say stop.
```

## Implementation

The adoption date is a proposal awaiting the maintainer's decision in `spec.md`; do not treat the proposed date as approved. This is a decision pull request because `decisions/adoption.yaml` is human-decided; the maintainer merges it.

1. In `scripts/check_research_handoff.py`, read the change class and date and the adoption day using existing repository conventions; enforce the prospective duty for features and architectural changes, including missing research and incomplete-only evidence, and retain legacy reporting for older changes and the existing behavior for bounded and spike changes. Read `research_swarm_exception` from the existing question-record parser, require a non-empty reason and a maintainer-answered record, identify it in the result, and never let it bypass validation of existing complete runs or malformed evidence. Fail closed when required inputs are unreadable or ambiguous; update the module's rule description.
2. In `tests/test_research_handoff.py`, add the criterion-ledger cases for live and archived changes, date boundaries and each class; update the existing legacy fixture to state its class and date. In `tests/test_stage2_research_deep_review.py`, update the existing legacy fixture if the new required metadata affects it.
3. In `docs/WORKFLOW.md`, explain the prospective duty and exception. After the accepted implementation attempt, the **orchestrator** edits the held `prompts/01a-interview.md` to describe the exception record and adds the maintainer-approved merge day under `research-handoff` in the held `decisions/adoption.yaml`; the actual merge day must match that entry. No implementation attempt edits those held paths.

Do not touch `docs/adr/`, `decisions/gates.yaml`, the seven earlier changes or the swarm runner. The existing kit manifest already includes the gate; leave it unchanged unless verification demonstrates otherwise.

Explore fallback: Stage 1 via `claude-code-plan`, Haiku 5.5, route `haiku`; `research.md` records a clean leak check but does not state why Stage 2 was off.

## Criterion ledger

- 1: not yet written tests/test_research_handoff.py::test_new_feature_and_architectural_need_complete_run_or_exception — a qualifying change without evidence passes.
- 2: not yet written tests/test_research_handoff.py::test_exception_names_change_and_record — the pass omits the change or question.
- 3: not yet written tests/test_research_handoff.py::test_exception_requires_maintainer_answer_and_reason — an agent answer, open record or empty reason passes.
- 4: not yet written tests/test_research_handoff.py::test_older_changes_remain_legacy — an older change fails for missing evidence.
- 5: not yet written tests/test_research_handoff.py::test_bounded_and_spike_do_not_owe_swarm — a bounded or spike change is charged.
- 6: not yet written tests/test_research_handoff.py::test_unreadable_duty_inputs_do_not_pass — ambiguous required metadata or evidence passes.
- 7: not yet written tests/test_research_handoff.py::test_exception_does_not_hide_complete_run_obligations — an unanswered item or invalid basis passes.
- 8: not a test — phase-6 review compares `docs/WORKFLOW.md` and `prompts/01a-interview.md` with the adopted rule and exception.

## Verification

```sh
python3 -m pytest -q tests/test_research_handoff.py tests/test_stage2_research_deep_review.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job with `python3 scripts/jobs.py list` and record its exit on the final head.

## Time used

2026-12-13 08:56:34–09:00:00 UTC, 207 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
