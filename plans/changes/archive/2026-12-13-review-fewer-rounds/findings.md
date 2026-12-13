---
title: "Findings — review-fewer-rounds"
category: findings
status: accepted
implementation_status: done
date: 2026-11-10
created: 2026-11-10
last_reviewed: 2026-12-13
updated: 2026-12-13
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

Stage-2 call, 2026-12-05: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1424 files, 6660 commits, 12 rules.

## Phase 6 — Codex, 2026-12-05

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | scripts/stage2.py:16333 | If `review_loop` is removed from the central configuration, a fresh run falls back to the legacy ladder instead of refusing before a model call. A missing declaration therefore bypasses the focused policy. [Criterion 5] | Codex | fixed — tests/test_stage2.py::test_fresh_review_refuses_missing_central_policy | — |
| P6-2 | MAJOR | SPEC | base | scripts/stage2.py:16979 | If a focused seat’s admission expires after the roster is frozen, the runner passes it over and can mark the lens complete when another seat succeeds. The test for this case expects one reviewer, although the configured lens requires two; the missing seat is neither substituted nor kept waiting. [Criteria 2 and 17] | Codex | fixed — tests/test_stage2.py::test_focused_calls_keep_admission_and_leak_checks | — |
| P6-3 | MAJOR | SPEC | base | decisions/gates.yaml:314 | The changed-line formality checker is not registered as a local or CI gate. The existing Markdown lint step is report-only, so a newly introduced Markdown error does not block either path. [Criterion 14] | Codex | rejected — decided by the maintainer (Q-46): the maintainer registers the gate in decisions/gates.yaml | — |
| P6-4 | MAJOR | SPEC | base | scripts/check_review_formalities.py:82 | Even if the new checker is registered, it ignores every Markdown finding under `plans/changes/` and every `MD013` finding. A lint error on a newly written line in those cases passes the checker. [Criterion 14] | Codex | rejected — decided by the maintainer (Q-46): plans/changes/ and the line length are exempt; criterion 14 says so now | — |

Reviewed commit: 22fb20cfe23c472515961f46854e611764abc3c6

Phase 6 verdict: codex 01a243b3-8d60-7432-89aa-39e6222b8e43, 2026-12-05
Reviewer session: codex 01a243b3-8d60-7432-89aa-39e6222b8e43 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-05

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | BLOCKER | SPEC | base | scripts/stage2.py:5152-5167 | Criterion 15's phase-6 bound never reaches a real re-check. `review` loads the budget only when `record is not None` and the Loop state line holds `lenses_run`; the first phase-6 review ends with `release()`, which calls `remove_loop_record` and deletes `loop.md`, the only carrier of that state. Every later `review` is a re-check with `record is None`, so `phase6_refusal` and `record_phase6_review` are skipped and re-checks are unlimited. docs/WORKFLOW.md:1847-1852, docs/how-it-works.md:110-112 and prompts/06-review.md:27-29 promise the configured bound. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_phase6_recheck_budget_survives_the_release | yes — tests/test_stage2.py::test_phase6_recheck_budget_survives_the_release | disagree — The phase-6 budget store survives release and is loaded for re-checks. |
| L1-2 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:221-246, scripts/stage2.py:15390-15430 | The finding cap and the location rule are never applied by the runner. `admit_rows`, the only code that drops a row without file and line or a MINOR over `finding_cap`, is called from no runner path; `_review_round` writes every parsed row straight into the round. Criteria 27 and 28 are refuted (a sixth MINOR and a locationless row are accepted), and docs/WORKFLOW.md:1823-1828 names the finding cap as an authority of the section. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_focused_answers_pass_the_runner_admission | yes — tests/test_stage2.py::test_focused_answers_pass_the_runner_admission | disagree — The runner calls `admit_loop_rows` before writing focused and free-round rows. |
| L1-3 | MAJOR | SPEC | base | scripts/stage2.py:14902-14924 | The free round's draw is not recorded. `free_roster` returns `seed` and `pool`, but `_guard_focused_run` persists only `scheduled`, `seats` and `shortfall` (the waiting branch stores none), so criterion 25's "drawn at round start with a recorded seed from a fresh reachable configured pool" is refuted by the state the runner writes. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_free_round_persists_draw_details | yes — tests/test_stage2_review_lenses.py::test_free_round_persists_draw_details | disagree — The free-round roster persists its seed and pool. |
| L1-4 | MAJOR | SPEC | base | scripts/stage2.py:14725-14774 | A lens can silently run with one seat. When no challenger and no substitute is reachable, `seats` stays `[seat1]`, the lens is not added to `unreachable`, and the run proceeds; criterion 2 is refuted by "a missing seat", and docs/WORKFLOW.md:1825-1830 says Round 1 seats each lens twice and a lens with no reachable candidate persists a waiting state. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_focused_snapshot_waits_for_missing_second_seat | yes — tests/test_stage2_review_lenses.py::test_focused_snapshot_waits_for_missing_second_seat | disagree — An incomplete focused roster is marked as waiting. |
| L1-5 | MAJOR | SPEC | base | scripts/stage2.py:15370-15510 | A failed focused seat is neither retried nor substituted. `run_swarm` records the member's exception, and only the `paid-swarm` branch has the retry and replacement loop; a focused stage with one surviving answer completes the round with a failed seat named. Criterion 17 ("one retry precedes eligible substitution") and S2-18 (retry, then substitutes in order, redraw a failed challenger) are not implemented. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_a_failed_focused_seat_is_retried_then_substituted | yes — tests/test_stage2.py::test_a_failed_focused_seat_is_retried_then_substituted | disagree — The focused route now calls `_retry_and_substitute`. |
| L1-6 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:422-441 | `review --night` can never be spent. `phase6_refusal` requires `phase6["night_mechanism"]`, but no code path sets it: it is initialised to `None` in `new_run_state`, `add_authorization` records only authorizations, and no CLI verb sets it. docs/WORKFLOW.md:1849 and docs/how-it-works.md:111 promise the run's single night exception; the option always refuses for want of evidence that cannot be recorded. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_night_exception_records_its_mechanism_and_runs_once | yes — tests/test_stage2.py::test_night_exception_records_its_mechanism_and_runs_once | disagree — The `night` command records mechanism evidence in the run’s phase-6 state. |
| L1-7 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:700-726, scripts/stage2.py:5152-5167 | `review --authorization` cannot spend a maintainer choice. The `authorize` verb edits a standalone JSON `--state` file, while the run state lives in the `Loop` line of `loop.md` (`persist_run_state`) and nothing imports that JSON into it; `phase6_refusal` also ignores the recorded `repair_revision`, so an authorization is not scoped to "its repair revision" (Q-27, docs/WORKFLOW.md:1850-1851). | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_authorization_is_saved_in_the_run_and_bound_to_its_revision | yes — tests/test_stage2.py::test_authorization_is_saved_in_the_run_and_bound_to_its_revision | disagree — The `authorize` command writes through the runner, and the re-check compares the repair revision. |
| L1-8 | MAJOR | SPEC | base | scripts/stage2.py:14828-14862 | Live mode never schedules the free round. The evidence passed to `free_round_due` is rebuilt by `_lens_state_for_decision`, which stores only `seats` per lens; the live branch needs `lens["panel"]` and skips every lens without it, so `live_triggered` is never consulted. Criterion 11 (an approved calibrated live policy schedules one free second round) has no implementation. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_live_mode_schedules_the_free_round_from_recorded_lens_evidence | yes — tests/test_stage2_review_lenses.py::test_live_mode_schedules_the_free_round_from_recorded_lens_evidence | disagree — `_lens_state_for_decision` now constructs a panel for each served lens. |
| L1-9 | MAJOR | SPEC | base | scripts/stage2.py:14847-14853 | MINORs are classified by reporting lens, not by nature. The Dimension cell is matched only against the category names, and for the maintainability lens any unrecognised value (for example `MAINT` or `SPEC`) is forced to `maintainability`, which `minor_disposition` defers; a logic MINOR written under the maintainability lens therefore does not block the minor-only early end. Criterion 13 and Q-41/S3-13 require classification "by the nature of the defect, not its reporting lens". | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_maintenance_lens_does_not_classify_unknown_minor_as_maintenance | yes — tests/test_stage2_review_lenses.py::test_maintenance_lens_does_not_classify_unknown_minor_as_maintenance | agree |
| L1-10 | MAJOR | SPEC | base | scripts/ci_gates.py:343-347 | The new changed-line gate is not wired in. `check_review_formalities.py` has no entry in `decisions/gates.yaml` and no CI step (the `ci_gates.py` note itself says "until then it has no gate step"), so criterion 14 ("blocks locally and in CI") and the plan's step 6 / Definition of Done (the same PR carries the gates file and generated `ci.yml`) are unmet; `make verify` never runs it. | deepseek-v4.1-flash | rejected — decisions/gates.yaml is edited by the maintainer only; the open question about the gate stands in the bead notes of coding-harness-3rtn. |  | agree |
| L1-11 | MINOR | SPEC | base | scripts/stage2_review_lenses.py:574-590 | S2-19's report command does not exist. `weekly_cleanup_report` is a library function only, and `main` exposes `report` (per-model shares), `authorize` and `export`. Criterion 21 and docs/WORKFLOW.md:1852-1856 describe weekly collection by source row id, but no command lists a closed week's uncollected deferred rows as S2-19 requires. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_weekly_cleanup_cli_lists_uncollected_rows | yes — tests/test_stage2_review_lenses.py::test_weekly_cleanup_cli_lists_uncollected_rows | disagree — The `cleanup` command exposes the weekly report. |
| L1-12 | MINOR | SPEC | base | docs/WORKFLOW.md:1856-1865 | The legacy-round rule contradicts itself and S2-15. AGENTS.md says a run started before the policy "keeps its stages and at most two rounds"; the new WORKFLOW paragraph says "the legacy route below continues for that run until it completes", and the legacy route below runs "until a round is clean ... or the ladder is consumed". S2-15 (confirmed) says such a run finishes under the two-round house rule, not loop-until-clean. | deepseek-v4.1-flash | fixed — not a test — orchestrator hand edit 2418f969d | no — not a test | agree |
| L1-13 | MINOR | SPEC | base | scripts/stage2_review_lenses.py:629-635 | The promised export contract is not implemented. `export_calibration` writes the caller's records verbatim: no eligibility filter through `calibration_candidates`, no named exclusions, no summary, no per-lens S, f1, f2, singleton share, jackknife, Chao or round-2 provenance fields. The research note says the export writes "one record per eligible complete shadow change, plus a summary" and names every excluded case with its reason. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_calibration_export_filters_names_exclusions_and_summarises | yes — tests/test_stage2_review_lenses.py::test_calibration_export_filters_names_exclusions_and_summarises | disagree — The export filters candidates and writes exclusions, per-lens data and a summary. |
| L2-1 | MAJOR | HOSTILE | base | scripts/stage2.py:15555-15559, scripts/stage2_review_lenses.py:160-173 | A focused or free-round seat reads only the first 4000 diff lines: `_review_round` bounds every focused/free-round prompt with `bounded_review_diff` and records the cut only as a round note, and the only completion guard is `_focused_round_pending`, which counts stages, not input. A change over the bound therefore completes round 1, the free round and reaches phase 6 as if reviewed. The spec's `[DETAIL]` ("complete review input may be split into bounded chunks ... all chunks must succeed") is unimplemented — `chunk_coverage_problems` has no caller anywhere in `scripts/` — and criterion 17's refuting case ("completing a round without ... full input") is exactly this path. This change's own diff (8810 lines) exceeds the bound. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_focused_seat_reads_the_whole_diff_in_chunks | yes — tests/test_stage2.py::test_focused_seat_reads_the_whole_diff_in_chunks | disagree — Focused and free-round inputs are split into chunks, with coverage checked. |
| L2-2 | MINOR | HOSTILE | base | scripts/stage2.py:5336-5349 | The re-check route is consumed before a verdict exists: `record_phase6_review` and `save_phase6_budget` run as soon as the answer parses, before `language_replacement` and before `review_tree_standing`, whose failure raises CallFailed ("the head or working tree changed ...; no verdict was recorded") after the store already holds `rechecks_used: 1` (or `night_used`/a used authorization). The next `review` is then refused with "the ordinary re-check budget of 1 is spent" although `findings.md` holds no re-check block, so a lost verdict is reported as a spent budget and the run stops one re-check early. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_lost_phase6_verdict_does_not_spend_recheck | yes — tests/test_stage2.py::test_lost_phase6_verdict_does_not_spend_recheck | disagree — The runner books before the call and restores the budget when no verdict was recorded. |
| L2-3 | MINOR | HOSTILE | base | scripts/check_review_formalities.py:28 | The changed-line gate fails open on input it cannot parse: `written_lines` accepts only a `+++ b/` header, so a git-quoted header (`+++ "b/docs/\303\244.md"` for a non-ASCII path under the default `core.quotePath`) sets the file to None and drops every line the change wrote there; `blocking_errors` skips every lint line whose path holds whitespace (`[^:\s]+`) and silently ignores any unrecognised output line. A markdownlint error on a written line of such a file therefore blocks nothing, which is criterion 14's refuting case, and no diagnostic records that a finding was dropped. | deepseek-v4.1-flash | fixed — tests/test_check_review_formalities.py::test_quoted_and_spaced_paths_and_unknown_lint_output_block | yes — tests/test_check_review_formalities.py::test_quoted_and_spaced_paths_and_unknown_lint_output_block | disagree — Git-quoted paths are decoded, and unrecognized lint output is reported. |
| L2-4 | MINOR | HOSTILE | base | scripts/stage2_review_policy.py:338-341 | The live-mode boundary resolves repository references as `root / value` without rejecting an absolute path or one that leaves the root, so `live_decision: /tmp/x.md`, `calibration_report` and `seat1_citation.source: ../…` are read from the host, outside the repository. A host file carrying a matching `review_loop_approval` mapping satisfies criterion 5/11's "recorded maintainer decision" for `mode: live`, and `seat1_citation` is accepted on any readable file, although the error messages promise a repository-file check. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_policy.py::test_repository_references_cannot_escape | yes — tests/test_stage2_review_policy.py::test_repository_references_cannot_escape | disagree — Repository references reject absolute paths and paths resolving outside the root. |
| L2-5 | MINOR | HOSTILE | base | scripts/ci_gates.py:343-347 | The new changed-line formality boundary has no caller: the script stands in `OHNE_AUFRUFER` with "its registration in decisions/gates.yaml follows ... until then it has no gate step", and neither `decisions/gates.yaml` nor `.github/workflows/ci.yml` names it, so neither `make verify` nor CI runs it. Malformed Markdown that this change writes therefore blocks nothing, while the gate's docstring and criterion 14 say it blocks locally and in CI. | deepseek-v4.1-flash | rejected — duplicate of L1-10: the gate entry waits for the maintainer. |  | agree |
| L3-1 | MAJOR | STATE | base | scripts/stage2.py:15418-15432 | A round that aborts after some seats answered persists only `waiting_since`; the answers live in local variables, the exception path writes a "no round" line and nothing else, so the next invocation re-calls every seat of the round (up to ten focused plus three free paid calls). `pending_seats` and `resume_problems` exist in `scripts/stage2_review_lenses.py` but are called nowhere, so criterion 6's "losing a completed seat" and "replaying those calls" refutations cannot fire. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_an_aborted_round_keeps_its_answered_seats | yes — tests/test_stage2.py::test_an_aborted_round_keeps_its_answered_seats | disagree — The exception path saves answered seats for resume. |
| L3-2 | MAJOR | STATE | base | scripts/stage2.py:15110-15114, scripts/stage2_availability.py:1442-1445 | The five-hour waiting stop is a dead end. The documented "fresh preparation" is refused for any run that has history (`stage2_availability.py:1442-1445`), `release-loop --restart` needs a round already in findings.md (`stage2.py:6562-6567`) while the waiting state is persisted before the first round is ever written (`stage2.py:15008`), and the guard refuses every later `review-loop` call (`stage2.py:15110-15114`). Nothing clears `waiting_since`; only hand-deleting the loop record escapes, which WORKFLOW says stops the run rather than restarting it. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_a_waiting_run_redraws_and_is_prepared_anew | yes — tests/test_stage2_review_lenses.py::test_a_waiting_run_redraws_and_is_prepared_anew | disagree — A fresh availability report can prepare a stopped focused run again. |
| L3-3 | MAJOR | STATE | base | scripts/stage2.py:5429-5445 | The phase-6 verdict is appended to findings.md before the budget is consumed and saved. A crash between the two leaves `phase6.json` at the pre-re-check value, and `phase6_budget` returns that store whenever its run id matches (`stage2.py:5210-5211`), so the next `review` sees the ordinary budget unspent and starts another re-check; a maintainer authorization stays `used: false` and can be spent again. WORKFLOW's "a lost budget counts the re-checks findings.md shows as spent" runs only when the store is missing or belongs to another run. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_a_crash_after_the_verdict_keeps_the_recheck_spent | yes — tests/test_stage2.py::test_a_crash_after_the_verdict_keeps_the_recheck_spent | disagree — The budget is booked before the verdict call. |
| L3-4 | MAJOR | STATE | base | scripts/stage2.py:14894-14903 | The free round draws its roster from `_reachable_models`, whose docstring claims reachability "is evaluated fresh, never frozen" but which only checks admission (terms validity); the prepared availability report is never consulted at free-round start. Models the declaration itself records as unreachable (`mimo-v2.5`, `mimo-v2.5-pro` "410 deprecated"; `glm-5.2` "403 access disabled"; `kimi-k3.1-pro` "not in the live Go catalog") sit in `free_pool` and `free_substitutes` and can be seated; each failure burns the one retry plus a substitute, and a free round where no seat answers persists the waiting state and stops after five hours. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_free_round_draws_only_from_a_fresh_availability_report | yes — tests/test_stage2_review_lenses.py::test_free_round_draws_only_from_a_fresh_availability_report | disagree — The free-round draw intersects admitted models with the fresh availability report. |
| L3-5 | MAJOR | state-retry-and-abort | base | scripts/stage2.py:5331-5344 | `review()` builds the phase-6 budget only when `policy is not None`, but `stage2_review_policy.load_policy` returns `None` (no refusal) whenever `model-endpoints.yaml` carries no `review_loop` section. An already-prepared focused run keeps its frozen `lenses_run.frozen_policy.phase6_rechecks`, yet the ordinary re-check limit and the night/single-use authorization guard are then skipped entirely (`budget = None`, so `phase6_refusal` and `save_phase6_budget` never run). Removing the section — or checking out a central file version without it, the common conflict/stash case for this shared file — resets a spent budget, which is criterion 15's refuting case "loss or release resetting the budget" and criterion 6's frozen run. `phase6_budget(..., policy: dict \| None)` already serves that exact case from the frozen value, so the guard is not needed for correctness. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_review_checks_frozen_budget_without_central_policy | yes — tests/test_stage2_review_lenses.py::test_review_checks_frozen_budget_without_central_policy | disagree — `phase6_budget` is called even when the current declaration is absent and can use the frozen policy. |
| L3-6 | MAJOR | state-retry-and-abort | base | scripts/stage2.py:5428-5452 | The phase-6 verdict is made durable (`append(ctx.findings, block)`) before the spend is recorded (`record_phase6_review` in memory, then `save_phase6_budget`). A crash between the two, or a failing store write (raised as `CallFailed`, "no verdict was recorded", after the verdict already stands), leaves the re-check recorded but unspent. The lost-store recovery in `phase6_budget` counts `## Phase 6` headings only when no store file exists (`record is None and release_at >= 0`); a stale store is taken as-is, so each such abort grants one further re-check beyond the limit, and `record_phase6_exception` on the still-standing record seeds `rechecks_used: 0` into the store. | deepseek-v4.1-flash | rejected — duplicate of L3-3: repaired there. |  | disagree — The budget is saved before the verdict call. |
| L3-7 | MAJOR | state-retry-and-abort | base | scripts/stage2.py:6025-6026 | A `focused` stage whose whole roster is no longer admitted makes `stage_is_eligible` return False (no ladder), and no waiting state is persisted for it: once a round exists and no unconsumed stage is eligible, the `spent` branch calls `_name_next_step` and exits 0 with `next: review`, so the change reaches phase 6 with that lens never reviewed, although the spec says the runtime "checks current reachability and waits if a required focused roster is unavailable", and the `_review_round` branch written for "every seat was passed over" (waiting state via `CallFailed`) is unreachable on that path. A skipped lens also leaves no stage key in the record, so `_decision_rows` maps the next lens's round onto it by position, moving its rows into the wrong lens's overlap panel. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_focused_stage_without_admitted_members_is_not_skipped | yes — tests/test_stage2_review_lenses.py::test_focused_stage_without_admitted_members_is_not_skipped | disagree — Focused stages remain eligible so their unavailable seats can enter the waiting path. |
| L3-8 | MAJOR | state-retry-and-abort | base | scripts/stage2.py:5428 | A re-check is consumed only after the verdict is appended: if `save_phase6_budget` (or the process) aborts between `append(ctx.findings, block)` and the save, the record still stands but the Loop state's `phase6` is stale. The read-back correction that counts `## Phase 6` blocks runs only `if record is None` (5214), so the aborted call's re-check is never counted and the next `review` passes `phase6_refusal` again (and an authorization used in that call stays unused/replayable) — the ordinary budget (and the single-use authorization) is exceeded by one after an abort. | deepseek-v4.1-flash | rejected — duplicate of L3-3: repaired there. |  | disagree — The budget is booked before the verdict call. |
| L3-9 | MINOR | state-retry-and-abort | base | scripts/stage2.py:15052-15081 | `_lens_state_for_decision` sets `served` from the roster stored at preparation, not from the seats that actually answered, so a lens that lost a seat without a replacement (allowed: the original failed seat stays in `members`) is still reported with a two-seat panel. Criterion 8 asks for "the actual number of independent seats"; with one surviving seat the panel yields `singleton_share = f1/S = 1.0` and `jackknife = S + f1/2`, whereas `seat_panel(..., 1)` defines neither, so `live_triggered` can demand a free round that the true seat count would never trigger. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_lens_panel_counts_only_answered_seats | yes — tests/test_stage2_review_lenses.py::test_lens_panel_counts_only_answered_seats | disagree — The panel uses `answered_seats` when available. |
| L3-10 | MINOR | state-retry-and-abort | base | scripts/stage2.py:5204-5225 | A lost/reset budget store after the release resets authorizations: the reconstruction only rebuilds `rechecks_used` and `night_used` from the Phase-6 headings, never the spent authorization ids, and `add_authorization` refuses only ids present in the seeded state. Deleting `phase6.json` after `review --authorization a1` therefore lets `a1` be re-recorded and replayed, buying an extra re-check beyond the budget — the store is the only receipt for a spent authorization. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_a_lost_store_keeps_a_spent_authorization_spent | yes — tests/test_stage2.py::test_a_lost_store_keeps_a_spent_authorization_spent | disagree — Reconstruction records authorization IDs from verdict route lines as spent. |
| L3-11 | MINOR | state-retry-and-abort | base | scripts/stage2.py:15829-15845 | `chunk_coverage` is appended once per physical attempt and never superseded: a seated whose chunk failed is retried (`_retry_and_substitute` → `call_seat` → `run_parts`) and the total-failure path persists the failed attempt's entries through `persist_run_state`, so one round/stage/seat can carry a `complete: false` entry beside its later `complete: true` entry with no marker of which attempt stands — the run's evidence then claims a seat did not read the whole diff although it did. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_retried_chunk_coverage_keeps_standing_attempt | yes — tests/test_stage2.py::test_retried_chunk_coverage_keeps_standing_attempt | agree |
| L3-12 | MINOR | state-retry-and-abort | base | scripts/stage2.py:15006-15015 | The lens waiting state is not re-evaluated on resume: `_focused_snapshot` persists the short roster (e.g. seat 1 only) with `waiting_since`, but the next invocation reads that snapshot and `stages_of` seats exactly its `lens.seats`, so the very next round runs the lens with one seat, clears `waiting_since` and consumes `lens:<id>` — the run never waits for the missing challenger (no re-draw, no note of the missing seat), silently losing the two-seat independence it refused to prepare. | deepseek-v4.1-flash | rejected — duplicate of L3-2: repaired there. |  | disagree — Resume redraws waiting lens rosters before running a stage. |
| L3-13 | MINOR | state-retry-and-abort | base | scripts/stage2.py:15144-15152 | The free-round waiting state is a dead end: when `free_roster` returns no seats, `scheduled: True` with empty `seats` is persisted, and `_guard_focused_run` refuses every resume on that shape without ever re-drawing the roster (only `_focused_snapshot`, i.e. a fresh preparation, draws). Repeated `review-loop` calls therefore keep refusing although the message promises the run "waits and resumes without replaying completed seats"; only the five-hour stop plus a restart with a new run recovers, discarding the completed lens rounds. | deepseek-v4.1-flash | rejected — duplicate of L3-2: repaired there. |  | disagree — Resume redraws an empty free-round roster. |
| L4-1 | BLOCKER | TESTS | base | scripts/stage2_review_lenses.py:294 | Criterion 7's only ledger evidence is `tests/test_stage2_review_lenses.py::test_union_triage_preserves_rows_and_group_ids`, but `union_triage` has no production caller (repo-wide grep: definition plus that test only). The loop record's row columns (`ROW_COLUMNS`, stage2.py:504) carry no lens, group, mechanism, trigger or invariant, and `_decision_rows` re-derives each row's lens from round position, its own docstring conceding misattribution after a restart floor. The criterion's refuting fault (a source row losing its seat/lens, or unrelated defects grouped) therefore cannot turn the named test red, and the required minted grouping evidence is absent from the released record. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_the_run_keeps_every_source_row_with_its_lens_and_group | yes — tests/test_stage2.py::test_the_run_keeps_every_source_row_with_its_lens_and_group | disagree — The runner records source rows and provides a production defect-grouping command; the stated absence is outdated. |
| L4-2 | MAJOR | TESTS | base | scripts/stage2_review_lenses.py:754 | Criterion 16 is held by `test_linked_phase_six_findings_require_mechanism_instruction`, which drives `repair_instruction_problems`; that function is called from no production path (grep: definition and test only). A repair instruction naming only the latest case therefore leaves the ledger evidence green while the mechanism-fix requirement is unenforced in the runner. | deepseek-v4.1-flash | rejected — duplicate of L4-9: repaired there. |  | disagree — The runner calls `repair_instruction_problems`. |
| L4-3 | MAJOR | TESTS | base | scripts/stage2_review_lenses.py:201-213 | Criterion 6 is held by `test_resume_pins_snapshot_and_completed_seats`, which calls only `pending_seats` and `resume_problems`; neither is used by `scripts/stage2.py`. The runner's real resume is `_resumed_seats` (stage2.py:15821), and `policy_digest` is computed once at snapshot creation (stage2.py:15066) and never compared on resume. The change's own `findings.md` records an answered-seat replay fault at the boundary (`tests/test_stage2.py::test_an_aborted_round_keeps_its_answered_seats`, 2026-12-04 11:08 rejection) that this ledgered helper test cannot catch, so the criterion's refuting fault would not turn its evidence red. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_a_resumed_run_keeps_its_frozen_policy | yes — tests/test_stage2.py::test_a_resumed_run_keeps_its_frozen_policy | disagree — The runner checks the frozen policy digest and has a boundary test for saved seats. |
| L4-4 | MAJOR | TESTS | base | model-endpoints.yaml:759-861 | The ~100-line `review_loop` section added to `model-endpoints.yaml` is validated by no test: `test_stage2_review_policy.py` says "no real `model-endpoints.yaml` is read" and every case writes a synthetic `declaration()`, while the boundary worlds build their own section via `pin_review_policy`. A defect in the shipped block that the loader rejects (unknown key, referenced model without a family, `free_substitutes` out of the hard-coded `anfragen_5h` order that `validate_policy` checks against this same file) keeps `make verify` green and only refuses the first real `review-loop`; the criterion-4/5 evidence cannot turn red for it. | deepseek-v4.1-flash | fixed — guard test — tests/test_stage2_review_policy.py::test_the_shipped_review_loop_section_loads | yes — guard test — tests/test_stage2_review_policy.py::test_the_shipped_review_loop_section_loads | disagree — A test now loads the shipped declaration. |
| L4-5 | MAJOR | TESTS | base | scripts/check_review_formalities.py:165-187 | Criterion 14's two ledger tests are offline parser tests, but `check_review_formalities.py` has no gate step: `scripts/ci_gates.py` states "its registration in `decisions/gates.yaml` follows with that change's orchestrator bootstrap, until then it has no gate step", and no Makefile, `decisions/gates.yaml` or workflow entry references it. The criterion's refuting case ("a new-line error passing … locally and in CI") therefore cannot turn the named tests red, and nothing tests that the gate is registered; the same gap exists for the `stage2_review_policy.py --check` validator named in the plan's verification. | deepseek-v4.1-flash | fixed — tests/test_check_review_formalities.py::test_the_gate_runs_on_a_real_repository | yes — tests/test_check_review_formalities.py::test_the_gate_runs_on_a_real_repository | agree |
| L4-6 | MAJOR | tests-as-evidence | base | scripts/stage2_availability.py:1444 | The changed `prepare()` line is never exercised at its boundary: `prepare-loop` admission of a focused run with history is evidenced only by `tests/test_stage2_review_lenses.py:983-986`, which calls `preparation_refusal` directly on a hand-built record and even tolerates the helper's absence via `getattr(...)` plus `pytest.fail`. No test runs `prepare-loop` on a focused record, so reverting `prepare` to its previous inline history refusal leaves the suite green while the declared recovery path (a fresh availability report for the free round after the five-hour stop, criteria 17 and 25) is dead. | deepseek-v4.1-flash | fixed — tests/test_stage2_availability.py::test_prepare_loop_renews_a_focused_run_with_history | yes — tests/test_stage2_availability.py::test_prepare_loop_renews_a_focused_run_with_history | disagree — The cited helper is now called by the preparation path; the claimed absence of boundary evidence needs a current test assessment. |
| L4-7 | MAJOR | tests-as-evidence | base | scripts/stage2_review_lenses.py:126 | `shared_answer_problems` is referenced nowhere outside its own test — scripts/stage2.py imports only run_identity, seeded_phase6, focused_roster, lens_panel, free_roster, waiting_stop_due, free_round_due, chunk_coverage_problems, admit_loop_rows, text_only_change and new_run_state — and the run-level tests feed both seats the same "No finding." and expect exit 0 (tests/test_stage2.py:2472, :2506, :37962); the helper even flags two clean seats, so the stated fault "shared answers passes" cannot turn any test red. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_focused_loop_rejects_shared_finding_answers | yes — tests/test_stage2.py::test_focused_loop_rejects_shared_finding_answers | disagree — The runner calls `shared_answer_problems`. |
| L4-8 | MAJOR | tests-as-evidence | base | scripts/stage2_review_lenses.py:201-213 | `resume_problems`, `pending_seats` and `union_triage` have no caller in scripts/stage2.py: the run writes `policy_digest` and `revision` (stage2.py:15064-15068) and never compares either, and the loop record carries no group cell, so a drifted declaration on resume or a row lost or mis-grouped in triage cannot turn these tests red. | deepseek-v4.1-flash | rejected — duplicate of L4-3: repaired there; union_triage in L4-1. |  | disagree — The runner checks resume policy and exposes defect grouping in production. |
| L4-9 | MAJOR | tests-as-evidence | base | scripts/stage2_review_lenses.py:512 | `pending_final_repairs` and `repair_instruction_problems` are never called by the runner or any script, so nothing at the run refuses a deferred round-2 repair, a third round or a case-only repair instruction; both tests assert only their own helper and would stay green with the mechanism absent. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_free_round_rows_take_their_final_repair_before_phase_six | yes — tests/test_stage2.py::test_free_round_rows_take_their_final_repair_before_phase_six | disagree — Both helpers now have runner callers. |
| L4-10 | MAJOR | tests-as-evidence | base | scripts/stage2_review_lenses.py:795-804 | `measurement_problems`, `seat1_overtake` and `round2_provenance` have no production caller (the wired report path is only `model_lens_shares` via the `report` verb), so an unmeasured run or an overtake that never happens stays green and the provenance asserted here is never produced at the boundary. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_the_run_writes_its_measurements_and_provenance | yes — tests/test_stage2.py::test_the_run_writes_its_measurements_and_provenance | disagree — The runner calls all three named measurement helpers. |
| L4-11 | MAJOR | tests-as-evidence | base | tests/test_stage2_review_policy.py:230-232 | `assert dict(base, finding_cap=3)["finding_cap"] == 3` and the `minor_early_end` line are local literals reaching no production function, and every run-level fixture pins `finding_cap: 5` (tests/test_stage2.py:703) with `minor_early_end: True`, so a runner that hardcoded the cap or ignored the flag would keep this test green. | deepseek-v4.1-flash | fixed — not a test — test_changed_configuration_drives_scheduling now drives finding_cap and minor_early_end through the admission and free-round decision boundaries, and tests/test_stage2.py::test_an_edited_finding_cap_reaches_a_fresh_run shows the declared cap reaching the runner | no — not a test | disagree — The suite now includes a fresh-run test for an edited finding cap. |
| L4-12 | MAJOR | tests-as-evidence | base | tests/test_check_review_formalities.py:157-173 | The hosted half is never exercised: no test invokes `run`/`main` with `--base`, and ci_gates records that the gate has "no gate step", so the docstring's fault "a hosted caller passing the PR head" cannot be observed; the evidence is a source-text count of `"git", "merge-base"` plus a comparison of two identical `merge_base_command` expressions. | deepseek-v4.1-flash | rejected — duplicate of L4-5: repaired there. |  | agree |
| L4-13 | MINOR | tests-as-evidence | base | scripts/check_review_formalities.py:165-187 | Criterion 14's evidence never executes the gate's production path: every test injects `diff_text` (and mostly `lint_output`), so the `git merge-base` and `git diff -U0` subprocess calls, their `cwd=root`, the `--base` to `resolve_base(base)` plumbing and the `main` exit code are unexecuted; `test_formality_gate_uses_same_merge_base_locally_and_in_ci` asserts a source-text occurrence count (`source.count('\"git\", \"merge-base\"') == 1`) instead. A `run()` that ignores `base` and always resolves `origin/main`, or that invokes git in the wrong directory, keeps every test green. | deepseek-v4.1-flash | rejected — duplicate of L4-5: repaired there. |  | disagree — A test now runs the gate against a real repository. |
| L4-14 | MINOR | tests-as-evidence | base | scripts/stage2.py:15123-15160 | `_decision_rows` maps released rounds to lenses by position and its own docstring admits the lens attribution shifts when a lens round leaves no row (a clean round adds no `history` key) or a restart floor is set, yet every fixture passes floor 0 with a row-bearing round per lens (`tests/test_stage2_review_lenses.py:730-794`, `953-1043`). The live free-round trigger (criterion 11) and the minor-only early end read those per-lens panels, so a wrong attribution can never turn the evidence red. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_each_round_records_its_lens_for_the_free_round_decision | yes — tests/test_stage2.py::test_each_round_records_its_lens_for_the_free_round_decision | disagree — The runner now records and uses the stage and lens for each round. |
| L4-15 | MINOR | tests-as-evidence | base | tests/test_check_review_formalities.py:151-154 | `test_without_a_name_every_touched_change_is_checked` calls `touched_changes` directly; the no-name path of `run`/`main` (reading every touched plan and spec, prefixing each change's problems, the fixed command the test name cites) is never executed, so the planted fault "the gate needs a name" would not turn it red. | deepseek-v4.1-flash | rejected — duplicate of L4-5: repaired there. |  | agree |
| L4-16 | MINOR | tests-as-evidence | base | tests/test_stage2_review_lenses.py:144-146 | `bounded = lenses.focused_roster(pol, LENS, reachable, seed=7)` repeats the earlier call with identical arguments (the function takes no class), so the asserted "a bounded change seats the same two independent reviewers" can only fail together with the line above and gives no bounded-specific evidence. | deepseek-v4.1-flash | fixed — not a test — the duplicate roster call is gone; the ledger test now checks the two seats scheduled per lens for a bounded change, and test_focused_calls_keep_admission_and_leak_checks seats a bounded change through the runner | no — not a test | agree |
| L5-1 | MAJOR | Maintainability | base | scripts/stage2_review_policy.py:88-140 | The approved fifteen check questions exist in three copies: the spec table, the `review_loop.lenses` texts, and the hardcoded `APPROVED_LENSES` tuple that actually decides whether a text counts as approved. `model-endpoints.yaml:757-759` claims "Its values change here, never in code" and the module docstring says the section is "configured, not coded", yet `_question_problems` compares against the Python constant and `_lens_problems` pins lens ids to `APPROVED_IDS`; `decisions.md#Q-13`, the source every question cites, states no question text at all (only "the list proposed in the draft spec, 5bda389c"). A later maintainer rewording or adding an approved question must edit spec, YAML and code in lockstep, and the config's `source: decisions.md#Q-13` cannot be checked against the cited record. | deepseek-v4.1-flash | rejected — The approved questions are pinned in code on purpose: a configuration edit alone must not admit an unapproved question (criterion 1). |  | disagree — The spec requires the initially approved question texts to be pinned and later additions to cite a phase-6 finding. |
| L5-2 | MAJOR | Maintainability | base | model-endpoints.yaml:765-847 | The same 24-model pool is repeated seven times in one section: five per-lens `substitutes` lists that are byte-identical copies of `challenger_pool`, plus a `free_pool` that is a near copy (adds `deepseek-v4.1-flash`, drops the two OpenAI models). One edited pool means editing 144 entries, and nothing derives the lens lists from the pool: `_lens_problems` only checks that substitutes stay in `challenger_pool` order inside the list, so a lens's list may silently become a different subset (still valid) and the five lists can drift apart with no gate. The file header's "change here, never in code" single-source intent is undermined by the copy-per-lens shape. | deepseek-v4.1-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The spec explicitly declares per-lens substitute lists; the reported copies alone do not demonstrate a fault. |
| L5-3 | MAJOR | Maintainability | base | docs/adr/0027-focused-review-with-a-shadow-period.md | `AGENTS.md`, `WORKFLOW.md` and `how-it-works.md` all name ADR 0027 as the document that specifies the focused route, while the same diff's `design.md` states "The existing branch-local ADR 0027 still describes the older policy; the orchestrator must reconcile it before the decision PR is ready" and repeats that creating 0028 would leave two ADR additions. The ADR also omits rules the shipped section enforces (finding cap, per-physical-call self-check, `rounds: 1` refusal in shadow), so the designated owner and the operative declaration disagree and a later maintainer cannot tell which one to trust. | deepseek-v4.1-flash | fixed — not a test — ADR 0027 states the finding cap, the self-check and the shadow rule; design.md no longer calls it outdated | no — not a test | disagree — The cited claim that the ADR still describes the older policy does not establish the stated current contradiction. |
| L5-4 | MAJOR | maintainability | base | scripts/stage2_review_policy.py:551 | The round/seat scheduling rule now has two owners: `stage2_review_policy.seat_plan` (whose module docstring says a value change "changes scheduling at the boundary `seat_plan` returns", and whose tests assert text-only/bounded/`rounds: 1`) is called only from tests, while `_focused_snapshot` (bounded/`rounds == 1` free-round gating, text-only `CleanStop`) and `_guard_focused_run`/`free_round_due` independently re-decide the same three conditions. A maintainer editing the tested boundary changes no shipped behavior, and the shipped copy is untested at that boundary; `_focused_snapshot` should build its stages from `seat_plan` so one place owns it. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_focused_snapshot_uses_policy_seat_plan | yes — tests/test_stage2_review_lenses.py::test_focused_snapshot_uses_policy_seat_plan | disagree — `_focused_snapshot` calls `seat_plan`. |
| L5-5 | MAJOR | maintainability | base | scripts/check_review_formalities.py:113 | The blocking gate parses the card appetite with its own whole-plan regex `^Appetite:\s*(\d+)` instead of the existing opening-card reader (`run_report.card_appetite_value` lifts the line through `stage2.CARD_LABELS`, `appetite_seconds` parses it). The copy requires digits directly after the label, so real cards such as `plans/changes/bd-trust-check/plan.md:23` ("Appetite:    Two hours …") or "3 hours 45 minutes" are reported as "must each carry a whole-number appetite", and because it runs `search` over the entire plan it can compare a later body line (`plans/changes/research-currency/plan.md:466`) instead of the card. Two blocking rules for one card diverge; the gate should reuse the card-lift/parse pair. | deepseek-v4.1-flash | fixed — tests/test_check_review_formalities.py::test_card_appetite_uses_opening_card_and_shared_parser | yes — tests/test_check_review_formalities.py::test_card_appetite_uses_opening_card_and_shared_parser | disagree — The gate now uses the shared card reader and appetite parser. |
| L5-6 | MAJOR | maintainability | base | scripts/stage2.py:14925 | The same diff is path-parsed four ways with different quoting rules: the new gate decodes git's quoted `+++ "b/…"` header with `ast.literal_eval`, but `_changed_paths` accepts only `+++ b/` and `review_diff_chunks` names a section with `line.rsplit(" b/", 1)`, so a non-ASCII or otherwise quoted path is dropped from the changed-path list (making `text_only_change` say "not text-only") and becomes a whole header line as a chunk unit. The working decoder already exists in this change; one parser should own diff path extraction and both consumers should use it. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_diff_consumers_decode_quoted_paths | yes — tests/test_stage2_review_lenses.py::test_diff_consumers_decode_quoted_paths | disagree — Both consumers now use the shared quoted-path decoder. |
| L5-7 | MAJOR | maintainability | base | scripts/stage2_review_lenses.py:446 | `overlap_diagnostics` keeps a full second copy of `seat_panel`'s estimator (S, f1, f2, jackknife, Chao branch) and even a second seat-count rule that infers seats from the defect count when `seats` is omitted; the two copies already disagree for S >= 3, and changing the estimator requires editing both. One owner (`seat_panel`) should serve both callers, with the legacy inference kept out of the arithmetic. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_overlap_delegates_to_seat_panel | yes — tests/test_stage2_review_lenses.py::test_overlap_delegates_to_seat_panel | disagree — The claimed estimator divergence is not demonstrated for the current callers. |
| L5-8 | MAJOR | maintainability | base | scripts/stage2_review_policy.py:551 | `seat_plan` is documented as "the scheduling boundary" but no runner code calls it (only tests do), while the rule it claims to own is re-implemented at stage2.py:15094 (`scheduled: False if klass == "bounded" or policy["rounds"] == 1`) and only partially at `free_round_due` (:537, which never reads `policy["rounds"]`). A maintainer changing bounded or `rounds: 1` semantics must find three places, one of which is dead. | deepseek-v4.1-flash | rejected — duplicate of L5-4: repaired there. |  | disagree — `_focused_snapshot` calls `seat_plan`. |
| L5-9 | MAJOR | maintainability | base | scripts/stage2_review_lenses.py:1210 | `focused_prompt`, `free_round_prompt` and `prompt_problems` duplicate the prompt the runner actually builds (stage2.py:16273 and stage2.py:3277) and are used only by tests, and their copy hard-codes "Report at most five MINOR rows" instead of the configured `finding_cap` that `admit_loop_rows` enforces. The prompt format and cap thus have two owners, and the unused copy already contradicts the configured cap. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_the_runner_owns_the_review_prompt_and_its_cap | yes — tests/test_stage2_review_lenses.py::test_the_runner_owns_the_review_prompt_and_its_cap | disagree — The unused prompt copies do not establish that the production prompt contradicts the configured cap. |
| L5-10 | MAJOR | maintainability | base | scripts/stage2_review_lenses.py:142 | `substitution_problems` re-derives the criterion-3 family rule, including the message "the sole reviewer ... belongs to the implementer family ...", that `stage2_review_policy.sole_seat_family_problem` (:576) owns, and `free_roster` (:101) carries a third variant (`implementer_used`, `free_seats == 1`). The sole-seat and per-family rules must be changed consistently in three places across two modules. | deepseek-v4.1-flash | fixed — tests/test_stage2_review_lenses.py::test_substitution_uses_shared_family_rule | yes — tests/test_stage2_review_lenses.py::test_substitution_uses_shared_family_rule | disagree — The claimed divergence is not demonstrated for a concrete input. |
| L5-11 | MAJOR | maintainability | base | tests/test_stage2_review_lenses.py:734 | The `if __name__ == "__main__": sys.exit(pytest.main([__file__]))` block sits mid-module, with the runner-level tests from line 738 to the end (~20 tests, including `test_focused_snapshot_waits_for_missing_second_seat`, the live-mode and calibration-export tests) defined after it; running the file as a script exits before those definitions execute, silently shrinking the suite, and every later addition at the bottom lands in that dead zone. Move the block to the end of the file. | deepseek-v4.1-flash | fixed — not a test — the __main__ block stands at the end of the test file | no — not a test | agree |
| L5-12 | MINOR | Maintainability | base | docs/how-it-works.md:102-118 | The legacy route is stated three ways: `AGENTS.md` and `WORKFLOW.md` cap a pre-policy run at two rounds, while `how-it-works.md` reverts to "until a clean round" with no cap and to a flat "one ordinary re-check" where `WORKFLOW.md` hedges "initially one" and the count lives in `review_loop.phase6_rechecks`. Copies of config-owned values without the hedge the other docs use will go stale the first time a value changes. | deepseek-v4.1-flash | fixed — not a test — docs/how-it-works.md states the same limits as AGENTS.md and WORKFLOW.md | no — not a test | disagree — The cited legacy table is introduced as the legacy route, and the reported wording does not establish the claimed uncapped current rule. |
| L5-13 | MINOR | Maintainability | base | plans/changes/review-fewer-rounds/research.md:1-40 | The filled research record still carries its empty-file template: "this file is empty until it has run" and a blockquote instructing the writer to change `provenance: human-written` to `ai-drafted-reviewed` and add `produced_by:`/`review:` — while the frontmatter above already says `ai-drafted-reviewed` with both fields set. Left in place, the stale instruction invites a later maintainer to "fix" something that is already correct, or to trust the template over the header. | deepseek-v4.1-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | agree |
| L5-14 | MINOR | Maintainability | base | plans/changes/review-fewer-rounds/plan.md:196-215 | Five sections are all headed `## Runner route — 2026-12-04` (four of them with the identical body "repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed"), so nothing ties a route line to its attempt or time; `Time used` below lists the same-day attempts with hour/minute timestamps that would have disambiguated them. A maintainer reading the plan cannot tell which route entry belongs to which accepted attempt. | deepseek-v4.1-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The repeated headings alone do not establish a correctness fault or a spec gap. |
| L5-15 | MINOR | maintainability | base | scripts/check_review_formalities.py:128-145 | The `## Time used` section is re-sliced with `TIME_HEADING`/`FOLLOWING_HEADING` in two new functions although `time_records.section_text` owns that rule, and the gate matches records with `time_records.RECORD.search` (substring) instead of `time_records.parse_entry`'s `fullmatch`, so a line merely containing a record-shaped substring passes; it also returns no problem when the heading is missing even though the formality inventory claims the gate checks the time-used heading. A maintainer must now keep three copies of one grammar in step. | deepseek-v4.1-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | agree |
| L5-16 | MINOR | maintainability | base | scripts/stage2.py:5164-5190 | The phase-6 block boundary gains a third definition: the new `PHASE6_HEADING = re.compile(r"^## Phase 6")` is used by `_phase6_verdicts`, `unresolved_phase6_ids` and `_budget`'s release reconstruction, while `findings_rows` classifies with `line.startswith("## Phase 6")` and the existing re-check check uses `^## Phase 6[^\n]*$`. `_phase6_verdicts` counts raw headings instead of reusing `findings_rows`, so a decorated or altered verdict heading updates one reader and silently shifts the reconstructed budget rather than refusing; the phase-6 section marker should have one owner. | deepseek-v4.1-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — No concrete heading is shown to produce the claimed differing budget result. |
| L5-17 | MAJOR | maintainability | base | scripts/stage2_review_lenses.py:1219 | The MINOR cap rule lives in the configurable `finding_cap` (validated over 1–20 and proven editable by `test_an_edited_finding_cap_reaches_a_fresh_run`), but both prompt builders hard-code "Report at most five MINOR rows" (`focused_prompt` line 1219 and `free_round_prompt` line 1231) and take no cap parameter; a declaration setting a different cap makes the prompt contradict the admission rule, and every future cap change must find and rewrite two prompt strings. | glm-5.3-flash | rejected — duplicate of L5-9: repaired there. |  | disagree — The named prompt builders are not the production prompt builders. |
| L5-18 | MAJOR | maintainability | base | scripts/stage2_review_lenses.py:159 | The criterion-3 sole-reviewer rule ("a sole reviewer sits in no implementer family") is coded in three diverging copies: `sole_seat_family_problem` (stage2_review_policy.py:577-582), `substitution_problems` (re-stating the same message and the "has no declared family" check inline), and `free_roster` (line 119 re-implements the exemption with its own `implementer_used` flag); a change to the rule must be applied in all three or the rosters and the validator disagree. | glm-5.3-flash | rejected — duplicate of L5-10: repaired there. |  | disagree — The reported copies do not demonstrate a concrete family-rule failure. |
| L5-19 | MINOR | maintainability | base | scripts/stage2_review_lenses.py:481 | The legacy branch of `overlap_diagnostics` re-implements `seat_panel`'s estimator formulas (jackknife S + f1/2 at line 481, S + 2*f1/3 at 484, Chao at 486) instead of delegating as the `seats`-given branch does; the two copies already differ subtly (the legacy path never caps counts at the seat count as `seat_panel` line 401 does), so a formula fix lands in only one of them. | glm-5.3-flash | rejected — duplicate of L5-7: repaired there. |  | disagree — No reachable input is shown to produce the claimed estimator difference. |
| L5-20 | MINOR | maintainability | base | scripts/stage2_review_lenses.py:204 | `new_run_state` hard-codes the fresh phase-6 budget dict that `fresh_phase6` (lines 724-726) owns, so the budget's shape is written in three places (`new_run_state`, `fresh_phase6`, `PHASE6_KEYS`); adding a budget key requires editing all three, and a miss passes `phase6_problems` unequally between a new run and a resumed one. | glm-5.3-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The duplicated shape alone does not demonstrate a current fault. |
| L5-21 | MINOR | maintainability | base | scripts/stage2_review_lenses.py:915 | The whole-or-nothing atomic write (mkstemp beside the target, fdopen write, `replace`, unlink on failure) is duplicated verbatim in `save_phase6_store` (813-823) and `save_links` (907-917); a later repair to the write mechanism, such as fsyncing before the rename, must be applied in both copies or the two stores diverge in durability. | glm-5.3-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The duplicated atomic-write code alone does not demonstrate a current fault. |
| L5-22 | MINOR | diverging-copies | base | tests/test_stage2_review_lenses.py:31 | The rule "what a valid review_loop declaration looks like" is owned by two independent hand-written copies: `mini_policy()` in the lenses suite and `declaration()` in the policy suite (same five models, families, pools, thresholds, cap). Adding a validated key or changing an approved lens must be edited in both, and the two suites drift silently when only one is updated; a shared conftest fixture (or one built from the other) would own the rule once. | glm-5.3-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — Separate test fixtures alone do not demonstrate a current fault. |
| L5-23 | MINOR | hidden-coupling | base | tests/test_stage2_review_lenses.py:778 | `test_maintenance_lens_does_not_classify_unknown_minor_as_maintenance` selects its lens with `policy_mod.APPROVED_IDS[-1]` while its name and purpose name the maintainability lens; which lens actually runs depends on the tuple order of `APPROVED_LENSES` (stage2_review_policy.py:89). Reordering the approved list makes the test exercise a different lens yet still pass or fail under the maintenance-lens name. | glm-5.3-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The test’s tuple-order dependency alone does not demonstrate that it currently exercises the wrong lens. |
| L6-1 | MAJOR | MAINT | base | docs/WORKFLOW.md:1095 | The same file that now documents the focused-lens loop still states the old loop shape in three other places: the roles table row "4b Review loop — the swarms, then the ladder", the `review-loop` command entry ("round 1 the free swarm … then one eligible ladder rung each, until a round is clean or the ladder is consumed"), and the availability section ("three cheapest reachable paid candidates dynamically fill the Flash swarm"). None mentions the focused lenses, the two-seat round 1, the free second round or the two-round cap, so a maintainer reading the command reference runs and expects the wrong loop; one rule now has diverging copies in one document. | mimo-v2.6-pro | fixed — not a test — docs/WORKFLOW.md describes the focused loop | no — not a test | agree |
| L6-2 | MAJOR | SPEC | base | tests/test_stage2_review_policy.py:393 | The file meant to lie outside the repository is created inside it: the repository fixture returns the very directory the test's temporary path names, so the absolute reference points at an in-repository file and the relative one resolves to a missing path. A refusal caused by a missing file passes the test, and the escape rule the test is named for is never demonstrated. | mimo-v2.6-pro | fixed — not a test — the outside file lies outside the fixture repository | no — not a test | disagree — The test now verifies that the referenced file exists outside the repository. |
| L6-3 | MAJOR | SPEC | base | tests/test_stage2_review_lenses.py:581 | The duplicate-collapse case appends one copied row whose absence or presence leaves the overtake verdict unchanged, so the assertion holds whether or not rows deduplicate by run and source row. The dedup rule this comment claims to prove cannot fail here and is unproven. | mimo-v2.6-pro | fixed — not a test — the duplicate row would reverse the verdict | no — not a test | agree |
| L6-4 | MAJOR | SPEC | base | tests/test_stage2_review_lenses.py:596 | The drawn pool holds one model per family and a single implementer-family member, so any three seats satisfy the distinct-family and one-implementer assertions whatever the roster does. The comment claims duplicate families are refused, but the planted fault cannot occur in this fixture; only the shortfall and one-seat cases exercise a rule. | mimo-v2.6-pro | fixed — not a test — the pool holds two models of one family | no — not a test | disagree — The fixture now adds a second model in the same family and checks multiple draws. |
| L6-5 | MAJOR | MAINT | base | scripts/stage2_review_lenses.py:724 | The repair-revision binding of the night exception and of maintainer authorizations is enforced only when the caller passes a revision; the same test's calls without one return no refusal, so a re-check of any other head can spend the exception or the authorization. The stated rule that an authorization is valid for its own repair revision only holds only when the caller volunteers the revision. | mimo-v2.6-pro | fixed — tests/test_stage2_review_lenses.py::test_exception_requires_reviewed_revision | yes — tests/test_stage2_review_lenses.py::test_exception_requires_reviewed_revision | disagree — Exception checks now refuse when the reviewed revision is absent. |
| L6-6 | MINOR | SPEC | base | plans/changes/review-fewer-rounds/decisions.md:758-760 | The ADR-number note states that the central-configuration change drafted `docs/adr/0026-one-central-harness-configuration.md` and "keeps 0026", but no file of that name exists and the number 0026 belongs to `docs/adr/0026-detached-job-launcher.md`; the record names a nonexistent file and a reservation that is false, so a maintainer checking why this ADR is numbered 0027 finds no supporting fact. | mimo-v2.6-pro | fixed — not a test — the note names the existing files | no — not a test | agree |
| L6-7 | MINOR | MAINT | base | AGENTS.md:192 | The replaced house-rule bullet keeps only "a run started before it keeps its stages and at most two rounds" and drops the rule's operative half — taken rows of round two are repaired and phase 6 checks that repair — which the change's own decision record (Q-17) and its legacy-run answer (S2-15) name as the governing rule for a legacy run. That instruction now appears in no live document, only in the interview record, so the disposition of round-two rows of a legacy run is unstated. | mimo-v2.6-pro | rejected — AGENTS.md is written by the maintainer. The text is proposed in the pull request, and the maintainer decides it there. |  | disagree — The workflow describes repair and phase-6 disposition for legacy rounds. |
| L6-8 | MINOR | MAINT | base | model-endpoints.yaml:847-848 | `free_substitutes` omits `gemini-4-argon` although `free_pool` and `challenger_pool` list it and the per-lens `substitutes` include it. It is the only free-pool member without a declared `anfragen_5h`, so the declared replacement order ("fewest requests per five hours first") cannot place it; the declaration drops it silently instead of naming the exception, so a free seat that drew this model can never be replaced by it and the stated ordering rule does not hold for the list as declared. | mimo-v2.6-pro | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The finding does not establish that the omitted model is an eligible substitute with a declared ordering value. |
| L6-9 | MINOR | MAINT | base | docs/WORKFLOW.md:1830-1832 | The substitution rule reads "A seat-1 model admission no longer admits falls to the lens's first eligible substitute and is reported" — a garbled sentence (a word such as "whose" is missing) that states a seat-failure rule no reader can parse as written, in the paragraph that is the only place the seat-1 fallback is described. | mimo-v2.6-pro | fixed — not a test — the sentence is complete | no — not a test | disagree — This is a wording issue without a demonstrated behavioral fault. |
| L6-10 | MINOR | MAINT | base | tests/test_stage2_review_lenses.py:235 | The two-seat panel contract is stated as carrying no Chao estimator, yet the same test asserts a Chao value for a two-seat panel a few lines below. A maintainer cannot tell which of the two the mechanism is meant to honor. | mimo-v2.6-pro | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | agree |
| L6-11 | MAJOR | SPEC | base | scripts/stage2.py:15049 | `_seat_lens` fires the sole-seat family rule whenever the seat list currently holds one entry, not only when the lens seats a single reviewer: with a two-seat lens whose challenger draw came back empty, the fixed seat is treated as a sole reviewer, may be replaced and dropped from the roster although the missing seat is the challenger, and when no outside-family substitute exists `seat_family_problems` raises `Refused` for the whole run — the policy contract instead requires the run to persist its waiting state and resume on the next invocation ("absent one the run waits"; "When no candidate succeeds, the run persists a waiting state"), so a shrunken reachable pool kills a fresh run outright with no waiting state persisted. | glm-5.3-flash | fixed — tests/test_stage2_review_lenses.py::test_incomplete_two_seat_lens_waits_without_sole_family_rule | yes — tests/test_stage2_review_lenses.py::test_incomplete_two_seat_lens_waits_without_sole_family_rule | disagree — The sole-seat rule now applies only when the policy configures one lens seat. |
| L6-12 | MAJOR | SPEC | base | scripts/stage2.py:16334 | The focused free round's prompt joins the whole `prompts/04b-review-loop.md` body, whose input rules tell the reviewer "A free round is confined to the implementation diff alone — source and test code in bounded hunks … and nothing else in its prompt" (prompts/04b-review-loop.md:32), while the stage actually carries the whole change diff including plans and prompts files; the reviewer receives contradictory scope instructions for the same call and may discount the non-source parts of the diff the focused free round is promised to read. | glm-5.3-flash | fixed — tests/test_stage2_review_lenses.py::test_focused_free_body_includes_whole_diff_without_legacy_scope | yes — tests/test_stage2_review_lenses.py::test_focused_free_body_includes_whole_diff_without_legacy_scope | disagree — The focused free-round prompt extracts the reviewer section and adds the whole-diff instruction. |
| L6-13 | MAJOR | SPEC | base | scripts/stage2.py:15209 | `_decision_row` derives a row's defect category from the Dimension cell and matches it only against `maintainability`, `clear-style`, `taste`, `logic`, `state`, `tests`, `security` and `false-statement`, but the loop's answer format fixes the Dimension vocabulary to `SPEC` and `MAINT` (prompts/04b-review-loop.md:54) — so no row ever receives a deferred category, `minor_disposition` sends every MINOR including maintainability and clear style to the repair path, criterion 13's weekly clean-up deferral is unreachable from the loop's own rows, and `pending_final_repairs` blocks phase 6 on maintainability MINORs the criterion defers (its own refuted case: "maintainability alone requiring a repair"). | glm-5.3-flash | fixed — tests/test_stage2_review_lenses.py::test_a_minor_row_takes_its_category_from_the_loop_record | yes — tests/test_stage2_review_lenses.py::test_a_minor_row_takes_its_category_from_the_loop_record | disagree — The runner now reads an orchestrator category from the status and also recognizes `MAINT`. |
| L6-14 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:103 | `free_roster` applies the sole-seat implementer-family refusal (`sole_seat_family_problem`) only when `policy["free_seats"] == 1`; when `free_seats` is 2–3 the first drawn candidate is appended with no check at all (`elif len(candidates) > 1` skips it), so a family shortfall that leaves the free round with a single seat can seat a reviewer from an implementer family. The spec's policy contract (spec.md:302) says free seats are "at most one seat per implementer family **and none when only one seat**", so the shortfall case must refuse or leave the round empty, not seat the implementer's own family as the sole reviewer. | glm-5.3-flash | fixed — tests/test_stage2_review_lenses.py::test_free_roster_shortfall_excludes_sole_implementer | yes — tests/test_stage2_review_lenses.py::test_free_roster_shortfall_excludes_sole_implementer | disagree — A final check removes a sole reviewer from an implementer family. |
| L6-15 | MINOR | MAINT | base | scripts/stage2.py:15045 | A seat-1 substitution picks the first reachable substitute without checking it against the already seated challenger's family; the resulting two-members-of-one-implementer-family lens then raises `Refused` for the entire run, while the retry path (`_retry_and_substitute.eligible`) treats `seat_family_problems` as per-candidate eligibility and would try the next substitute in declared order. | glm-5.3-flash | fixed — tests/test_stage2_review_lenses.py::test_seat1_substitution_skips_challenger_family_conflict | yes — tests/test_stage2_review_lenses.py::test_seat1_substitution_skips_challenger_family_conflict | disagree — Seat-one substitution now checks candidates against the already seated reviewers. |
| L6-16 | MINOR | MAINT | base | scripts/check_review_formalities.py:217 | The gate parses markdownlint's stdout and stderr as one stream and turns every unmatched nonempty line into a blocking problem ("unrecognised markdownlint output", line 93), so npm or npx install and warning noise on stderr (for example the first uncached `npx --yes markdownlint-cli2` run) fails the formality gate spuriously with no lint finding behind it. | glm-5.3-flash | fixed — tests/test_check_review_formalities.py::test_lint_stderr_notices_do_not_block | yes — tests/test_check_review_formalities.py::test_lint_stderr_notices_do_not_block | disagree — The runner filters stderr to lint findings before parsing it. |
| L6-17 | MINOR | MAINT | base | scripts/check_review_formalities.py:202 | With an explicit `--change`, `run` reads `plan.md` and `spec.md` directly without the existence check the auto-discovery path applies (`touched_changes`), so naming a change folder that lacks either file crashes the gate with an uncaught OSError traceback instead of reporting a finding. | glm-5.3-flash | fixed — tests/test_check_review_formalities.py::test_missing_named_artifact_is_reported | yes — tests/test_check_review_formalities.py::test_missing_named_artifact_is_reported | disagree — The gate catches read errors and reports them as problems. |
| L6-18 | MINOR | MAINT | base | scripts/stage2_review_lenses.py:936 | `seat1_overtake` reassigns `entry` inside the per-model loop, so when several challengers overtake the fixed seat on one lens only the lexicographically last model's overtake survives; earlier overtakes (with their share figures) are silently dropped, and the `no overtake` entry has a different shape (`{"overtake": False}` without lens/model/share keys) than the overtake entry, which a consumer of the report must special-case. | glm-5.3-flash | fixed — tests/test_stage2_review_lenses.py::test_every_overtake_of_seat_one_is_reported_in_one_shape | yes — tests/test_stage2_review_lenses.py::test_every_overtake_of_seat_one_is_reported_in_one_shape | disagree — The report now retains all overtaking challengers in one consistent shape. |
| L6-19 | MINOR | MAINT | base | scripts/stage2_review_policy.py:614 | The module docstring documents `2 = refused (unreadable file, no central endpoint file)` as a distinct exit code, but `main` catches `PolicyRefused` and returns 1 — the same code as findings — so the documented refused exit is unreachable and a caller cannot distinguish a refusal from a finding. Only the "nothing to do without --check" path returns 2. | glm-5.3-flash | fixed — tests/test_stage2_review_policy.py::test_policy_refusal_exit_code | yes — tests/test_stage2_review_policy.py::test_policy_refusal_exit_code | disagree — The policy checker now returns the documented refusal code. |
| L6-20 | MAJOR | SPEC | base | AGENTS.md:24-29 | The one instruction file still prescribes the legacy phase-4b loop. The phase-table row and the Stage-2 paragraph say the loop runs "until a clean round or a consumed ladder — the free swarm, the Flash swarm, then the paid ladder (ADR 0021)", and nothing in AGENTS.md mentions the five lenses, the two seats, the whole-diff free round, the minor-only early end or the phase-6 re-check budget; the only edit is the house rule at line 192 pointing at `review_loop`. Because this change adds that section, every fresh run now takes the focused route (docs/WORKFLOW.md:1819-1875, ADR 0027), so an agent reading AGENTS.md runs the ladder the change replaced, and the file contradicts its own house rule. The plan's step 6 required amending AGENTS.md to match the spec and the actual settings. | minimax-m3 | rejected — AGENTS.md is written by the maintainer. The text is proposed in the pull request, and the maintainer decides it there. |  | agree |
| L6-21 | MAJOR | SPEC | base | prompts/04b-review-loop.md:29-32 | The prompt the focused free round receives still states "A free round is confined to the implementation diff alone — source and test code in bounded hunks, no tools, no repository access", but that round is handed the whole post-repair diff: stage2.py builds this round's body from this same file and feeds it `free_input` in chunks, and its own comment says the focused free round "reads the whole diff with the loop's ordinary body". The reviewer of that round is therefore told its input is bounded implementation code while it is handed plans/, docs/ and ADR hunks, so the isolation and input claims in the contract it reads are false for the route this change activates. | minimax-m3 | rejected — duplicate of L6-12: repaired there. |  | disagree — The focused free-round prompt excludes the legacy input paragraph and explicitly requests the whole diff. |
| L6-22 | MAJOR | MAINT | base | scripts/check_review_formalities.py:93 | The lines this change wrote are far over the repository's Markdown line limit: the cited lines run 107 to about 185 characters, and the repository holds no markdownlint configuration, so MD013 defaults to 80 (the runner's own logs report "Expected: 80"). Every line of a new file counts as written (`new_file_lines`), and the gate this change installs blocks exactly those lines ("only errors on lines the change wrote"), so it would report these very files. The gate runs nowhere yet — ci_gates.py:343-347 says it "has no gate step" until the orchestrator registers it in decisions/gates.yaml, and no such entry exists — so the violation is invisible now and turns the branch red the moment the bootstrap the plan requires registers the gate. | minimax-m3 | fixed — tests/test_check_review_formalities.py::test_markdown_excludes_change_plans_and_line_length | yes — tests/test_check_review_formalities.py::test_markdown_excludes_change_plans_and_line_length | disagree — The current checker explicitly excludes `MD013`, so registering it would not produce the claimed line-length failures. |
| L6-23 | MAJOR | SPEC | base | scripts/stage2.py:15208 | The MINOR's category is read from the loop row's Dimension cell (`item[2]`), whose only values are `SPEC` and `MAINT` (prompts/04b-review-loop.md:54, prompts/06-review.md:66), and is compared with `logic`, `state`, `tests`, `security`, `false-statement`, `maintainability`, `clear-style`, `taste`. No Dimension value can match, so `category` is always `None` and `minor_disposition` returns `repair` for every MINOR. Criterion 13's deferral of maintainability and clear-style MINORs to the weekly clean-up therefore never happens, criterion 9's minor-only early end cannot fire on such a finding, and criterion 21 has nothing to collect. The library test (tests/test_stage2_review_lenses.py::test_minor_dispositions) supplies the category itself and never exercises this mapping, so the gap is green in the suite. | minimax-m3 | rejected — duplicate of L6-13: repaired there. |  | disagree — The runner now reads the category from the status and recognizes `MAINT`; the claim that every category is `None` is outdated. |
| L6-24 | MAJOR | SPEC | base | scripts/stage2.py:16314 | The focused seat's prompt replaces the body of prompts/04b-review-loop.md with a two-line lens header, so the reviewer is never told the dimensions `SPEC`/`MAINT`, the severities, that every row must be in English, that no customer name may appear in a row, or that a finding reads without the spec beside it. Only `ANSWER_FORMAT` and `READ_REQUEST` remain, and they name the columns but not their values. The focused rows' Dimension cell therefore has no defined vocabulary, while the loop record, the release and the phase-6 verdict read that same cell as `SPEC`/`MAINT` — and with M1 the classification of every MINOR is decided by a cell nobody was told how to fill. | minimax-m3 | fixed — tests/test_stage2_review_lenses.py::test_focused_requirements_define_review_rules | yes — tests/test_stage2_review_lenses.py::test_focused_requirements_define_review_rules | agree |
| L6-25 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:1233 | The `report --state` branch of the CLI feeds `model_lens_shares` the rows of `round1_accepted_rows`, which keeps only accepted rows and whose dicts carry neither a `model` nor a `lens` key (`stage2._decision_row` returns id/severity/disposition/disposition_detail/category; the runner's persisted `lens` record holds roster entries, not rows). The command therefore prints `shares: {"by_model": {}, "by_lens": {}}` for every state the runner writes, and a fabricated `share: 1.0` for any state whose rows do carry those keys, because the denominator is the accepted rows themselves and not the triaged ones. The verb's help promises "print per-model and per-lens shares of a run state"; the runner's own report path (`stage2.focused_report`) builds the rows with `model`/`lens` correctly, this CLI path does not, and no test covers it. | minimax-m3 | fixed — tests/test_stage2_review_lenses.py::test_report_state_reads_model_and_lens_over_triaged_rows | yes — tests/test_stage2_review_lenses.py::test_report_state_reads_model_and_lens_over_triaged_rows | disagree — The state report now reads `state_share_rows` and refuses when those rows are unavailable. |
| L6-26 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:1057 | `calibration_record` writes `chao_calls_rereview` as `panel["chao"] is None or panel["chao"] > panel["S"]`. A two-seat panel never fills `chao` unless f2 > 0, so under the declared policy (`lens_seats: 2` in model-endpoints.yaml) every exported lens — including a lens with zero accepted findings, which is exported with `zero_findings: true` as well — is exported with `chao_calls_rereview: true`. The Chao diagnostic does not apply to a two-seat panel (`seat_panel`'s and `overlap_diagnostics`' own docstrings say "no Chao" for two seats; the export contract in docs/research/review-fewer-rounds-calibration.md limits the Chao diagnostic to "three seats with `f2 > 0`"), so the export turns "this estimator does not apply" into a re-review signal in the maintainer's calibration evidence. | minimax-m3 | fixed — tests/test_stage2_review_lenses.py::test_two_seat_calibration_has_no_chao_verdict | yes — tests/test_stage2_review_lenses.py::test_two_seat_calibration_has_no_chao_verdict | disagree — The export now sets the Chao re-review field to `None` for two seats. |
| L6-27 | MINOR | MAINT | base | model-endpoints.yaml:843 | The declaration is to be the single authority for the seating, and the switch "stays a maintainer edit of the central setting" (Q-30), yet the fixed seat's model id is also written into two live doctrine pages ("the fixed DeepSeek Flash seat"), into the ADR's decision and into the measurement note the declaration cites as `seat1_citation.source`. Editing `seat1_model` changes one line and leaves four stale statements, and the validator's citation check then points at a note that measures the old model. | minimax-m3 | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | disagree — The cited measurement is dated evidence for the original seat; the row does not establish a current incorrect scheduling result. |
| L6-28 | MINOR | SPEC | base | docs/adr/0027-focused-review-with-a-shadow-period.md:111 | ADR 0027 §9 states that an added check question "applies at once" — the exact wording the maintainer's confirmed decision S-11 replaced: "an added check question is committed on the branch of the change whose phase 6 found it and reaches other lanes when that PR merges; 'applies immediately' is reworded to 'applies from the merge on'". The ADR is the record of that decision, so the decision document states the superseded rule and contradicts decisions.md in the same change. | minimax-m3 | fixed — not a test — ADR 0027 says: from the merge on | no — not a test | disagree — The ADR now says the addition applies from the merge. |
| L6-29 | MINOR | MAINT | base | plans/changes/review-fewer-rounds/research.md:23-30 | The research note of record still carries the template's two reminders: "this file is empty until it has run" and "The frontmatter says `provenance: human-written` — that holds for this skeleton", while the file is filled with the exploration and the public-evidence research and its own frontmatter reads `provenance: ai-drafted-reviewed` with `produced_by` and `review`. A reader of the file of record is told to perform a provenance update that is already done and that the file is empty when it is not. | minimax-m3 | rejected — maintainability only, no wrong result; left to the weekly clean-up (criterion 13). |  | agree |
| L6-30 | MINOR | SPEC | base | docs/WORKFLOW.md:1840-1842 | The workflow defines the implementer family by the change's `## Time used` ledger ("the models the plan's `## Time used` records name with verb `implement`"), while the maintainer's confirmed Q-38 defines it by the reviewed diff ("every model whose implement attempt left edits in the reviewed diff"). The readings differ for an implement attempt whose edits were later replaced: the ledger rule still removes that family from the seats although its code is gone, and it removes a model that left edits under a different verb. The rule decides which families may review, so the divergence belongs in one place before the first focused run seats. | minimax-m3 | rejected — duplicate of L6-31: repaired there. |  | agree |
| L6-31 | MINOR | SPEC | base | scripts/stage2.py:14977 | The implementer families are every model with an `implement` record in the plan's time ledger, whatever the attempt's result and whatever its edits. In this change all three implement attempts were rejected (glm-5.3-flash twice, claude-sonnet-5-5 once), so no implement attempt left edits in the reviewed diff, yet zhipu and anthropic are barred from every seat; the diff's code came from the accepted repair attempts, which the spec says do not add families. The spec counts a family only when the attempt "left edits in the reviewed diff". | minimax-m3 | fixed — tests/test_stage2.py::test_only_an_implement_attempt_that_left_edits_restricts_the_seats | yes — tests/test_stage2.py::test_only_an_implement_attempt_that_left_edits_restricts_the_seats | disagree — The implementation now filters for accepted implement records; the claim that it includes every attempt is outdated. |

Rounds run: 6

Record digest: sha256:ff0554fe8afd08c2caf9420b94b3a44fe905a724b0c99ac992bf9751303f2639

Record identity: sha256:b30edede63a1b585b194292a66d883ad5327d251d4815e8880b473682e283af8

Cut rounds: 1, 2

Loop state: {"consumed": ["lens:spec-fidelity-and-scope", "lens:hostile-input-and-failure-paths", "lens:state-retry-and-abort", "lens:tests-as-evidence", "lens:maintainability", "free-round"], "free": {}, "lenses_run": {"attempts": [{"failure": "pi call failed: exit 1 (403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"})", "lens": "hostile-input-and-failure-paths", "order": ["glm-5.3", "hy4-preview", "grok-4.7", "step-5-preview", "deepseek-v4-pro", "qwen3.7-plus", "qwen3.8-max", "minimax-m3.1-flash", "glm-5.2", "glm-5.3-flash", "mimo-v2.6-flash", "mimo-v2.5-pro", "mimo-v2.6-pro", "qwen3.8-flash", "kimi-k3", "mimo-v2.5", "minimax-m3", "kimi-k2.7-code"], "outcome": "substituted", "retried": true, "seat": "hy3", "seed": 1106492264, "substitute": "step-5-preview"}, {"failure": "pi call failed: exit 1 (410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"})", "lens": "state-retry-and-abort", "order": ["hy4-preview", "qwen3.7-plus", "minimax-m3.1-flash", "glm-5.2", "step-5-preview", "hy3", "glm-5.3-flash", "qwen3.8-max", "mimo-v2.5-pro", "minimax-m3", "grok-4.7", "mimo-v2.6-pro", "glm-5.3", "deepseek-v4-pro", "kimi-k3", "mimo-v2.6-flash", "qwen3.8-flash", "kimi-k2.7-code"], "outcome": "substituted", "retried": true, "seat": "mimo-v2.5", "seed": 3282696558, "substitute": "qwen3.7-plus"}, {"failure": "pi call failed: exit 1 (410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"})", "lens": "tests-as-evidence", "order": ["step-5-preview", "kimi-k3", "qwen3.8-flash", "glm-5.2", "hy4-preview", "mimo-v2.6-pro", "qwen3.7-plus", "mimo-v2.6-flash", "minimax-m3.1-flash", "grok-4.7", "glm-5.3-flash", "minimax-m3", "mimo-v2.5-pro", "hy3", "glm-5.3", "deepseek-v4-pro", "kimi-k2.7-code", "qwen3.8-max"], "outcome": "substituted", "retried": true, "seat": "mimo-v2.5", "seed": 274426974, "substitute": "step-5-preview"}, {"failure": "malformed finding output: expected six-cell findings or exactly 'No finding.'", "lens": "maintainability", "order": ["grok-4.7", "hy3", "glm-5.3-flash", "qwen3.7-plus", "step-5-preview", "minimax-m3.1-flash", "mimo-v2.6-flash", "glm-5.2", "qwen3.8-max", "mimo-v2.6-pro", "minimax-m3", "glm-5.3", "mimo-v2.5-pro", "mimo-v2.5", "kimi-k3", "deepseek-v4-pro", "hy4-preview", "kimi-k2.7-code"], "outcome": "substituted", "retried": false, "seat": "qwen3.8-flash", "seed": 1631586745, "substitute": "glm-5.3-flash"}], "availability": {"checked_at": "2026-12-04T21:08:35+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-flash-free": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k2.7-code": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model kimi-k2.7-code isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["deepseek-v4.1-flash", "glm-5.3-flash", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "qwen3.7-plus", "qwen3.8-flash", "step-5-preview"]}, "chunk_coverage": [{"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "done"}, {"files": ["scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/stage2.py", "scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py"], "label": "part 2 of 3", "status": "done"}, {"files": ["tests/test_stage2.py", "tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 3 of 3", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 3, "seat": "deepseek-v4.1-flash", "stage": "lens:state-retry-and-abort"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 3, "seat": "mimo-v2.5", "stage": "lens:state-retry-and-abort"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 3, "seat": "mimo-v2.5", "stage": "lens:state-retry-and-abort"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 3, "seat": "hy4-preview", "stage": "lens:state-retry-and-abort"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "done"}, {"files": ["scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/stage2.py", "scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py"], "label": "part 2 of 3", "status": "done"}, {"files": ["tests/test_stage2.py", "tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 3 of 3", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 3, "seat": "qwen3.7-plus", "stage": "lens:state-retry-and-abort"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "done"}, {"files": ["scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/stage2.py", "scripts/stage2_availability.py", "scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py"], "label": "part 2 of 3", "status": "done"}, {"files": ["tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 3 of 3", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 4, "seat": "deepseek-v4.1-flash", "stage": "lens:tests-as-evidence"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 4, "seat": "mimo-v2.5", "stage": "lens:tests-as-evidence"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md", "plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md"], "label": "part 1 of 3", "status": "done"}, {"files": ["scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/stage2.py", "scripts/stage2_availability.py", "scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py"], "label": "part 2 of 3", "status": "done"}, {"files": ["tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 3 of 3", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 4, "seat": "step-5-preview", "stage": "lens:tests-as-evidence"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "done"}, {"files": ["plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md", "scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/stage2.py", "scripts/stage2_availability.py"], "label": "part 2 of 4", "status": "done"}, {"files": ["scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_availability.py"], "label": "part 3 of 4", "status": "done"}, {"files": ["tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 4 of 4", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 5, "seat": "deepseek-v4.1-flash", "stage": "lens:maintainability"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 5, "seat": "qwen3.8-flash", "stage": "lens:maintainability"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 5, "seat": "grok-4.7", "stage": "lens:maintainability"}, {"complete": false, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "failed"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 5, "seat": "hy3", "stage": "lens:maintainability"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "done"}, {"files": ["plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md", "scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/stage2.py", "scripts/stage2_availability.py"], "label": "part 2 of 4", "status": "done"}, {"files": ["scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_availability.py"], "label": "part 3 of 4", "status": "done"}, {"files": ["tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 4 of 4", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 5, "seat": "glm-5.3-flash", "stage": "lens:maintainability"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "done"}, {"files": ["plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md", "scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/run_report.py", "scripts/stage2.py", "scripts/stage2_availability.py"], "label": "part 2 of 4", "status": "done"}, {"files": ["scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_availability.py"], "label": "part 3 of 4", "status": "done"}, {"files": ["tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 4 of 4", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 6, "seat": "mimo-v2.6-pro", "stage": "free-round"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "done"}, {"files": ["plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md", "scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/run_report.py", "scripts/stage2.py", "scripts/stage2_availability.py"], "label": "part 2 of 4", "status": "done"}, {"files": ["scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_availability.py"], "label": "part 3 of 4", "status": "done"}, {"files": ["tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 4 of 4", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 6, "seat": "glm-5.3-flash", "stage": "free-round"}, {"complete": true, "parts": [{"files": ["AGENTS.md", "docs/WORKFLOW.md", "docs/adr/0027-focused-review-with-a-shadow-period.md", "docs/how-it-works.md", "docs/research/2026-11-08-lens-seat-measurement.md", "docs/research/review-fewer-rounds-calibration.md", "model-endpoints.yaml", "plans/INDEX.md", "plans/changes/review-fewer-rounds/decisions.md", "plans/changes/review-fewer-rounds/design.md", "plans/changes/review-fewer-rounds/findings.md", "plans/changes/review-fewer-rounds/plan.md", "plans/changes/review-fewer-rounds/research.md"], "label": "part 1 of 4", "status": "done"}, {"files": ["plans/changes/review-fewer-rounds/spec.md", "prompts/04b-review-loop.md", "prompts/06-review.md", "scripts/check_review_formalities.py", "scripts/ci_gates.py", "scripts/run_report.py", "scripts/stage2.py", "scripts/stage2_availability.py"], "label": "part 2 of 4", "status": "done"}, {"files": ["scripts/stage2_review_lenses.py", "scripts/stage2_review_policy.py", "tests/test_check_review_formalities.py", "tests/test_stage2.py", "tests/test_stage2_availability.py"], "label": "part 3 of 4", "status": "done"}, {"files": ["tests/test_stage2_review_lenses.py", "tests/test_stage2_review_policy.py"], "label": "part 4 of 4", "status": "done"}], "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round": 6, "seat": "minimax-m3", "stage": "free-round"}], "free_round": {"availability": {"checked_at": "2026-12-04T21:08:35+00:00", "reachable": ["deepseek-v4.1-flash", "glm-5.3-flash", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "qwen3.7-plus", "qwen3.8-flash", "step-5-preview"]}, "pool": ["deepseek-v4.1-flash", "glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "mimo-v2.6-pro", "mimo-v2.6-flash", "qwen3.7-plus", "minimax-m3.1-flash", "step-5-preview"], "scheduled": true, "seats": ["mimo-v2.6-pro", "glm-5.3-flash", "minimax-m3"], "seed": 2506425658, "shortfall": null}, "frozen_policy": {"calibration_report": null, "challenger_pool": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"], "comparison": "gt", "finding_cap": 5, "free_pool": ["deepseek-v4.1-flash", "glm-5.3-flash", "qwen3.8-flash", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"], "free_seats": 3, "free_substitutes": ["kimi-k3", "kimi-k3.1-pro", "qwen3.8-max", "grok-4.7", "glm-5.3", "step-5-preview", "glm-5.2", "deepseek-v4-pro", "hy4-preview", "kimi-k2.7-code", "minimax-m3", "mimo-v2.5-pro", "mimo-v2.6-pro", "claude-haiku-5-5", "minimax-m3.1-flash", "hy3", "qwen3.7-plus", "qwen3.8-flash", "glm-5.3-flash", "mimo-v2.5", "mimo-v2.6-flash", "deepseek-v4.1-flash"], "lens_seats": 2, "lenses": [{"id": "spec-fidelity-and-scope", "questions": [{"source": "decisions.md#Q-13", "text": "Does every criterion hold for its trigger, state and refuting case?"}, {"source": "decisions.md#Q-13", "text": "Does the implementation preserve the recorded decisions and non-goals?"}, {"source": "decisions.md#Q-13", "text": "Do current user instructions promise behavior the implementation actually provides?"}], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, {"id": "hostile-input-and-failure-paths", "questions": [{"source": "decisions.md#Q-13", "text": "Can malformed, adversarial or missing input bypass a boundary?"}, {"source": "decisions.md#Q-13", "text": "Do timeout, denial and dependency failure stop safely with truthful evidence?"}, {"source": "decisions.md#Q-13", "text": "Can credentials or outside data enter output or foreign calls?"}], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, {"id": "state-retry-and-abort", "questions": [{"source": "decisions.md#Q-13", "text": "Does retry/resume preserve revision, ownership and completed work?"}, {"source": "decisions.md#Q-13", "text": "Can abort/crash leave ambiguous or replayable state?"}, {"source": "decisions.md#Q-13", "text": "Do concurrent operations, stale receipts or release/reset bypass a limit?"}], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, {"id": "tests-as-evidence", "questions": [{"source": "decisions.md#Q-13", "text": "Does each criterion have evidence that reaches the production boundary?"}, {"source": "decisions.md#Q-13", "text": "Would its stated fault turn that evidence red?"}, {"source": "decisions.md#Q-13", "text": "Do fixtures hide failure, partial results or a missing prerequisite?"}], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, {"id": "maintainability", "questions": [{"source": "decisions.md#Q-13", "text": "Does one place own each rule without diverging copies?"}, {"source": "decisions.md#Q-13", "text": "Does the repair close the faulty mechanism across its callers?"}, {"source": "decisions.md#Q-13", "text": "Can a later maintainer understand and change the behavior without hidden coupling or unrelated scope?"}], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}], "live_decision": null, "minor_early_end": true, "mode": "shadow", "model_families": {"claude-haiku-5-5": "anthropic", "claude-opus-5-5": "anthropic", "claude-sonnet-5-5": "anthropic", "deepseek-v4-pro": "deepseek", "deepseek-v4.1-flash": "deepseek", "gemini-4-argon": "google", "glm-5.2": "zhipu", "glm-5.3": "zhipu", "glm-5.3-flash": "zhipu", "gpt-5.6-luna": "openai", "gpt-6-luna": "openai", "gpt-6.1-terra": "openai", "grok-4.7": "xai", "hy3": "tencent", "hy4-preview": "tencent", "kimi-k2.7-code": "moonshot", "kimi-k3": "moonshot", "kimi-k3.1-pro": "moonshot", "mimo-v2.5": "xiaomi", "mimo-v2.5-pro": "xiaomi", "mimo-v2.6-flash": "xiaomi", "mimo-v2.6-pro": "xiaomi", "minimax-m3": "minimax", "minimax-m3.1-flash": "minimax", "qwen3.7-plus": "alibaba", "qwen3.8-flash": "alibaba", "qwen3.8-max": "alibaba", "step-5-preview": "stepfun"}, "phase6_rechecks": 1, "rounds": 2, "seat1_citation": {"date": "2026-11-08", "source": "docs/research/2026-11-08-lens-seat-measurement.md"}, "seat1_model": "deepseek-v4.1-flash", "seat1_since": "2026-11-08", "threshold": 0.5, "trigger": "singleton_share"}, "lens": {"hostile-input-and-failure-paths": {"draw": {"lens": "hostile-input-and-failure-paths", "picked": "hy3", "pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "minimax-m3.1-flash", "step-5-preview"], "seed": 4262410442}, "lens": "hostile-input-and-failure-paths", "seats": ["deepseek-v4.1-flash", "hy3"], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, "maintainability": {"answered_seats": ["deepseek-v4.1-flash", "glm-5.3-flash"], "draw": {"lens": "maintainability", "picked": "qwen3.8-flash", "pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "minimax-m3.1-flash", "step-5-preview"], "seed": 4262410442}, "lens": "maintainability", "seats": ["deepseek-v4.1-flash", "qwen3.8-flash"], "substitutes": ["glm-5.3-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, "spec-fidelity-and-scope": {"draw": {"lens": "spec-fidelity-and-scope", "picked": "kimi-k3", "pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "minimax-m3.1-flash", "step-5-preview"], "seed": 4262410442}, "lens": "spec-fidelity-and-scope", "seats": ["deepseek-v4.1-flash", "kimi-k3"], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, "state-retry-and-abort": {"draw": {"lens": "state-retry-and-abort", "picked": "mimo-v2.5", "pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "minimax-m3.1-flash", "step-5-preview"], "seed": 4262410442}, "lens": "state-retry-and-abort", "seats": ["deepseek-v4.1-flash", "mimo-v2.5"], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}, "tests-as-evidence": {"answered_seats": ["deepseek-v4.1-flash", "step-5-preview"], "draw": {"lens": "tests-as-evidence", "picked": "mimo-v2.5", "pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "minimax-m3.1-flash", "step-5-preview"], "seed": 4262410442}, "lens": "tests-as-evidence", "seats": ["deepseek-v4.1-flash", "mimo-v2.5"], "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "gpt-6-luna", "claude-haiku-5-5", "minimax-m3", "mimo-v2.6-pro", "deepseek-v4-pro", "glm-5.2", "glm-5.3", "hy3", "hy4-preview", "mimo-v2.5-pro", "mimo-v2.6-flash", "qwen3.7-plus", "qwen3.8-max", "kimi-k3", "kimi-k2.7-code", "grok-4.7", "gpt-5.6-luna", "gemini-4-argon", "kimi-k3.1-pro", "minimax-m3.1-flash", "step-5-preview"]}}, "measurements": [{"call_count": 12, "calls": [{"batch_seconds": 159.232, "model": "deepseek-v4.1-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 159.232, "model": "qwen3.8-flash", "outcome": "failed", "tokens": null}, {"batch_seconds": 233.63, "model": "deepseek-v4.1-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 100.068, "model": "deepseek-v4.1-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 95.713, "model": "deepseek-v4.1-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 102.442, "model": "qwen3.8-flash", "outcome": "failed", "tokens": null}, {"batch_seconds": 2.168, "model": "grok-4.7", "outcome": "failed", "tokens": null}, {"batch_seconds": 2.617, "model": "hy3", "outcome": "failed", "tokens": null}, {"batch_seconds": 86.794, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 139.706, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 67.371, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 117.429, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}], "lens": "maintainability", "round": 5, "stage": "lens:maintainability", "unmeasured": ["tokens was not measured; the run records the gap instead of a guess", "verification was not measured; the run records the gap instead of a guess"]}, {"call_count": 12, "calls": [{"batch_seconds": 470.388, "model": "mimo-v2.6-pro", "outcome": "answered", "tokens": null}, {"batch_seconds": 470.388, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 470.388, "model": "minimax-m3", "outcome": "answered", "tokens": null}, {"batch_seconds": 797.036, "model": "mimo-v2.6-pro", "outcome": "answered", "tokens": null}, {"batch_seconds": 797.036, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 797.036, "model": "minimax-m3", "outcome": "answered", "tokens": null}, {"batch_seconds": 239.114, "model": "mimo-v2.6-pro", "outcome": "answered", "tokens": null}, {"batch_seconds": 239.114, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 239.114, "model": "minimax-m3", "outcome": "answered", "tokens": null}, {"batch_seconds": 413.745, "model": "mimo-v2.6-pro", "outcome": "answered", "tokens": null}, {"batch_seconds": 413.745, "model": "glm-5.3-flash", "outcome": "answered", "tokens": null}, {"batch_seconds": 413.745, "model": "minimax-m3", "outcome": "answered", "tokens": null}], "lens": "free-round", "round": 6, "stage": "free-round", "unmeasured": ["tokens was not measured; the run records the gap instead of a guess", "verification was not measured; the run records the gap instead of a guess"]}], "observations": {"hostile-input-and-failure-paths": {"S": 0, "chao": null, "f1": 0, "f2": 0, "jackknife": 0.0, "seats": 2, "singleton_share": null}, "maintainability": {"S": 9, "chao": 15.0, "f1": 6, "f2": 3, "jackknife": 12.0, "seats": 2, "singleton_share": 0.6666666666666666}, "spec-fidelity-and-scope": {"S": 0, "chao": null, "f1": 0, "f2": 0, "jackknife": 0.0, "seats": 2, "singleton_share": null}, "state-retry-and-abort": {"S": 0, "chao": null, "f1": 0, "f2": 0, "jackknife": 0.0, "seats": 2, "singleton_share": null}, "tests-as-evidence": {"S": 0, "chao": null, "f1": 0, "f2": 0, "jackknife": 0.0, "seats": 2, "singleton_share": null}}, "phase6": {"authorizations": [], "night_mechanism": null, "night_used": false, "rechecks_used": 0}, "plan": {"class": "architectural", "text_only": false}, "policy_digest": "sha256:83319a290caf166b5fc1960f4ed91637737b0cc379d5064ff546a820c77a17e8", "revision": "sha256:cc9ab04de68711cece357aa127a2c5584f2ba4e1b54df109f6c3d73a27e1ee91", "round_lens": {"5": {"date": "2026-12-04", "head": "8d758e6e82f5ce5b968daf8e6c6cc5af0f8ccd71", "lens": "maintainability", "stage": "lens:maintainability"}, "6": {"date": "2026-12-04", "head": "0483db812e05a2dc4989ecc8d073299371d3f84c", "lens": "free-round", "stage": "free-round"}}, "rounds": {}, "rows": [{"admitted": false, "file": "scripts/stage2.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 6090, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M6", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "scripts/stage2.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 15369, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M7", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "scripts/stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 204, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M5", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "scripts/stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 813, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M6", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "scripts/stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 386, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M7", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 797, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M2", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 31, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M3", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_policy.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 241, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M4", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 973, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M5", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_policy.py", "group": null, "id": "L5-1", "invariant": null, "lens": "maintainability", "line": 88, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M-1", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "model-endpoints.yaml", "group": null, "id": "L5-2", "invariant": null, "lens": "maintainability", "line": 765, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M-2", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "plans/changes/review-fewer-rounds/design.md", "group": null, "id": "L5-3", "invariant": null, "lens": "maintainability", "line": 39, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M-3", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L5-4", "invariant": null, "lens": "maintainability", "line": 15045, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M1", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/check_review_formalities.py", "group": null, "id": "L5-5", "invariant": null, "lens": "maintainability", "line": 30, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M2", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L5-6", "invariant": null, "lens": "maintainability", "line": 14925, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M3", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-7", "invariant": null, "lens": "maintainability", "line": 446, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M1", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_policy.py", "group": null, "id": "L5-8", "invariant": null, "lens": "maintainability", "line": 551, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M2", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-9", "invariant": null, "lens": "maintainability", "line": 1210, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M3", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-10", "invariant": null, "lens": "maintainability", "line": 142, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M4", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L5-11", "invariant": null, "lens": "maintainability", "line": 734, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MAJOR", "source": "M1", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "docs/how-it-works.md", "group": null, "id": "L5-12", "invariant": null, "lens": "maintainability", "line": 102, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M-4", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "plans/changes/review-fewer-rounds/research.md", "group": null, "id": "L5-13", "invariant": null, "lens": "maintainability", "line": 1, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M-5", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "plans/changes/review-fewer-rounds/plan.md", "group": null, "id": "L5-14", "invariant": null, "lens": "maintainability", "line": 196, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M-6", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/check_review_formalities.py", "group": null, "id": "L5-15", "invariant": null, "lens": "maintainability", "line": 128, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M4", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L5-16", "invariant": null, "lens": "maintainability", "line": 5164, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "deepseek-v4.1-flash", "severity": "MINOR", "source": "M5", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "MN-1", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "MNT-1", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MN-2", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MN-3", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MN-4", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MNT-2", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MNT-3", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MNT-4", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MNT-5", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "MNT-6", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 904, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M3", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 748, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M4", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 200, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M5", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "maintainability", "line": 734, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M6", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-17", "invariant": null, "lens": "maintainability", "line": 1219, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "M1", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-18", "invariant": null, "lens": "maintainability", "line": 159, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "M2", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-19", "invariant": null, "lens": "maintainability", "line": 481, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M3", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-20", "invariant": null, "lens": "maintainability", "line": 204, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M4", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L5-21", "invariant": null, "lens": "maintainability", "line": 915, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M5", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L5-22", "invariant": null, "lens": "maintainability", "line": 31, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M1", "stage": "lens:maintainability", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L5-23", "invariant": null, "lens": "maintainability", "line": 778, "mechanism": null, "provenance": null, "reason": null, "round": 5, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "M2", "stage": "lens:maintainability", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "P2-1", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "P2-2", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "1", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "2", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "P2-3", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "P2-4", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "P2-5", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "3", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "4", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "5", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "docs/WORKFLOW.md", "group": null, "id": "L6-1", "invariant": null, "lens": "free-round", "line": 1095, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_policy.py", "group": null, "id": "L6-2", "invariant": null, "lens": "free-round", "line": 393, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "R6-1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L6-3", "invariant": null, "lens": "free-round", "line": 581, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "R6-2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L6-4", "invariant": null, "lens": "free-round", "line": 596, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "R6-3", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L6-5", "invariant": null, "lens": "free-round", "line": 423, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MAJOR", "source": "R6-4", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "plans/changes/review-fewer-rounds/decisions.md", "group": null, "id": "L6-6", "invariant": null, "lens": "free-round", "line": 758, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "AGENTS.md", "group": null, "id": "L6-7", "invariant": null, "lens": "free-round", "line": 192, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "3", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "model-endpoints.yaml", "group": null, "id": "L6-8", "invariant": null, "lens": "free-round", "line": 847, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "4", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "docs/WORKFLOW.md", "group": null, "id": "L6-9", "invariant": null, "lens": "free-round", "line": 1830, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "5", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "tests/test_stage2_review_lenses.py", "group": null, "id": "L6-10", "invariant": null, "lens": "free-round", "line": 235, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "mimo-v2.6-pro", "severity": "MINOR", "source": "R6-5", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "R1-P1-1", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "R1-P1-2", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R1-P1-3", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R1-P1-4", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R1-P1-5", "stage": "free-round", "trigger": null}, {"admitted": false, "file": "scripts/stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "free-round", "line": 1087, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R6-P3-4", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R4-1", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R4-2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-11", "invariant": null, "lens": "free-round", "line": 15049, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "L6-1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-12", "invariant": null, "lens": "free-round", "line": 16334, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "L6-2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-13", "invariant": null, "lens": "free-round", "line": 15209, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "L6-3", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L6-14", "invariant": null, "lens": "free-round", "line": 103, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MAJOR", "source": "R6-P3-1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-15", "invariant": null, "lens": "free-round", "line": 15045, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "L6-4", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/check_review_formalities.py", "group": null, "id": "L6-16", "invariant": null, "lens": "free-round", "line": 217, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "L6-5", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/check_review_formalities.py", "group": null, "id": "L6-17", "invariant": null, "lens": "free-round", "line": 202, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "L6-6", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L6-18", "invariant": null, "lens": "free-round", "line": 936, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R6-P3-2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_policy.py", "group": null, "id": "L6-19", "invariant": null, "lens": "free-round", "line": 614, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "glm-5.3-flash", "severity": "MINOR", "source": "R6-P3-3", "stage": "free-round", "trigger": null}, {"admitted": false, "file": "scripts/check_review_formalities.py", "group": null, "id": null, "invariant": null, "lens": "free-round", "line": 202, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "M4", "stage": "free-round", "trigger": null}, {"admitted": false, "file": "scripts/check_review_formalities.py", "group": null, "id": null, "invariant": null, "lens": "free-round", "line": 206, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "M5", "stage": "free-round", "trigger": null}, {"admitted": false, "file": "scripts/check_review_formalities.py", "group": null, "id": null, "invariant": null, "lens": "free-round", "line": 142, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "M6", "stage": "free-round", "trigger": null}, {"admitted": false, "file": "scripts/stage2_review_lenses.py", "group": null, "id": null, "invariant": null, "lens": "free-round", "line": 458, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "R3", "stage": "free-round", "trigger": null}, {"admitted": false, "file": "scripts/stage2_review_policy.py", "group": null, "id": null, "invariant": null, "lens": "free-round", "line": 22, "mechanism": null, "provenance": null, "reason": "MINOR cap of 5 reached for this seat answer", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "R4", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "L6-1", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "L6-2", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "L6-3", "stage": "free-round", "trigger": null}, {"admitted": false, "file": null, "group": null, "id": null, "invariant": null, "lens": "free-round", "line": null, "mechanism": null, "provenance": null, "reason": "no file and line (line 0 names an absent item)", "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "L6-4", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "AGENTS.md", "group": null, "id": "L6-20", "invariant": null, "lens": "free-round", "line": 24, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "P1-1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "prompts/04b-review-loop.md", "group": null, "id": "L6-21", "invariant": null, "lens": "free-round", "line": 29, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "P1-2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "docs/WORKFLOW.md", "group": null, "id": "L6-22", "invariant": null, "lens": "free-round", "line": 1868, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "P1-3", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-23", "invariant": null, "lens": "free-round", "line": 15208, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "M1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-24", "invariant": null, "lens": "free-round", "line": 16314, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "M2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L6-25", "invariant": null, "lens": "free-round", "line": 1233, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "R1", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2_review_lenses.py", "group": null, "id": "L6-26", "invariant": null, "lens": "free-round", "line": 1057, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MAJOR", "source": "R2", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "model-endpoints.yaml", "group": null, "id": "L6-27", "invariant": null, "lens": "free-round", "line": 843, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "P1-4", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "docs/adr/0027-focused-review-with-a-shadow-period.md", "group": null, "id": "L6-28", "invariant": null, "lens": "free-round", "line": 111, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "P1-5", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "plans/changes/review-fewer-rounds/research.md", "group": null, "id": "L6-29", "invariant": null, "lens": "free-round", "line": 23, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "P1-6", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "docs/WORKFLOW.md", "group": null, "id": "L6-30", "invariant": null, "lens": "free-round", "line": 1840, "mechanism": null, "provenance": "pre-existing", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "P1-7", "stage": "free-round", "trigger": null}, {"admitted": true, "file": "scripts/stage2.py", "group": null, "id": "L6-31", "invariant": null, "lens": "free-round", "line": 14977, "mechanism": null, "provenance": "repair-introduced", "reason": null, "round": 6, "seat": "minimax-m3", "severity": "MINOR", "source": "M3", "stage": "free-round", "trigger": null}], "substitutions": [], "waiting_since": null}, "paid": {}}

Kept from the loop record:

> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> kimi-k3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> The diff was cut: the change diff was cut at 4000 of 7318 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> hy3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."}); retried once on the same input
> substitute glm-5.3 for hy3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> substitute hy4-preview for hy3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> substitute grok-4.7 for hy3 failed: pi call failed: exit 1 (opencode-go API error (403): {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> hy3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."}); replaced by step-5-preview (redrawn with seed 1106492264)
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> hy3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> glm-5.3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> hy4-preview failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> grok-4.7 failed: pi call failed: exit 1 (opencode-go API error (403): {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> step-5-preview's row HI-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · Input boundary · implementation · `scripts/stage2.py:_review_round`, `bounded_review_diff` · Focused and free rounds still receive `bounded_review_diff(change_diff(root))`, which truncates input at `REVIEW_DIFF_MAX_LINES`; no chunking or coverage check is wired into the runner. The truncated round is nevertheless consumed and can complete the loop, so files beyond the cutoff are never reviewed while the run proceeds toward phase 6. `chunk_coverage_problems` is only tested in isolation. Oversized input must pause or be completely chunked before a round can count as served.
> step-5-preview's row HI-2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · Fail-open budget · implementation · `scripts/stage2.py:_phase6_run`, `phase6_budget`, `review` · `_phase6_run` converts any `Refused` from `read_state` into `None`, and `phase6_budget` consequently returns `None`. `review` then skips the focused re-check guard entirely and starts another phase-6 call. A malformed JSON snapshot, missing Loop state line, or non-dict `lenses_run` therefore disables the ordinary, night and authorization limits instead of stopping with the broken evidence. Unreadable focused-run state must refuse before any reviewer call.
> step-5-preview's row HI-3 was not admitted (no file and line (line 0 names an absent item)): MAJOR · Missing evidence · implementation · `scripts/stage2.py:_implementer_families` · Missing or unreadable `plan.md`, a missing `## Time used` heading, and unparsable ledger lines all produce an empty implementer-family set rather than a refusal. Focused and free rosters then treat every model as family-eligible, allowing an implementer family to review its own work despite the independence boundary. Missing or malformed implementation evidence must fail closed; only a readable ledger with no implement attempts may yield an empty set.
> step-5-preview reported no admitted finding.
> The diff was cut: the change diff was cut at 4000 of 8810 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From step-5-preview:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | HI-1 | MAJOR | Input boundary | implementation | `scripts/stage2.py:_review_round`, `bounded_review_diff` | Focused and free rounds still receive `bounded_review_diff(change_diff(root))`, which truncates input at `REVIEW_DIFF_MAX_LINES`; no chunking or coverage check is wired into the runner. The truncated round is nevertheless consumed and can complete the loop, so files beyond the cutoff are never reviewed while the run proceeds toward phase 6. `chunk_coverage_problems` is only tested in isolation. Oversized input must pause or be completely chunked before a round can count as served. |
> | HI-2 | MAJOR | Fail-open budget | implementation | `scripts/stage2.py:_phase6_run`, `phase6_budget`, `review` | `_phase6_run` converts any `Refused` from `read_state` into `None`, and `phase6_budget` consequently returns `None`. `review` then skips the focused re-check guard entirely and starts another phase-6 call. A malformed JSON snapshot, missing Loop state line, or non-dict `lenses_run` therefore disables the ordinary, night and authorization limits instead of stopping with the broken evidence. Unreadable focused-run state must refuse before any reviewer call. |
> | HI-3 | MAJOR | Missing evidence | implementation | `scripts/stage2.py:_implementer_families` | Missing or unreadable `plan.md`, a missing `## Time used` heading, and unparsable ledger lines all produce an empty implementer-family set rather than a refusal. Focused and free rosters then treat every model as family-eligible, allowing an implementer family to review its own work despite the independence boundary. Missing or malformed implementation evidence must fail closed; only a readable ledger with no implement attempts may yield an empty set. |
> 
> The diff is read in 3 parts of at most 4000 lines each; a seat counts only when every part answered.
> mimo-v2.5 failed on part 1 of 3 of the diff: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); the seat did not read it all
> mimo-v2.5 failed: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); retried once on the same input
> mimo-v2.5 failed on part 1 of 3 of the diff: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); the seat did not read it all
> hy4-preview failed on part 1 of 3 of the diff: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."}); the seat did not read it all
> substitute hy4-preview for mimo-v2.5 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> mimo-v2.5 failed: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); replaced by qwen3.7-plus (redrawn with seed 3282696558)
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> mimo-v2.5 failed: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."})
> hy4-preview failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> qwen3.7-plus's row L1 was not admitted (no file and line (line 0 names an absent item)): MINOR · state-retry-and-abort · spec · `plans/changes/review-fewer-rounds/spec.md` criterion 15 (refutation: "loss or release resetting the budget"); criterion 5 (refusal scope); `design.md` §Data model "Budget" · The design claims "Release, crash, missing data or retry cannot refund or replay authorization" and criterion 15 lists "loss or release resetting the budget" as a refuting case, but the contract's criterion 5 refusal rule covers only a missing or malformed central review declaration — not a missing or corrupted durable budget store. The spec provides no prescribed runner behavior when the phase-6 budget file is lost or unreadable on resume after crash, so a replayed night exception or maintainer authorization could bypass the stated budget invariant without the runner refusing; the design further says "the maintainer's exact authorization is stored in findings" without stating which of the two stores is authoritative when they diverge after a partial write.
> qwen3.7-plus's row state-retry-and-abort-001 was not admitted (no file and line (line 0 names an absent item)): MINOR · state-retry-and-abort · scripts/stage2.py `phase6_budget` · scripts/stage2.py ~`phase6_budget` reconstruction block · When the phase-6 budget store is missing or does not match the run and the record has been released, the fallback counts `## Phase 6` verdict headings after the release and sets `phase6["rechecks_used"] = max(current, min(shown, ordinary))` and `phase6["night_used"] = shown > ordinary`. The rule "spent ordinary re-checks first, any beyond them as the spent night exception" ignores maintainer authorizations: a re-check actually authorized via `record_phase6_exception --authorization` is counted as ordinary or night spend. Consequence: `rechecks_used` can be inflated past what ordinary re-checks actually consumed, and `night_used` can be flipped to True even though the night exception never ran — both of which can refuse a later legitimate ordinary or night re-check (`phase6_refusal` returns `authorization … is not recorded`/`night exception already ran`/`budget … is spent`). The `lenses_run["phase6"]["authorizations"]` list survives (it is read back via `seeded_phase6`), so only the ordinary counter and the night flag are corrupted; the maintainer is warned on stderr, but the corrupted flags still drive the refusal logic.
> qwen3.7-plus's row 1 was not admitted (no file and line (line 0 names an absent item)): state-retry-and-abort · N/A · N/A · N/A · No finding.
> qwen3.7-plus reported no admitted finding.
> From qwen3.7-plus:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | ID | Severity | Dimension | Origin | Where | Finding |
> | --- | --- | --- | --- | --- | --- |
> | L1 | MINOR | state-retry-and-abort | spec | `plans/changes/review-fewer-rounds/spec.md` criterion 15 (refutation: "loss or release resetting the budget"); criterion 5 (refusal scope); `design.md` §Data model "Budget" | The design claims "Release, crash, missing data or retry cannot refund or replay authorization" and criterion 15 lists "loss or release resetting the budget" as a refuting case, but the contract's criterion 5 refusal rule covers only a missing or malformed central review declaration — not a missing or corrupted durable budget store. The spec provides no prescribed runner behavior when the phase-6 budget file is lost or unreadable on resume after crash, so a replayed night exception or maintainer authorization could bypass the stated budget invariant without the runner refusing; the design further says "the maintainer's exact authorization is stored in findings" without stating which of the two stores is authoritative when they diverge after a partial write. |
> 
> 
> | ID | Severity | Dimension | Origin | Where | Finding |
> | state-retry-and-abort-001 | MINOR | state-retry-and-abort | scripts/stage2.py `phase6_budget` | scripts/stage2.py ~`phase6_budget` reconstruction block | When the phase-6 budget store is missing or does not match the run and the record has been released, the fallback counts `## Phase 6` verdict headings after the release and sets `phase6["rechecks_used"] = max(current, min(shown, ordinary))` and `phase6["night_used"] = shown > ordinary`. The rule "spent ordinary re-checks first, any beyond them as the spent night exception" ignores maintainer authorizations: a re-check actually authorized via `record_phase6_exception --authorization` is counted as ordinary or night spend. Consequence: `rechecks_used` can be inflated past what ordinary re-checks actually consumed, and `night_used` can be flipped to True even though the night exception never ran — both of which can refuse a later legitimate ordinary or night re-check (`phase6_refusal` returns `authorization … is not recorded`/`night exception already ran`/`budget … is spent`). The `lenses_run["phase6"]["authorizations"]` list survives (it is read back via `seeded_phase6`), so only the ordinary counter and the night flag are corrupted; the maintainer is warned on stderr, but the corrupted flags still drive the refusal logic. |
> 
> 
> After thorough analysis of the diff, I've examined all the key functions and tests related to state-retry-and-abort. Looking at the retry/resume logic, abort/crash handling, and concurrent operations, I found no issues with the state-retry-and-abort dimension.
> 
> The code correctly:
> - Preserves revision, ownership and completed work during retry/resume through `resume_problems()` checking policy_digest and revision, and `pending_seats()` returning only incomplete seats
> - Prevents abort/crash from leaving ambiguous or replayable state by persisting the phase6 budget store separately and reconstructing it from record text when lost
> - Prevents concurrent operations, stale receipts or release/reset from bypassing limits through single-use authorizations bound to repair revisions, single-use night exceptions, and proper deadline checking in retry logic
> 
> | 1 | state-retry-and-abort | N/A | N/A | N/A | No finding. |
> 
> The diff is read in 3 parts of at most 4000 lines each; a seat counts only when every part answered.
> mimo-v2.5 failed on part 1 of 3 of the diff: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); the seat did not read it all
> mimo-v2.5 failed: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); retried once on the same input
> mimo-v2.5 failed on part 1 of 3 of the diff: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); the seat did not read it all
> mimo-v2.5 failed: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}); replaced by step-5-preview (redrawn with seed 274426974)
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> mimo-v2.5 failed: pi call failed: exit 1 (410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."})
> step-5-preview's row TE-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · tests · plans/changes/review-fewer-rounds/plan.md, criterion 29 · The cited prompt test exercises `focused_prompt()` and `free_round_prompt()` helpers, not the scheduler’s actual physical-call prompts. The production free-round prompt omits `SELF_CHECK_SENTENCE`, so the stated fault—a reviewer instruction omitting the self-check—remains green. The same boundary gap hides the missing configured cap and grouping-field instructions in scheduler-generated prompts.
> step-5-preview's row TE-2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · tests · plans/changes/review-fewer-rounds/plan.md, criteria 8 and 10; docs/research/review-fewer-rounds-calibration.md · The evidence encodes contradictory two-seat Chao behavior. `test_two_seat_overlap_diagnostics` expects no Chao for two seats with `f2 > 0`, while `test_calibration_export_filters_names_exclusions_and_summarises` expects Chao `5.0` for a two-seat lens. The export contract permits Chao only for three seats, so a fault producing an inapplicable two-seat diagnostic is explicitly blessed rather than turned red.
> step-5-preview's row TE-3 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · tests · plans/changes/review-fewer-rounds/plan.md, criterion 10 · The calibration test constructs eligibility with a bare `complete: true` flag. It does not require evidence that every focused/free seat was served, triage completed, or a phase-6 verdict exists, and it never tests exclusion of a live-mode record. `calibration_candidates()` trusts that flag and does not check `mode`, allowing incomplete or non-shadow evidence to enter the ten-change sample despite the stated contract.
> step-5-preview's row TE-4 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · tests · plans/changes/review-fewer-rounds/plan.md, criterion 18 · The cited measurement test supplies fabricated row and measurement dictionaries directly to helpers. It never executes review or repair, so it cannot detect omitted failed calls, invented token counts, missing verification records, or lock wait conflated with execution time—the exact faults criterion 18 says must refute it.
> step-5-preview's row TE-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · fixture omission · `scripts/check_review_formalities.py:blocking_errors`; `tests/test_check_review_formalities.py:test_the_linter_findings_on_standard_error_block` · Real markdownlint-cli2 output includes `Linting: …`, but the parser treats it as an unrecognised blocking diagnostic. The fake linter omits that line, so clean runs and legacy-only findings pass the test while the production gate fails them.
> step-5-preview's row TE-2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · unwired helper · `scripts/stage2.py:_review_round`; `tests/test_stage2_review_lenses.py:test_union_triage_preserves_rows_and_group_ids` · The triage test exercises `union_triage` directly with fabricated rich row dictionaries. Production never calls it; `_review_round` parses six-cell answers and writes rows without mechanism, trigger, invariant or group metadata. Dropping or misgrouping that evidence at the runner boundary would leave the test green.
> step-5-preview's row TE-3 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · schema mismatch · `scripts/stage2.py:_lens_state_for_decision`; `tests/test_stage2_review_lenses.py:test_minor_dispositions` · Disposition tests supply a synthetic `category` field, but production derives category from the row’s Dimension cell, which contains lens IDs such as SPEC or MAINT. Real MINOR rows therefore get no deferred category and require repair, yet the tests never drive `_review_round` output through the decision path.
> step-5-preview's row TE-4 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · unreachable production evidence · `scripts/stage2_review_lenses.py:round1_accepted_rows` and `main(report)`; `tests/test_stage2_review_lenses.py:test_model_lens_shares_and_measurement_provenance` · Share tests pass pre-shaped row dictionaries directly. The production `report` command reads a state shape the runner does not persist: actual rows are under top-level `lenses_run` and released round history, while roster seats are model strings. Reporting a real focused run can therefore return zero accepted rows without any test failing.
> step-5-preview's row TE-5 was not admitted (no file and line (line 0 names an absent item)): MAJOR · tests-as-evidence · unwired guard · `scripts/stage2.py:_review_round`; `tests/test_stage2_review_lenses.py:test_free_round_initial_mixed_family_roster` · The shared-answer check has no production caller. Its unit test invokes `shared_answer_problems` directly, so two seated reviewers returning identical rows are still admitted and counted by the runner without turning the evidence red.
> step-5-preview's row TE-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · Production boundary · tests · `tests/test_stage2_review_lenses.py::test_two_seeded_independent_seats_for_full_and_bounded`, `::test_union_triage_preserves_rows_and_group_ids`, `::test_round_two_one_final_repair`, `::test_linked_phase_six_findings_require_mechanism_instruction`, `::test_model_lens_shares_and_measurement_provenance` · The evidence for criteria 2, 7, 12, 16 and 18 stops at orphan helpers: `shared_answer_problems`, `union_triage`, `pending_final_repairs`, `repair_instruction_problems`, `model_lens_shares` and `measurement_problems` have no caller in `scripts/stage2.py`. The tests supply hand-built rows and inspect helper returns, so shared answers reaching a real round, dropped source rows, a deferred round-2 repair, a case-only repair instruction, or omitted failed-call/verification measurements can all remain green.
> step-5-preview's row TE-2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · Production boundary · tests · `tests/test_stage2_review_policy.py::test_invalid_policy_blocks_before_calls` · Despite its name and criterion-5 ledger claim, this test only calls `policy.load_policy(root)` on an offline fixture. It never invokes `review-loop` or asserts that no reviewer call started, so a caller that ignores or catches `PolicyRefused` and proceeds to a model would leave every assertion green.
> step-5-preview's row TE-5 was not admitted (no file and line (line 0 names an absent item)): MINOR · tests-as-evidence · tests · plans/changes/review-fewer-rounds/plan.md, criterion 30 · The text-only evidence tests path classification, `free_round_due()`, and `seat_plan()` only. It never invokes `_focused_snapshot()` or the `review-loop` command, so it does not reach the production boundary where a text-only change must raise `CleanStop` before reachability checks or any reviewer call.
> step-5-preview reported no admitted finding.
> From step-5-preview:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | TE-1 | MAJOR | tests-as-evidence | tests | plans/changes/review-fewer-rounds/plan.md, criterion 29 | The cited prompt test exercises `focused_prompt()` and `free_round_prompt()` helpers, not the scheduler’s actual physical-call prompts. The production free-round prompt omits `SELF_CHECK_SENTENCE`, so the stated fault—a reviewer instruction omitting the self-check—remains green. The same boundary gap hides the missing configured cap and grouping-field instructions in scheduler-generated prompts. |
> | TE-2 | MAJOR | tests-as-evidence | tests | plans/changes/review-fewer-rounds/plan.md, criteria 8 and 10; docs/research/review-fewer-rounds-calibration.md | The evidence encodes contradictory two-seat Chao behavior. `test_two_seat_overlap_diagnostics` expects no Chao for two seats with `f2 > 0`, while `test_calibration_export_filters_names_exclusions_and_summarises` expects Chao `5.0` for a two-seat lens. The export contract permits Chao only for three seats, so a fault producing an inapplicable two-seat diagnostic is explicitly blessed rather than turned red. |
> | TE-3 | MAJOR | tests-as-evidence | tests | plans/changes/review-fewer-rounds/plan.md, criterion 10 | The calibration test constructs eligibility with a bare `complete: true` flag. It does not require evidence that every focused/free seat was served, triage completed, or a phase-6 verdict exists, and it never tests exclusion of a live-mode record. `calibration_candidates()` trusts that flag and does not check `mode`, allowing incomplete or non-shadow evidence to enter the ten-change sample despite the stated contract. |
> | TE-4 | MAJOR | tests-as-evidence | tests | plans/changes/review-fewer-rounds/plan.md, criterion 18 | The cited measurement test supplies fabricated row and measurement dictionaries directly to helpers. It never executes review or repair, so it cannot detect omitted failed calls, invented token counts, missing verification records, or lock wait conflated with execution time—the exact faults criterion 18 says must refute it. |
> | TE-5 | MINOR | tests-as-evidence | tests | plans/changes/review-fewer-rounds/plan.md, criterion 30 | The text-only evidence tests path classification, `free_round_due()`, and `seat_plan()` only. It never invokes `_focused_snapshot()` or the `review-loop` command, so it does not reach the production boundary where a text-only change must raise `CleanStop` before reachability checks or any reviewer call. |
> 
> 
> | TE-1 | MAJOR | tests-as-evidence | fixture omission | `scripts/check_review_formalities.py:blocking_errors`; `tests/test_check_review_formalities.py:test_the_linter_findings_on_standard_error_block` | Real markdownlint-cli2 output includes `Linting: …`, but the parser treats it as an unrecognised blocking diagnostic. The fake linter omits that line, so clean runs and legacy-only findings pass the test while the production gate fails them. |
> | TE-2 | MAJOR | tests-as-evidence | unwired helper | `scripts/stage2.py:_review_round`; `tests/test_stage2_review_lenses.py:test_union_triage_preserves_rows_and_group_ids` | The triage test exercises `union_triage` directly with fabricated rich row dictionaries. Production never calls it; `_review_round` parses six-cell answers and writes rows without mechanism, trigger, invariant or group metadata. Dropping or misgrouping that evidence at the runner boundary would leave the test green. |
> | TE-3 | MAJOR | tests-as-evidence | schema mismatch | `scripts/stage2.py:_lens_state_for_decision`; `tests/test_stage2_review_lenses.py:test_minor_dispositions` | Disposition tests supply a synthetic `category` field, but production derives category from the row’s Dimension cell, which contains lens IDs such as SPEC or MAINT. Real MINOR rows therefore get no deferred category and require repair, yet the tests never drive `_review_round` output through the decision path. |
> | TE-4 | MAJOR | tests-as-evidence | unreachable production evidence | `scripts/stage2_review_lenses.py:round1_accepted_rows` and `main(report)`; `tests/test_stage2_review_lenses.py:test_model_lens_shares_and_measurement_provenance` | Share tests pass pre-shaped row dictionaries directly. The production `report` command reads a state shape the runner does not persist: actual rows are under top-level `lenses_run` and released round history, while roster seats are model strings. Reporting a real focused run can therefore return zero accepted rows without any test failing. |
> | TE-5 | MAJOR | tests-as-evidence | unwired guard | `scripts/stage2.py:_review_round`; `tests/test_stage2_review_lenses.py:test_free_round_initial_mixed_family_roster` | The shared-answer check has no production caller. Its unit test invokes `shared_answer_problems` directly, so two seated reviewers returning identical rows are still admitted and counted by the runner without turning the evidence red. |
> 
> 
> | TE-1 | MAJOR | Production boundary | tests | `tests/test_stage2_review_lenses.py::test_two_seeded_independent_seats_for_full_and_bounded`, `::test_union_triage_preserves_rows_and_group_ids`, `::test_round_two_one_final_repair`, `::test_linked_phase_six_findings_require_mechanism_instruction`, `::test_model_lens_shares_and_measurement_provenance` | The evidence for criteria 2, 7, 12, 16 and 18 stops at orphan helpers: `shared_answer_problems`, `union_triage`, `pending_final_repairs`, `repair_instruction_problems`, `model_lens_shares` and `measurement_problems` have no caller in `scripts/stage2.py`. The tests supply hand-built rows and inspect helper returns, so shared answers reaching a real round, dropped source rows, a deferred round-2 repair, a case-only repair instruction, or omitted failed-call/verification measurements can all remain green. |
> | TE-2 | MAJOR | Production boundary | tests | `tests/test_stage2_review_policy.py::test_invalid_policy_blocks_before_calls` | Despite its name and criterion-5 ledger claim, this test only calls `policy.load_policy(root)` on an offline fixture. It never invokes `review-loop` or asserts that no reviewer call started, so a caller that ignores or catches `PolicyRefused` and proceeds to a model would leave every assertion green. |
> 
> The diff is read in 4 parts of at most 4000 lines each; a seat counts only when every part answered.
> qwen3.8-flash failed on part 1 of 4 of the diff: malformed finding output: expected six-cell findings or exactly 'No finding.'; the seat did not read it all
> qwen3.8-flash was asked again with the format reminder: the first answer was malformed
> qwen3.8-flash failed on part 1 of 4 of the diff: malformed finding output: expected six-cell findings or exactly 'No finding.'; the seat did not read it all
> grok-4.7 failed on part 1 of 4 of the diff: pi call failed: exit 1 (opencode-go API error (403): {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."}); the seat did not read it all
> substitute grok-4.7 for qwen3.8-flash failed: pi call failed: exit 1 (opencode-go API error (403): {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> hy3 failed on part 1 of 4 of the diff: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."}); the seat did not read it all
> substitute hy3 for qwen3.8-flash failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> qwen3.8-flash failed: malformed finding output: expected six-cell findings or exactly 'No finding.'; replaced by glm-5.3-flash (redrawn with seed 1631586745)
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> deepseek-v4.1-flash's row M6 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · scripts/stage2.py:6090, 6111, 15765, 15882, 16217-16223, 16309, 16329, 16597, 16675, 16703, 16731, 16788 · Stage-kind dispatch is spelled as ad-hoc string tuples in a dozen sites with overlapping sets (`("free", "free-round", "focused")`, `("free", "free-round")`, `("focused", "free-round")`, `("paid-swarm", "focused")`) plus three derived booleans in `_review_round` (`free`, `legacy_free`, `chunked`); a new or renamed kind requires finding every tuple, and `call_seat` hardcodes `free=False` where every sibling call passes `free=legacy_free`, so a later change to free-round isolation applies to only some calls.
> deepseek-v4.1-flash's row M7 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · scripts/stage2.py:15369-15399 (_lens_state_for_decision), scripts/stage2.py:15213 (final_repair_refusal), scripts/stage2.py:5396-5398 (review) · The runner feeds library functions hand-built fragments instead of the persisted run state (`{"rounds": {"focused": …}}`, `{"rounds": {"free-round": {"seats": [{"admitted": rows}]}}}`, `{"phase6": …}` with `{"phase6_rechecks": …}`). The library readers use `.get(...)` defaults, so if the decision-state shape changes, `free_round_due`/`round1_accepted_rows` silently see empty evidence (no free round, no minor-only early end) instead of failing; the state shape is the library's contract and is duplicated in the runner without a named adapter.
> deepseek-v4.1-flash's row M5 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · scripts/stage2_review_lenses.py:204 · The default phase-6 budget is written as two separate literals — inline in `new_run_state` and in `fresh_phase6` (:726) — while the key set is owned a third time by `PHASE6_KEYS` (:45). Adding or renaming a key in one literal leaves the other producing a state that `phase6_problems` then refuses, with no single place to make the change.
> deepseek-v4.1-flash's row M6 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · scripts/stage2_review_lenses.py:813 · `save_phase6_store` and `save_links` (:907) duplicate the whole atomic-write sequence (mkstemp, fdopen, write, replace, unlink on BaseException), and the readers `load_phase6_store` (:786) and `load_links` (:873) duplicate the read/JSON/error mapping with differing empty results (None vs []). One write and one read helper would carry the atomicity and error contract; as copied, a fix to the temp-file handling must be applied twice.
> deepseek-v4.1-flash's row M7 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · scripts/stage2_review_lenses.py:386 · `group_defects` reuses `union_triage` but writes back only the `group` key and drops `group_size` (:316), so rows persisted in the run never carry the group size the triage contract promises (its test asserts it). A consumer or later maintainer reading `union_triage` cannot rely on the row shape that `group_defects` actually stores; the grouping state has two shapes produced from one computation.
> deepseek-v4.1-flash's row M2 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · tests/test_stage2_review_lenses.py:797, tests/test_stage2_review_lenses.py:976, tests/test_stage2_review_lenses.py:1042 · Three hand-built copies of the `lenses_run` run-state fixture exist (`run_state()` in the live-mode test, `waiting_state()` in the waiting-run test, and the inline dict in `test_free_round_draws_only_from_a_fresh_availability_report`), and they already diverge (`run_state` carries no `free`/`paid`, the other two do; only one carries `waiting_since`). A change to the run-state shape must be applied in three places, and whether a missing key is noticed depends on the tolerance of `_guard_focused_run`; no single builder owns the fixture shape.
> deepseek-v4.1-flash's row M3 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · tests/test_stage2_review_lenses.py:31 · `mini_policy` is a second, unvalidated model of the declaration while `tests/test_stage2_review_policy.py::declaration` builds the real one from `policy.APPROVED_LENSES`; the copies already disagree (mini_policy lacks `seat1_citation`, `live_decision` and `calibration_report`, declares only two lenses, one of them the unapproved `tests-as-evidence`, and `rounds: 2` is never read). A later change to the declaration contract drifts silently because nothing validates the fragment.
> deepseek-v4.1-flash's row M4 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · tests/test_stage2_review_policy.py:241 · The comment claims "the validator demands the pool still covers them" for `free_seats=2`, but the lines below only assert `seat_plan(...)["rounds"][1]["seats"] == 2`; nothing exercises the validator's free-pool/free-seats rule, so a reader trusts a rule that can be removed while the suite stays green. Either assert the validator refusal or drop the claim.
> deepseek-v4.1-flash's row M5 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · maintainability · new · tests/test_stage2_review_lenses.py:973, tests/test_stage2_review_lenses.py:1057 · `_availability_configured` exists in `scripts/stage2.py` (`def _availability_configured`), yet both patches use `raising=False`; if the function is renamed the patch silently creates a new attribute instead of failing, and in the `False` case the real unconfigured function would return `False` too, so the availability preparation is controlled by the test only as long as nobody renames it. Patch without `raising=False` so the test fails loudly on a rename.
> qwen3.8-flash failed: malformed finding output: expected six-cell findings or exactly 'No finding.'
> grok-4.7 failed: pi call failed: exit 1 (opencode-go API error (403): {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> hy3 failed: pi call failed: exit 1 (403: {"type":"permission_error","message":"Model access is disabled. Change model access at [credential]opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go."})
> glm-5.3-flash's row MN-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · maintainability · config · `model-endpoints.yaml` `review_loop` section (lenses[].substitutes, challenger_pool, free_pool, free_substitutes) · The new "one place" declaration hand-copies the model rosters eight times: the five lenses' `substitutes` lists are byte-identical copies of `challenger_pool`, and `free_pool`/`free_substitutes` are two further independently maintained lists (they already diverge — `gemini-4-argon` sits in `free_pool` but not in `free_substitutes`, with no comment saying whether that is intended). A roster change (a model expiring, being deprecated, or joining) needs up to eight synchronized edits inside the very file the change bills as the single authority (Q-24: "no constant repeats it"); one missed copy silently skews lens equivalence, the challenger draw, or free-round replacement order, and nothing in this section declares which list owns the others or derives the copies.
> glm-5.3-flash's row MNT-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · maintainability · introduced · scripts/stage2.py (`_focused_snapshot`, `_guard_focused_run`, `_draw_free_round`, the `CallFailed` handler in `review_loop`, and the pre-stage clear in `_review_round`) · The waiting-state lifecycle has no single owner: five scattered sites each set, clear or re-stamp `lenses_run["waiting_since"]` with slightly different conditions (snapshot sets it, `_guard_focused_run` clears it on a fresh report and re-sets it after a redraw, `_draw_free_round` sets it only when `None`, the `CallFailed` path sets it only when the record exists, `_review_round` clears it before a stage runs), while the five-hour stop itself lives in `stage2_review_lenses.waiting_stop_due`. A later maintainer changing the waiting rule must find and keep all sites consistent; nothing ties them together.
> glm-5.3-flash's row MN-2 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · spec · `docs/WORKFLOW.md` new focused-loop paragraph vs `docs/adr/0027-focused-review-with-a-shadow-period.md` Decision items 4–5 · The MINOR disposition classes (repair: logic, state, tests, security, false statements; deferred: maintainability, clear style, taste) are restated independently in the new WORKFLOW paragraph and in ADR 0027 (and again in `decisions.md` Q-6/Q-28/Q-41), with no pointer naming one text as authoritative; adding or reclassifying a MINOR class (e.g. under S2-20/Q-41) requires coordinated edits across three governed documents or they diverge.
> glm-5.3-flash's row MN-3 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · spec · `docs/how-it-works.md` focused-loop paragraph ("a single-use maintainer authorization") · The phase-6 exception rule is compressed here to "a single-use maintainer authorization", which reads as one authorization per run, while `docs/WORKFLOW.md` and decisions.md Q-31 own the rule as one re-check per newly confirmed mechanism repair (repeatable across stops). A maintainer reading only how-it-works enforces a different cap than the declared authority.
> glm-5.3-flash's row MN-4 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · diff · `plans/changes/review-fewer-rounds/plan.md` (four identical "## Runner route — 2026-12-04" sections) · Four byte-identical route sections were appended for the same date/model/reason; the "Time used" ledger already owns the attempt history, so these duplicate headings are redundant state a later reader cannot disambiguate (which route governs?) and will keep multiplying with every stage-1 fallback.
> glm-5.3-flash's row MNT-2 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · introduced · scripts/stage2.py (`stages_of`, `stage_is_eligible`, `passed_over_models`, `review_loop`, `_review_round`, `_name_next_step`, `_save_answered_seats`) · The set of focused stage kinds is re-encoded as the literal tuple `("focused", "free-round")` (and `"free-round"` alone) at roughly a dozen dispatch points instead of being owned by one constant or the stage record; `stage_is_eligible` already had to be updated from `("free",)` to `("free", "free-round", "focused")`, showing the pattern: adding a kind requires editing every one of these sites or a stage silently falls into legacy handling.
> glm-5.3-flash's row MNT-3 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · introduced · scripts/stage2.py (`final_repair_refusal`, `review`, `record_phase6_exception`) · Library calls receive hand-built synthetic state wrappers: `pending_final_repairs({"rounds": {"free-round": {"seats": [{"admitted": rows}]}}})`, and `phase6_refusal`/`record_phase6_review`/`add_authorization`/`record_night_evidence` all get `{"phase6": phase6}` instead of the phase-6 dict directly. The callers must keep reproducing the exact nested shape the library happens to read; if the library ever reads another key (e.g. a lens or frozen-policy field), these minimal dicts silently change behavior rather than fail loudly.
> glm-5.3-flash's row MNT-4 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · introduced · scripts/stage2.py (`review` re-check booking block vs. the `stage2_review_lenses.phase6_refusal` guard) · The "when is an exception spent vs. the ordinary re-check consumed" rule is decided in two places that must agree: the pre-call guard `phase6_refusal(...)` in the library, and the booking block's own arithmetic (`ordinary_left`, `spend_night`, `spend_authorization`). If the two copies drift, a re-check can be refused yet booked, or booked without the guard's conditions; there is no shared owner of the spend policy.
> glm-5.3-flash's row MNT-5 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · introduced · scripts/stage2.py (`review_loop` fresh-run branch, focused vs. legacy sub-paths) · Fresh-run preparation now exists in two near-parallel copies that already diverge: `entry_problem(root, OPENCODE)` and the `skipped_models` notice are checked/reported only in the legacy branch, so a focused fresh run proceeds past a broken endpoint declaration and surfaces the failure later as a generic waiting state instead of the named refusal. A maintainer editing one branch's preparation sequence has no signal that the other branch must follow.
> glm-5.3-flash's row MNT-6 was not admitted (no file and line (line 0 names an absent item)): MINOR · maintainability · introduced · scripts/stage2.py (`phase6_budget`) · The ordinary phase-6 re-check budget has two authority sources: the run's frozen `phase6_rechecks`, and, whenever the frozen copy does not carry a plain integer, the live central declaration (`ordinary = policy["phase6_rechecks"]`). This fallback lets an edit to `model-endpoints.yaml` change an ongoing run's re-check limit for any run whose frozen state lacks the key, contradicting the single-frozen-authority rule the rest of the focused path enforces via the digest check.
> glm-5.3-flash's row M3 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · hidden-coupling · test · tests/test_stage2_review_lenses.py:904, 1004, 1068, 1023 · The runner-driving tests probe the availability-report parameter by calling production code inside `except TypeError … pytest.fail(...)`; a genuine TypeError from anywhere inside `_focused_snapshot`/`_guard_focused_run` is then reported as "cannot read the availability report", masking the real fault site. At :1023 `getattr(stage2, "preparation_refusal", None)` soft-probes the API, so a rename surfaces as a hand-written message instead of an AttributeError at the use site; referencing the symbol directly keeps failures traceable.
> glm-5.3-flash's row M4 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · hidden-coupling · test · tests/test_stage2_review_lenses.py:748 · The monkeypatched `persist_run_state` identifies its argument positionally (`saved.append(_args[1])`), coupling the assertion to the current argument order of `persist_run_state(change, state, root)` (stage2.py:6238). Reordering the call or passing the state by keyword makes the assertion read the wrong object or pass vacuously.
> glm-5.3-flash's row M5 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · diverging-copies · test · tests/test_stage2_review_lenses.py:200, 780, 808, 1082 · The released loop-row column schema (severity/category/location, reviewer at column 6, status at column 7) is re-encoded in four different-width shapes (6, 8, 9 and 8 cells) with no shared builder; a schema change must be applied to each copy, and the diverging widths already rely on the `len(item) > 6` positional fallbacks in `_lens_state_for_decision`/`_decision_row` (stage2.py:15383).
> glm-5.3-flash's row M6 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · readability · test · tests/test_stage2_review_lenses.py:734 · The `if __name__ == "__main__": sys.exit(pytest.main([__file__]))` block sits mid-file, before the last ten runner-driving tests; readers take line 734 as the file's end and the runner-driving tests after it read like an appendix. Moving the guard to the end of the file (or removing it) makes the file's structure match its content.
> From qwen3.8-flash:
> qwen3.8-flash's first answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | M1 | MAJOR | maintainability | introduced | model-endpoints.yaml:759-811 (`review_loop.lenses`) vs scripts/stage2_review_policy.py:90-132, 271, 321-326 | The approved lens list has two owners: the five ids and the fifteen Q-13 question texts are written out in `model-endpoints.yaml` *and* hard-coded as `APPROVED_LENSES`/`APPROVED_TEXTS` in the validator, and the code copy is the authority (`text in APPROVED_TEXTS` admits a yaml text; the prefix must equal `APPROVED_IDS`). The yaml's own comment says "Its values change here, never in code" and AGENTS.md now claims "Review rounds are set in one place", but any change to an approved question or the lens set is a coordinated edit of a file only the orchestrator may touch plus a file only the implement attempt may touch (plan.md ownership). Diverging copies are possible for every future amendment — the exact defect class the maintainability lens's first question names, instantiated by the diff that installs that lens.
> | M2 | MAJOR | maintainability | introduced | model-endpoints.yaml:774, 783, 792, 801, 810, 846-848 + scripts/stage2_review_policy.py:314-318, 465-489 | The 24-model challenger pool is hand-copied six times (identical `substitutes` for all five lenses plus `challenger_pool`), with near-copies in `free_pool`, `free_substitutes` and `model_families`. Q-45's rule ("substitutes initially holds the challenger pool in its recorded order") is a derived value materialized as copies, and the validator's constraints (substitutes must be pool members in pool order; free_substitutes must follow `anfragen_5h` order; every pool model must be in `modelle` and declare a family) mean adding or retiring one model is up to nine coordinated hand-edits with order traps. This contradicts the change's central promise (AGENTS.md "set in one place", Q-4 "a one-line edit"); nothing derives the lists, and a model removed from `challenger_pool` but left in one lens's substitutes makes the whole section refuse, while a pool member silently absent from substitutes changes per-lens failure behaviour with no error.
> | M3 | MINOR | maintainability | introduced | docs/WORKFLOW.md (new focused-loop paragraph) and docs/how-it-works.md:102-114 | Both documents restate configurable values as prose — five lenses, two seats, "up to three" free-round models, the fixed DeepSeek seat, rechecks "initially one", five hours, two legacy rounds — while AGENTS.md declares `review_loop` the one authority and Q-24 makes these values maintainer-editable. No automated check ties these numbers to the section (the loop-doctrine test only pins the legacy phrases "until a round is clean", "free swarm", `free_stage`), so a one-value config edit silently makes two governance documents wrong, and the stale-guidance refutation (criterion 20) is left to a human phase-6 read. The INDEX.md rationale for central values ("a hand-kept list ages exactly as fast as files are added") applies to these sentences.
> | M4 | MINOR | maintainability | introduced | plans/changes/review-fewer-rounds/decisions.md, "Decided by the agent — the ADR number" | The newly committed record states as fact that the central-config change "drafted docs/adr/0026-one-central-harness-configuration.md ... merges first and keeps 0026", but in this tree 0026 is `0026-detached-job-launcher.md` and no such central-config ADR exists; bead coding-harness-twvx (Q-16) has not started. A later maintainer trying to reconcile the ADR numbering — or the promised future relocation of the `review_loop` section — gets a rationale that cannot be verified against the repository, and the section's stated destination has no anchor.
> 
> From qwen3.8-flash:
> qwen3.8-flash's second answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | M1 | MAJOR | maintainability | implementation | model-endpoints.yaml `review_loop` (lines ~756-860) | The same 24-model list is written six times over: once as `challenger_pool` and again verbatim as `substitutes` on each of the five lenses; `free_pool` and `free_substitutes` are two further near-copies, and every model must also appear in `model_families`. The validator (stage2_review_policy.py:311-318) only checks each lens list is a pool-ordered subsequence, never that the five copies agree or that a pool member belongs to `free_pool`/`free_substitutes`. Adding one model — the edit AGENTS.md now advertises as "set in one place" — requires six to nine coordinated edits, and a maintainer who updates the pool but one lens substitute gets a silently diverging copy that passes validation. A single derived default (substitutes = pool, free pool = pool minus excluded families plus seat 1) would close the mechanism.
> | M2 | MAJOR | maintainability | implementation | model-endpoints.yaml comment "Its values change here, never in code" vs scripts/stage2_review_policy.py `APPROVED_LENSES` | The fifteen check-question texts exist in three places: the YAML `lenses[].questions`, the hardcoded `APPROVED_LENSES` tuple in the validator, and decisions.md Q-13/ADR 0027 by reference. The YAML comment claims values change there "never in code", but the code owns a second authoritative copy that the validator pins the YAML against — so the rule "these are the approved questions" is not owned in one place, and the documented Q-9/Q-10 flow (a phase-6 finding adds a question, applied from merge) works only for *additions* with finding sources; any correction to an approved text is a silent code-plus-config double edit with no test in this part tying them.
> | M3 | MAJOR | maintainability | decisions | plans/changes/review-fewer-rounds/decisions.md — Q-2 statement, S-13, Q-15 vs Q-19/Q-30 | Replaced maintainer answers remain standing as `status: answered` text: Q-2's decision statement still says a small change "gets one reviewer per lens, 5 calls" and Codex "joins round 1" (superseded by Q-30's unconditional two seats, which its own header line notes only in passing); S-13, confirmed by Q-36 on 2026-11-24 *after* Q-30, still says "only changes with full three-seat lenses count toward the ten shadow changes" — under the final two-seat design of the YAML (`lens_seats: 2`) no change can ever be "full three-seat", so the calibration-counting rule as written excludes everything. A later maintainer cannot read decisions.md plus the YAML and derive the current rule without an archaeology pass through Q-15→Q-19, Q-2→Q-30, Q-4→Q-16; the superseded texts carry no marker at their own location.
> | M4 | MAJOR | maintainability | implementation | docs/WORKFLOW.md (new "focused loop" section) + docs/adr/0027 §2-§6 + docs/how-it-works.md | Every value of the central declaration is restated as prose in three documents: two seats per lens, five lenses, fixed DeepSeek Flash plus seeded challenger, three free-round models of distinct families, minor-only early end, one phase-6 re-check, five-hour wait, weekly clean-up. AGENTS.md and WORKFLOW.md simultaneously declare `review_loop` "the one authority", yet flipping e.g. `minor_early_end: false` or `free_seats: 2` in the YAML — the edit the change was built to enable without a code change — leaves all three prose copies describing the old policy, and nothing in this part links the prose to the config (the change's own repair cycle already broke on exactly this drift class: `test_the_loop_doctrine_names_both_swarms_until_clean` failed because WORKFLOW.md no longer said "until a round is clean"). The repair closes one divergence but does not establish a mechanism that keeps docs and declaration consistent across callers.
> | M5 | MINOR | maintainability | implementation | docs/WORKFLOW.md "where the central file declares the availability preparation" | The sentence asserts the `review_loop` section declares the availability preparation, but the section carries no such key (`POLICY_KEYS` in the validator has no availability-preparation field), and the preparation commands actually live in `scripts/stage2.py prepare-loop` / `stage2_review_lenses.py`. The pointer names a declaration field that does not exist, so a maintainer searching the YAML for the cited authority finds nothing; the hidden coupling is in the prose, not the file it claims owns the rule.
> | M6 | MINOR | maintainability | implementation | AGENTS.md "Review rounds are set in one place" bullet vs docs/WORKFLOW.md legacy paragraph | The two summaries of the same transition rule differ: AGENTS.md says "a run started before it keeps its stages and at most two rounds", tying legacy to run start time only, while WORKFLOW.md adds a second condition — "a central file without the section keeps the legacy route for fresh runs until the orchestrator's bootstrap adds the section" — and defines the legacy cap via snapshots "created before this policy". Two copies of one rule already worded apart is the diverging-copy pattern the ADR's own maintainability lens forbids; AGENTS.md should carry both conditions or point to WORKFLOW.md as the owner.
> 
> The diff is read in 4 parts of at most 4000 lines each; a seat counts only when every part answered.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> mimo-v2.6-pro's row P2-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · SPEC · spec-impl mismatch · scripts/stage2.py::\_decision_row · Criterion 13 requires the orchestrator to classify each MINOR by the nature of the defect (logic/state/tests/security/false statements vs maintainability/clear style/taste), but the decisions reader takes the category from the reviewer's own Dimension cell (item[2], which the answer format fixes as SPEC/MAINT) and matches it by exact equality against the nature category names — it can never match, so `category` is always None. As a result the criterion-13 rule is never applied: a clear-style or maintainability MINOR that criterion 13 defers to weekly clean-up is kept on the "conservative repair path" and blocks phase 6 via `final_repair_refusal`/`pending_final_repairs`, and criterion 9's minor-only early end keys off the fallback instead of the criterion-13 classification.
> mimo-v2.6-pro's row P2-2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · SPEC · promise not delivered · scripts/ci_gates.py::OHNE_AUFRUFER · The entry for `check_review_formalities.py` states its gate registration "follows with the review-fewer-rounds orchestrator bootstrap, until then it has no gate step" (and the same for `stage2_review_policy.py`), yet criterion 14 promises that a Markdown lint error on a written line blocks locally and in CI, and the Definition of Done requires the new checks and the generated `.github/workflows/ci.yml` in the same decision PR. As written, the change ships the gate without any gate step and defers its blocking behavior to a later bootstrap of the very change that is supposed to deliver it.
> mimo-v2.6-pro's row 1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · SPEC · base · scripts/stage2_review_policy.py:\_construct_mapping / \_load_yaml · The duplicate-key refusal the module promises only guards the top-level mapping: `_UniqueKeyLoader.add_constructor` is registered on the default mapping tag and `_load_yaml` is used only in `read_declaration` for the whole file, while `_endpoint_models` and `_anfragen_values` parse with `yaml.safe_load`. A duplicated key nested inside `review_loop` (e.g. two `threshold` entries) or inside `endpunkte`/`modelle_terms` silently overwrites the earlier value, so a run reads a configuration nobody wrote, contradicting "unknown keys, duplicate keys … refuse with the offending field named".
> mimo-v2.6-pro's row 2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · MAINT · base · scripts/stage2_review_lenses.py:free_roster · `free_roster` refuses any second model of a seen family, and records `seen_families` for every picked model regardless of family kind; `seat_family_problems` and the docstring restrict only implementer families. The free seating therefore enforces a rule the validator does not check and the comment does not describe: a non-implementer family can be skipped silently, and when the reachable pool holds two same-family models the seat is filled (or short) on a constraint the policy declaration cannot express.
> mimo-v2.6-pro's row P2-3 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · internal inconsistency · scripts/stage2.py::review · The re-check guard calls `stage2_review_lenses.phase6_refusal` with the raw `--night`/`--authorization` values, but the booking later computes `spend_night = night and not ordinary_left` and `spend_authorization = None if ordinary_left else authorization`, printing "the ordinary re-check budget covers this re-check; the exception stays unspent". When ordinary re-checks remain, the guard can therefore refuse the call on the validity of an exception (e.g. an authorization bound to an older repair revision, checked against `budget_head`) that the booking would never spend, blocking a re-check the ordinary budget covers.
> mimo-v2.6-pro's row P2-4 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · gap in a claimed gate · scripts/check_review_formalities.py::time_entry_problems · The formality inventory names "Time-used heading and runner entry format" as covered by this gate, but the function returns no problem when the `## Time used` heading is missing entirely (`if heading is None: return problems`), so a plan without its time ledger silently passes the very check the inventory credits to the gate; only malformed entries under a present heading are flagged.
> mimo-v2.6-pro's row P2-5 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · dead/fragile code · scripts/stage2.py::review_diff_chunks · The section path is taken from `line.rsplit(" b/", 1)[-1]`, which mis-derives the unit name for any path containing " b/", and the `--- ` header branch (`line.startswith("--- ") and sections[-1][0].startswith("diff --git ")`) can never fire because `sections[-1][0]` holds the parsed path, never the `diff --git` line; continuation pieces therefore keep a guessed name and the recorded chunk coverage can list units the seat never saw.
> mimo-v2.6-pro's row 3 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · base · scripts/stage2_review_lenses.py:substitution_problems · The family check runs only when `seated_models` has one entry ("`if len(attempt.get("seated_models", [attempt["model"]])) == 1`"). A substitution attempt that carries two seated models records no family problem at all — an unknown family or a two-of-one-implementer-family seating passes this guard even though `seat_family_problems` would report it — so the function's promise that "every replacement must be declared and family-eligible" holds only for single-seat attempts.
> mimo-v2.6-pro's row 4 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · base · scripts/stage2_review_lenses.py:shared_answer_problems · The independence check compares `json.dumps(seat.get("rows"), sort_keys=True)` exactly. Two seats whose rows are the same findings with reordered cells inside a row, a whitespace change or a differently worded finding serialize differently and pass as independent; only byte-identical answers are caught. The docstring ("identical answers are a finding") is met only in the narrowest reading.
> mimo-v2.6-pro's row 5 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · base · scripts/stage2_review_lenses.py:repair_instruction_problems · The required instruction is checked by substring: any lowercase text containing "mechanism" and the mechanism name passes, e.g. "fix the latest case of the seat-replay mechanism" — precisely the case-only instruction criterion 16 forbids — while an instruction that genuinely demands a mechanism fix but spells the name differently is refused. The check cannot distinguish the two forms it is written to separate.
> glm-5.3-flash's row R1-P1-1 was not admitted (no file and line (line 0 names an absent item)): MAJOR · SPEC · spec · `model-endpoints.yaml` `review_loop.free_substitutes` · The declared free-round replacement list omits `gemini-4-argon` although that model is in `modelle` (terms valid until 2026-12-14, `anfragen_5h: 147`) and in `free_pool`. The spec's declared initial value for `free_substitutes` (spec.md, contract table, line ~308) is "the eligible `opencode-go` `modelle` ordered by fewest declared `anfragen_5h` first"; in that ordering `gemini-4-argon` belongs between `kimi-k3.1-pro` (147) and `qwen3.8-max` (160). As written, a failed free seat can never be replaced by an eligible free model the spec's initial value includes, and the config-vs-spec contradiction is one the validator would have to derive from `anfragen_5h` to catch — the recorded review-loop calls show it passed, so the completeness rule is not enforced.
> glm-5.3-flash's row R1-P1-2 was not admitted (no file and line (line 0 names an absent item)): MAJOR · SPEC · spec · `docs/adr/0027-focused-review-with-a-shadow-period.md`, Decision ¶4 · The ADR states the minor-only early end as "except when round 1 brought only MINOR findings and all that need a repair are repaired (Q-20)". The decided rule (spec criterion 9; decisions.md S2-2, confirmed) requires round 1 to have brought **at least one accepted** finding, all MINOR, with only accepted rows counting — a round 1 with zero accepted findings goes to the free round. Under the ADR's wording a zero-accepted round 1 vacuously satisfies "only MINOR findings" and would early-end to phase 6, the opposite routing. The ADR is the normative amendment of ADR 0021, so this formulation contradicts both the spec and the same change's WORKFLOW text, which states the decided rule correctly.
> glm-5.3-flash's row R1-P1-3 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · spec · `model-endpoints.yaml` `review_loop.seat1_since` · `seat1_since: "2026-11-08"` records the date the precision of the fixed seat was measured (the cited research note says the figure "was not measured again here"), not the date the fixed seat was set — the seat was decided by Q-30 on 2026-11-23 and configured in this change on 2026-12-04. The spec's contract for the key is "date this fixed seat was set; start of its comparison window" (spec.md line 304), so the declared value misdates the start of the overtake comparison window in the one central declaration.
> glm-5.3-flash's row R1-P1-4 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · spec · `docs/WORKFLOW.md`, focused-loop paragraph · The doctrine says only "A seat-1 model admission no longer admits falls to the lens's first eligible substitute and is reported; a lens with no reachable candidate persists a waiting state". The decided rule (decisions.md Q-40, reading B) also treats an admitted but **unreachable** seat 1 (e.g. exhausted quota shown by the availability report) as substituted by its first eligible reachable substitute with the substitution reported. A maintainer working from the doctrine text alone would let the run wait and stop after five hours instead of substituting.
> glm-5.3-flash's row R1-P1-5 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · spec · `docs/WORKFLOW.md`, focused-loop paragraph · The doctrine defines the implementers as "the models the plan's `## Time used` records name with verb `implement`". The decided definition (decisions.md Q-38, reading B; spec.md line 477; plan step 3) is all models whose phase-4 implement attempts **left edits in the reviewed diff** — a named attempt whose edits were fully reverted or superseded counts under the doctrine wording but not under the decided one, so the family-limit rule would be applied to the wrong set.
> glm-5.3-flash's row R6-P3-4 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · MAINT · pre-existing · scripts/stage2_review_lenses.py:1087 · `calibration_summary` hardcodes `"comparison": "gt"` and the stopping condition `lens["singleton_share"] > threshold` for every candidate threshold, while the validator admits `comparison: ge` and `live_triggered` honors it; for a `ge` policy the exported threshold-sensitivity analysis reports the wrong comparison and the wrong stopping set.
> glm-5.3-flash's row R4-1 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · base · tests/test_stage2_review_lenses.py::test_two_seat_overlap_diagnostics (docstring) · The test's docstring says "no Chao" for two seats, but the same test asserts `panel["chao"] == pytest.approx(2.5)` for `overlap_diagnostics([1, 2])`, and both the spec ("Chao is diagnostic only when `f2 > 0`", spec.md `[DETAIL]` on the two-seat estimate) and `seat_panel` compute Chao whenever `f2 > 0` regardless of seat count. The stale "no Chao" claim contradicts the behavior the test pins and will mislead the next maintainer who reads the docstring instead of the assertions.
> glm-5.3-flash's row R4-2 was not admitted (no file and line (line 0 names an absent item)): MINOR · MAINT · base · tests/test_stage2_review_lenses.py::test_prompt_requires_self_check (docstring) · The docstring promises "Focused and free-round prompts both instruct one self-check per physical call", but the test body only builds `focused_review_requirements` and asserts the self-check sentence and the MINOR cap; it never composes or inspects a free-round prompt, so whether the free-round call actually carries the self-check (decided where the runner assembles that prompt, not in the builder) is claimed here without any test behind it.
> minimax-m3's row M4 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · MAINT · impl · scripts/check_review_formalities.py:202 (`run`) · `--change` naming a change whose `plan.md` or `spec.md` is missing raises an unhandled `FileNotFoundError`: the gate dies with a traceback instead of naming the missing file, while the path without `--change` filters exactly those changes out (`touched_changes`).
> minimax-m3's row M5 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · MAINT · impl · scripts/check_review_formalities.py:206 (`run`) · The gate lints every Markdown file the change wrote, with no exclusions, while the standing markdownlint gate deliberately excludes `docs/journal/**` and `tools/pi/node_modules/**` (decisions/gates.yaml:317-321, .github/workflows/ci.yml:67-70). Once the gate is registered, a change that writes a journal file would be blocked for an error the house lint ignores.
> minimax-m3's row M6 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · MAINT · impl · scripts/check_review_formalities.py:142 (`tool_failure_problems`) · Every exit code 1 is read as "lint findings", so a linter that could not be fetched or started (npm exits 1) is parsed as findings: its stderr lines become "unrecognised markdownlint output" problems instead of the intended "markdownlint did not run … a missing tool fails the gate", and the gate's own diagnosis of the missing tool is lost.
> minimax-m3's row R3 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · SPEC · base · scripts/stage2_review_lenses.py:458 · `overlap_diagnostics` without an explicit seat count sets `inferred = len(per_defect_seat_counts)`, i.e. it guesses the number of seats from the number of defects. A lens served by two seats that found three defects then receives the three-seat panel (`jackknife = S + 2*f1/3`), the estimate the specification forbids for two seats ("never apply a three-seat estimate to two seats"). The runner does not call this helper (it uses `lens_panel(rows, served)`), but the public function encodes the guess as its default and the unit tests rely on it.
> minimax-m3's row R4 was not admitted (MINOR cap of 5 reached for this seat answer): MINOR · MAINT · base · scripts/stage2_review_policy.py:22 · The module docstring's exit contract ("1 = findings", "2 = refused (unreadable file, no central endpoint file)") does not match `main`: a `PolicyRefused` — an unreadable or malformed central file as well as any validation finding — returns 1, and 2 is returned only for the undocumented case "no `--check`". A caller that follows the documented contract reads a refusal as "findings" and a usage error as "refused"; the `--check` command is the one gate that names an offending field before any model call.
> minimax-m3's row L6-1 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · base · tests/test_stage2_review_lenses.py::test_review_budget_night_and_maintainer_authorization · The test pins the ordinary re-check budget at `phase6_rechecks=1` and never exercises `0`, although 0 is a value the policy validator accepts (range 0–1 in scripts/stage2_review_policy.py) and the change promises the night exception also works there. A change that made the night exception unreachable with an ordinary budget of zero would leave every test of this change green.
> minimax-m3's row L6-2 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · base · tests/test_stage2_review_lenses.py::test_substitution_and_complete_chunk_coverage · The substitution rules are "proved" through `stage2_review_lenses.substitution_problems`, which no production code calls — only this test does — and whose notion of a declared substitute covers `seat1_model`, `challenger_pool` and the lens substitutes, never the `free_substitutes` list the runner seats free-round replacements from (scripts/stage2.py:16039). The runner decides eligibility itself in `_retry_and_substitute`, so this test cannot refute an ineligible free-round replacement, and the two rules can disagree.
> minimax-m3's row L6-3 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · base · tests/test_stage2_review_lenses.py::test_prompt_requires_self_check · The docstring claims "Focused and free-round prompts both instruct one self-check per physical call", but the test asserts only on the shared builder `stage2.focused_review_requirements`; the free-round prompt builder `stage2.free_round_prompt` (scripts/stage2.py:3302) carries no self-check sentence at all, so a free-round prompt that lost the check would not be caught by this test.
> minimax-m3's row L6-4 was not admitted (no file and line (line 0 names an absent item)): MINOR · SPEC · base · tests/test_stage2_review_policy.py::test_changed_configuration_drives_scheduling · The cost order of `free_substitutes` is never exercised: no test changes the order and expects the refusal the validator states (scripts/stage2_review_policy.py:474-489), and no test observes the order's effect on the replacement the runner takes from that list (scripts/stage2.py:16039). A validator accepting any order and a runner ignoring the list would both pass, although the order decides which model replaces a failed free-round seat.
> From glm-5.3-flash:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> I've verified the suspicious spots against the worktree and the change's spec (`plans/changes/review-fewer-rounds/spec.md`, policy contract line 302). Findings for part 3:
> I've cross-checked part 4 (the two new test files) against the implementation (`scripts/stage2_review_lenses.py`, `scripts/stage2_review_policy.py`, `scripts/stage2.py`) and the change's spec. The test assertions trace cleanly against the shipped behavior (admission and cap, union triage, panels, early end, live trigger, budgets, rosters, provenance, quoted-path decoding, cross-referenced runner tests all exist and match). Two documentation-level findings remain that the diff itself evidences:
> 
> From minimax-m3:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> I reviewed the change's diff (part 3 of 4): the two new library modules `scripts/stage2_review_lenses.py` and `scripts/stage2_review_policy.py`, the new `tests/test_check_review_formalities.py`, and the additions to `tests/test_stage2.py` / `tests/test_stage2_availability.py`, against `plans/changes/review-fewer-rounds/spec.md` (criteria 5, 8, 10, 18, 26, 28, 30) and `docs/research/review-fewer-rounds-calibration.md`.
> I reviewed the change's part 4 (the two new test files) against the implementation (`scripts/stage2_review_lenses.py`, `scripts/stage2_review_policy.py`, `scripts/stage2.py`), the spec (`plans/changes/review-fewer-rounds/spec.md`), the criterion ledger (`plan.md`) and the already-taken rows in `findings.md`.

<!-- End of released loop record -->

Stage-2 call, 2026-12-05: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1424 files, 6660 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1492 files, 6983 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +14 -45
> - `tests/test_stage2.py` +15 -4
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 5710 lines of this gate left out …]
> FAILED tests/test_stage2.py::test_each_kept_block_names_its_member - Assertio...
> FAILED tests/test_stage2.py::test_every_retained_answer_block_carries_its_attribution[False]
> FAILED tests/test_stage2.py::test_every_retained_answer_block_carries_its_attribution[True]
> FAILED tests/test_stage2.py::test_every_secrets_value_is_scrubbed_from_loop_answers_and_errors
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[FOO_TOKEN]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[SERVICE_PASSWORD]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[client_secret]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[AUTH]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_auth_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[APIKEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_apikey_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_api_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[BEARER]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_bearer_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASS]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pass_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PAT]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pat_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[TOKEN]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_token_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[SECRET]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_secret_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWORD]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_password_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWD]
> FAILED tests/test_stage2.py::test_mechanism_review_prompts_describe_suffix - ...
> FAILED tests/test_stage2.py::test_a_dropped_catalog_id_carries_no_control_bytes
> FAILED tests/test_stage2.py::test_a_findings_file_without_a_header_is_left_without_one
> FAILED tests/test_stage2.py::test_every_prompt_asks_to_read_nothing_outside
> FAILED tests/test_stage2_availability.py::test_preparation_filters_failures_and_requires_main_chat_report
> FAILED tests/test_stage2_availability.py::test_each_record_verb_is_refused_by_its_own_lock[review-loop]
> FAILED tests/test_stage2_availability.py::test_an_accepted_receipt_is_spent_by_the_round_that_is_written
> FAILED tests/test_stage2_availability.py::test_a_maintainer_restart_lets_a_released_run_be_prepared_again
> FAILED tests/test_stage2_availability.py::test_paid_review_can_start_without_a_free_candidate
> FAILED tests/test_stage2_availability.py::test_receipts_of_two_worktrees_do_not_meet
> FAILED tests/test_stage2.py::test_a_lost_record_stops_release_and_the_loop - ...
> FAILED tests/test_stage2.py::test_a_lost_record_after_a_failed_attempt_still_stops_the_loop
> FAILED tests/test_stage2.py::test_an_attempt_without_a_round_leaves_a_line_and_admits_the_retry
> FAILED tests/test_stage2.py::test_a_release_after_a_restart_needs_a_new_verdict
> FAILED tests/test_stage2.py::test_the_next_round_waits_for_the_repair - Asser...
> FAILED tests/test_stage2.py::test_a_rate_limited_free_round_moves_on_to_the_flash_swarm
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[other-exit]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer-with-429-warning]
> FAILED tests/test_stage2.py::test_a_rate_limited_member_beside_an_answer_keeps_the_free_round
> FAILED tests/test_stage2.py::test_a_failed_stage_after_the_drop_names_the_drop
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warning_window_on_preparation_and_review
> FAILED tests/test_stage2_terms_expiry.py::test_saved_admission_cannot_authorize_an_expired_call
> FAILED tests/test_stage2_terms_expiry.py::test_terms_evaluation_never_renews_the_declaration
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_preserves_prior_admission_guards
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warnings_survive_receipt_round_and_release
> FAILED tests/test_stage2.py::test_round_three_starts_after_a_fixed_round_two_row
> 167 failed, 8509 passed, 17 skipped, 6 warnings in 920.56s (0:15:20)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 83868 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261208T113322844003Z-653c9d72.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1492 files, 6986 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> Terms warning: the data terms of deepseek-v4.1-flash expire on 2026-10-31 (1 day left)
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> Availability checked: 2026-12-08T11:53:29+00:00
> Reachable: acme-v1-free, beacon-2-free, deepseek-v4.1-flash, mimo-v2.6-flash, mimo-v2.6-pro
> Free swarm: acme-v1-free, beacon-2-free
> Flash swarm: deepseek-v4.1-flash, mimo-v2.6-flash, mimo-v2.6-pro
> Paid ladder: none
> Terms warning: the data terms of deepseek-v4.1-flash expire on 2026-10-31 (1 day left)
> Reachability is a point-in-time result, not a billing or review-quality measurement.
> Report this selection in the main conversation, then run review-loop demo --availability-reported d720dd3016cdf2bd16bd9b39a31cb0f4bab04944939b612e474768f17e49f05d
> ----------------------------- Captured stderr call -----------------------------
> review-loop: Notice: the data terms of deepseek-v4.1-flash expire on 2026-10-31 (1 day left).
> refused: review_loop: the central review declaration is missing; no call is started
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_a_failed_stage_after_the_drop_names_the_drop
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer-with-429-warning]
> FAILED tests/test_stage2.py::test_an_attempt_without_a_round_leaves_a_line_and_admits_the_retry
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[FOO_TOKEN]
> FAILED tests/test_stage2.py::test_a_rate_limited_free_round_moves_on_to_the_flash_swarm
> FAILED tests/test_stage2.py::test_a_dropped_catalog_id_carries_no_control_bytes
> FAILED tests/test_stage2.py::test_a_findings_file_without_a_header_is_left_without_one
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[SERVICE_PASSWORD]
> FAILED tests/test_stage2.py::test_each_kept_block_names_its_member - Assertio...
> FAILED tests/test_stage2.py::test_a_rate_limited_member_beside_an_answer_keeps_the_free_round
> FAILED tests/test_stage2.py::test_every_retained_answer_block_carries_its_attribution[False]
> FAILED tests/test_stage2.py::test_a_lost_record_after_a_failed_attempt_still_stops_the_loop
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[other-exit]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[client_secret]
> FAILED tests/test_stage2.py::test_every_retained_answer_block_carries_its_attribution[True]
> FAILED tests/test_stage2.py::test_a_release_after_a_restart_needs_a_new_verdict
> FAILED tests/test_stage2.py::test_a_lost_record_stops_release_and_the_loop - ...
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_every_secrets_value_is_scrubbed_from_loop_answers_and_errors
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_auth_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_api_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[APIKEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[BEARER]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pass_value]
> FAILED tests/test_stage2.py::test_mechanism_review_prompts_describe_suffix - ...
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_apikey_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_bearer_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PAT]
> FAILED tests/test_stage2.py::test_round_three_starts_after_a_fixed_round_two_row
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_key_value]
> FAILED tests/test_stage2.py::test_every_prompt_asks_to_read_nothing_outside
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASS]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pat_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[AUTH]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[TOKEN]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[SECRET]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_password_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[CREDENTIAL]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[CREDENTIALS]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_token_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_secret_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWD]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_credential_value]
> FAILED tests/test_stage2.py::test_the_next_round_waits_for_the_repair - Asser...
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_credentials_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWORD]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_passwd_value]
> FAILED tests/test_stage2_availability.py::test_each_record_verb_is_refused_by_its_own_lock[review-loop]
> FAILED tests/test_stage2_availability.py::test_an_accepted_receipt_is_spent_by_the_round_that_is_written
> FAILED tests/test_stage2_availability.py::test_paid_review_can_start_without_a_free_candidate
> FAILED tests/test_stage2_availability.py::test_preparation_filters_failures_and_requires_main_chat_report
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warning_window_on_preparation_and_review
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_preserves_prior_admission_guards
> FAILED tests/test_stage2_availability.py::test_receipts_of_two_worktrees_do_not_meet
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warnings_survive_receipt_round_and_release
> FAILED tests/test_stage2_terms_expiry.py::test_saved_admission_cannot_authorize_an_expired_call
> FAILED tests/test_stage2_availability.py::test_a_maintainer_restart_lets_a_released_run_be_prepared_again
> FAILED tests/test_stage2_terms_expiry.py::test_terms_evaluation_never_renews_the_declaration
> 61 failed, 40 passed in 12.49s
>
> Standard error, last lines:
> Exception ignored in atexit callback: <function cleanup_numbered_dir at 0x1064953a0>
> Traceback (most recent call last):
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 372, in cleanup_numbered_dir
>     try_cleanup(path, consider_lock_dead_if_created_before)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 341, in try_cleanup
>     maybe_delete_a_numbered_dir(path)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 293, in maybe_delete_a_numbered_dir
>     rm_rf(garbage)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 168, in rm_rf
>     shutil.rmtree(str(path), onexc=onerror)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 759, in rmtree
>     _rmtree_safe_fd(stack, onexc)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 674, in _rmtree_safe_fd
>     topfd = os.open(name, os.O_RDONLY | os.O_NONBLOCK, dir_fd=dirfd)
>             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "<repo>/tests/stand_in_log_guard.py", line 134, in os_open
>     check(path, "os.open")
>   File "<repo>/tests/stand_in_log_guard.py", line 119, in check
>     raise RawStandInLogAccess(message)
> stand_in_log_guard.RawStandInLogAccess: raw os.open of the declared stand-in counter calls.jsonl.counts.json at <repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:168: use atomic_test_log.append_counted
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261208T113322844003Z-653c9d72.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1492 files, 6988 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +29 -19
> - `scripts/stage2_review_policy.py` +2 -2
> - `tests/test_stage2.py` +31 -2
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 322 lines of this gate left out …]
> E        +  where 'INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - leak check clean: 34 ...en-gw2/test_ineligible_flash_member_i0/state/coding-harness/stage2/demo@649806d1/loop.md: 2 rows from 2 of 2 members\n' = CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...from 2 of 2 members\n', err='review-loop: Notice: in the live catalog without a terms reading: deepseek-v4.1-flash.\n' [… 5 characters left out …]
> E        +    where CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...from 2 of 2 members\n', err='review-loop: Notice: in the live catalog without a terms reading: deepseek-v4.1-flash.\n') = readouterr()
> E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x117b86b40>.readouterr
>
> tests/test_stage2.py:27127: AssertionError
> ______ test_ineligible_flash_member_is_named_and_skipped[undeclared-paid] ______
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-nu_dmx96/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> capsys = <_pytest.capture.CaptureFixture object at 0x117bf7da0>
> member = 'undeclared-paid'
>
>     @pytest.mark.parametrize("member", [TEST_FLASH[0], "undeclared-paid"])
>     def test_ineligible_flash_member_is_named_and_skipped(
>         world: World, capsys: pytest.CaptureFixture[str], member: str
>     ) -> None:
>         path = world.root / "model-endpoints.yaml"
>         data = yaml.safe_load(path.read_text())
>         entry = next(e for e in data["endpunkte"] if e["name"] == "opencode-go")
>         entry["flash_swarm"] = [member, TEST_FLASH[1]]
>         entry["modelle_terms"].pop(member, None)
>         path.write_text(yaml.safe_dump(data), encoding="utf-8")
>         world.script(pi=[{"stdout": rows(1)}] * 3)
>         assert world.run("review-loop") == 0
> >       assert member in capsys.readouterr().out
> E       AssertionError: assert 'undeclared-paid' in 'INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - leak check clean: 34 ...en-gw2/test_ineligible_flash_member_i1/state/coding-harness/stage2/demo@c57beb2f/loop.md: 2 rows from 2 of 2 members\n'
> E        +  where 'INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - leak check clean: 34 ...en-gw2/test_ineligible_flash_member_i1/state/coding-harness/stage2/demo@c57beb2f/loop.md: 2 rows from 2 of 2 members\n' = CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...st_ineligible_flash_member_i1/state/coding-harness/stage2/demo@c57beb2f/loop.md: 2 rows from 2 of 2 members\n', err='' [… 5 characters left out …]
> E        +    where CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...st_ineligible_flash_member_i1/state/coding-harness/stage2/demo@c57beb2f/loop.md: 2 rows from 2 of 2 members\n', err='') = readouterr()
> E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x117bf7da0>.readouterr
>
> tests/test_stage2.py:27127: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=62186) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29715: DeprecationWarning: This process (pid=62183) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_ineligible_paid_models_are_skipped_and_named
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-model-review-loop-opencode-go]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-framework-review-loop-opencode-go]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-residency-review-loop-opencode-go]
> FAILED tests/test_stage2.py::test_free_round_needs_no_eligible_paid_ladder - ...
> FAILED tests/test_stage2.py::test_ineligible_flash_member_is_named_and_skipped[deepseek-v4.1-flash]
> FAILED tests/test_stage2.py::test_ineligible_flash_member_is_named_and_skipped[undeclared-paid]
> 7 failed, 8669 passed, 17 skipped, 6 warnings in 1269.55s (0:21:09)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 83933 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-3-20261208T113322844003Z-653c9d72.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1492 files, 7228 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +14 -45
> - `tests/test_stage2.py` +15 -5
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 5710 lines of this gate left out …]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[client_secret]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_a_pi_off_the_pin_is_refused[too-slow-review-loop]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[AUTH]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_auth_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[APIKEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_apikey_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_api_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[BEARER]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_bearer_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASS]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pass_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PAT]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pat_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[TOKEN]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_token_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[SECRET]
> FAILED tests/test_stage2.py::test_a_rate_limited_free_round_moves_on_to_the_flash_swarm
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_secret_value]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[other-exit]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWORD]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_password_value]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer-with-429-warning]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWD]
> FAILED tests/test_stage2.py::test_a_rate_limited_member_beside_an_answer_keeps_the_free_round
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_passwd_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[CREDENTIAL]
> FAILED tests/test_stage2.py::test_a_failed_stage_after_the_drop_names_the_drop
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_credential_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[CREDENTIALS]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_credentials_value]
> FAILED tests/test_stage2.py::test_a_catalog_id_with_a_pipe_is_dropped_and_named
> FAILED tests/test_stage2.py::test_catalog_drops_an_invalid_id_before_listing[bad id-free]
> FAILED tests/test_stage2.py::test_catalog_drops_an_invalid_id_before_listing[bad|id-free]
> FAILED tests/test_stage2.py::test_catalog_drops_an_invalid_id_before_listing[bad\tid-free]
> FAILED tests/test_stage2.py::test_round_three_starts_after_a_fixed_round_two_row
> FAILED tests/test_stage2.py::test_a_dropped_catalog_id_carries_no_control_bytes
> FAILED tests/test_stage2.py::test_the_free_stage_selects_only_ids_of_the_fresh_overlay
> FAILED tests/test_stage2.py::test_a_refresh_that_leaves_no_overlay_store_refuses
> FAILED tests/test_stage2.py::test_overlay_ids_without_a_terms_reading_are_named_never_admitted
> FAILED tests/test_stage2.py::test_mechanism_review_prompts_describe_suffix - ...
> FAILED tests/test_stage2_availability.py::test_receipts_of_two_worktrees_do_not_meet
> FAILED tests/test_stage2_availability.py::test_preparation_filters_failures_and_requires_main_chat_report
> FAILED tests/test_stage2_availability.py::test_each_record_verb_is_refused_by_its_own_lock[review-loop]
> FAILED tests/test_stage2_availability.py::test_an_accepted_receipt_is_spent_by_the_round_that_is_written
> FAILED tests/test_stage2_availability.py::test_a_maintainer_restart_lets_a_released_run_be_prepared_again
> FAILED tests/test_stage2_availability.py::test_paid_review_can_start_without_a_free_candidate
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warning_window_on_preparation_and_review
> FAILED tests/test_stage2_terms_expiry.py::test_saved_admission_cannot_authorize_an_expired_call
> FAILED tests/test_stage2_terms_expiry.py::test_terms_evaluation_never_renews_the_declaration
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_preserves_prior_admission_guards
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warnings_survive_receipt_round_and_release
> 167 failed, 8509 passed, 17 skipped, 6 warnings in 1280.09s (0:21:20)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 83993 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261209T141613994665Z-8bd97562.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1492 files, 7234 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +2 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> Report this selection in the main conversation, then run review-loop demo --availability-reported 410ae05f705256926c3d9cef35cdc950f5475c2b976b5c168ff18f376aa8fcf8
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> Availability checked: 2026-12-09T14:56:33+00:00
> Reachable: acme-v1-free, beacon-2-free, deepseek-v4.1-flash, mimo-v2.6-flash, mimo-v2.6-pro
> Free swarm: acme-v1-free, beacon-2-free
> Flash swarm: deepseek-v4.1-flash, mimo-v2.6-flash, mimo-v2.6-pro
> Paid ladder: none
> Reachability is a point-in-time result, not a billing or review-quality measurement.
> Report this selection in the main conversation, then run review-loop demo --availability-reported 51589874e4d0920433eb35536d5d75a7e9e06a7f1807f98759aa920e96a767a3
> ----------------------------- Captured stderr call -----------------------------
> refused: the central review declaration review_loop is missing; no call is started.
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_a_dropped_catalog_id_carries_no_control_bytes
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer-with-429-warning]
> FAILED tests/test_stage2.py::test_a_catalog_id_with_a_pipe_is_dropped_and_named
> FAILED tests/test_stage2.py::test_a_rate_limited_free_round_moves_on_to_the_flash_swarm
> FAILED tests/test_stage2.py::test_a_pi_off_the_pin_is_refused[too-slow-review-loop]
> FAILED tests/test_stage2.py::test_a_failed_stage_after_the_drop_names_the_drop
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_a_refresh_that_leaves_no_overlay_store_refuses
> FAILED tests/test_stage2.py::test_a_rate_limited_member_beside_an_answer_keeps_the_free_round
> FAILED tests/test_stage2.py::test_round_three_starts_after_a_fixed_round_two_row
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_apikey_value]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[other-exit]
> FAILED tests/test_stage2.py::test_catalog_drops_an_invalid_id_before_listing[bad id-free]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[AUTH]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[API_KEY]
> FAILED tests/test_stage2.py::test_a_free_round_with_an_ordinary_failure_still_writes_nothing[empty-answer]
> FAILED tests/test_stage2.py::test_catalog_drops_an_invalid_id_before_listing[bad|id-free]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_auth_value]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[FOO_TOKEN]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_api_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_bearer_value]
> FAILED tests/test_stage2.py::test_catalog_drops_an_invalid_id_before_listing[bad\tid-free]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[APIKEY]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[SERVICE_PASSWORD]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[BEARER]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASS]
> FAILED tests/test_stage2.py::test_mechanism_review_prompts_describe_suffix - ...
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pat_value]
> FAILED tests/test_stage2.py::test_a_short_value_of_a_credential_named_key_is_scrubbed[client_secret]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[TOKEN]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_pass_value]
> FAILED tests/test_stage2.py::test_overlay_ids_without_a_terms_reading_are_named_never_admitted
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[KEY]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWD]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PAT]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_token_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_credential_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_key_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_passwd_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_credentials_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[SECRET]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_secret_value]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[CREDENTIALS]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[CREDENTIAL]
> FAILED tests/test_stage2.py::test_the_free_stage_selects_only_ids_of_the_fresh_overlay
> FAILED tests/test_stage2_availability.py::test_each_record_verb_is_refused_by_its_own_lock[review-loop]
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[PASSWORD]
> FAILED tests/test_stage2_availability.py::test_a_maintainer_restart_lets_a_released_run_be_prepared_again
> FAILED tests/test_stage2_availability.py::test_paid_review_can_start_without_a_free_candidate
> FAILED tests/test_stage2.py::test_short_credentials_under_common_names_are_scrubbed[service_password_value]
> FAILED tests/test_stage2_availability.py::test_preparation_filters_failures_and_requires_main_chat_report
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_preserves_prior_admission_guards
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warning_window_on_preparation_and_review
> FAILED tests/test_stage2_availability.py::test_an_accepted_receipt_is_spent_by_the_round_that_is_written
> FAILED tests/test_stage2_terms_expiry.py::test_saved_admission_cannot_authorize_an_expired_call
> FAILED tests/test_stage2_terms_expiry.py::test_expiry_warnings_survive_receipt_round_and_release
> FAILED tests/test_stage2_terms_expiry.py::test_terms_evaluation_never_renews_the_declaration
> FAILED tests/test_stage2_availability.py::test_receipts_of_two_worktrees_do_not_meet
> 58 failed, 51 passed in 29.81s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261209T141613994665Z-8bd97562.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1492 files, 7234 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +30 -17
> - `tests/test_stage2.py` +49 -1
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 322 lines of this gate left out …]
> E        +  where 'INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - leak check clean: 34 ...en-gw2/test_ineligible_flash_member_i0/state/coding-harness/stage2/demo@bbe90913/loop.md: 2 rows from 2 of 2 members\n' = CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...from 2 of 2 members\n', err='review-loop: Notice: in the live catalog without a terms reading: deepseek-v4.1-flash.\n' [… 5 characters left out …]
> E        +    where CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...from 2 of 2 members\n', err='review-loop: Notice: in the live catalog without a terms reading: deepseek-v4.1-flash.\n') = readouterr()
> E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x11c74a690>.readouterr
>
> tests/test_stage2.py:27145: AssertionError
> ______ test_ineligible_flash_member_is_named_and_skipped[undeclared-paid] ______
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-mnrlh29i/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> capsys = <_pytest.capture.CaptureFixture object at 0x114e3d3d0>
> member = 'undeclared-paid'
>
>     @pytest.mark.parametrize("member", [TEST_FLASH[0], "undeclared-paid"])
>     def test_ineligible_flash_member_is_named_and_skipped(
>         world: World, capsys: pytest.CaptureFixture[str], member: str
>     ) -> None:
>         path = world.root / "model-endpoints.yaml"
>         data = yaml.safe_load(path.read_text())
>         entry = next(e for e in data["endpunkte"] if e["name"] == "opencode-go")
>         entry["flash_swarm"] = [member, TEST_FLASH[1]]
>         entry["modelle_terms"].pop(member, None)
>         path.write_text(yaml.safe_dump(data), encoding="utf-8")
>         world.script(pi=[{"stdout": rows(1)}] * 3)
>         assert world.run("review-loop") == 0
> >       assert member in capsys.readouterr().out
> E       AssertionError: assert 'undeclared-paid' in 'INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - leak check clean: 34 ...en-gw2/test_ineligible_flash_member_i1/state/coding-harness/stage2/demo@d7f768b0/loop.md: 2 rows from 2 of 2 members\n'
> E        +  where 'INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - leak check clean: 34 ...en-gw2/test_ineligible_flash_member_i1/state/coding-harness/stage2/demo@d7f768b0/loop.md: 2 rows from 2 of 2 members\n' = CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...st_ineligible_flash_member_i1/state/coding-harness/stage2/demo@d7f768b0/loop.md: 2 rows from 2 of 2 members\n', err='' [… 5 characters left out …]
> E        +    where CaptureResult(out='INFO  (1):\n  - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts\nINFO  (1):\n  - lea...st_ineligible_flash_member_i1/state/coding-harness/stage2/demo@d7f768b0/loop.md: 2 rows from 2 of 2 members\n', err='') = readouterr()
> E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x114e3d3d0>.readouterr
>
> tests/test_stage2.py:27145: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=40754) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29733: DeprecationWarning: This process (pid=40754) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_ineligible_paid_models_are_skipped_and_named
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-model-review-loop-opencode-go]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-framework-review-loop-opencode-go]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-residency-review-loop-opencode-go]
> FAILED tests/test_stage2.py::test_free_round_needs_no_eligible_paid_ladder - ...
> FAILED tests/test_stage2.py::test_ineligible_flash_member_is_named_and_skipped[deepseek-v4.1-flash]
> FAILED tests/test_stage2.py::test_ineligible_flash_member_is_named_and_skipped[undeclared-paid]
> 7 failed, 8669 passed, 17 skipped, 6 warnings in 988.40s (0:16:28)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 84051 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-3-20261209T141613994665Z-8bd97562.md
> ````

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7260 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | scripts/stage2.py:6028 | If a phase-6 re-check launches but fails or returns no valid verdict, the runner restores its previous budget. The same ordinary re-check or single-use authorization can then launch again, contrary to the required durable reservation. Mechanism: failed-launch-refund; Choke point: review (criterion 15) | Codex | fixed — tests/test_stage2.py::test_lost_phase6_verdict_spends_recheck | — |
| P6-2 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:1080 | For the initial two-seat lenses, the calibration export sets the Chao re-review indication to null even when Chao is undefined. The report therefore cannot compare the required Chao diagnostic with second-round findings for the initial policy. Mechanism: two-seat-chao-omission; Choke point: calibration_record (criterion 10) | Codex | fixed — tests/test_stage2_review_lenses.py::test_two_seat_calibration_reports_chao_rereview | — |

Reviewed commit: 08d5fe8eea9226faeab8949b07121be47aa79e41

Phase 6 budget route: ordinary re-check

Phase 6 verdict: codex 01a25bea-f9b4-7e43-bee7-7568f5a36d67, 2026-12-09
Reviewer session: codex 01a25bea-f9b4-7e43-bee7-7568f5a36d67 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7271 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +2 -14
> - `scripts/stage2_review_lenses.py` +1 -1
> - `tests/test_stage2.py` +2 -2
> - `tests/test_stage2_review_lenses.py` +4 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 200 lines of this gate left out …]
>         stale = _doc()
>         _write(repo, "docs/abort.md", stale)
>         _git(repo, "add", "docs/abort.md")
>         head_before = _git(repo, "rev-parse", "HEAD").stdout
>         # --only makes git use a temporary commit index; an empty message aborts after the hook
>         erg = _git(repo, "commit", "--only", "docs/abort.md", "-m", "", check=False)
>         assert erg.returncode != 0
> >       assert "Aborting" in erg.stderr
> E       AssertionError: assert 'Aborting' in 'Commit aufgrund leerer Beschreibung abgebrochen.\n'
> E        +  where 'Commit aufgrund leerer Beschreibung abgebrochen.\n' = CompletedProcess(args=['git', '-C', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-5oe75vb0/pyte...nly', 'docs/abort.md', '-m', ''], returncode=1, stdout='', stderr='Commit aufgrund leerer Beschreibung abgebrochen.\n').stderr
>
> tests/test_commit_hook_stamp.py:765: AssertionError
> _________ test_only_commit_keeps_other_staged_edits_in_the_real_index __________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-5oe75vb0/pytest-of-mikypiky/pytest-1/popen-gw2/test_only_commit_keeps_other_s0')
>
>     def test_only_commit_keeps_other_staged_edits_in_the_real_index(tmp_path):
>         # phase-6 P6-2: `commit --only` with a separately staged edit; the abort keeps that edit
>         repo = _repo(tmp_path)
>         _write(repo, "docs/a.md", _doc(body="committed\n"))
>         _git(repo, "add", "-A")
>         _git(repo, "commit", "-m", "setup")
>         _install_hook(repo)
>         staged = _doc(body="staged edit\n")
>         _write(repo, "docs/a.md", staged)
>         _git(repo, "add", "docs/a.md")
>         _write(repo, "docs/a.md", _doc(body="working edit\n"))
>         erg = _git(repo, "commit", "--only", "docs/a.md", "-m", "", check=False)
> >       assert erg.returncode != 0 and "Aborting" in erg.stderr
> E       AssertionError: assert (1 != 0 and 'Aborting' in 'stamp_staged: docs/a.md: the real index holds other staged edits — left unchanged\nCommit aufgrund leerer Beschreibung abgebrochen.\n')
> E        +  where 1 = CompletedProcess(args=['git', '-C', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-5oe75vb0/pyte...cs/a.md: the real index holds other staged edits — left unchanged\nCommit aufgrund leerer Beschreibung abgebrochen.\n').returncode
> E        +  and   'stamp_staged: docs/a.md: the real index holds other staged edits — left unchanged\nCommit aufgrund leerer Beschreibung abgebrochen.\n' = CompletedProcess(args=['git', '-C', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-5oe75vb0/pyte...cs/a.md: the real index holds other staged edits — left unchanged\nCommit aufgrund leerer Beschreibung abgebrochen.\n').stderr
>
> tests/test_commit_hook_stamp.py:1031: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=85117) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30002: DeprecationWarning: This process (pid=85117) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_commit_hook_stamp.py::test_commit_stamps_staged_held_documents
> FAILED tests/test_commit_hook_stamp.py::test_later_commit_abort_keeps_stamp
> FAILED tests/test_commit_hook_stamp.py::test_only_commit_keeps_other_staged_edits_in_the_real_index
> 3 failed, 8771 passed, 17 skipped, 6 warnings in 1311.90s (0:21:51)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 85944 earlier lines left out …]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261209T180130329466Z-7c7c9aeb.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1521 files, 7280 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7292 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | BLOCKER | SPEC | base | AGENTS.md:24, AGENTS.md:29, docs/WORKFLOW.md:89, prompts/04b-review-loop.md:4, prompts/04b-review-loop.md:35, prompts/06-review.md:38 | [DIVERGENT] The current workflow table and review prompts still require rounds until a clean round or the old ladder is consumed, while the focused-run instructions require one focused round and at most one free round for a fresh run. An orchestrator following the unqualified gate receives the opposite stopping rule. Mechanism: conflicting-review-instructions (criterion 20) | Codex | fixed — not a test — the six named places (AGENTS.md workflow row and stage-2 paragraph, docs/WORKFLOW.md row 4b, prompts/04b-review-loop.md opening and Gate, prompts/06-review.md "Verdict first") now give the focused rule for a fresh run and keep the ladder rule only for a run started before the focused loop; held paths, by the orchestrator; the 319 tests that pin these texts are green | — |

Reviewed commit: bee9a5c5757553d53617c7af8cf3ed6dc07ac7ae

Phase 6 budget route: authorization maintainer-2026-12-09-1 · mechanism P6-1 failed-launch refund of the re-check budget and P6-2 two-seat Chao indication, both repaired in bee9a5c57 · repair revision bee9a5c5757553d53617c7af8cf3ed6dc07ac7ae

Phase 6 verdict: codex 01a25c62-f2d8-79c1-a4b2-c1df002c53e1, 2026-12-09
Reviewer session: codex 01a25c62-f2d8-79c1-a4b2-c1df002c53e1 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7312 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | scripts/stage2.py:17645; scripts/stage2_review_lenses.py:1207 | A free-round defect in any file touched by the first repair is labeled repair-introduced, even if the defect existed before that repair. Conversely, a defect in another file can have been caused by the repair. The calibration report therefore counts false misses or omits real ones instead of retaining unknown origins for orchestrator attribution. Mechanism: file-based-origin-inference; Choke point: round2_provenance (criterion 10) | Codex | fixed — tests/test_stage2_review_lenses.py::test_round2_file_membership_does_not_prove_origin, tests/test_stage2_review_lenses.py::test_round2_recording_does_not_infer_origin_from_files | — |
| P6-2 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:1025; scripts/stage2_review_lenses.py:1233 | The weekly cleanup command only filters a caller-supplied JSON file; it does not collect merged changes, their merge weeks, or outstanding deferred rows. An empty input produces an empty report even when an uncollected deferred finding exists, so the required completeness check cannot identify it. Mechanism: caller-supplied-cleanup-inventory; Choke point: weekly_cleanup_report (criterion 21) | Codex | fixed — tests/test_stage2_review_lenses.py::test_cleanup_collects_merged_findings_without_caller_inventory, tests/test_stage2_review_lenses.py::test_cleanup_cli_cannot_hide_merged_rows_with_empty_input | — |
| P6-3 | MAJOR | SPEC | base | scripts/stage2_review_lenses.py:1045; scripts/stage2_review_lenses.py:1183 | The calibration export accepts a complete record in live mode as a shadow observation because eligibility never checks its mode. If an incomplete record precedes a complete record for the same change, the duplicate check also excludes the complete record. The resulting evidence can include the wrong population or omit an eligible change. Mechanism: calibration-eligibility-filter; Choke point: calibration_candidates (criterion 10) | Codex | fixed — tests/test_stage2_review_lenses.py::test_calibration_candidates_only_complete_shadow_before_deduplication, tests/test_stage2_review_lenses.py::test_calibration_export_chooses_eligible_record | — |

Reviewed commit: bf24a3eeef6e891df28b11997a1361768cf38a35

Phase 6 budget route: authorization maintainer-2026-12-09-2 · mechanism P6-1 of the third verdict: conflicting review instructions, aligned by hand in bf24a3eee · repair revision bf24a3eeef6e891df28b11997a1361768cf38a35

Phase 6 verdict: codex 01a25ce4-12f8-7933-b2e2-73d0466ee348, 2026-12-09
Reviewer session: codex 01a25ce4-12f8-7933-b2e2-73d0466ee348 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7317 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +1 -22
> - `scripts/stage2_review_lenses.py` +57 -13
> - `tests/test_stage2_review_lenses.py` +85 -12
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2_review_lenses.py:1248:23: ARG001 Unused function argument: `row`
>      |
> 1248 | def round2_provenance(row: dict, repair_files: set[str] | None) -> str:
>      |                       ^^^ ARG001
> 1249 |     """Whether a round-2 defect existed before the round-1 repair, was introduced by it, or is unknown.
>      |
>
> scripts/stage2_review_lenses.py:1248:34: ARG001 Unused function argument: `repair_files`
>      |
> 1248 | def round2_provenance(row: dict, repair_files: set[str] | None) -> str:
>      |                                  ^^^^^^^^^^^^ ARG001
> 1249 |     """Whether a round-2 defect existed before the round-1 repair, was introduced by it, or is unknown.
>      |
>
> tests/test_stage2_review_lenses.py:1316:56: ARG005 Unused lambda argument: `args`
>      |
> 1314 |     import stage2
> 1315 |
> 1316 |     monkeypatch.setattr(stage2, "_git_output", lambda *args: "src/repair.py\n")
>      |                                                        ^^^^ ARG005
> 1317 |     state = {"round_lens": {"1": {"stage": "lens:x", "head": "old"}}}
> 1318 |     rows = [{"admitted": True, "file": "src/repair.py"}, {"admitted": True, "file": "src/other.py"}]
>      |
>
> Found 3 errors.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-1-20261209T223100488837Z-de3d6fbb.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1521 files, 7318 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2_review_lenses.py` +1 -0
> - `tests/test_stage2_review_lenses.py` +1 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>         labels nothing, so the report reads no shares, calls or origins.
>         """
>         pin_review_policy(world.root / "model-endpoints.yaml")
>         _feature_class(world)
>         lens_ids = list(stage2_review_policy.APPROVED_IDS)
>     
>         def answered(_ctx, members, prompts, _key, **_options):
>             found = {}
>             for member in members:
>                 number = _round_of(prompts[member])
>                 if number <= len(lens_ids):
>                     found[member] = f"| R1 | MAJOR | SPEC | base | spec.md:{number} | {member} lens finding |"
>                 else:
>                     found[member] = "\n".join(
>                         [
>                             f"| F1 | MAJOR | SPEC | base | src/app.py:1 | {member} repaired file |",
>                             f"| F2 | MAJOR | SPEC | base | spec.md:9 | {member} older file |",
>                         ]
>                     )
>             return found
>     
>         monkeypatch.setattr(stage2, "run_swarm", answered)
>         for _ in lens_ids:
>             assert world.run("review-loop") == 0
>             decide_record(world, status="rejected — noise")
>         (world.root / "src" / "app.py").write_text("value = 3\n", encoding="utf-8")
>         assert world.run("review-loop") == 0
>         lenses_run = _loop_state_of(world)["lenses_run"]
>         measured = lenses_run.get("measurements") or []
>         assert len(measured) == len(lens_ids) + 1, "a round wrote no measurements"
>         for item in measured:
>             assert item["call_count"] == len(item["calls"]) >= 2
>             assert all(call["tokens"] is None and call["outcome"] == "answered" for call in item["calls"])
>             assert any("tokens was not measured" in gap for gap in item["unmeasured"]), "an unmeasured quantity is unnamed"
>         origins = {row["file"]: row["provenance"] for row in lenses_run.get("rows") or [] if row["stage"] == "free-round"}
> >       assert origins == {"src/app.py": "repair-introduced", "spec.md": "pre-existing"}
> E       AssertionError: assert {'spec.md': '...y': 'unknown'} == {'spec.md': '...r-introduced'}
> E         
> E         Differing items:
> E         {'src/app.py': 'unknown'} != {'src/app.py': 'repair-introduced'}
> E         {'spec.md': 'unknown'} != {'spec.md': 'pre-existing'}
> E         Use -v to get more diff
>
> tests/test_stage2.py:39704: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 1 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6348/popen-gw5/test_the_run_writes_its_measur0/state/coding-harness/stage2/demo@3bac1fd6/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 2 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6348/popen-gw5/test_the_run_writes_its_measur0/state/coding-harness/stage2/demo@3bac1fd6/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 3 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6348/popen-gw5/test_the_run_writes_its_measur0/state/coding-harness/stage2/demo@3bac1fd6/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 4 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6348/popen-gw5/test_the_run_writes_its_measur0/state/coding-harness/stage2/demo@3bac1fd6/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 5 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6348/popen-gw5/test_the_run_writes_its_measur0/state/coding-harness/stage2/demo@3bac1fd6/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 6 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6348/popen-gw5/test_the_run_writes_its_measur0/state/coding-harness/stage2/demo@3bac1fd6/loop.md: 4 rows from 2 of 2 members
> ----------------------------- Captured stderr call -----------------------------
> review-loop: the free round seats 2 of 3 distinct families; the reachable pool has no further eligible family (shortfall reported, not filled).
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_the_run_writes_its_measurements_and_provenance
> 1 failed, 44 passed in 15.36s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/review-fewer-rounds/attempt-2-20261209T223100488837Z-de3d6fbb.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1521 files, 7318 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7336 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | BLOCKER | SPEC | base | scripts/stage2.py:17215, scripts/stage2.py:17367, scripts/stage2.py:17720 | Each focused lens runs as a separate invocation, and an accepted finding from an earlier lens must be repaired before the next lens runs. The later lens then reads the current diff, so a repair between lenses makes the focused round review different revisions. All lenses must review one frozen revision before repairs begin. Mechanism: focused-round-revision-drift; Choke point: review_loop | Codex | fixed — tests/test_stage2.py::test_focused_round_continues_with_taken_findings, tests/test_stage2.py::test_focused_round_refuses_repair_until_all_lenses_answer, tests/test_stage2.py::test_focused_round_keeps_its_input_between_lenses | — |

Reviewed commit: c5c7759486ab77fbfd9bededdc97ba6d931fc23f

Phase 6 budget route: authorization maintainer-2026-12-09-3 · mechanism Fourth verdict P6-1 to P6-3 repaired: round2_provenance no longer infers a finding's origin from its file, weekly_cleanup_report no longer trusts a caller-supplied cleanup inventory, calibration_candidates applies the eligibility filter · repair revision c5c7759486ab77fbfd9bededdc97ba6d931fc23f

Phase 6 verdict: codex 01a25d97-ec4e-7171-b681-c2c4eb50bbd0, 2026-12-10
Reviewer session: codex 01a25d97-ec4e-7171-b681-c2c4eb50bbd0 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7338 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7381 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | scripts/stage2_review_policy.py:521 | If `lens_seats` is malformed, for example `"two"`, policy validation raises a `TypeError` while subtracting 1 instead of refusing with a diagnostic naming the offending field. A malformed declaration must be rejected before any model call with the field identified. Mechanism: invalid-policy-type-crash; Choke point: validate_policy (criterion 5) | Codex | fixed — tests/test_stage2_review_policy.py::test_wrong_policy_types_refuse_with_field_before_calls | — |

Reviewed commit: a10e38e516e53bef337bcc912a7a86137bb6568e

Phase 6 budget route: authorization maintainer-2026-12-10-1 · mechanism Fifth verdict P6-1 repaired: every lens of a focused round reads one frozen revision · repair revision a10e38e516e53bef337bcc912a7a86137bb6568e

Phase 6 verdict: codex 01a25f83-88de-70d1-a0e1-ac0a7881f85a, 2026-12-10
Reviewer session: codex 01a25f83-88de-70d1-a0e1-ac0a7881f85a — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7383 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/review-fewer-rounds/design.md, plans/changes/review-fewer-rounds/plan.md, plans/changes/review-fewer-rounds/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7390 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | implementation | scripts/stage2.py:16690; scripts/stage2_review_lenses.py:497 | An accepted MINOR logic defect reported as MAINT with status `taken` and no category is classified as maintainability. It can therefore permit the minor-only early end without repair; the same fallback can let an unrepaired free-round defect pass phase 6. Classification must follow the defect’s nature. Mechanism: dimension-as-defect-category; Choke point: scripts/stage2.py:_decision_row (criteria 9, 12, 13) | Codex | rejected — accepted limit by a one-time maintainer exception from house rule 10 (maintainer, 2026-12-10); the finding stands as a defect and moves to bead coding-harness-2xz9, to close before the ten shadow changes are evaluated | — |
| P6-2 | MAJOR | SPEC | implementation | scripts/stage2.py:16850; scripts/stage2.py:16909; scripts/stage2_review_lenses.py:431 | The observation builder ignores recorded defect groups and primary lenses: it counts each taken row separately under its reporting lens, and omits deferred accepted rows. For example, two accepted rows assigned to one defect by different seats become two singleton defects instead of one shared defect. The resulting share and live re-review decision can be wrong; the model report also attributes out-of-lens rows to the reporting lens. Mechanism: observations-ignore-triage-provenance (criteria 7, 8, 11, 18) | Codex | rejected — accepted limit by a one-time maintainer exception from house rule 10 (maintainer, 2026-12-10); the finding stands as a defect and moves to bead coding-harness-tnk3, to close before the ten shadow changes are evaluated | — |
| P6-3 | MAJOR | SPEC | implementation | scripts/stage2_review_lenses.py:1086; scripts/stage2_review_lenses.py:1224; scripts/stage2_review_lenses.py:1272 | Calibration export accepts caller-supplied records and treats `complete: true` as proof of completion without checking the recorded seats, triage or phase-6 verdict. A record with no lenses or review evidence can therefore count toward the ten complete shadow changes, producing a misleading calibration report. Mechanism: calibration-trusts-unverified-completion (criterion 10) | Codex | rejected — accepted limit by a one-time maintainer exception from house rule 10 (maintainer, 2026-12-10); the finding stands as a defect and moves to bead coding-harness-u709 | — |
| P6-4 | MAJOR | SPEC | implementation | scripts/stage2_review_lenses.py:1025 | The weekly cleanup report assigns a change to the week when its `findings.md` was first added to main. If that file was merged in an earlier planning change and deferred findings were merged later, those findings are assigned to the earlier week and omitted from the week in which the change actually merged. Mechanism: cleanup-uses-file-creation-week (criterion 21) | Codex | rejected — accepted limit by a one-time maintainer exception from house rule 10 (maintainer, 2026-12-10); the finding stands as a defect and moves to bead coding-harness-ifu6 | — |

Reviewed commit: 604cf5f45dea3f2c6dc27184af0a6245c3e1ac9f

Phase 6 budget route: authorization maintainer-2026-12-10-2 · mechanism Sixth verdict P6-1 repaired: every field of the review policy is type-checked and a malformed field is refused by name before any model call · repair revision 604cf5f45dea3f2c6dc27184af0a6245c3e1ac9f

Phase 6 verdict: codex 01a25fae-db33-7640-bb46-f1ce36d7cf3f, 2026-12-10
Reviewer session: codex 01a25fae-db33-7640-bb46-f1ce36d7cf3f — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
