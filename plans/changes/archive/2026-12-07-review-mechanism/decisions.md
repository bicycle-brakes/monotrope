---
title: "Decisions — review-mechanism"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-har2.1
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: antigravity, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, review-loop]
---

# review-mechanism — Decisions

Class: bounded (bead coding-harness-har2.1).

## Q-1 · Split off review mechanism reporting as a bounded change

asked: 2026-11-30
answer: "Maintainer split part (c) of coding-harness-har2 into bounded bead coding-harness-har2.1 on 2026-11-30 (~23:30 CET, AskUserQuestion): the review-loop prompt (prompts/04b-review-loop.md) and phase-6 prompt (prompts/06-review.md) ask, for every finding, for every place sharing its mechanism; one finding row = one mechanism; Where lists every place; the finding text carries a fixed line 'Mechanism: <short name>' and names the choke point where one fix closes every place, if there is one; a repair of such a row is accepted only when its red-first or guard test covers every place listed in Where; the Mechanism: line lets the orchestrator detect a returning mechanism across rounds."
answered_by: maintainer
status: answered
context: |
  Topic: review findings today report one place per row with free-text descriptions, so repairs fix one case at a time while siblings of the same mechanism survive to later rounds.
  Intention: make reviewers report the whole mechanism class once, with every affected place and choke point, and hold repairs to proving coverage across all listed places.
  Today: prompts/04b-review-loop.md and prompts/06-review.md do not ask for mechanisms or sibling places; scripts/stage2.py parses multi-path Where cells for scope, but has no Mechanism: parser and accepts a single red-first test anchor without checking multi-place coverage.
  Repository change: prompts/04b-review-loop.md, prompts/06-review.md, scripts/stage2.py (ANSWER_FORMAT, mechanism parser, multi-place repair proof check), docs/WORKFLOW.md, and tests in tests/test_stage2.py.
  Architecture change: none (bounded change inside existing review-loop and phase-6 contracts; no ADR edit).

In the context of repeated review rounds finding sibling cases of the same bug mechanism, facing a choice between deferring everything into the architectural feature coding-harness-har2 or delivering mechanism reporting now as a bounded change, we decided to split part (c) into bounded bead coding-harness-har2.1, to achieve whole-mechanism findings and multi-place repair proofs without waiting for an ADR amendment, accepting that the table stays at six cells and phase-2a spec reviews keep their existing format — 2026-11-30

## Orchestrator [DETAIL] notes for draft (2026-12-01, run 2026-12-01-a)

- [DETAIL] **Where `Mechanism:` lives:** Inside the existing Finding cell (single physical line, preserving the six-cell table format, `split_row`, `findings_reader.py`, and `Record identity` hash) as an explicit structured suffix `Mechanism: <short-name>` (and optional `Choke point: <path-or-symbol>` when one exists). No seventh column and no separate beside-the-row line.
- [DETAIL] **Scope across review call kinds:** Applies to phase 4b (`prompts/04b-review-loop.md`, paid and free rounds — free rounds omit `Choke point:` when not visible in the diff) and phase 6 (`prompts/06-review.md`). Phase 2a (`spec-review`, dimension `SPEC`) stays unchanged so `spec_review_answer_format` keeps its exactly-once invariant cleanly.
- [DETAIL] **Multi-place repair proof:** When a taken row's `Where` names multiple repository paths, the repair's `Fixed` line may name either one test anchor or a comma-separated list of `tests/<file>.py::test_<function>` anchors (one per place or parametrised); the runner verifies that red-first / guard proof passes for every named anchor and that the repair's proof covers every distinct file path listed in `Where` (e.g., via per-place anchor or explicit coverage check on the test(s) run).
- [DETAIL] **Returning-mechanism extraction:** `scripts/stage2.py` provides a pure helper to extract and normalize `Mechanism: <short-name>` from finding rows so returning mechanisms across rounds are detectable deterministically without prose guessing.

## Orchestrator [DETAIL] decisions on spec review round 1 (2026-12-01, run 2026-12-01-a)

- [DETAIL] **S-1 (how multi-place proof coverage is verified):** Reading B — during the passing proof run on the repaired tree (after red-first failed on baseline; or on the clean tree for guard tests), the runner executes the named test anchor(s) under a lightweight stdlib coverage/access hook (no external dependency, no change to `Fixed` path declarations) that records executed Python file/line hits (`sys.monitoring` / `trace`) and opened repository files (`sys.addaudithook` `"open"` event, plus `subprocess.Popen` args for shell scripts). A test that merely mentions a path as a string literal without executing or opening it fails coverage and is refused.
- [DETAIL] **S-2 (place-level vs file-level):** Place-level when a `Where` token specifies `:line` or `:start-end` / `#L<n>` on a Python file (at least one line in the cited range must execute during the proof run); file-level when no line suffix is given or for non-Python files.
- [DETAIL] **S-3 (non-Python files in `Where`):** Non-Python files (Markdown prompts, docs, YAML, shell scripts) count as exercised when opened/read by the test process (`sys.addaudithook` `"open"` resolving to that repo file) or passed to a subprocess (`subprocess.Popen` audit event).
- [DETAIL] **S-4 (`taken — not a test` rows):** Reading A — criterion 5 binds only repairs that name test anchor(s). Rows triaged `taken — not a test — <reason>` keep their existing `fixed — not a test — <reason>` path unchanged.
- [DETAIL] **S-5 (choke point in `Where`):** `repair_scope` stays strictly `Where` + change folder + `tests/`. Prompts instruct reviewers: when a choke point lives outside the listed places, include the choke-point file in `Where` too so repair scope admits it (and criterion 5 then covers it like every other listed path).
- [DETAIL] **S-6 (exact `Mechanism:` and `Choke point:` grammar):** Trailing suffix at the end of the Finding cell (single physical line, no raw pipe character): `Mechanism: <slug>` where `<slug>` matches `[a-z0-9]+(?:-[a-z0-9]+)*` (2–64 chars, lowercase kebab-case), optionally followed by `; Choke point: <target>` (1–120 chars, no `;` or raw pipe), optional trailing `.`. The runner anchors on the final `Mechanism:` suffix at end-of-cell; missing, empty, or non-matching suffix is rejected.
- [DETAIL] **S-7 (normalization equivalence):** `normalize_mechanism(raw)` strips surrounding whitespace, backticks, and trailing `.`, `;`, `,`, lowercases, collapses runs of whitespace/underscores/hyphens to a single `-`, and validates `^[a-z0-9]+(?:-[a-z0-9]+)*$` (length 2–64). Inputs producing the same slug are equivalent.
- [DETAIL] **S-8 (returning-mechanism detection scope):** Pure `extract_mechanism` / `normalize_mechanism` helpers in `scripts/stage2.py`, plus `review_loop` and `review` (phase 6) compare each new finding's normalized mechanism against earlier rounds of the same change (loop record, released blocks, and prior phase-6 blocks in `findings.md`) and print `returning mechanism: <slug> (first seen in <ID>)` when a match occurs. Cross-change matching stays deferred to `coding-harness-7v65`.
- [DETAIL] **S-9 (phase-6 format-retry policy):** Reading A — phase 4b keeps its single `FORMAT_REMINDER` retry; phase 6 keeps its existing policy (no new retry loop; malformed verdict is recorded as rejected and fails the call).
- [DETAIL] **S-10 (which `Where` tokens require coverage):** Only tracked repository file paths returned by `where_locations` outside `tests/` and outside `plans/changes/<change>/` require proof coverage. Untracked paths, trailing-slash directories, `tests/` paths, and change-folder docs remain scope grants only.
- [DETAIL] **S-11 (hand-repaired rows):** Automated runner coverage checks apply to runner-repaired rows only (same boundary as red-first today); orchestrator hand-repaired rows (`repair_hand_rows`) keep existing targeted/full verify + phase-6 re-check.
- [DETAIL] **S-12 (multiple anchors format):** `Fixed` accepts one or more comma-separated `tests/<file>.py::test_<function>` anchors; `Status` writes `fixed — <anchor1>, <anchor2>`, `Broke a test` writes `yes — <anchor1>, <anchor2>` or `yes — guard test — <anchor1>, <anchor2>` (or `no`). For guard rows, every listed anchor must pass the guard proof; phase-6 `Guard evidence:` accepts one line per anchor (or the existing single line for one anchor).

## Q-2 · Multi-place repair proof without runtime line tracing (replaces S-1..S-3 runtime tracing)

asked: 2026-12-01
answer: "Option A — maintainer answered on 2026-12-01 (AskUserQuestion): for a multi-place Where cell, require one red-first or guard test anchor per listed place (or a parametrised test with >= N cases where N is the number of distinct listed places), proven by red-first or guard proof without fragile runtime line tracing; keep the fixed trailing 'Mechanism: <slug>' suffix at the end of the Finding cell."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 2 (S-14..S-16) showed that runtime line/file tracing breaks on module-level imports, subprocess CLI tests, and structural choke-point repairs that delete or shift lines at sibling places.
  Intention: make multi-place mechanism repair proofs enforceable, deterministic, and compatible with choke-point deletions and subprocess tests.
  Today: FIXED_TEST matches one test anchor and red-first runs it on baseline without checking multi-place coverage.
  Repository change: plans/changes/review-mechanism/spec.md (criteria 3..6 rewritten directly into the criteria), scripts/stage2.py (multi-anchor FIXED_TEST, parametrised case count check, mechanism parser + returning-mechanism notice), prompts/04b-review-loop.md, prompts/06-review.md, and tests/test_stage2.py.
  Architecture change: none (bounded change inside existing review-loop and phase-6 contracts; no ADR edit).

In the context of multi-place mechanism findings where runtime tracing fails on imports, subprocesses, and choke-point deletions, facing a choice between subprocess-aware coverage instrumentation or multi-anchor/parametrised red-first proofs, we decided on Option A (one red-first or guard anchor per listed place, or a parametrised test with at least N cases, without runtime tracing), to achieve a sustainable and deterministic proof rule, accepting that coverage is proven by red-first/guard failure count rather than line execution tracing — 2026-12-01

## Orchestrator [DETAIL] decisions on spec review round 2 (2026-12-01, run 2026-12-01-a)

- [DETAIL] **S-13 (write every rule into spec.md criteria):** All rules from Q-2 and S-4..S-12 and S-17..S-22 MUST be written directly into the acceptance criteria and Refuted-by lines of `spec.md` (not only referenced in `decisions.md`). Specifically: Criterion 5 explicitly exempts `taken — not a test` rows (S-4) and orchestrator hand-repaired rows (S-11).
- [DETAIL] **S-17 (what counts as a listed place N):** Each distinct `(path, line_spec)` entry returned by `where_locations` outside `tests/` and outside `plans/changes/<change>/` counts as one listed place. Thus `scripts/stage2.py:1200, scripts/stage2.py:8800` has N=2 places; `scripts/stage2.py` + `tests/test_stage2.py` has N=1 after filtering. Criterion 5's multi-place anchor/case count check applies whenever N >= 2.
- [DETAIL] **S-18 (normalize before validate):** Reading B — extract the raw value after the final `Mechanism:` (stopping at `; Choke point:` or end-of-cell or trailing bracketed criterion), normalize it with `normalize_mechanism(raw)` (strip whitespace/backticks/trailing `.;,`, lowercase, collapse whitespace/underscores/hyphens to `-`), and validate the normalized slug against `^[a-z0-9]+(?:-[a-z0-9]+)*$` (2–64 chars).
- [DETAIL] **S-19 (returning-mechanism criterion):** Add an explicit acceptance criterion requiring `review_loop` and phase-6 `review` to compare each new finding's normalized mechanism against prior rounds of the same change (loop record, released blocks, prior phase-6 blocks in `findings.md`) and print `returning mechanism: <slug> (first seen in <ID>)`.
- [DETAIL] **S-20 (`[AMBIGUITY]` rows exempt):** Reading B — rows whose Severity is `[AMBIGUITY]` are exempt from requiring a `Mechanism:` suffix (so spec-ambiguity rows do not trigger false returning-mechanism matches or reject phase-6 verdicts).
- [DETAIL] **S-21 (bracketed criterion position in phase 6):** Allow an optional trailing parenthetical `(criterion ...)` after the `Mechanism:` / `Choke point:` suffix in the Finding cell (and document in `prompts/06-review.md` that `(criterion N)` goes before `Mechanism:` or after it — both parse cleanly).
- [DETAIL] **S-22 (phase-2a prompt untouched):** Keep `SPEC_REVIEW_ANSWER_FORMAT` completely free of any `Mechanism:` or `Choke point:` instruction (derive `ANSWER_FORMAT` for 4b/6 without injecting mechanism instructions into 2a), and add a test asserting `SPEC_REVIEW_ANSWER_FORMAT` does not mention `Mechanism:`.

## Orchestrator [DETAIL] decisions on spec review round 3 (2026-12-01, run 2026-12-01-a, final draft)

- [DETAIL] **S-23 (zero open `[DECISION]` blocks in `spec.md`):** Remove both open `[DECISION]` blocks from `spec.md`. All items are settled as Option A under Q-1, Q-2, and the bounded standing grant: applicable non-ambiguity findings require `Mechanism: <slug>` (normalized before validation), returning mechanisms are compared and printed, `taken — not a test` and orchestrator hand-repaired rows stay exempt from criterion 5, and phase-6 keeps its existing rejection policy without adding a new retry loop.
- [DETAIL] **S-24 (prompts and refusal on missing `Mechanism:`):** Criteria 1–3 explicitly require the free, paid (`prompts/04b-review-loop.md`), and phase-6 (`prompts/06-review.md` and `ANSWER_FORMAT` / `PHASE6_ANSWER_FORMAT`) instructions to ask for the trailing `Mechanism: <slug>` suffix and optional `; Choke point: <target>`, and require the runner to **refuse** any applicable finding that omits `Mechanism:` (phase 4b uses its one format-reminder retry; phase 6 rejects as malformed).
- [DETAIL] **S-25 (parametrized red-first/guard failure count):** Reading B — for a multi-place row (`N >= 2`), total distinct failing test cases across the row's unique anchor(s) on the baseline run (or planted-fault run for a guard row) must be `>= N`, and all selected cases must pass on the repaired/clean tree.
- [DETAIL] **S-26 (choke-point file in `Where`):** Reading A — every distinct tracked place in `Where` outside `tests/` and outside `plans/changes/<change>/` counts toward `N`, including a choke-point file added for repair scope (covered by a test exercising the choke point); no free-text matching against `Choke point:`.
- [DETAIL] **S-27 (deterministic place and anchor counting):** Normalize `:line` and `#L<line>` to the same `(path, start, end)` tuple and deduplicate; drop a bare `path` entry if any line-specific entry for the same `path` is also listed; deduplicate identical anchors within a `Fixed` line; total proof count is the sum across unique anchors of distinct failing cases on the baseline/planted run (each failing non-parametrized anchor counts as 1; parametrized anchors count their distinct failing `FAILED` node ids), which must be `>= N`.
- [DETAIL] **S-28 (`[AMBIGUITY]` exemption):** Reading B — reuse the runner's existing ambiguity detection: a row is exempt when Severity is `[AMBIGUITY]` or `AMBIGUITY` (case-insensitive) OR when the Finding cell starts with `[AMBIGUITY]` (after optional whitespace).
- [DETAIL] **S-29 (trailing bracketed reference after `Mechanism:`):** Before matching the trailing `Mechanism: <raw>(; Choke point: <target>)?\.?$` suffix, strip at most one trailing parenthetical `(...)` or bracketed `[...]` reference (e.g. `(criterion 5)`, `(criteria 3 and 5)`, `[criterion 5]`, `(non-goal 2)`) at the end of the Finding cell.
- [DETAIL] **S-30 (returning-mechanism sources and earliest ID):** Compare against all three sources of the same change — earlier phase-6 blocks in `findings.md`, released loop blocks in `findings.md`, and earlier rounds in the current loop record — in document/round order, and report the earliest recorded finding ID across all three sources (`returning mechanism: <slug> (first seen in <ID>)`), with tests covering all three sources.

## Q-3 · Ambiguity S-25

asked: 2026-12-02
answer: "Reading B — maintainer answered on 2026-12-02 (AskUserQuestion): for a parametrized anchor proving N listed places, at least N distinct selected test cases must fail on baseline (or under the planted fault for a guard row), and all selected cases must pass on the repaired/clean tree."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-25 of review-mechanism — how many cases of a parametrized test must fail on baseline/planted-fault for an N-place row.
  Intention: prevent 1 failing case plus N-1 already-passing dummy cases from satisfying a multi-place repair proof.
  Today: red-first accepts any >=1 failing case.
  Repository change: scripts/stage2.py counts distinct failing pytest node ids on the baseline/planted run (>= N) and requires 0 failures on the repaired/clean run.
  Architecture change: none.

In the context of parametrized anchors proving N listed places of one mechanism, facing a choice between requiring >=1 failing case or >=N distinct failing cases, we decided on Reading B (>=N distinct failing cases on baseline/planted-fault and 0 failing after repair), to achieve genuine coverage of every listed place without dummy cases, accepting stricter pytest node-id counting in the proof runner — 2026-12-02

## Q-4 · Ambiguity S-26

asked: 2026-12-02
answer: "Reading A — maintainer answered on 2026-12-02 (AskUserQuestion): every distinct tracked production place in Where (outside tests/ and plans/changes/<change>/), including a choke-point file added to Where for repair scope, counts toward N; no free-text matching against the Choke point: text."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-26 of review-mechanism — whether a choke-point file added to Where counts toward the place count N.
  Intention: keep place counting deterministic without brittle free-text matching against Choke point: while ensuring the choke point itself is covered by tests.
  Today: no place count N exists.
  Repository change: scripts/stage2.py counts every distinct tracked place in Where outside tests/ and the change folder.
  Architecture change: none.

In the context of multi-place Where cells that also name a choke-point file for repair scope, facing a choice between counting it toward N or excluding it via free-text matching, we decided on Reading A (count every distinct tracked production place in Where toward N), to achieve a deterministic rule that covers the choke point too, accepting one additional test anchor/case when the choke point sits in a separate file — 2026-12-02

## Q-5 · Ambiguity S-28

asked: 2026-12-02
answer: "Reading B — maintainer answered on 2026-12-02 (AskUserQuestion): a finding row is exempt from the Mechanism: suffix when Severity is [AMBIGUITY] or AMBIGUITY (case-insensitive) OR when the Finding cell starts with [AMBIGUITY] after optional whitespace, matching the runner's existing open-ambiguity detection."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-28 of review-mechanism — how the runner identifies an [AMBIGUITY] row exempt from requiring Mechanism:.
  Intention: avoid rejecting an entire phase-6 verdict when a reviewer writes Severity=MAJOR with [AMBIGUITY] at the start of the Finding cell.
  Today: open-ambiguity detection checks both Severity and the start of Finding (scripts/stage2.py:4131).
  Repository change: scripts/stage2.py reuses both positions for the Mechanism: exemption.
  Architecture change: none.

In the context of phase-4b and phase-6 ambiguity findings that report no failure mechanism, facing a choice between checking Severity only or checking both Severity and the Finding prefix, we decided on Reading B (exempt on both positions, case-insensitive AMBIGUITY), to achieve consistency with existing ambiguity detection and prevent false phase-6 verdict rejections, accepting two recognized markers for ambiguity rows — 2026-12-02

## Q-6 · Fourth spec-review round

asked: 2026-12-03
answer: "authorized — maintainer answered on 2026-12-03 (ask_question, Option A): authorize a fourth spec-review round for review-mechanism so Opus 5.5 reviews 82eb642e and implement can proceed."
answered_by: maintainer
status: answered
context: |
  Topic: Fourth spec-review round for review-mechanism (coding-harness-har2.1).
  Intention: Unblock implement after incorporating maintainer answers Q-3..Q-5 into spec.md (82eb642e).
  Today: Commit a33948e5 already used the one permitted post-round-3 spec body edit before b4fdf81c/82eb642e incorporated Q-3..Q-5, so stage2.py implement refuses spec.md as stale.
  Repository change: Record Q-6 in plans/changes/review-mechanism/decisions.md, then run spec-review round 4 and implement.
  Architecture change: None.

In the context of review-mechanism having consumed its single post-round-3 spec edit before maintainer answers Q-3..Q-5 landed in 82eb642e, facing a choice between authorizing a fourth spec-review round or re-slicing the change, we decided on Option A (authorized fourth spec-review round), to let Opus 5.5 verify 82eb642e and unblock implement directly, accepting one additional spec-review pass — 2026-12-03

## Q-7 · Ambiguity S-31

asked: 2026-12-03
answer: "Reading A — maintainer answered on 2026-12-03 (AskUserQuestion): option A in both open [DECISION] blocks: ambiguity rows need no suffix, non-test and hand repairs skip the case count, names are normalized before validation, phase 6 has no retry, and returning mechanisms are printed."
answered_by: maintainer
status: answered
context: |
  Topic: the two [DECISION] blocks still open in spec.md.
  Intention: unblock implement; round 4 was the last allowed spec review.
  Today: criteria 3, 4, 5, 8 and 9 depend on the two open blocks.
  Repository change: the runner behavior follows option A of both blocks.
  Architecture change: none.

In the context of two open decision blocks, facing a choice between option A and option B in both, we decided on option A, to keep criteria 4 and 8 as written, accepting that some rows and repairs are exempt — 2026-12-03

## Q-8 · Ambiguity S-32

asked: 2026-12-03
answer: "Reading B — maintainer answered on 2026-12-03 (AskUserQuestion): a row whose Severity cell begins with the ambiguity mark, such as [AMBIGUITY] MAJOR, is exempt from the Mechanism: suffix."
answered_by: maintainer
status: answered
context: |
  Topic: whether a combined Severity such as [AMBIGUITY] MAJOR is exempt.
  Intention: unblock implement; round 4 was the last allowed spec review.
  Today: the existing detection uses startswith (scripts/stage2.py:4131).
  Repository change: scripts/stage2.py uses the same prefix test for the exemption.
  Architecture change: none.

In the context of recorded rows that combine the mark with a severity, facing a choice between an exact match and a prefix match, we decided on the prefix match, to stay consistent with the existing detection, accepting a wider exemption — 2026-12-03

## Q-9 · Ambiguity S-34

asked: 2026-12-03
answer: "Reading A — maintainer answered on 2026-12-03 (AskUserQuestion): three line ranges named for one file, such as scripts/stage2.py:1104-1114, 989-993, 1067-1068, count as three places."
answered_by: maintainer
status: answered
context: |
  Topic: how many places a shorthand Where cell lists.
  Intention: unblock implement; round 4 was the last allowed spec review.
  Today: the existing Where parser ignores the bare ranges after a comma.
  Repository change: scripts/stage2.py counts each range as one place.
  Architecture change: none.

In the context of reviewers using comma-separated ranges, facing a choice between counting three places or one, we decided on three, to make the multi-place check start, accepting a parser extension — 2026-12-03

## Q-10 · Ambiguity S-35

asked: 2026-12-03
answer: "Reading B — maintainer answered on 2026-12-03 (AskUserQuestion): one failing case per place is required only for findings that carry a mechanism name, not for older rows without one."
answered_by: maintainer
status: answered
context: |
  Topic: whether the case-per-place rule covers findings without a mechanism name.
  Intention: unblock implement; round 4 was the last allowed spec review.
  Today: criterion 5 can be read as covering every repaired finding with two or more places.
  Repository change: scripts/stage2.py applies the rule only to rows with a mechanism name.
  Architecture change: none.

In the context of rows taken before this change merges, facing a choice between covering all multi-place rows or only named mechanisms, we decided on named mechanisms, to keep older repairs valid, accepting that older rows need only one test — 2026-12-03

## Q-11 · Boundary of the place count

asked: 2026-12-04
answer: "Only the named spellings — maintainer answered on 2026-12-04 (AskUserQuestion): the spec lists the counted spellings; anything else counts as one place."
answered_by: maintainer
status: answered
context: |
  Topic: which spellings of a location the runner must count.
  Intention: phase 6 cannot end while the spec promises every spelling.
  Today: six phase-6 reviews found further spellings the runner did not count.
  Repository change: a Boundary section in spec.md and the repair of F-2.
  Architecture change: none.

In the context of ever new spellings of a location, facing a choice between a closed list and case-by-case repairs, we decided on the closed list, to end phase 6, accepting that an unusually written finding may be repaired with too few tests — 2026-12-04
