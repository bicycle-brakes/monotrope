---
title: "Findings — review-fewer-rounds"
category: findings
status: draft
implementation_status: none
date: 2026-11-10
created: 2026-11-10
last_reviewed: 2026-11-10
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-3rtn
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — review-fewer-rounds

Stage-2 call, 2026-11-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-sol · leak check clean over 960 files, 3796 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0026-focused-review-with-a-shadow-period.md` +111 -0
> - `plans/changes/review-fewer-rounds/design.md` +179 -0
> - `plans/changes/review-fewer-rounds/plan.md` +201 -0
> - `plans/changes/review-fewer-rounds/spec.md` +291 -0
>
> Diagnostics:
> ````text
> - `bash scripts/verify_all.sh --job docs` exited 1
> The gates that blocked, each with its last lines:
> ── [question-context] $ lauf_cmd
>   - plans/changes/review-fewer-rounds/decisions.md: Q-1 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-2 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-3 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-4 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-5 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-6 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-7 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-8 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-9 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-10 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-11 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-12 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
> question-context NOT MEASURED: 12 unreadable evidence — exit 3, nothing measured.
> ── [question-context] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 34414 earlier lines left out …]
> templates/spec.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 127]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:3:81 error MD013/line-length Line length [Expected: 80; Actual: 117]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:17:81 error MD013/line-length Line length [Expected: 80; Actual: 105]
> tools/claude-code/README.md:18:81 error MD013/line-length Line length [Expected: 80; Actual: 109]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 134]
> tools/claude-code/README.md:23:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:23:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:23:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:24:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:25:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:29:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:38:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:38:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:38:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:41:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:67:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:99:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:99:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:99:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:100:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:101:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:102:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-11-10: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-sol · reason the first draft attempt failed · leak check clean over 965 files, 3803 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`
> - `plans/changes/review-fewer-rounds/decisions.md`

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/review-fewer-rounds/decisions.md` +76 -0
> - `plans/changes/review-fewer-rounds/plan.md` +5 -2
>
> Diagnostics:
> ````text
> - `bash scripts/verify_all.sh --job docs` exited 1
> The gates that blocked, each with its last lines:
> ── [question-context] $ lauf_cmd
>   - plans/changes/review-fewer-rounds/decisions.md: Q-1 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-2 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-3 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-4 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-5 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-6 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-7 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-8 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-9 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-10 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-11 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-12 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
> question-context NOT MEASURED: 12 unreadable evidence — exit 3, nothing measured.
> ── [question-context] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 34470 earlier lines left out …]
> templates/spec.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 127]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:3:81 error MD013/line-length Line length [Expected: 80; Actual: 117]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:17:81 error MD013/line-length Line length [Expected: 80; Actual: 105]
> tools/claude-code/README.md:18:81 error MD013/line-length Line length [Expected: 80; Actual: 109]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 134]
> tools/claude-code/README.md:23:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:23:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:23:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:24:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:25:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:29:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:38:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:38:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:38:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:41:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:67:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:99:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:99:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:99:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:100:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:101:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:102:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-11-10: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.3 · reason two Codex draft attempts failed · leak check clean over 965 files, 3806 commits, 12 rules.

> Attempt 3 (glm): the runner put back what a draft may not change:
> - `plans/INDEX.md`
> - `plans/changes/review-fewer-rounds/decisions.md`

> Attempt 3 (glm) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/review-fewer-rounds/decisions.md` +118 -6
> - `plans/changes/review-fewer-rounds/plan.md` +8 -7
>
> Diagnostics:
> ````text
> - `bash scripts/verify_all.sh --job docs` exited 1
> The gates that blocked, each with its last lines:
> ── [question-context] $ lauf_cmd
>   - plans/changes/review-fewer-rounds/decisions.md: Q-1 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-2 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-3 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-4 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-5 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-6 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-7 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-8 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-9 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-10 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-11 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
>   - plans/changes/review-fewer-rounds/decisions.md: Q-12 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
> question-context NOT MEASURED: 12 unreadable evidence — exit 3, nothing measured.
> ── [question-context] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 34527 earlier lines left out …]
> templates/spec.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 127]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:3:81 error MD013/line-length Line length [Expected: 80; Actual: 117]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:17:81 error MD013/line-length Line length [Expected: 80; Actual: 105]
> tools/claude-code/README.md:18:81 error MD013/line-length Line length [Expected: 80; Actual: 109]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 134]
> tools/claude-code/README.md:23:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:23:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:23:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:23:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:24:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:25:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:29:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:38:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:38:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:38:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:38:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:41:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:67:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:99:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:99:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:99:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:99:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:100:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:101:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:102:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-11-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-sol · leak check clean over 965 files, 3823 commits, 12 rules.

Stage-2 call, 2026-11-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-sol · leak check clean over 965 files, 3882 commits, 12 rules.

Stage-2 call, 2026-11-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 965 files, 3894 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-11-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | MAJOR | SPEC | spec | Criteria 2, 15, 20, 25 against criterion 4 | [AMBIGUITY] Criterion 4 says the central declaration supplies seats, round count and the phase-6 limit, and that no prompt, test or doc may fix those values on its own. Q-4 makes "which and how many models sit in a round" changeable. Yet criterion 2 refutes anything but fifteen and five calls, criterion 25 anything but three, criterion 15 "any fourth review", and criterion 20 requires the docs to describe a "three-model" round. Reading A: these numbers are runner invariants. Tests then assert 15, 5, 3 and the review cap literally, and a maintainer edit to the declaration (for example two seats per lens) is either refused or turns criteria 2, 15 and 25 red. Those tests and docs then break criterion 4. Reading B: the numbers describe only the initial configuration. Tests derive the expected counts from the declaration, and a mis-seated declaration still passes criterion 2. The spec also does not say whether the Q-15 small-change rule, the Q-14 free-round seating, the night exception and the family rule are configurable values or fixed code. | Opus | in spec | — |
| S-2 | MAJOR | SPEC | spec | Terms; criteria 2, 3, 25; `[DETAIL]` small-change seat | [GAP] Criteria 2, 3 and 25 depend on "model family" and "lineage", and the spec uses the two side by side. Terms defines neither. `model-endpoints.yaml` has no family or lineage field, and `scripts/stage2.py` has no such concept. An implementer would have to invent five things: whether lineage and family are the same thing; whether family means the vendor of the weights, the serving provider (such as `opencode-go`) or the base model a model was derived from; where each reviewer's family is declared; how the implementer's family is found (from the route or from the model); and how the validator refuses a model with no declared family. The answer decides whether `gpt-6.1-terra` counts as self-family when `gpt-6.1-sol` implemented the change, and so whether criterion 3 can go red at all. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | spec | Criterion 2 ("best measured precision", "an unmeasured precision claim"); `[DETAIL]` initial precision seat | [AMBIGUITY] Reading A: the declaration names a model and cites a dated measurement (the 2026-11-08 aggregate of 91%), and the validator only checks that the citation is there. The criterion then goes red only on a missing citation, never on a stale or wrong one. Reading B: the runner computes the best accepted share from loop rows when it prepares a run and seats the winner. Then the measurement window, the minimum row count, the tie rule and the basis (per lens or aggregate) all have to be specified, and a configured seat that is no longer best refutes. The spec says neither what form a "measured" claim takes nor what the refuting fixture would look like. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | spec | `[DETAIL]` out-of-lens BLOCKERs; Terms "Capture"; criterion 8 | [AMBIGUITY] A lens reviewer may report a BLOCKER outside its own lens, and the spec does not say which lens's counts it enters. Reading A: it is a capture of the reviewer's own lens. It raises that lens's S and, usually as a singleton, its f1, singleton share and jackknife total, even though it belongs to another defect class. Reading B: it counts toward the lens whose class it belongs to. That lens then holds a capture from a reviewer outside its trio, which breaks the three-seat basis of the criterion 8 formulas. Reading C: it is accepted and repaired but left out of every lens observation. The same fixture gives a different S and f1 under each reading. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | spec | Criterion 7; Terms "Capture"; criterion 8 | [GAP] Criterion 8's f1/f2/f3 come from the "explicit accepted-defect grouping", but the spec never says how that grouping is recorded. It is open who writes it (the orchestrator at triage or the runner), where it lives (a `findings.md` column or the run state), what form it takes (a group id, a canonical row), and whether one defect found by reviewers of two lenses (say a missing retry test, which fits both "tests as evidence" and "state, retry") is merged or counted in each lens. Without a recorded form, no test can turn "combining different defects merely because they share a location or category" red, because the runner would only echo a judgment it cannot check. The counts also cannot be recomputed from `findings.md`. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | spec | Criterion 17 with criteria 9, 25; `scripts/stage2.py:450` | [GAP] The runner cuts every review diff at `REVIEW_DIFF_MAX_LINES = 2000`, and today a cut round merely can never count as clean. Under criterion 17, cut input leaves a round incomplete with no completion evidence, while criteria 9 and 25 require the whole diff. A change over 2000 lines (the A1 run had 2617) could therefore never complete round 1 or the free round, and no criterion lets the run move on. The spec does not say which of these applies: keep the bound, raise it, make it configurable, split the diff across calls, or let a marked cut round complete. A 12-hour change like this one is itself likely to exceed the bound. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | spec | Criterion 17; Boundary ("pause completion"); Q-8 downside | [AMBIGUITY] The spec does not say what happens after a required seat fails, for example on an exhausted quota or a timeout. Reading A: the whole loop pauses until that frozen seat succeeds on retry, so round-1 triage, the repair and the shadow round 2 all wait, possibly for a quota window of hours. Reading B: only the affected lens loses its observation. The other seats' accepted rows are triaged and repaired, and shadow round 2 still runs because criterion 9 makes it independent of stopping signals. It is also unstated whether the maintainer may re-seat (the Boundary forbids only doing so "silently"), and how a retry relates to the completed seats that criterion 6 keeps. Q-8's accepted downside allows either "fewer reviewers or waits". | Opus | in spec | — |
| S-8 | MAJOR | SPEC | decisions | Criterion 10 ("evidence-based end of shadow if clear"); Non-goals; criteria 5, 11; Q-11, Q-12 | [AMBIGUITY] Reading A follows Q-12 ("ends after 10 changes when the data are clear; otherwise the runner asks the maintainer") and Q-11 ("the better trigger decides from then on"). Clear data end shadow without asking the maintainer, and the run records the calibration decision and switches mode. Reading B follows the Non-goal "automatic promotion from shadow", criterion 5 ("unapproved live threshold") and criterion 11 ("approved calibrated live policy"). Every end of shadow then needs the maintainer's approval, so "clear" and "unclear" differ only in what the report says. "Clear" also has no definition: no margin and no minimum number of would-stop misses. As a result, the clear/unclear branch of criterion 10 cannot be made red. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | spec | Criteria 5, 10, 11 ("unapproved live threshold", "recorded calibration decision") | [GAP] The validator must refuse an unapproved live threshold, and criteria 10 and 11 forbid a winning trigger without a recorded calibration decision. The spec does not say what the declaration carries as proof of approval: a decision-record id, a dated approver field, or a path or hash of the calibration report. It also does not say where the calibration decision is recorded once this change's `decisions.md` is closed. Without that, the validator can only check that some field is non-empty, and a hand-set `mode: live` citing an invented reference passes criterion 5. | Opus | in spec | — |
| S-10 | MAJOR | SPEC | spec | Criterion 1 against criterion 23; Approved lens questions | [GAP] Criterion 1 is refuted by "an unapproved question list reaching a model", but criterion 23 (and Q-10) lets later additions apply without approval. The spec does not say how the declaration tells the approved fifteen apart from additions, for example by giving each question an origin: the Q-13 approval, or the id of the phase-6 finding that justified it. Without that marker, a legitimate addition trips criterion 1, and the validator cannot refuse an addition made without an uncovered phase-6 finding, which is criterion 23's refuting case. It is also unstated who derives an addition (the phase-6 reviewer, the orchestrator or a repair attempt) and who decides that "no question covers" a finding. | Opus | in spec | — |
| S-11 | MAJOR | SPEC | spec | Criterion 23 ("applies immediately") against criterion 6 (frozen policy) | [AMBIGUITY] The question list lives in the central declaration. Reading A: the addition is committed on the branch of the change whose phase 6 found it and appears in that change's PR. It reaches main, and other lanes, only when that PR merges, so it is not immediate. Reading B: it is committed to main at once and applies to the next round of every run. That contradicts criterion 6, which freezes the policy of runs in progress. Reading C: it applies only to loops started afterwards. Each reading needs different runner behaviour: re-reading the questions each round, or a frozen snapshot per run. | Opus | in spec | — |
| S-12 | MAJOR | SPEC | spec | Criterion 10 ("would-stop MAJOR/BLOCKER misses"); criterion 9; Q-11 comparison | [GAP] Round 2 has no lenses and reviews the whole diff after the round-1 repair. To report would-stop misses per lens, each accepted round-2 defect must be assigned to a lens. It must also be classed either as something round 1 missed or as a defect the round-1 repair introduced; research records that repairs create further findings. The spec names no attribution step (who assigns the lens, recorded where) and does not say whether repair-introduced defects are excluded from the misses. It also defines a candidate threshold only for the singleton share. Without thresholds for the jackknife and Chao candidates, their would-stop sets cannot be computed, so the single Q-11 comparison of triggers cannot be done. | Opus | in spec | — |
| S-13 | MAJOR | SPEC | spec | Criterion 10 ("ten complete shadow changes") | [AMBIGUITY] Reading A: every change completed under shadow counts, including small changes. Their one-seat lenses produce no overlap and no usable singleton signal, so ten small changes could reach the count with no calibration data at all. Reading B: only full three-seat changes count, which can take much longer and leaves small-change runs out of the report. "Complete" is also undefined. It could mean both loop rounds done, phase 6 done, or merged, and the spec does not say whether a change stopped at the phase-6 limit counts. The refuting case "counting incomplete … runs" cannot be built until that is settled. | Opus | in spec | — |
| S-14 | MAJOR | SPEC | spec | Criterion 15 ("night run", "single-mechanism repair evidence") | [GAP] "Night run" is defined nowhere, and `scripts/stage2.py` has no such mode. It could be a clock window (which timezone, which hours), an explicit unattended flag, or the maintainer's absence. The runner also needs a recorded claim to check that "open findings all belong to one repaired mechanism", such as rows tagged with a mechanism id and linked to the repair commit. Who records that claim and in what form is unspecified, so the runner would either trust free text or not check at all. Either way, "a night third review without the single-mechanism repair evidence" cannot be made red. | Opus | in spec | — |
| S-15 | MAJOR | SPEC | decisions | Criterion 15 ("an ordinary third review", "any fourth review"); Q-5 proposal options | [AMBIGUITY] After the stop, Q-5 offers the maintainer three proposals: a named limit in the PR, a mechanism repair, or stop. Reading A: the review caps are absolute. A mechanism repair the maintainer chooses after the stop is then never re-checked by phase 6, and the change merges with an unreviewed repair or not at all. Reading B: the maintainer's recorded choice authorizes another re-check. The spec then has to say how that authorization is recorded and how it differs from the forbidden "state release or loss resetting the budget". The two readings give the runner different refusal rules. | Opus | in spec | — |
| S-16 | MINOR | SPEC | spec | Criterion 16 | [UNTESTABLE] No test can observe whether a repair is "case-only" or a "mechanism" repair; that is a property of the repair's content. "The same defective mechanism" also has no recorded link between findings. A refuting case could only be built if the spec named a link field and an obligation it creates, for example two linked rows and a repair prompt missing the mechanism instruction; it names neither. Its scope is also unclear. Q-5 places the rule in phase-6 re-checks, criterion 16 names no phase, and `AGENTS.md` already applies it to every repair. | Opus | in spec | — |
| S-17 | MAJOR | SPEC | spec | Criterion 13; Q-6, Q-7 | [AMBIGUITY] The MINOR rule covers tests, security and false statements (repair), clear style (rides along) and taste (named as a PR limit), and stops there. Other MINORs are not covered: a maintainability MINOR from the fifth lens (a duplicated rule, hidden coupling; research measured 65% of loop rows as MAINT), or a small logic or state defect that is neither a test nor a security issue. Reading A: these count as style and only ride along, so maintainability MINORs never require a repair. Reading B: they are defects and require one, so on their own they can trigger the last repair after round 2. Q-6 sends every round-2 MINOR through this rule, so the answer decides whether round 2 ends in a repair. | Opus | in spec | — |
| S-18 | MAJOR | SPEC | decisions | Criterion 14; Q-8 ("block new and changed files") | [AMBIGUITY] Reading A, the file-level reading of Q-8's wording: any markdownlint error in a changed file blocks. This change edits `docs/WORKFLOW.md` (146 lines longer than 80 characters) and `AGENTS.md` (35), so it and every later change touching them would have to clean legacy lines, close to the non-goal "repository-wide Markdown cleanup". Under this reading, a legacy error on an untouched line of a changed file blocks, which criterion 14 lists as a refuting case ("an unchanged legacy defect failing"). Reading B, line-level: only errors on changed lines block. The spec also does not name the base for "changed": the PR merge base in CI or something else for a local `make verify`. | Opus | in spec | — |
| S-19 | MINOR | SPEC | spec | Criterion 21 | [UNTESTABLE] The weekly clean-up is an orchestrator action outside the runner. Triage has no status that separates a clear style finding left standing from a taste limit, and "a week" has no defined start or end. So neither the input nor the state needed to show "clear findings being discarded" can be constructed. As written, the criterion is a statement of intent. | Opus | in spec | — |
| S-20 | MINOR | SPEC | spec | Criterion 22; Formality inventory | [UNTESTABLE] "An omitted formality" needs a reference list to compare the inventory against. Reading A: the inventory is its own reference, so the criterion cannot go red. Reading B: the reference is the formality categories behind the measured 26% of 296 rows. Neither the spec nor the research lists those categories, so the refuting case cannot be built. Reading C: Q-1's four named formalities are the reference; the inventory already covers them, so the criterion is green by construction. | Opus | in spec | — |
| S-21 | MINOR | SPEC | spec | Criterion 11; `[DETAIL]` "S=0 is undefined"; criterion 8 | [AMBIGUITY] Criterion 11's live evaluation is built in this change, but the spec gives no rule for a lens whose singleton share is undefined (S=0) or whose observation is incomplete. Reading A: undefined means not triggered (research's proposal), so a change with no accepted round-1 findings on any lens goes straight to phase 6. Reading B: undefined means triggered, leaning toward re-review as the Boundary's "zero accepted findings are weak evidence" suggests. Neither the configured comparison nor any listed declaration field covers this case. | Opus | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1190 files, 5481 commits, 12 rules.

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1190 files, 5487 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1190 files, 5491 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-23

Spec fingerprint: sha256:1da822e8dda7af93a1e4cdd574c626d8ed49c2340e121630ed5c0c22efba3e23

Spec review commit: 437306136db24ae99344de32e951908198bc3944

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S2-1 | [AMBIGUITY] | SPEC | spec | spec.md:123-128; decisions.md Q-20, Q-28 | The minor-only early end needs "all are repaired". Criterion 13 sends maintainability and clear-style MINORs to the weekly clean-up without a repair, so the two rules collide. Reading A: "all" means every MINOR that criterion 13 requires to be repaired, and deferred maintainability or style rows do not block. A round 1 with only deferred MAINT rows, or with one repaired logic MINOR plus deferred MAINT rows, goes straight to phase 6. Reading B: every accepted MINOR must be repaired. Then any deferred maintainability or style row (MAINT is 65% of loop rows, Q-10) either forces the free second round or forces a repair that criterion 13 forbids. The two readings route most minor-only changes differently and change which changes enter the shadow sample. | Opus | in spec | — |
| S2-2 | [AMBIGUITY] | SPEC | spec | spec.md:125-126; decisions.md Q-20 | The condition "round 1 brought at least one finding, all findings were MINOR" can be read two ways. Reading A counts only accepted findings, so a rejected MAJOR or BLOCKER from a weak challenger does not stop the early end. Reading B counts every reported row, so one rejected false-positive MAJOR forces the free round. Separately, Q-20 ("only MINOR rows") says nothing about a round 1 with zero accepted findings. The spec's "at least one finding" sends that change to the free round, while the vacuous reading of Q-20 sends it straight to phase 6. No recorded answer settles either point. | Opus | in spec | — |
| S2-3 | [AMBIGUITY] | SPEC | spec | spec.md:75-77; decisions.md Q-30 | How often the challenger is drawn is not stated. Reading A: one independent draw per lens, so a run may seat up to five different challengers and the seed record holds five picks. Reading B: one challenger is drawn per run and sits on all five lenses. Reading A spreads quota across models and gives small per-lens samples of many models. Reading B puts five calls on one model per run and gives a cleaner fixed-versus-challenger comparison per run. Criterion 2's refutations ("duplicate models", "unrecorded draw and seed") hold under both, so neither the runner's draw nor the per-model report can be built without a choice. | Opus | in spec | — |
| S2-4 | MAJOR | SPEC | spec | spec.md:52-54, 238-244 | The free second round has no initial roster. Round 1 names its fixed seat and its pool; for the free round the spec says only "three distinct models from several families". An implementer would have to invent: which three models sit under the initial policy; whether they are fixed or drawn with a recorded seed; whether round-1 seats or Codex gpt-6.1-terra may sit; whether the same substitute list covers this round; and how the implementer-family rule chooses among candidates. Criterion 25 tests the "initial policy", but the spec never states that policy for this round. | Opus | in spec | — |
| S2-5 | MAJOR | SPEC | spec | spec.md:89-100; decisions.md Q-24 | Q-24 requires the spec to list every setting with its validator and a test that a changed value takes effect. Criteria 4 and 5 name only categories: no key names, types, allowed values or ranges, and no meaning for any value other than the initial one. Left to the implementer: what a round count of 3 schedules (lens or free round, which trigger, whether the early end applies, which repair follows); what a round order may contain; what 1 or 3 seats per lens does to the estimators and the challenger draw; which trigger kinds live mode accepts; and what "contradictory" means. Criterion 5's "invalid references/ranges" cannot go red while no range is defined. | Opus | in spec | — |
| S2-6 | [AMBIGUITY] | SPEC | spec | spec.md:131-137, 397-412; decisions.md Q-11 | The spec does not say which jackknife quantity is compared with the singleton share. With two seats, jackknife completeness S/(S+f1/2) equals 1/(1+share/2), a monotone function of the singleton share. So any threshold on it stops exactly the same changes as some threshold on the share. Reading A (threshold on estimated completeness): the Q-11 comparison of the simple share against the recorded estimators is empty for the jackknife, and the report cannot show a difference. Reading B (threshold on estimated remaining defects, f1/2, an absolute count): the comparison means something and the threshold grid is different. The spec defines totals only. | Opus | in spec | — |
| S2-7 | [AMBIGUITY] | SPEC | spec | spec.md:391-393, 75-76, 238-244, 255-265 | Chunked input conflicts with the call counts. The detail lets a seat's input be split into bounded chunks. Reading A: a seat counts as one call however many chunks it uses, so an oversized diff still gets a three-seat free round. Reading B: each chunk is a call. Then criterion 25 ("fewer or more than three required calls") and criterion 2 ("two calls") forbid chunking, and an oversized diff cannot get a conforming round. The same choice decides whether the finding cap (criterion 28) and the self-check (criterion 29) apply per chunk, allowing up to five MINORs per chunk, or per seat across all chunks. | Opus | in spec | — |
| S2-8 | [AMBIGUITY] | SPEC | spec | spec.md:255-259; decisions.md Q-21 | How the finding cap counts is unclear. Reading A, by position after ranking by severity: an answer holds at most five rows unless every row after the fifth is MAJOR or BLOCKER, so 7 MAJOR + 1 MINOR is refuted. Reading B, counting only MINORs with BLOCKER and MAJOR exempt: up to five MINORs plus any number of MAJOR or BLOCKER rows, so 7 MAJOR + 5 MINOR conforms. The criterion's wording ("every finding above that cap") supports A; its refutation ("a sixth MINOR") supports B. | Opus | in spec | — |
| S2-9 | MAJOR | SPEC | spec | spec.md:251-259 | The spec does not say how the answer form is enforced. Criteria 27 and 28 say a finding without file and line, or a MINOR above the cap, is not accepted, but not what the runner then does. It could drop the offending rows and keep the rest. Or it could treat the whole answer as unreadable: the seat counts as failed, retry and substitution under criterion 17 start, and the round may have to wait. The choice changes call counts, cost and which findings are lost. Also undecided: which line a finding about something absent cites (a missing test, a missing doc section, a deleted file). | Opus | in spec | — |
| S2-10 | [AMBIGUITY] | SPEC | spec | spec.md:251-265, 338-340; decisions.md Q-21, Q-22 | Criteria 27–29 say "a reviewer" without saying which reviewers. Reading A: only the phase-4b loop reviewers (round 1 and the free round), and phase 6 keeps its current answer form. Reading B: every reviewer, including phase 6, whose prompt `prompts/06-review.md` this PR edits. Under B, phase 6 is capped at five MINORs, must self-check, and rejects rows without a location. What the phase-6 limit and its stop report contain depends on which rows phase 6 may return. | Opus | in spec | — |
| S2-11 | [AMBIGUITY] | SPEC | spec | spec.md:57-59, 83-87, 238-244 | It is unclear whose family counts as "the implementer's family" when another model made the repairs. The free round and phase 6 read the post-repair diff. Reading A: only the phase-4 implementer's recorded model ID counts. Reading B: every family that wrote code in the reviewed revision counts as self-family, including each repair or fallback attempt. Under B the free-round roster and a lens's eligible substitutes shrink, and a change implemented and repaired by two families may have no valid seating. Under A, a repairer's family may take a seat reviewing its own repair. | Opus | in spec | — |
| S2-12 | [AMBIGUITY] | SPEC | spec | spec.md:167-174; decisions.md Q-5, Q-27 | It is unclear whether the extra phase-6 re-checks can add up. Reading A: one extra re-check per change in total, either the night exception or one maintainer authorization. Reading B: each is separate, and every new maintainer choice after a later stop authorizes one more (Q-27: "exactly one more" per choice, "then the cap holds again"). Under B the number of re-checks is limited only by the maintainer. The refutations ("replaying an authorization", "an ordinary third review") do not decide between A and B, and the re-check counter's state cannot be designed without a choice. | Opus | in spec | — |
| S2-13 | [AMBIGUITY] | SPEC | spec | spec.md:176-180; decisions.md Q-5 | What triggers the mechanism-fix rule is unclear. Reading A, the spec's text: two confirmed findings, both raised in phase-6 re-checks. With the initial limit of one re-check, this fires only for two findings in that one re-check or in an extra re-check. Reading B, Q-5's "from the second re-check finding of one kind": one finding from the first review and one with the same mechanism in the re-check. Also open: the runner stops after the single re-check, so "the next repair instruction" could be the night-exception repair, the maintainer-chosen repair or the stop proposal, and the criterion names none of them. | Opus | in spec | — |
| S2-14 | [AMBIGUITY] | SPEC | spec | spec.md:189-194, 375-381; decisions.md Q-30 | It is unclear how a challenger "overtake" is measured. Reading A: within one run, per lens. With 0–5 accepted rows per seat per lens, the report would flag overtakes from noise in many runs. Reading B: cumulatively across all runs, per model and lens. That needs a persistent store across runs that the spec does not name, and with a random pool each challenger model builds up data slowly. Q-30 ties the measure to bead coding-harness-qut1's per-model measure, but the spec never mentions qut1, so whether to reuse it or build a new measure is undecided. | Opus | in spec | — |
| S2-15 | [AMBIGUITY] | SPEC | spec | spec.md:331-333; decisions.md Q-17 | "Existing legacy snapshots retain their old semantics" can be read two ways. Reading A: the old runner semantics, looping until clean over the paid ladder (which reached ten rounds on 2026-10-23). Because this change replaces AGENTS.md's two-round house rule, legacy runs would lose that cap. Reading B: the Q-17 house rule (at most two rounds) still governs legacy runs. Under either reading, the spec does not say how a snapshot is recognised as legacy. Nor does it say whether the ladder and flash-swarm settings in `model-endpoints.yaml` stay live as a second authority beside `review_loop` (which criterion 4 refutes) or are frozen into the snapshot. | Opus | in spec | — |
| S2-16 | [AMBIGUITY] | SPEC | spec | spec.md:60-62 | "Early-ended or stopped changes are reported but do not count" can be read two ways. Reading A: "stopped" includes a change that reached the phase-6 limit and stopped with unresolved rows. Excluding those removes from calibration the changes where round 2 most clearly missed defects, which biases the report toward stopping. Reading B: "stopped" means a run that ended before any phase-6 verdict (aborted, waiting on a seat, abandoned); a phase-6 stop is a verdict, so it counts. The ten-change sample differs between the readings. | Opus | in spec | — |
| S2-17 | [AMBIGUITY] | SPEC | spec | spec.md:385-390, 115-121; research.md §(a) | The spec settles only a BLOCKER found outside its reporting lens, not lower severities. Reading A: reviewers report any severity outside their lens, and the accepted defect counts in the reporting lens's observation, inflating that lens's singletons with off-class captures. Reading B: it counts in its primary lens, where it is a capture by a seat outside that lens's two seats, which breaks the two-seat formulas of criterion 8. Reading C: reviewers report only BLOCKERs outside their lens (the research proposal), and other out-of-lens defects go unreported. The lens prompts and S, f1 and f2 differ under each reading. | Opus | in spec | — |
| S2-18 | MAJOR | SPEC | spec | spec.md:182-187, 331-332, 394-396 | Seat-failure handling leaves the state machine to the implementer. Undecided: how many retries of the same model come before substitution; in which order the declared substitutes are tried (list order or random, and whether the order is recorded); whether a failed challenger is replaced from the substitute list or by a new draw from the reachable pool; and what "completion waits" means. For the wait, the spec does not say which run state is left behind, what resumes it (a later invocation or a maintainer command), or whether there is a time limit before it is reported as stopped. | Opus | in spec | — |
| S2-19 | MAJOR | SPEC | spec | spec.md:210-214, 428-430 | Criterion 21 cannot go red in phase 4. It describes a weekly orchestrator action but names no artefact or command that produces the collection. Nothing in the record marks a row as "left standing" rather than fixed later in another repair, and nothing says when a week is closed. The refuting state is a clear style or maintainability MINOR from a closed ISO week that appears in no clean-up bead. No test can construct that input, so the criterion-ledger can only cite prose. | Opus | in spec | — |
| S2-20 | MINOR | SPEC | spec | spec.md:154-159 | Criterion 13 sorts MINORs into a closed list: logic, state, tests, security and false statements (repaired); maintainability and clear style (weekly); taste (PR limit). A MINOR outside the list has no rule, for example performance, a documentation omission that is not a false statement, or a scope or fidelity gap from the spec lens. The triage record, and any runner check on unrepaired rows that need repair, need a disposition for such rows. | Opus | in spec | — |
| S2-21 | MINOR | SPEC | spec | spec.md:108-113, 385-390 | One refutation of criterion 7, "unrelated defects grouped merely because they share a location or category", cannot go red unless the record stores mechanism, trigger and violated invariant as separate fields that a check compares. The detail calls grouping a human judgment and does not say whether these are structured fields or prose. Without them, no test input can tell a correct group from one grouped only by location. | Opus | in spec | — |
| S2-22 | MINOR | SPEC | spec | spec.md:161-165 | "The merge base with main" does not name a git ref. Locally, `main` can be stale or missing in a worktree branched from `origin/main`, while CI computes against the PR base. An unspecified ref produces exactly the refuting case "local and CI comparisons using different bases". | Opus | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1190 files, 5493 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1190 files, 5496 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-23

Spec fingerprint: sha256:95b8436d93235c76823609c3f27279d380f6a57b38b71878c92173c3814eb49b

Spec review commit: 816f21617ff7e6c89b8244e6b7c58362255c2b4c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S3-1 | MAJOR | SPEC | spec | spec.md:57-59, 286-310, 312-314; criteria 4, 5 | The contract lists sixteen keys and refuses unknown keys before any model call (criterion 5). But data the validator must check has no key. First, the family declarations ("model IDs have an explicit family in the policy"), including implementer models that sit in no pool, such as `glm-5.3-flash` and `gpt-6.1-terra`. Second, the lens definitions and each question's source: `lenses` holds only "declared lens IDs", and the spec does not say where they are declared. Third, the fixed seat's dated precision citation. Fourth, the decision and calibration-report references that `mode: live` requires. An implementer must invent where each lives: nested values inside the listed keys, extra keys, or another file such as `modelle_terms`. Extra keys are refuted by criterion 5's unknown-key rule, and another file by criterion 4's second authority. As written, no key can hold the live references, so `mode: live` can never pass validation. | Opus | in spec | — |
| S3-2 | [AMBIGUITY] | SPEC | spec | spec.md:307-308, 135-141, 502-507; decisions.md Q-11, Q-26 | `trigger` admits only `singleton_share`. Yet Q-11 says that after shadow "the better trigger decides from then on", and the `[DETAIL]` says the maintainer's decision "sets the winning rule". Reading A: this change builds only the singleton trigger. If the calibration report favours Chao or the jackknife remaining-defect count, adopting it is a later code change, and criterion 10's comparison can only move the threshold. Reading B: the estimator triggers must be accepted `trigger` values now, so the switch is the single edited value of Q-24 and Q-26. That reading needs a comparison rule for each estimator: Chao is undefined at f2=0, and at two seats jackknife completeness is a monotone function of the share. The validator's allowed values and the key tests differ between the readings. | Opus | in spec | — |
| S3-3 | [AMBIGUITY] | SPEC | spec | spec.md:48-49, 110-116, 260-271, 329-331, 197-202 | Terms define "accepted" as the orchestrator having taken a defect, and criteria 27 and 28 say a locationless row or a sixth MINOR is not "accepted". But the Policy contract has answer validation "drop" those rows, and criterion 7 requires the union to keep every source row. Reading A: the runner drops them before triage, so they are not union rows and are never triaged. A locationless BLOCKER is then never repaired, and the cap keeps the first five MINORs in answer order even when those are false and the sixth is real. Reading B: the orchestrator sees every row and may not take a non-conforming one. Those rows then count as triaged but not accepted, which lowers the model's accepted-row share under criterion 18, and the orchestrator chooses which five MINORs to take. The readings differ in the captures, the per-model shares and what happens to a locationless BLOCKER. | Opus | in spec | — |
| S3-4 | [AMBIGUITY] | SPEC | spec | spec.md:300-303, 312-314; model-endpoints.yaml:187-218 | The pools' initial value is "the admitted `opencode-go` `modelle` set", and the validator checks "all model references". Admission has an end date: `deepseek-v4.1-flash`'s terms reading is `valid_until: 2026-11-30`. Reading A: `fixed_model` and the pools are literal ID lists, validated as admitted at load. From 2026-12-01, unless the terms are re-read, every review refuses before any call (criterion 5). A model later added to `modelle` also reaches no pool until a second list is edited. Reading B: the pools refer to `modelle`, and admission is checked per run, like reachability. An expired model is then filtered out or treated as a failed seat and substituted (criterion 17), so the fixed seat changes silently and the fixed-versus-challenger comparison loses its baseline. The spec states neither rule. | Opus | in spec | — |
| S3-5 | [AMBIGUITY] | SPEC | spec | spec.md:57-59, 247-253, 302; model-endpoints.yaml:192, 209; docs/WORKFLOW.md:1057 | The free pool excludes "Codex", but the spec defines a family by weight origin, independent of endpoint. Codex's model `gpt-6.1-terra` is not in the `opencode-go` set. The OpenAI-weight models `gpt-6-luna` and `gpt-5.6-luna` are in it, and Codex writes the round-1 repair that the free round reads. Reading A: "Codex" means the endpoint or the model ID. The exclusion then removes nothing, and OpenAI-family models may review Codex's repair. Reading B: the OpenAI family is excluded. Those two models never sit, and the validator refuses a free pool that lists them. Criterion 25's "ineligible draw" differs between the readings. | Opus | in spec | — |
| S3-6 | [AMBIGUITY] | SPEC | spec | spec.md:478-482, 266-277; decisions.md Q-22 | A seat may need several physical calls, and "the MINOR cap and self-check apply to the consolidated seat answer". Q-22 puts the self-check "in its own context before it answers", but a consolidated answer exists in no single model context. Reading A: each chunked seat gets one more consolidation call that self-checks and ranks all chunk rows. That call has its own input bound, failure and retry, and the spec does not count it. Reading B: each chunk call self-checks its own rows, and the runner only concatenates them and applies the cap mechanically. The self-check then does not cover the consolidated answer, and the dropped MINORs are always those of the last chunks in diff order. The prompt text, the call count and which MINORs survive all differ. | Opus | in spec | — |
| S3-7 | [AMBIGUITY] | SPEC | spec | spec.md:296, 317, 85-89, 143-149, 483-485 | `lens_seats: 1` is a valid value, but two behaviours are undefined. First, the live trigger: the spec says "for one seat no overlap estimator is reported". Reading A: no share means no positive trigger, as for S=0, so a full change never gets the free round. Reading B: the share is f1/S = 1, so every lens with a finding triggers it. Second, the only seat is the fixed model. When the implementer is of the fixed model's family, criterion 3 forbids it as the sole reviewer. The contract does not say whether a challenger or substitute then takes the seat or the run refuses. The required effect test for this key cannot be written without both answers. | Opus | in spec | — |
| S3-8 | [AMBIGUITY] | SPEC | spec | spec.md:310, 173-181; decisions.md Q-5 | `phase6_rechecks: 0` is valid, but criterion 15 is written for "first review and one re-check", and Q-5's night exception is "a second re-check". Reading A: the night exception adds one check beyond the configured limit, so with 0 a night run may still re-check once. Reading B: the night exception exists only after an ordinary re-check, so with 0 it never applies. The required effect test for this key has no defined expected outcome. | Opus | in spec | — |
| S3-9 | MINOR | SPEC | spec | spec.md:297-298, 314-317 | `round_order` cannot meet the contract's rule that every key is changed to a valid alternative and its effect observed. Its only values are `focused` and `focused, free`, and it must hold at least `rounds` entries. With `rounds: 1`, both values run the focused round alone; with `rounds: 2`, only `focused, free` is valid. No valid change of `round_order` alone alters behaviour, and the single-value rejection rule does not apply either. The required test is therefore either vacuous or relies on a meaning the implementer invents. | Opus | in spec | — |
| S3-10 | [AMBIGUITY] | SPEC | spec | spec.md:247-253, 104-108; decisions.md Q-30; model-endpoints.yaml:583-587 | Q-30 draws the round-1 challenger at run preparation, but the spec does not say when the free round's three models are drawn. Reading A: at preparation, frozen with the run. By the time the free round starts, after the repair and its verification, the reachability data is hours old, so unavailable members go to retry and substitution. Reading B: at the free round's start, from a fresh availability report. The run then needs a second preparation and receipt part-way through (today's receipt expires after 900 seconds), and the seed record holds two draws. The command sequence and the recorded draw evidence differ. | Opus | in spec | — |
| S3-11 | MINOR | SPEC | spec | spec.md:458-465, 197-202 | The overtake check compares cumulative observations "since the fixed seat was set", but nothing records when that was. The citation date, 2026-11-08, is a measurement taken before any lens existed, and no key or run record dates a change of `fixed_model`. The spec also does not name where the cumulative per-lens counts are read from, while run evidence is released into each change's own `findings.md`. The implementer must invent the start of the window and the source of the counts. Until then, criterion 18's "missing challenger comparison" has no defined expected value to test against. | Opus | in spec | — |
| S3-12 | [AMBIGUITY] | SPEC | decisions | spec.md:70-75, 232-238, 295, 508-511; decisions.md Q-9, Q-10, Q-13, Q-24 | The validator "checks source citations", and the initial list "cites Q-13". Reading A: a question is valid when it cites Q-13 or a phase-6 row that resolves. A reworded or newly written question that cites Q-13 then passes, so "an unapproved initial list" can turn red only on a missing citation, and a lens added under Q-24 needs a phase-6 source for every question. Reading B: the fifteen approved texts are pinned, and any deviation refutes the criterion. Under this reading, rewording or removing a question needs an uncovered phase-6 finding (Q-9), and adding a whole lens with new questions under Q-24 needs a source rule the spec does not give. The validator and criterion 1's refuting fixture differ. | Opus | in spec | — |
| S3-13 | [AMBIGUITY] | SPEC | decisions | spec.md:158-164, 126-133, 218-223, 430; decisions.md Q-28, S2-20 | Criterion 13 defers "maintainability" MINORs, but it does not say whether that means the reporting lens or the nature of the defect, nor who assigns it. Two of the maintainability lens's questions, "Does the repair close the faulty mechanism across its callers?" and the one on "diverging copies", often surface behaviour defects. Reading A: every MINOR from that lens is deferred. A caller the repair left broken then waits for the weekly bead and does not block the minor-only early end. Reading B: the orchestrator classifies each row by its nature at triage. Such a row is then a logic MINOR that must be repaired before the early end applies. S2-20 ("unless the reviewer marks it") gives a third reading, in which the reporting reviewer's own label decides. | Opus | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1190 files, 5505 commits, 12 rules.

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1201 files, 5623 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1201 files, 5629 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-24

Spec fingerprint: sha256:e272206e7f38632f302310d07e2f562c0d3340aa8a389096d4a561cba47cc359

Spec review commit: e3df59e2e6d8bce3daaa97385b74c44baecbbfd4

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S4-1 | [AMBIGUITY] | SPEC | spec | spec.md:57-59, 478-482; scripts/stage2.py:12440-12444; docs/WORKFLOW.md:1096-1097 | The spec speaks of "the recorded phase-4 implementer" as one model. But `implement` runs up to three attempts: glm-5.3-flash, then a glm-5.3-flash retry, then claude-sonnet-5-5. Each later attempt keeps the edits of the earlier failed ones. So after two failed Flash attempts and an accepted Sonnet attempt, the reviewed diff holds code written by GLM and by Anthropic models. Reading A: the implementer is the model of the accepted attempt (Sonnet). Then glm-5.3-flash or glm-5.3, both in the challenger and free pools, may be the sole reviewer, or one of two GLM reviewers on a lens, of code GLM wrote. Reading B: every model whose attempt left edits counts. Then both GLM and Anthropic (claude-haiku-5-5 is in both pools) are limited to one seat, and with two restricted families a free-round roster of three distinct families may not be possible. Reading C: the model of the first route counts. S2-11 settles repair models only, not implement fallbacks. The family filter and criterion 3's refuting fixture differ under each reading. | Opus | in spec — decided by the maintainer, decisions.md Q-38 (2026-11-24) | — |
| S4-2 | [AMBIGUITY] | SPEC | spec | spec.md:342-344 | A failed challenger "is redrawn from remaining eligible reachable members of both the challenger pool and its lens substitute list". Reading A (union): any eligible reachable model on either list may replace it. Reading B (intersection): only a model on both lists may. When the two lists do not overlap, Reading B leaves no candidate, and a failed challenger sends the run into the waiting state and the five-hour stop. Reading A seats a replacement. The recorded draw population, and so the seed replay, also differs. | Opus | in spec — decided by the maintainer, decisions.md Q-39 (2026-11-24) | — |
| S4-3 | [AMBIGUITY] | SPEC | spec | spec.md:320-323, 333-337, 342-346 | At preparation, the contract gives a terms-expired seat 1 to the first eligible substitute and filters challengers by the availability report. It does not say what happens when seat 1 is admitted but the availability report says it is unreachable, for example because its quota is used up. Reading A: the roster is incomplete, so the run waits ("waits if a complete roster is unavailable") and stops after five hours, even though reachable substitutes exist. Reading B: an unreachable seat 1 is treated like an expired one, and its first eligible reachable substitute takes the seat, with the substitution reported. Reading C: seat 1 is called anyway, fails, is retried once and is then substituted, which costs two wasted calls per lens. Criterion 2's "unreported substitution" and criterion 17's retry-then-substitute order apply differently under each reading. | Opus | in spec — decided by the maintainer, decisions.md Q-40 (2026-11-24) | — |
| S4-4 | MAJOR | SPEC | spec | spec.md:299, 309, 334-336; model-endpoints.yaml:189-191, 223 | The contract gives an initial value for every key except each lens's `substitutes`. The `lenses` row names the five lenses and the Q-13 texts, but no substitute model, and it does not say whether an empty list is valid. That list decides who takes the fixed seat when it fails or its terms expire. `deepseek-v4.1-flash` is admitted only until 2026-11-30. From 2026-12-01, unless its terms are re-read, seat 1 of every lens goes to an undefined first substitute; with an empty list, every run waits and stops after five hours. The implementer would have to choose the replacement best-precision model for each lens, which Q-30 leaves to the maintainer. Separately, `free_substitutes` is to follow the "declared order" of the `opencode-go` `modelle` set, and that file declares the set's order meaningless ("A set: the order here does not count"). So the initial order of the free-round replacements is undefined as well. | Opus | in spec — decided by the maintainer, decisions.md Q-45 (2026-11-24) | — |
| S4-5 | MAJOR | SPEC | spec | spec.md:136-142, 498-513; decisions.md Q-11, S2-6 | Criterion 10 and the report `[DETAIL]` require, "for each candidate and threshold", the number of changes where the candidate would stop and how many of those had accepted pre-existing MAJOR/BLOCKER defects in round 2. The jackknife and Chao candidates are included. But criterion 8 defines only their totals, and S2-6 removed a jackknife quantity from the trigger only, not from the comparison. The implementer must invent three things: (1) which quantity a threshold applies to: the total S+f1/2, the remaining f1/2, or the completeness S/N̂ (at two seats the completeness is monotone in the singleton share, so its stop sets equal the share's and the comparison is empty); (2) the direction: whether a lens is re-reviewed above or below the threshold; (3) whether an undefined Chao value (f2=0) counts as stop or re-review. Each choice gives different would-stop sets. The single Q-11 comparison and the refutation "omitting would-stop MAJOR/BLOCKER misses" therefore have no defined expected value. | Opus | in spec — decided by the maintainer, decisions.md Q-45 (2026-11-24) | — |
| S4-6 | MAJOR | SPEC | spec | spec.md:99-103, 313-317, 514-520 | Criterion 5 is refuted by "an unapproved live threshold". The contract only requires `live_decision` to resolve to a dated maintainer decision. It does not say whether the validator reads the approved trigger, comparison and threshold from that decision and compares them with the configured values, or what machine-readable form would let it. Reading A: a resolving, dated reference counts as the approval. Then a decision approving 0.4 with `gt` beside a configuration of 0.6 with `ge` passes validation, and the refutation goes red only for a null or broken reference. Reading B: the decision must state the values in a parseable form that the validator matches, and the spec gives no such form. Either way, no fixture of an unapproved value under a valid reference can be built. | Opus | in spec — decided by the maintainer, decisions.md Q-45 (2026-11-24) | — |
| S4-7 | [AMBIGUITY] | SPEC | decisions | spec.md:159-165; decisions.md S2-20, S3-13, Q-35 | Criterion 13 has the orchestrator classify each MINOR "by the nature of the defect, not its reporting lens or reviewer label". S2-20, confirmed in the same Q-35 bundle as S3-13, says a MINOR outside the listed classes "is repaired unless the reviewer marks it maintainability, style or taste". Reading A (S2-20): the reviewer's label decides. A performance MINOR the reviewer labels style then goes to the weekly bead and does not block the minor-only early end. Reading B (the spec and S3-13): the orchestrator's classification decides. The same row is then repaired before the early end can apply. Both are recorded maintainer answers, so a criterion-13 fixture with a reviewer-labelled performance MINOR has opposite expected outcomes. | Opus | in spec — decided by the maintainer, decisions.md Q-41 (2026-11-24) | — |
| S4-8 | [AMBIGUITY] | SPEC | spec | spec.md:60-64, 127-134, 302 | Criterion 9 gives every eligible full change in shadow mode the free round, while `rounds: 1` "omits the free round". The spec does not say which rule wins. Reading A: `rounds` wins. Criterion 9 is then red whenever `rounds` is 1, and the required effect test for `rounds` contradicts it. Such a change also counts as a "complete shadow change", because no free-round seat was required. It enters the ten-change report as a would-stop with no round-2 misses, which biases calibration toward stopping. Reading B: shadow mode forces the free round, or the validator refuses `rounds: 1` as contradictory in shadow mode. The key then has no effect until live mode. The validator's contradiction rule and the ten-change count both depend on this choice. | Opus | in spec — decided by the maintainer, decisions.md Q-42 (2026-11-24) | — |
| S4-9 | [AMBIGUITY] | SPEC | spec | spec.md:201-206, 469-477, 483-489 | Out-of-lens rows are excluded from lens observations. Criterion 18's per-model, per-lens accepted-row share and unique yield, and the overtake comparison "on the same lens", do not say where such a row counts. Reading A: it counts for the reporting lens, so the share measures a model's precision when given that lens's questions, out-of-lens rows included. Reading B: it counts for its primary lens, or for no lens, as with observations. A model that often reports accepted defects outside its lens gets a different share under each reading. So the 20-row minimum and the overtake flag differ too. | Opus | in spec — decided by the maintainer, decisions.md Q-43 (2026-11-24) | — |
| S4-10 | MINOR | SPEC | spec | spec.md:347-349 | The rule "is reported stopped after five hours" names no starting point: the first failed attempt, the persisted waiting state, run preparation, or the start of the round. It also does not say what a stop means afterwards. A later invocation might still resume the run, might have to restart it with a fresh preparation, or might be refused. A fixture with a waiting state persisted at t0, the first failure earlier, and an invocation at t0+5h therefore has no defined expected outcome. | Opus | in spec — decided by the maintainer, decisions.md Q-45 (2026-11-24) | — |
| S4-11 | [AMBIGUITY] | SPEC | spec | spec.md:222-227, 534-539 | Criterion 21 assigns deferred rows to a closed ISO week, but `findings.md` rows have no date column and the spec names no date source. Reading A: a row belongs to the week it was triaged. Rows from a change still on its branch then belong to a closed week, and a clean-up PR would have to fix code that is not yet on main. Reading B: a row belongs to the week its change merges. Rows from an unmerged or abandoned change are then never collected. Row IDs such as `L1-2` also repeat across changes, so "source row IDs" need a change qualifier the spec does not name. The refuting case "an uncollected deferred source row omitted from the report" differs between the readings. | Opus | in spec — decided by the maintainer, decisions.md Q-44 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1201 files, 5640 commits, 12 rules.

Stage-2 call, 2026-12-03: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1402 files, 6549 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +44 -2
> - `docs/how-it-works.md` +18 -3
> - `docs/research/review-fewer-rounds-calibration.md` +79 -0
> - `plans/changes/review-fewer-rounds/plan.md` +30 -30
> - `plans/changes/review-fewer-rounds/spec.md` +5 -5
> - `scripts/check_review_formalities.py` +208 -0
> - `scripts/ci_gates.py` +16 -0
> - `scripts/stage2.py` +527 -39
> - `scripts/stage2_review_lenses.py` +722 -0
> - `scripts/stage2_review_policy.py` +622 -0
> - `tests/test_check_review_formalities.py` +136 -0
> - `tests/test_ci.py` +20 -0
> - `tests/test_stage2.py` +106 -0
> - `tests/test_stage2_review_lenses.py` +665 -0
> - `tests/test_stage2_review_policy.py` +379 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/check_review_formalities.py`, `scripts/stage2.py`, `scripts/stage2_review_lenses.py`, `scripts/stage2_review_policy.py`, `tests/test_check_review_formalities.py`, `tests/test_stage2_review_lenses.py`, `tests/test_stage2_review_policy.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2.py:14566:12: F821 Undefined name `secrets`
>       |
> 14564 |     implementers = _implementer_families(root, change, policy)
> 14565 |     reachable = _reachable_models(root, policy)
> 14566 |     seed = secrets.randbits(32)
>       |            ^^^^^^^ F821
> 14567 |     state = stage2_review_lenses.new_run_state(
> 14568 |         policy,
>       |
>
> scripts/stage2.py:14758:9: F821 Undefined name `secrets`
>       |
> 14756 |         frozen,
> 14757 |         _reachable_models(root, frozen),
> 14758 |         secrets.randbits(32),
>       |         ^^^^^^^ F821
> 14759 |         _implementer_families(root, change, frozen),
> 14760 |     )
>       |
>
> scripts/stage2_review_lenses.py:113:28: C416 Unnecessary set comprehension (rewrite using `set()`)
>     |
> 111 |     problems: list[str] = []
> 112 |     answers = [json.dumps(seat.get("rows"), sort_keys=True) for seat in seats if seat.get("status") == "done"]
> 113 |     if len(answers) != len({answer for answer in answers}):
>     |                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ C416
> 114 |         problems.append("two seats of one lens returned the same answer; the seats are not independent")
> 115 |     return problems
>     |
>     = help: Rewrite using `set()`
>
> scripts/stage2_review_policy.py:367:16: UP038 Use `X | Y` in `isinstance` call instead of `(X, Y)`
>     |
> 365 |                 )
> 366 |         threshold = approval.get("threshold")
> 367 |         if not isinstance(threshold, (int, float)) or isinstance(threshold, bool):
>     |                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ UP038
> 368 |             problems.append(f"live_decision: review_loop_approval.threshold is {threshold!r}, not a number")
> 369 |         elif policy.get("threshold") != threshold:
>     |
>     = help: Convert to `X | Y`
>
> scripts/stage2_review_policy.py:418:12: UP038 Use `X | Y` in `isinstance` call instead of `(X, Y)`
>     |
> 416 |             problems.append(f"{key}: must be one of {', '.join(allowed)}, got {policy[key]!r}")
> 417 |     threshold = policy["threshold"]
> 418 |     if not isinstance(threshold, (int, float)) or isinstance(threshold, bool) or not 0 <= threshold <= 1:
>     |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ UP038
> 419 |         problems.append(f"threshold: must be a number in [0, 1], got {threshold!r}")
> 420 |     for key in NULLABLE_KEYS:
>     |
>     = help: Convert to `X | Y`
>
> scripts/stage2_review_policy.py:502:5: SIM102 Use a single `if` statement instead of nested `if` statements
>     |
> 500 |               if not path.exists():
> 501 |                   problems.append(f"seat1_citation.source: {source} does not resolve to a repository file")
> 502 | /     if since and isinstance(citation, dict) and isinstance(citation.get("date"), str):
> 503 | |         if citation["date"] > since:
>     | |____________________________________^ SIM102
> 504 |               problems.append(
> 505 |                   f"seat1_citation.date {citation['date']} is after seat1_since {since}; "
>     |
>     = help: Combine `if` statements using `and`
>
> Found 6 errors.
> No fixes available (4 hidden fixes can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-12-04: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1409 files, 6555 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/review-fewer-rounds/plan.md` +29 -29
> - `scripts/stage2.py` +27 -11
> - `scripts/stage2_review_lenses.py` +13 -3
> - `scripts/stage2_review_policy.py` +12 -8
> - `tests/test_check_review_formalities.py` +5 -3
> - `tests/test_stage2.py` +49 -1
> - `tests/test_stage2_review_lenses.py` +12 -2
> - `tests/test_stage2_review_policy.py` +3 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2_review_policy.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>         pin_review_policy(world.root / "model-endpoints.yaml")
>         first_lens = stage2_review_policy.APPROVED_IDS[0]
>         (world.root / "src" / "leak.txt").write_text(LEAK, encoding="utf-8")
>         assert world.run("review-loop") == 2
>         assert world.reviews("pi") == [], "a reviewer call started despite the leak"
>         assert not world.record().exists(), "a refused snapshot wrote a record"
>         (world.root / "src" / "leak.txt").unlink()
>         world.script(
>             pi=[
>                 {"model": "deepseek-v4.1-flash", "stdout": rows(1)},
>                 {"model": "mimo-v2.6-flash", "stdout": rows(1, "M")},
>                 {"model": "mimo-v2.6-pro", "stdout": rows(1, "P")},
>             ]
>         )
> >       assert world.run("review-loop") == 0
> E       AssertionError: assert 2 == 0
> E        +  where 2 = run('review-loop')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4869/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:2382: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> BLOCK (2):
>   - src/leak.txt:1 - rule 'planted' matches (length 15)
>       The matched text is not shown. Open the place, remove or replace the value, run the check again.
>   - prompt text prompt:167 - rule 'planted' matches (length 15)
>       The matched text is not shown. Open the place, remove or replace the value, run the check again.
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> refused: the leak check is not clean; the call does not start.
> refused: no refreshed provider definitions accompany the reviewer call for deepseek-v4.1-flash; its destination cannot be assessed and the call does not start.
> _______ test_the_free_round_reads_the_whole_diff_without_lens_questions ________
> [gw2] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/review-fewer-rounds/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4869/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def test_the_free_round_reads_the_whole_diff_without_lens_questions(world: World) -> None:
>         """The free second round reads the whole post-repair diff and carries no lens prompt (criteria 9, 25).
>     
>         The class flip makes a plans/ hunk part of the change diff; the legacy
>         implementation-only free diff filters that file out, so its presence in a
>         free-round prompt is the whole-diff evidence. The reachable pool offers two
>         distinct families, so the round seats two models and reports the shortfall
>         instead of filling it.
>         """
>         pin_review_policy(world.root / "model-endpoints.yaml")
>         research = world.root / "plans" / "changes" / "demo" / "research.md"
>         research.write_text(
>             research.read_text(encoding="utf-8").replace("class: bounded", "class: feature"), encoding="utf-8"
>         )
>     
>         def seat_steps() -> list[dict]:
>             return [
>                 {"model": "deepseek-v4.1-flash", "stdout": rows(1)},
>                 {"model": "mimo-v2.6-flash", "stdout": rows(1, "M")},
>                 {"model": "mimo-v2.6-pro", "stdout": rows(1, "P")},
>             ]
>     
>         for _ in stage2_review_policy.APPROVED_IDS:
>             world.script(pi=seat_steps())
> >           assert world.run("review-loop") == 0
> E           AssertionError: assert 2 == 0
> E            +  where 2 = run('review-loop')
> E            +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4869/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:2436: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> refused: no refreshed provider definitions accompany the reviewer call for mimo-v2.6-pro; its destination cannot be assessed and the call does not start.
> =========================== short test summary info ============================
> FAILED tests/test_stage2_review_policy.py::test_addition_source_and_frozen_runs
> FAILED tests/test_stage2.py::test_focused_calls_keep_admission_and_leak_checks
> FAILED tests/test_stage2.py::test_the_free_round_reads_the_whole_diff_without_lens_questions
> 3 failed, 39 passed in 8.91s
> ```

Stage-2 call, 2026-12-04: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1409 files, 6556 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +6 -0
> - `tests/test_stage2_review_policy.py` +4 -4
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> _______ test_the_free_round_reads_the_whole_diff_without_lens_questions ________
> [gw2] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/review-fewer-rounds/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def test_the_free_round_reads_the_whole_diff_without_lens_questions(world: World) -> None:
>         """The free second round reads the whole post-repair diff and carries no lens prompt (criteria 9, 25).
>     
>         The class flip makes a plans/ hunk part of the change diff; the legacy
>         implementation-only free diff filters that file out, so its presence in a
>         free-round prompt is the whole-diff evidence. The reachable pool offers two
>         distinct families, so the round seats two models and reports the shortfall
>         instead of filling it.
>         """
>         pin_review_policy(world.root / "model-endpoints.yaml")
>         research = world.root / "plans" / "changes" / "demo" / "research.md"
>         research.write_text(
>             research.read_text(encoding="utf-8").replace("class: bounded", "class: feature"), encoding="utf-8"
>         )
>     
>         def seat_steps() -> list[dict]:
>             return [
>                 {"model": "deepseek-v4.1-flash", "stdout": rows(1)},
>                 {"model": "mimo-v2.6-flash", "stdout": rows(1, "M")},
>                 {"model": "mimo-v2.6-pro", "stdout": rows(1, "P")},
>             ]
>     
>         for _ in stage2_review_policy.APPROVED_IDS:
>             world.script(pi=seat_steps())
>             assert world.run("review-loop") == 0
>             decide_record(world, status="rejected — noise")
>         world.script(pi=seat_steps())
>         assert world.run("review-loop") == 0
>         state = json.loads(stage2.STATE_LINE.search(world.record().read_text(encoding="utf-8")).group(1))
> >       assert [key for key in state["consumed"] if key.startswith("lens:")] == [
>             f"lens:{lens_id}" for lens_id in stage2_review_policy.APPROVED_IDS
>         ]
> E       AssertionError: assert ['lens:spec-f...-as-evidence'] == ['lens:spec-f...ntainability']
> E         
> E         At index 2 diff: 'lens:maintainability' != 'lens:state-retry-and-abort'
> E         Use -v to get more diff
>
> tests/test_stage2.py:2441: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 1 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw2/test_the_free_round_reads_the_0/state/coding-harness/stage2/demo@9c83428d/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 2 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw2/test_the_free_round_reads_the_0/state/coding-harness/stage2/demo@9c83428d/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 3 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw2/test_the_free_round_reads_the_0/state/coding-harness/stage2/demo@9c83428d/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 4 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw2/test_the_free_round_reads_the_0/state/coding-harness/stage2/demo@9c83428d/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 5 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw2/test_the_free_round_reads_the_0/state/coding-harness/stage2/demo@9c83428d/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 6 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4872/popen-gw2/test_the_free_round_reads_the_0/state/coding-harness/stage2/demo@9c83428d/loop.md: 2 rows from 2 of 2 members
> ----------------------------- Captured stderr call -----------------------------
> review-loop: the free round seats 2 of 3 distinct families; the reachable pool has no further eligible family (shortfall reported, not filled).
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_focused_calls_keep_admission_and_leak_checks
> FAILED tests/test_stage2.py::test_the_free_round_reads_the_whole_diff_without_lens_questions
> 2 failed, 40 passed in 12.42s
> ```

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1417 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6571 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +4 -4
> - `scripts/stage2.py` +3 -6
> - `scripts/stage2_review_lenses.py` +16 -0
> - `tests/test_stage2_review_lenses.py` +65 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 95 lines of this gate left out …]
> ........................................................................ [ 84%]
> ........................................................................ [ 85%]
> ........................................................................ [ 86%]
> ........................................................................ [ 87%]
> ........................................................................ [ 88%]
> ........................................................................ [ 89%]
> ........................................................................ [ 90%]
> ........................................................................ [ 91%]
> ........................................................................ [ 92%]
> ........................................................................ [ 93%]
> ........................................................................ [ 93%]
> ........................................................................ [ 94%]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> ..............................................                           [100%]
> =================================== FAILURES ===================================
> _____________ test_the_loop_doctrine_names_both_swarms_until_clean _____________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_the_loop_doctrine_names_both_swarms_until_clean() -> None:
>         """Criterion 15: the live text agrees on both swarms, live discovery, the stops and the brake - no old cap."""
>         texts = {
>             "workflow": section(WORKFLOW.read_text(encoding="utf-8"), "### The review loop (phase 4b)"),
>             "runner": (REPO_ROOT / "scripts" / "stage2.py").read_text(encoding="utf-8"),
>             "template": (REPO_ROOT / "templates" / "findings.md").read_text(encoding="utf-8"),
>             "agents": (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8"),
>         }
> >       assert loop_doctrine_problems(**texts) == []
> E       assert ["the workflo...und is clean"] == []
> E         
> E         Left contains one more item: "the workflow's loop section lacks until a round is clean"
> E         Use -v to get more diff
>
> tests/test_stage2.py:12954: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=55616) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29248: DeprecationWarning: This process (pid=55621) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_the_loop_doctrine_names_both_swarms_until_clean
> 1 failed, 7876 passed, 17 skipped, 6 warnings in 1585.92s (0:26:25)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76360 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T020712610508Z-8264e887.md
> ````

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6578 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +5 -4
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [leerprobe] $ python3 scripts/kit/probe.py --strict
> BLOCK (1):
>   - 1 red case(s) without a declared reason
>       tests.test_ci::test_formality_gate_uses_same_merge_base_locally_and_in_ci
>       
>       Add them with: python3 scripts/kit/probe.py --messen
>
> INFO  (1):
>   - 1663 of 1710 cases carry into a foreign repository (97 %)
>       mechanismus 129 · bestand 1288 file(s)
>
> BLOCK (1), repeated last:
>   - 1 red case(s) without a declared reason
> ── [leerprobe] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76410 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T020712610508Z-8264e887.md
> ````

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6586 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6588 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T034246829195Z-7c35a2a9.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6588 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T034246829195Z-7c35a2a9.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6588 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +10 -4
> - `scripts/ci_gates.py` +1 -1
> - `scripts/stage2.py` +386 -31
> - `scripts/stage2_review_lenses.py` +447 -29
> - `tests/test_stage2.py` +165 -0
> - `tests/test_stage2_review_lenses.py` +141 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2.py:15489:16: UP038 Use `X | Y` in `isinstance` call instead of `(X, Y)`
>       |
> 15487 |             "order": [],
> 15488 |         }
> 15489 |         if not isinstance(failure, (MalformedAnswer, AdmissionRefused)) and monotonic_now() < deadline:
>       |                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ UP038
> 15490 |             say(f"{member} failed: {failure}; retried once on the same input")
> 15491 |             log["retried"] = True
>       |
>       = help: Convert to `X | Y`
>
> scripts/stage2_review_lenses.py:1004:21: C416 Unnecessary dict comprehension (rewrite using `dict()`)
>      |
> 1002 |         "kind": "summary",
> 1003 |         "eligible": len(exported),
> 1004 |         "excluded": {name: reasons for name, reasons in sorted(excluded.items(), key=lambda item: str(item[0]))},
>      |                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ C416
> 1005 |         "zero_finding_lenses": sorted(zero),
> 1006 |         "thresholds": thresholds,
>      |
>      = help: Rewrite using `dict()`
>
> Found 2 errors.
> No fixes available (2 hidden fixes can be enabled with the `--unsafe-fixes` option).
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-3-20261204T034246829195Z-7c35a2a9.md
> ```

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6589 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6589 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6589 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1417 files, 6589 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1417 files, 6589 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1417 files, 6589 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6591 commits, 12 rules.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6591 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/check_review_formalities.py` +14 -1
> - `scripts/stage2.py` +15 -15
> - `scripts/stage2_review_policy.py` +15 -4
> - `tests/test_check_review_formalities.py` +9 -0
> - `tests/test_stage2.py` +21 -0
> - `tests/test_stage2_review_policy.py` +16 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-1: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T041156979967Z-c49fe192.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6593 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T041156979967Z-c49fe192.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6601 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6604 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 1 · route codex — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6604 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T084501247785Z-6459ebc4.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6605 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T084501247785Z-6459ebc4.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6606 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6614 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6614 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6614 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6614 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6614 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1417 files, 6615 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6615 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6615 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6615 commits, 12 rules.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6615 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +2 -4
> - `tests/test_stage2_review_lenses.py` +30 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L3-1: no fixed line
> - L3-2: no fixed line
> - L3-3: no fixed line
> - L3-4: no fixed line
> - L3-9: no fixed line
> - L3-10: no fixed line
> - L3-11: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T101306242121Z-0b2e8375.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6615 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +9 -1
> - `tests/test_stage2.py` +22 -0
> - `tests/test_stage2_review_lenses.py` +13 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L3-1: no fixed line
> - L3-2: no fixed line
> - L3-3: no fixed line
> - L3-4: no fixed line
> - L3-10: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T101306242121Z-0b2e8375.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6615 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +15 -5
> - `scripts/stage2.py` +463 -133
> - `scripts/stage2_availability.py` +6 -5
> - `tests/test_stage2.py` +98 -0
> - `tests/test_stage2_review_lenses.py` +118 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .................................F....                                   [100%]
> =================================== FAILURES ===================================
> ________________ test_an_aborted_round_keeps_its_answered_seats ________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5006/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10b3f0f80>
>
>     def test_an_aborted_round_keeps_its_answered_seats(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>         """L3-1, criterion 6: a round that aborts after a seat answered saves that answer; the resume skips it.
>     
>         Seat 1 answers, the challenger fails, and its retry aborts the round. Planted
>         fault: the answer lives only in the aborted call, so the next invocation
>         calls seat 1 again.
>         """
>         pin_review_policy(world.root / "model-endpoints.yaml")
>         batches: list[list[str]] = []
>     
>         def answered(_ctx, members, _prompts, _key, **_options):
>             batches.append(list(members))
>             if len(batches) == 1:
>                 return {
>                     member: rows(1, "A") if member == "deepseek-v4.1-flash" else stage2.CallFailed("pi call failed")
>                     for member in members
>                 }
>             if len(batches) == 2:
>                 raise stage2.CallFailed("the connection dropped during the retry")
>             return {member: rows(1, "B") for member in members}
>     
>         monkeypatch.setattr(stage2, "run_swarm", answered)
>         world.script(pi=[{"stdout": "No finding."}])
>         assert world.run("review-loop") != 0, "the aborted round reported success"
>         assert "deepseek-v4.1-flash" in batches[0]
>         called_before = len(batches)
>         world.script(pi=[{"stdout": "No finding."}])
>         assert world.run("review-loop") == 0
>         resumed = [model for batch in batches[called_before:] for model in batch]
>         assert resumed, "the resumed round called no seat"
> >       assert "deepseek-v4.1-flash" not in resumed, "the resumed round called a seat that had answered"
> E       AssertionError: the resumed round called a seat that had answered
> E       assert 'deepseek-v4.1-flash' not in ['deepseek-v4.1-flash', 'mimo-v2.6-pro']
>
> tests/test_stage2.py:38014: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 1 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5006/popen-gw2/test_an_aborted_round_keeps_it0/state/coding-harness/stage2/demo@279ab59a/loop.md: 2 rows from 2 of 2 members
> ----------------------------- Captured stderr call -----------------------------
> review-loop: mimo-v2.6-pro failed: pi call failed; retried once on the same input
> failed: the connection dropped during the retry
> review-loop: Notice: the input changed since an earlier attempt of this round; its saved answers are discarded and every seat reads the current input.
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_an_aborted_round_keeps_its_answered_seats
> 1 failed, 37 passed in 12.78s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-3-20261204T101306242121Z-0b2e8375.md
> ```

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6616 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6616 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-04

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L4-4 — `model-endpoints.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L4-4 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/review-fewer-rounds@d35d7797/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6617 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T130701804921Z-a4f103a0.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6617 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +5 -0
> - `scripts/stage2_review_lenses.py` +5 -1
> - `tests/test_stage2.py` +12 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L4-1: no fixed line
> - L4-3: no fixed line
> - L4-5: no fixed line
> - L4-6: no fixed line
> - L4-7: no fixed line
> - L4-9: no fixed line
> - L4-10: no fixed line
> - L4-11: no fixed line
> - L4-14: no fixed line
> - L4-16: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T130701804921Z-a4f103a0.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6621 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6624 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6624 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6624 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6624 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6624 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6629 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1417 files, 6629 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6629 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6630 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6630 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6631 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6632 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-04

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L5-3 — `docs/adr/0027-focused-review-with-a-shadow-period.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L5-3 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/review-fewer-rounds@d35d7797/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6632 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/how-it-works.md` +4 -4
> - `scripts/check_review_formalities.py` +6 -6
> - `scripts/run_report.py` +2 -0
> - `scripts/stage2_review_lenses.py` +12 -42
> - `tests/test_check_review_formalities.py` +6 -0
> - `tests/test_stage2_review_lenses.py` +19 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `scripts/check_review_formalities.py`, `scripts/run_report.py`, `scripts/stage2_review_lenses.py`, `tests/test_stage2_review_lenses.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_stage2_review_lenses.py:1085:54: ARG005 Unused lambda argument: `counts`
>      |
> 1083 | def test_overlap_delegates_to_seat_panel(monkeypatch) -> None:
> 1084 |     expected = {"sentinel": True}
> 1085 |     monkeypatch.setattr(lenses, "seat_panel", lambda counts, seats: expected)
>      |                                                      ^^^^^^ ARG005
> 1086 |     assert lenses.overlap_diagnostics([1, 2, 1]) is expected
>      |
>
> tests/test_stage2_review_lenses.py:1085:62: ARG005 Unused lambda argument: `seats`
>      |
> 1083 | def test_overlap_delegates_to_seat_panel(monkeypatch) -> None:
> 1084 |     expected = {"sentinel": True}
> 1085 |     monkeypatch.setattr(lenses, "seat_panel", lambda counts, seats: expected)
>      |                                                              ^^^^^ ARG005
> 1086 |     assert lenses.overlap_diagnostics([1, 2, 1]) is expected
>      |
>
> tests/test_stage2_review_lenses.py:1091:90: ARG005 Unused lambda argument: `args`
>      |
> 1089 | def test_substitution_uses_shared_family_rule(monkeypatch) -> None:
> 1090 |     pol = mini_policy()
> 1091 |     monkeypatch.setattr(lenses.stage2_review_policy, "sole_seat_family_problem", lambda *args: "shared rule")
>      |                                                                                          ^^^^ ARG005
> 1092 |     assert "shared rule" in lenses.substitution_problems([{"model": pol["seat1_model"]}], pol, set())
>      |
>
> Found 3 errors.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T191507615946Z-28a186bc.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6632 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/check_review_formalities.py` +3 -16
> - `scripts/stage2.py` +46 -8
> - `scripts/stage2_review_lenses.py` +3 -36
> - `tests/test_stage2_review_lenses.py` +30 -12
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 8168 lines of this gate left out …]
> FAILED tests/test_stage2.py::test_a_stage_retirement_over_a_lost_record_is_refused
> FAILED tests/test_stage2.py::test_a_lost_record_after_a_failed_attempt_still_stops_the_loop
> FAILED tests/test_stage2.py::test_a_continued_run_needs_a_verdict_after_the_last_release
> FAILED tests/test_stage2.py::test_the_next_round_waits_for_the_repair - KeyEr...
> FAILED tests/test_stage2.py::test_every_prompt_asks_to_read_nothing_outside
> FAILED tests/test_stage2.py::test_the_review_loop_launches_pi_isolated - KeyE...
> FAILED tests/test_stage2.py::test_a_rate_limited_free_round_moves_on_to_the_flash_swarm
> FAILED tests/test_stage2.py::test_a_failed_stage_after_the_drop_names_the_drop
> FAILED tests/test_stage2.py::test_round_three_starts_after_a_fixed_round_two_row
> FAILED tests/test_stage2.py::test_a_model_without_the_cost_value_is_named_in_the_record_and_on_stderr
> FAILED tests/test_stage2.py::test_a_failed_flash_member_is_replaced_by_the_cheapest_unconsumed_rung
> FAILED tests/test_stage2.py::test_replacements_run_down_the_ladder_each_model_once
> FAILED tests/test_stage2.py::test_an_expired_round_starts_no_replacement_and_consumes_no_stage
> FAILED tests/test_stage2.py::test_a_spent_ladder_leaves_the_failed_member_named
> FAILED tests/test_stage2.py::test_a_flash_swarm_that_is_not_the_three_cheapest_gets_a_notice
> FAILED tests/test_stage2.py::test_empty_free_diff_skips_to_paid_models[review-loop]
> FAILED tests/test_stage2.py::test_ineligible_flash_member_is_named_and_skipped[deepseek-v4.1-flash]
> FAILED tests/test_stage2.py::test_ineligible_flash_member_is_named_and_skipped[undeclared-paid]
> FAILED tests/test_stage2.py::test_reviewer_words_cannot_count_as_rounds[False]
> FAILED tests/test_stage2.py::test_origin_history_check_is_limited_to_repair_targets
> FAILED tests/test_stage2.py::test_reviewer_words_cannot_count_as_rounds[True]
> FAILED tests/test_stage2.py::test_first_paid_rung_names_missing_cost_when_flash_is_skipped
> FAILED tests/test_stage2.py::test_refreshed_model_definitions_reach_each_launch[review-loop-0]
> FAILED tests/test_stage2.py::test_refreshed_model_definitions_reach_each_launch[review-loop-946684800000]
> FAILED tests/test_stage2.py::test_refreshed_model_definitions_reach_each_launch[prepare-loop-0]
> FAILED tests/test_stage2.py::test_refreshed_model_definitions_reach_each_launch[prepare-loop-946684800000]
> FAILED tests/test_stage2.py::test_a_replacement_the_deadline_stopped_is_not_consumed
> FAILED tests/test_stage2.py::test_a_replacement_admitted_after_the_deadline_is_not_started
> FAILED tests/test_stage2.py::test_a_deadline_stop_names_the_round_limit - Key...
> FAILED tests/test_stage2.py::test_a_free_round_over_a_cut_file_is_never_clean
> FAILED tests/test_stage2.py::test_review_diff_4000_cut_record - KeyError: 'le...
> FAILED tests/test_stage2.py::test_a_refused_flash_replacement_is_named_and_the_round_kept
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[expired]
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[skipped]
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[malformed date]
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[missing date]
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[removed]
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[excluded]
> FAILED tests/test_stage2.py::test_expired_rungs_count_as_consumed_for_next_step[training]
> FAILED tests/test_stage2.py::test_flash_eligibility_for_consumed_ladder - Key...
> FAILED tests/test_stage2.py::test_review_loop_invalidates_previous_instruction
> FAILED tests/test_stage2_availability.py::test_paid_review_can_start_without_a_free_candidate
> FAILED tests/test_stage2.py::test_stage_selection_passes_over_inadmissible_rung_and_replaces_inadmissible_flash
> FAILED tests/test_stage2_go_access.py::test_notices_are_kept_and_sanitised[False]
> FAILED tests/test_stage2_go_access.py::test_notices_are_kept_and_sanitised[True]
> FAILED tests/test_stage2.py::test_a_leak_refusal_for_a_replacement_stops_the_run
> FAILED tests/test_stage2.py::test_a_flash_member_malformed_twice_is_still_replaced
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warnings_print_before_a_refused_call[review-expired]
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warnings_print_before_a_refused_call[review-leak]
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warning_window_on_preparation_and_review
> FAILED tests/test_stage2_terms_expiry.py::test_saved_admission_cannot_authorize_an_expired_call
> FAILED tests/test_stage2_terms_expiry.py::test_paid_retries_and_replacements_recheck_expiry
> FAILED tests/test_stage2_terms_expiry.py::test_paid_calls_recheck_expiry_after_leak_scan[retry]
> FAILED tests/test_stage2_terms_expiry.py::test_paid_calls_recheck_expiry_after_leak_scan[replacement]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-11-04-review]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-10-31-review]
> 86 failed, 7831 passed, 17 skipped, 6 warnings in 1573.97s (0:26:13)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76622 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T191507615946Z-28a186bc.md
> ````

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6636 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/how-it-works.md` +1 -1
> - `scripts/stage2.py` +4 -1
> - `tests/test_stage2_review_lenses.py` +10 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L5-4: tests/test_stage2_review_lenses.py::test_focused_snapshot_uses_policy_seat_plan: the call of `tests/test_stage2_review_lenses.py::test_focused_snapshot_uses_policy_seat_plan` failed with Refused, which is neither Python's AssertionError nor pytest's own failed outcome (pytest.fail.Exception)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-3-20261204T191507615946Z-28a186bc.md
> ```

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6643 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6646 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6646 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-04

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L6-7 — `AGENTS.md` — runner-held path
- L6-20 — `AGENTS.md` — runner-held path
- L6-28 — `docs/adr/0027-focused-review-with-a-shadow-period.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L6-7, L6-20, L6-28 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/review-fewer-rounds@d35d7797/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6648 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +11 -14
> - `plans/changes/review-fewer-rounds/decisions.md` +4 -4
> - `scripts/check_review_formalities.py` +9 -3
> - `scripts/stage2_review_lenses.py` +9 -3
> - `scripts/stage2_review_policy.py` +1 -1
> - `tests/test_check_review_formalities.py` +17 -0
> - `tests/test_stage2_review_lenses.py` +32 -4
> - `tests/test_stage2_review_policy.py` +9 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_check_review_formalities.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_review_lenses.py`, `tests/test_stage2_review_policy.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ........................................................................ [  6%]
> ........................................................................ [ 12%]
> ........................................................................ [ 18%]
> .................................................................F...... [ 24%]
> ........................................................................ [ 30%]
> ........................................................................ [ 36%]
> ........................................................................ [ 42%]
> ........................................................................ [ 48%]
> ........................................................................ [ 54%]
> ........................................................................ [ 60%]
> ........................................................................ [ 66%]
> ........................................................................ [ 72%]
> ........................................................................ [ 78%]
> ........................................................................ [ 84%]
> ........................................................................ [ 90%]
> ........................................................................ [ 96%]
> .......................................                                  [100%]
> =================================== FAILURES ===================================
> ________________ test_every_model_in_the_routing_table_resolves ________________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_every_model_in_the_routing_table_resolves() -> None:
>         """The doctrine names models too, and they must resolve as well.
>     
>         Otherwise the rule holds for agent definitions and not for the table from
>         which a person picks a model.
>         """
>         text = WORKFLOW.read_text(encoding="utf-8")
>         tabelle = routing_models(text)
>         assert tabelle, "no model found in the routing of docs/WORKFLOW.md (RB-G7)"
>         # The table names display names ("Haiku 4.5"), the declaration ids.
>         ids = zugelassene_modelle()
>         for anzeige in tabelle:
>             if anzeige in {"the ladder", "the swarms, then the ladder", "none (a local command)"}:
>                 continue  # a local command has no model; ladder ids are checked in the endpoint declaration
>             if anzeige == "the research swarm":
>                 # No single model id: the swarm is a declared role roster. The row
>                 # resolves only while the declaration itself is complete and every
>                 # id it names sits on its declared endpoint.
>                 assert swarm_block_problems(_erklaerung()) == [], (
>                     "docs/WORKFLOW.md routes to 'the research swarm', but the declared swarm is incomplete"
>                 )
>                 continue
> >           assert _loest_auf(anzeige, ids), (
>                 f"docs/WORKFLOW.md routes to '{anzeige}', which no endpoint lists. "
>                 f"Looked for: {' or '.join(sorted(_kandidaten(anzeige)))}"
>             )
> E           AssertionError: docs/WORKFLOW.md routes to 'focused lenses, then at most one free round', which no endpoint lists. Looked for: claude-focused-lenses,-then-at-most-one-free-round or focused-lenses,-then-at-most-one-free-round
> E           assert False
> E            +  where False = _loest_auf('focused lenses, then at most one free round', {'beam-free', 'claude-haiku-5-5', 'claude-opus-5', 'claude-opus-5-5', 'claude-sonnet-5', 'claude-sonnet-5-5', ...})
>
> tests/test_model_endpoints.py:300: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_endpoints.py::test_every_model_in_the_routing_table_resolves
> 1 failed, 1190 passed in 510.00s (0:08:29)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T215634888385Z-579b59c9.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6650 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/check_review_formalities.py` +3 -1
> - `tests/test_check_review_formalities.py` +14 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .....F........................................                           [100%]
> =================================== FAILURES ===================================
> ________________ test_every_model_in_the_routing_table_resolves ________________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_every_model_in_the_routing_table_resolves() -> None:
>         """The doctrine names models too, and they must resolve as well.
>     
>         Otherwise the rule holds for agent definitions and not for the table from
>         which a person picks a model.
>         """
>         text = WORKFLOW.read_text(encoding="utf-8")
>         tabelle = routing_models(text)
>         assert tabelle, "no model found in the routing of docs/WORKFLOW.md (RB-G7)"
>         # The table names display names ("Haiku 4.5"), the declaration ids.
>         ids = zugelassene_modelle()
>         for anzeige in tabelle:
>             if anzeige in {"the ladder", "the swarms, then the ladder", "none (a local command)"}:
>                 continue  # a local command has no model; ladder ids are checked in the endpoint declaration
>             if anzeige == "the research swarm":
>                 # No single model id: the swarm is a declared role roster. The row
>                 # resolves only while the declaration itself is complete and every
>                 # id it names sits on its declared endpoint.
>                 assert swarm_block_problems(_erklaerung()) == [], (
>                     "docs/WORKFLOW.md routes to 'the research swarm', but the declared swarm is incomplete"
>                 )
>                 continue
> >           assert _loest_auf(anzeige, ids), (
>                 f"docs/WORKFLOW.md routes to '{anzeige}', which no endpoint lists. "
>                 f"Looked for: {' or '.join(sorted(_kandidaten(anzeige)))}"
>             )
> E           AssertionError: docs/WORKFLOW.md routes to 'focused lenses, then at most one free round', which no endpoint lists. Looked for: claude-focused-lenses,-then-at-most-one-free-round or focused-lenses,-then-at-most-one-free-round
> E           assert False
> E            +  where False = _loest_auf('focused lenses, then at most one free round', {'beam-free', 'claude-haiku-5-5', 'claude-opus-5', 'claude-opus-5-5', 'claude-sonnet-5', 'claude-sonnet-5-5', ...})
>
> tests/test_model_endpoints.py:300: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_endpoints.py::test_every_model_in_the_routing_table_resolves
> 1 failed, 45 passed in 7.26s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T215634888385Z-579b59c9.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6650 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6652 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +18 -3
> - `tests/test_stage2_review_lenses.py` +23 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 91 lines of this gate left out …]
> ........................................................................ [ 80%]
> ........................................................................ [ 81%]
> ........................................................................ [ 82%]
> ........................................................................ [ 83%]
> ........................................................................ [ 84%]
> ........................................................................ [ 85%]
> ........................................................................ [ 86%]
> ........................................................................ [ 87%]
> ........................................................................ [ 87%]
> ........................................................................ [ 88%]
> ........................................................................ [ 89%]
> ........................................................................ [ 90%]
> ........................................................................ [ 91%]
> ........................................................................ [ 92%]
> ........................................................................ [ 93%]
> ........................................................................ [ 94%]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> ........................                                                 [100%]
> =================================== FAILURES ===================================
> ________________ test_spent_ladder_workflow_describes_exit_zero ________________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_spent_ladder_workflow_describes_exit_zero() -> None:
>         """Criterion 9. Planted fault: the workflow says exit 0 always means a round was written."""
>         text = flat((REPO_ROOT / "docs" / "WORKFLOW.md").read_text(encoding="utf-8"))
> >       assert (
>             "Exit 0 means a round was written, or that a consumed ladder named its next step without writing a round"
>             in text
>         )
> E       assert 'Exit 0 means a round was written, or that a consumed ladder named its next step without writing a round' in '--- title: "Workflow and model routing — phases and stages" category: governance status: current created: 2026-09-05 ...nd files despite good naming, add an LSP MCP server — and only when that is not enough, think about a semantic index. '
>
> tests/test_stage2.py:36607: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=76827) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29479: DeprecationWarning: This process (pid=76796) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_spent_ladder_workflow_describes_exit_zero
> 1 failed, 7926 passed, 17 skipped, 6 warnings in 1261.39s (0:21:01)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76743 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261204T234634237016Z-944f37ba.md
> ````

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6655 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +11 -0
> - `tests/test_stage2_review_lenses.py` +27 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..................................F.......                               [100%]
> =================================== FAILURES ===================================
> ________________ test_spent_ladder_workflow_describes_exit_zero ________________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_spent_ladder_workflow_describes_exit_zero() -> None:
>         """Criterion 9. Planted fault: the workflow says exit 0 always means a round was written."""
>         text = flat((REPO_ROOT / "docs" / "WORKFLOW.md").read_text(encoding="utf-8"))
> >       assert (
>             "Exit 0 means a round was written, or that a consumed ladder named its next step without writing a round"
>             in text
>         )
> E       assert 'Exit 0 means a round was written, or that a consumed ladder named its next step without writing a round' in '--- title: "Workflow and model routing — phases and stages" category: governance status: current created: 2026-09-05 ...nd files despite good naming, add an LSP MCP server — and only when that is not enough, think about a semantic index. '
>
> tests/test_stage2.py:36607: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_spent_ladder_workflow_describes_exit_zero
> 1 failed, 41 passed in 10.70s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261204T234634237016Z-944f37ba.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6655 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +3 -2
> - `scripts/stage2.py` +48 -13
> - `scripts/stage2_review_lenses.py` +54 -10
> - `tests/test_stage2.py` +19 -1
> - `tests/test_stage2_review_lenses.py` +95 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `scripts/stage2_review_lenses.py`; ruff check left findings without a safe fix or a file that does not parse; ruff format exited 2.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_stage2.py:37980:6: SyntaxError: Simple statements must be separated by newlines or semicolons
>       |
> 37978 |     assert stage2._implementer_families(world.root, "demo", policy) == {families[second]}, (
> 37979 |         "only the accepted implement attempt left edits in the reviewed diff"
> 37980 |     )world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>       |      ^
> 37981 |     _big_change(world, monkeypatch, 6)
> 37982 |     failed = set()
>       |
>
> tests/test_stage2.py:37980:18: SyntaxError: Expected a statement
>       |
> 37978 |     assert stage2._implementer_families(world.root, "demo", policy) == {families[second]}, (
> 37979 |         "only the accepted implement attempt left edits in the reviewed diff"
> 37980 |     )world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>       |                  ^
> 37981 |     _big_change(world, monkeypatch, 6)
> 37982 |     failed = set()
>       |
>
> tests/test_stage2.py:37980:51: SyntaxError: Expected a statement
>       |
> 37978 |     assert stage2._implementer_families(world.root, "demo", policy) == {families[second]}, (
> 37979 |         "only the accepted implement attempt left edits in the reviewed diff"
> 37980 |     )world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>       |                                                   ^
> 37981 |     _big_change(world, monkeypatch, 6)
> 37982 |     failed = set()
>       |
>
> tests/test_stage2.py:37980:53: SyntaxError: Expected a statement
>       |
> 37978 |     assert stage2._implementer_families(world.root, "demo", policy) == {families[second]}, (
> 37979 |         "only the accepted implement attempt left edits in the reviewed diff"
> 37980 |     )world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>       |                                                     ^
> 37981 |     _big_change(world, monkeypatch, 6)
> 37982 |     failed = set()
>       |
>
> tests/test_stage2.py:37980:56: SyntaxError: Invalid annotated assignment target
>       |
> 37978 |     assert stage2._implementer_families(world.root, "demo", policy) == {families[second]}, (
> 37979 |         "only the accepted implement attempt left edits in the reviewed diff"
> 37980 |     )world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>       |                                                        ^
> 37981 |     _big_change(world, monkeypatch, 6)
> 37982 |     failed = set()
>       |
>
> tests/test_stage2.py:37980:61: SyntaxError: Expected an expression
>       |
> 37978 |     assert stage2._implementer_families(world.root, "demo", policy) == {families[second]}, (
> 37979 |         "only the accepted implement attempt left edits in the reviewed diff"
> 37980 |     )world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>       |                                                             ^
> 37981 |     _big_change(world, monkeypatch, 6)
> 37982 |     failed = set()
>       |
>
> Found 6 errors.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-3-20261204T234634237016Z-944f37ba.md
> ```
