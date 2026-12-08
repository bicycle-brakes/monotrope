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

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1480 files, 6958 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0027-one-night-launcher.md` +48 -0
> - `plans/changes/night-launcher/design.md` +62 -0
> - `plans/changes/night-launcher/plan.md` +61 -0
> - `plans/changes/night-launcher/spec.md` +136 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `research-handoff` (block) exited 1
> archive/2026-11-06-repair-fixed-line-format: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-repair-fixed-lines: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-repair-restore-status: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-research-swarm: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-restore-symlink-parent: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-review-loop-deep-b: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-review-release-lock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-review-verdict-validated: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-run-report: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-runner-time-line: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-runner-time-line-exits: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-sol-effort: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-stage2-format: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-stage2-repair: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-swarm-time-limits: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-terms-expiry: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-terms-test-fixtures: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-test-key-runtime: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-test-strength-rows: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-tolerate-derived-leftovers: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-venv-pycache: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-absolute-python: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-duration: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-machine-lock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-stages-new-files: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-worker-cap: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-workflow-promises: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-address-drift-warning: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-adr-0016-docs-check: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-archive-closed-changes: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-decision-statement-skeleton: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-docs-job-report-header: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-explore-provenance: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-go-wire-apis: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-guard-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-midnight-stamp-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-night-heartbeat: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-night-machine-facts: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-night-stall-guard: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-no-work-done: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-no-work-ledger-marker: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-omnigent-test-not-blocking: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-origin-cell: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-origin-check-across-blocks: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-outcome-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-pi-no-compaction: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-raising-fault-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-red-first-own-refs: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-redraft-after-scope: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-repair-targeted-check: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-research-free-paid: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-runner-clock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-status-fields-restore: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-swarm-citation-feedback: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-swarm-report-format: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-targeted-check-more-verbs: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-time-records-data: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-triage-verb: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-verify-cheap-first: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-verify-step-limit: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-verify-tmp-cleanup: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-adr-repair-check: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-bd-1-3-4: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-close-budget-clock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-detached-job-launcher: 4 v2 run(s), 1 complete
> archive/2026-11-26-finder-partial-report: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-flaky-swarm-leak-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-journal-citation-gate: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-ledger-ids-before-pytest: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-loop-record-other-worktree: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-mandatory-spec-review: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-phase6-english: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-repair-hand-held-rows: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-slip-counter: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-venv-guard: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-verify-cheap-before-admission: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-verify-two-slots: exempt - legacy, no research-swarm/v2 evidence
> research-handoff: night-launcher: open research item 79ba679a3c1a0dd7555889feb33369c7/H-121 (neighbour contradicts): contradicts for plans/changes/agent-policy-list/spec.md: three counting related or contradicts relations [claims: 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:deepseek-v4.1-flash/C2, 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:deepseek-v4.1-flash/C3, 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:deepseek-v4.1-flash/C6, 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:qwen3.8-f [… 318 characters left out …]
> research-handoff: night-launcher: open research item 79ba679a3c1a0dd7555889feb33369c7/H-122 (neighbour contradicts): contradicts for plans/changes/archive/2026-11-16-night-stall-guard/spec.md: three counting related or contradicts relations [claims: 79ba679a3c1a0dd7555889feb33369c7/5/claude-code-plan:claude-haiku-5-5/C5, 79ba679a3c1a0dd7555889feb33369c7/5/claude-code-plan:claude-haiku-5-5/C6, 79ba679a3c1a0dd7555889feb33369c7/5/claude-code-plan:claude-haiku-5-5/C7] - link it in a maintainer-answe [… 83 characters left out …]
> research-handoff: 2 finding(s)
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1484 files, 6961 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`
> - `plans/changes/night-launcher/decisions.md`

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/night-launcher/decisions.md` +1 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `research-handoff` (block) exited 1
> archive/2026-11-06-repair-fixed-line-format: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-repair-fixed-lines: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-repair-restore-status: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-research-swarm: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-restore-symlink-parent: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-review-loop-deep-b: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-review-release-lock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-review-verdict-validated: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-run-report: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-runner-time-line: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-runner-time-line-exits: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-sol-effort: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-stage2-format: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-stage2-repair: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-swarm-time-limits: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-terms-expiry: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-terms-test-fixtures: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-test-key-runtime: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-test-strength-rows: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-tolerate-derived-leftovers: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-venv-pycache: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-absolute-python: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-duration: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-machine-lock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-stages-new-files: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-verify-worker-cap: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-06-workflow-promises: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-address-drift-warning: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-adr-0016-docs-check: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-archive-closed-changes: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-decision-statement-skeleton: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-docs-job-report-header: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-explore-provenance: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-go-wire-apis: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-guard-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-midnight-stamp-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-night-heartbeat: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-night-machine-facts: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-night-stall-guard: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-no-work-done: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-no-work-ledger-marker: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-omnigent-test-not-blocking: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-origin-cell: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-origin-check-across-blocks: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-outcome-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-pi-no-compaction: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-raising-fault-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-red-first-own-refs: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-redraft-after-scope: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-repair-targeted-check: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-research-free-paid: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-runner-clock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-status-fields-restore: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-swarm-citation-feedback: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-swarm-report-format: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-targeted-check-more-verbs: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-time-records-data: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-triage-verb: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-verify-cheap-first: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-verify-step-limit: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-16-verify-tmp-cleanup: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-adr-repair-check: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-bd-1-3-4: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-close-budget-clock: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-detached-job-launcher: 4 v2 run(s), 1 complete
> archive/2026-11-26-finder-partial-report: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-flaky-swarm-leak-test: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-journal-citation-gate: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-ledger-ids-before-pytest: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-loop-record-other-worktree: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-mandatory-spec-review: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-phase6-english: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-repair-hand-held-rows: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-slip-counter: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-venv-guard: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-verify-cheap-before-admission: exempt - legacy, no research-swarm/v2 evidence
> archive/2026-11-26-verify-two-slots: exempt - legacy, no research-swarm/v2 evidence
> research-handoff: night-launcher: open research item 79ba679a3c1a0dd7555889feb33369c7/H-121 (neighbour contradicts): contradicts for plans/changes/agent-policy-list/spec.md: three counting related or contradicts relations [claims: 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:deepseek-v4.1-flash/C2, 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:deepseek-v4.1-flash/C3, 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:deepseek-v4.1-flash/C6, 79ba679a3c1a0dd7555889feb33369c7/5/opencode-go:qwen3.8-f [… 318 characters left out …]
> research-handoff: night-launcher: open research item 79ba679a3c1a0dd7555889feb33369c7/H-122 (neighbour contradicts): contradicts for plans/changes/archive/2026-11-16-night-stall-guard/spec.md: three counting related or contradicts relations [claims: 79ba679a3c1a0dd7555889feb33369c7/5/claude-code-plan:claude-haiku-5-5/C5, 79ba679a3c1a0dd7555889feb33369c7/5/claude-code-plan:claude-haiku-5-5/C6, 79ba679a3c1a0dd7555889feb33369c7/5/claude-code-plan:claude-haiku-5-5/C7] - link it in a maintainer-answe [… 83 characters left out …]
> research-handoff: 2 finding(s)
> ```

Stage-2 call, 2026-12-08: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.4 · reason two Codex draft attempts failed · leak check clean over 1484 files, 6961 commits, 12 rules.

> Attempt 3 (glm) failed its call: claude call failed: exit 1 ([claude-code:unrecognized_model] {"model":"glm-5.4","query_source":"sdk"})
>
> the attempt is saved at refs/stage2/attempts/night-launcher/draft-attempt-3-20261208T012333253614Z (9a1151a85041); `git diff 3d7abe74ce7b refs/stage2/attempts/night-launcher/draft-attempt-3-20261208T012333253614Z` shows it.
>
> The runner put back:
> - `docs/adr/0027-one-night-launcher.md`
> - `plans/INDEX.md`
> - `plans/changes/night-launcher/design.md`
> - `plans/changes/night-launcher/plan.md`
> - `plans/changes/night-launcher/spec.md`

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1480 files, 6965 commits, 12 rules.
