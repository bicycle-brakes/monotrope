---
title: "Findings — implement-stop-report"
category: findings
status: draft
implementation_status: none
date: 2026-12-09
created: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — implement-stop-report

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1506 files, 7245 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/implement-stop-report/plan.md` +56 -0
> - `plans/changes/implement-stop-report/spec.md` +75 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-12-09: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1509 files, 7245 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-12-09: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1509 files, 7251 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-09

Spec fingerprint: sha256:3a6387672cdbe9383bc8039ff2d44549337b72be253e26630d58d35d076e521e

Spec review commit: 32143e7c7a97a88a63cdac2f58e8171d59117d04

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | MAJOR | SPEC | base | spec.md, Terms ("Complete stop report"), AC 3, AC 4, AC 7; `prompts/04-implement.md:41-50`, `:110-112` | [AMBIGUITY] The term does not say where a label counts or where a field's content ends. Reading A: a label counts only at the start of a line, spelled as the prompt prints it (`expected:`). Each field runs to the next label, and `proposal:` runs to the end of the answer. Reading B: a label counts wherever it appears, in any case or Markdown form (`**Expected:**`, `- found:`), and a field ends at a blank line. An answer written `**Expected:** … **Proposal:** …` ends the run as stopped under B and goes to the Codex retry under A (AC 4 against AC 7). Prose such as "the test expected: 3, found: 2 …" can pass B's ordered-label test without being a report. The prompt also requires a session that ends at the four-line stop to end with a `Resume: when I start, I will …` line. Under A that line, and any closing summary, is `proposal:` content that AC 3 quotes; under B it is not. | Opus | in spec | — |
| S-2 | MAJOR | SPEC | base | spec.md, AC 1, AC 2, AC 9; `scripts/stage2.py:13891-13942`, `:14121-14182`, `:14515-14516` | [AMBIGUITY] The spec does not say whether evidence is kept only for completed no-work attempts or for every implement attempt, as repair's `retain_answer` does. Reading A: only an attempt the runner judged to have no work saves its answer. That verdict exists only after verification (`attempt_has_work` runs after `verify_attempt`). So a failed call's partial output, an attempt with work, and an attempt ended earlier by a refusal keep nothing, and a successful run prints no location. Reading B: every attempt saves its answer before any check, as repair does. A failed call's partial output is kept, the success path prints the location, and an evidence failure on an attempt with work fails the run under AC 9 where reading A would have committed it. Under reading A, AC 9's refutation "accepts work" can never happen, because no attempt with work ever saves evidence. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | base | spec.md, AC 3; decisions.md Q-1; `scripts/stage2.py:620`, `:8840-8868` | [AMBIGUITY] AC 3 asks for "the report's four fields with their content", while the maintainer's answer in decisions.md and the bead quote only "its first lines". Reading A: every line of every field is quoted, and `quote_block`'s existing 500-character line cut counts as "altered beyond protection". A long `proposal:` then lands in findings.md whole; the structural-choice block asks for a choice, its reason, the two strongest alternatives and the number omitted. Reading B: only the first lines are quoted, through the existing quote path, and a long line is cut there. A test that quotes a field longer than its first line, or longer than 500 characters, is red under A and green under B. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC 1, AC 4, AC 7, AC 8; `scripts/stage2.py:14189-14192`; `docs/WORKFLOW.md:1191-1193` | "Leaves no model work" has two readings for an attempt whose work could not be measured, which the runner and WORKFLOW.md both record as `no work done`. Reading A: the phrase means that verdict. An unmeasured attempt with a complete stop report then saves its answer and ends the run as stopped. Reading B: the phrase means a measured absence of work only. The same attempt then keeps no evidence under AC 1 and goes to the retry or the closing failure. AC 7 and AC 8 cover neither case, so a test cannot refute either reading. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, AC 3, AC 4; `scripts/stage2.py:8822-8825`, `:14197-14199` | AC 4's refutation "it reports ordinary failure" does not say where the report is read. Reading A: only on the caller's side, meaning the exit code and the standard-error line. The attempt's findings block then keeps the header "Attempt n (route) failed its post-run checks." and the `no work done` line beside the quoted report. Reading B: the findings record must call the attempt stopped as well, so that same block refutes AC 4. Under either reading the implementer has to choose the header and whether the `no work done` line stays. | Opus | in spec | — |
| S-6 | MINOR | SPEC | base | spec.md, AC 4, AC 5; `scripts/stage2.py:14154-14160`, `:14169-14188`, `:14376-14386` | The spec does not say which outcome wins when an attempt that would end as stopped also hits one of the runner's existing terminal conditions. One is a credential found after verification: today that is a refusal (exit 2), and the work verdict is never measured. The other is a `make verify` that could not be started: today that is a failure (exit 1), and the work verdict is still measured. The implementer has to choose the exit code, and whether the answer is saved and the report quoted before such a stop. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, AC 5; decisions.md Q-1; `scripts/stage2.py:14028`, `:14519-14529`, `:7926-7931` | No criterion says what a stopped run leaves in the worktree, though the maintainer's accepted downside is that a stopped run is started again by hand. Today there are three different paths. A failed call restores the baseline except findings.md. A rejected attempt that is followed by a retry gets its inputs back. A rejected last attempt is not restored. A stopped first attempt fits none of these. `refuse_preexisting` refuses the next `implement` on any change left outside findings.md other than the runner's derived leftovers. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md, AC 4; `scripts/stage2.py:296-297`, `:16920-16936` | The spec does not fix the stopped exit code's value. AC 4 excludes only success, failure and refusal (0, 1 and 2), so 3 passes. Yet 3 is already the runner's `CLEAN_CODE` ("the loop is finished") and the gates' "not measured" code, so a caller that reads exit 3 the same way across verbs would read a stop as a finished loop. The implementer also has to choose the standard-error prefix that replaces `failed:`. | Opus | in spec | — |
| S-9 | MINOR | SPEC | base | spec.md, AC 2; `scripts/stage2.py:8857-8860`, `:14304-14311`, `:14515-14516` | AC 2's refutation turns on "usable", which the spec does not define, and names no output stream and no moment. Findings carry the neutral locator `<git-dir>/stage2/attempts/...`. Repair prints the absolute path on success and puts it inside the `failed:` message otherwise. Printing only the neutral form meets one reading of "usable" and refutes the other. The spec also does not say whether the location must reach standard output or standard error, or when attempt 1's location is printed if a later attempt ends the run. So no fixed test can refute the criterion. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md, Definition of Done; `docs/WORKFLOW.md:1169-1172`, `:1191-1195` | The Definition of Done lists spec, plan, runner and tests as what changes together, and does not say whether `docs/WORKFLOW.md` changes. That file is not a maintainer-held path. It states that an attempt without work is rejected through the retry path, and that the run exits 1 when every attempt is rejected. After this change both statements are incomplete, and the stopped exit code is not documented in the workflow document. The implementer has to decide whether that file is part of the pull request. | Opus | in spec | — |

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1509 files, 7278 commits, 12 rules.
