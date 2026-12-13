---
title: "Plan — spec-review-further-rounds"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, spec-review]
---

# Plan — spec-review-further-rounds

```text
For you:     Each additional spec-review round can run after your authorization for that round.
Done when:   Admission and refusal tests pass and the instructions match the rule.
Appetite:    4 hours for implementation and repairs; stop at the limit.
Not now:     Changes to review models, review currency or the meaning of a round.
Pre-mortem:  suppose it failed: most likely because a record releases a different round.
Starts unless you say stop.
```

## Steps

1. Change `scripts/stage2.py`: extend the shared round admission using the existing maintainer-answer reader; retain the fourth-round form, match each numbered record from round four to the whole case-insensitive title and exact next canonical decimal round number, preserve fallback re-check and fingerprint rules, and update the verb and implement admission remedies with the required next heading (both forms for round four) and re-slicing. Match grants ignoring answer case and leading quotation marks; a note quoting the rule, a declined answer or a non-maintainer record does not authorize a round. For open ambiguities retain the ambiguity-settlement remedy; when a next-round grant exists, stale, blocker and detail-answer remedies direct the released review and report completed rounds without a cap.
2. Change `tests/test_stage2.py`: update the existing fourth-round and doctrine tests and add the cases in the ledger, including a later round beyond five, missing and out-of-order grants, repeated use, invalid records, re-checks and review currency.
3. Change `docs/WORKFLOW.md` phase table, verb list, spec-review section including ambiguity settlement, and draft chain to describe the fourth and numbered further records and re-slicing as an alternative. After the accepted implementation attempt, the orchestrator changes held paths `prompts/02-spec.md`, `prompts/02a-spec-review.md` and `AGENTS.md` to agree; the attempt does not edit those paths.
4. Run `python3 -m pytest tests/test_stage2.py` and `python3 scripts/jobs.py start -- make verify`; wait for and record the verification result before phase 6.

Phase 1 used Stage 1 through `claude-code-plan`, model `claude-haiku-5-5`; research records the route but does not state why Stage 2 was off.

## Criterion ledger

- 1: tests/test_stage2.py::test_first_three_spec_rounds_need_no_further_authorization — an ordinary early round is refused for a missing record.
- 2: tests/test_stage2.py::test_existing_fourth_round_grant_remains_valid — the original grant fails or releases a later round.
- 3: tests/test_stage2.py::test_numbered_further_round_grants — a matching fifth or later grant is refused.
- 4: tests/test_stage2.py::test_further_round_grant_only_releases_named_round — an early or already used grant admits the wrong round.
- 5: tests/test_stage2.py::test_further_round_refusal_names_required_record — invalid or missing grants pass or the required heading is wrong.
- 6: tests/test_stage2.py::test_fallback_recheck_needs_no_additional_round_grant — a re-check consumes another round or requires a new grant.
- 7: tests/test_stage2.py::test_further_round_preserves_review_currency — fingerprint or detail-answer admission differs for a further round.
- 8: tests/test_stage2.py::test_doctrine_repeats_review_after_edit — a named instruction omits the per-round rule or keeps a fixed upper limit.
- 9: tests/test_stage2.py::test_numbered_round_heading_matches_whole_canonical_number — a prefix, leading zero or suffix qualifies, or case changes fail.
- 10: tests/test_stage2.py::test_implement_refusals_name_next_round_remedy — stale, blocker or ambiguity refusals omit an available route, a round-four heading, or the next round; an existing grant still prompts for a record or reports a fixed cap.
- 11: tests/test_stage2.py::test_doctrine_repeats_review_after_edit — the documented numbered heading differs from the accepted heading.
- 12: tests/test_stage2.py::test_doctrine_repeats_review_after_edit — workflow or spec prompt omits re-slicing as an alternative.
- 13: tests/test_stage2.py::test_ambiguity_refusal_retains_settlement — an ambiguity remedy omits the settlement record.
- 14: tests/test_stage2.py::test_granted_next_round_remedies — an existing grant is ignored or the remedy reports a fixed cap or wrong round count.

## Do not touch

Leave historical handovers, other changes, ADRs, model routing and the phase-4b review loop alone.

## Time used

2026-12-08 23:24:41–23:30:47 UTC, 366 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 00:07:50–00:13:59 UTC, 369 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 00:54:54–00:57:09 UTC, 135 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 01:56:43–02:47:38 UTC, 3055 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 02:48:06–03:18:06 UTC, 1800 s — implement · attempt 2 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 10:43:59–11:13:55 UTC, 1796 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 11:36:36–13:37:55 UTC, 7278 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
