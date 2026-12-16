---
title: "Findings — review-loop-where-form"
category: findings
status: draft
implementation_status: none
date: 2026-12-16
created: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: pi, version: "2026-12-16"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — review-loop-where-form

Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1729 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.
Stage-2 call, 2026-12-16: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8294 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-16

Flash round record: {"fingerprint": "sha256:f70a7f89bb6d3737f6449e16700d7936688146409a726af0105038601394ca68", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F2-1", "F2-2", "F3-1", "F4-1", "F4-2", "F4-3", "F5-1"]}

- pass 1 (ambiguity): 2 rows
- pass 2 (testability): 2 rows
- pass 3 (contradiction): 1 rows
- pass 4 (gap): 3 rows
- pass 5 (role-free): 1 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md · Acceptance criteria 3 | "names `path::function` as not a location" admits two readings: (A) the sentence must contain that literal token, or (B) it must name that form with any concrete path, e.g. `scripts/example.py::test_main`. The sentence "`scripts/example.py::test_main` is not a location" passes the refuted-by clause (the named non-location is refused) under B, but fails a literal-substring test or check under A; the criterion does not say which is required. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 3: the form is written literally as `path::function` | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md · Acceptance criteria 3 | "one with line 0 for an absent item" admits two readings: (A) the sentence must state that line 0 marks an absent item, or (B) it need only include an example numbered 0. Input: "Use `scripts/example.py:42`; a line of 0, as in `docs/example.md:0`, is also accepted." satisfies B and the "read by the admission" clause, but fails A ("a sentence without one of these parts"); the criterion does not say whether the absent-item explanation is a required part. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 3: the sentence states that line 0 names an item that is absent | — |
| F2-1 | MINOR | SPEC | base | spec.md, Acceptance criteria 3 | [AMBIGUITY] "gives ... one with line 0 for an absent item" admits two readings. Reading A: the sentence must state that line 0 means the item is absent (so the reviewer knows when to write `:0`), and the test must check that clause; Reading B: the sentence need only show a line-0 example such as `docs/example.md:0`, with no statement about absence. Under reading B a sentence that shows `docs/example.md:0` with no mention of an absent item passes, and the test in the plan (`docs/example.md:0` in the sentence) only enforces reading B. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-2 | — |
| F2-2 | MINOR | SPEC | base | spec.md, Acceptance criteria 3 | [AMBIGUITY] "each example it gives is read by the admission with the path and line it shows and admitted" does not say how a test identifies the examples inside a prose sentence, nor whether the sentence may give more than the two mandated examples. Reading A: the test hardcodes the two example tokens named in the sentence and checks those; Reading B: the test extracts every backticked `path:N` token from the sentence and checks each. Under reading A a third example added to the sentence that the admission reads with another path or line would not fail the test, though criterion 3 says each example it gives is read as shown. (pass: testability) | deepseek-v4.1-flash | taken — Terms "Location example": every backticked token ending in a colon and digits; criterion 4 holds each one | — |
| F3-1 | MAJOR | SPEC | base | `spec.md:23` (summary), `spec.md:41-43` (criterion 3) | The summary promises "a test keeps the two from drifting apart", but criterion 3 is phrased only as a property of the sentence against the admission: its refutations are a sentence missing a part, an example refused or read differently, or a named non-location admitted. An implementation that adds a correct sentence and writes no `LOCATION_SENTENCE`/`LOCATION` drift test at all satisfies criteria 1–3, and the test that does exist can hardcode the two examples instead of reading them out of the sentence without any criterion going red; the test promised in the summary therefore needs its own acceptance criterion. (pass: contradiction) | deepseek-v4.1-flash | taken — criterion 5: a test that make verify runs goes red when rule and sentence disagree | — |
| F4-1 | [AMBIGUITY] | SPEC | base | Acceptance criteria 3 | "gives one example with line 0 for an absent item" admits two readings: (a) the sentence must explain that line 0 marks an item absent from the change as well as show the example, or (b) the sentence need only include an example ending in `:0`, with "for an absent item" describing the spec's intent. Reading (a) makes a sentence that just lists `docs/example.md:0` fail; reading (b) accepts a sentence that never tells a reviewer when line 0 is meant. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-2 | — |
| F4-2 | [AMBIGUITY] | SPEC | base | Acceptance criteria 3 | "each example it gives is read by the admission with the path and line it shows and admitted" does not say whether "example" includes the `path::function` form the sentence also names. Read as every example in the sentence, a concrete non-location example such as `scripts/example.py::main` would have to be both admitted and refused; read as only the two location examples, the non-location example is outside the admission check. The sentence and its test differ by that reading. (pass: gap) | deepseek-v4.1-flash | taken — Terms "Location example" excludes the `path::function` form; criterion 4 refuses that form separately | — |
| F4-3 | MINOR | SPEC | base | Acceptance criteria 3 | The spec's Problem names `MECHANISM_ROW_INSTRUCTIONS` asking for "every affected place" in the Where cell, but neither Acceptance criteria 3 nor the Open decisions says whether the location sentence must tell the reviewer how to combine the required `path:line` with that list. A sentence that only says the Where cell names a `path:line` location can be read as replacing the list of every affected place, while one saying to begin with the location and list further places after it does not. (pass: gap) | deepseek-v4.1-flash | taken — criterion 3: the Where cell begins with the location and further places may follow it | — |
| F5-1 | MAJOR | SPEC | base | Acceptance criteria / Definition of Done | The opening sentence promises "a test keeps the two from drifting apart" and decisions.md says one test reads the examples out of the sentence and runs them through the rule, but no acceptance criterion or DoD item requires that test to exist or to fail when the sentence and the admission diverge; an implementation that adds the sentence to `focused_review_requirements` and writes no new test satisfies AC1–AC3 and `verify` green, so the promised drift guard can be omitted unchecked. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F3-1 | — |
