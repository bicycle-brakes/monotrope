---
title: "Findings — night-launcher"
category: findings
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — night-launcher

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1479 files, 6950 commits, 12 rules.

> Attempt 1 (codex): the runner put back what a draft may not change:
> - `plans/changes/night-launcher/decisions.md`

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0027-one-night-launcher.md` +48 -0
> - `plans/changes/night-launcher/decisions.md` +1 -0
> - `plans/changes/night-launcher/design.md` +62 -0
> - `plans/changes/night-launcher/plan.md` +61 -0
> - `plans/changes/night-launcher/spec.md` +136 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `frontmatter-current` (block) exited 1
> plans/changes/night-launcher/research.md: stale — updated 2026-12-04 is older than its last change 2026-12-08 (559de38dc)
> fix: python3 scripts/check_frontmatter_current.py --stamp
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1484 files, 6951 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/night-launcher/spec.md` +1 -1
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `frontmatter-current` (block) exited 1
> plans/changes/night-launcher/research.md: stale — updated 2026-12-04 is older than its last change 2026-12-08 (559de38dc)
> fix: python3 scripts/check_frontmatter_current.py --stamp
> ```

Stage-2 call, 2026-12-08: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.4 · reason two Codex draft attempts failed · leak check clean over 1484 files, 6952 commits, 12 rules.

> Attempt 3 (glm) failed its call: claude call failed: exit 1 ([claude-code:unrecognized_model] {"model":"glm-5.4","query_source":"sdk"})
>
> the attempt is saved at refs/stage2/attempts/night-launcher/draft-attempt-3-20261208T010330904542Z (2d97dd85d3dd); `git diff 559de38dca8f refs/stage2/attempts/night-launcher/draft-attempt-3-20261208T010330904542Z` shows it.
>
> The runner put back:
> - `docs/adr/0027-one-night-launcher.md`
> - `plans/INDEX.md`
> - `plans/changes/night-launcher/design.md`
> - `plans/changes/night-launcher/plan.md`
> - `plans/changes/night-launcher/research.md`
> - `plans/changes/night-launcher/spec.md`
