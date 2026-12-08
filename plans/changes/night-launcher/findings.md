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

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1484 files, 6966 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:590517eb85edd766a2c5fb08e52fbbae081931692084bf9652ed11bb26b7f56b

Spec review commit: b171a272053c07029a64a8d794eb025649866f36

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC4; AC12, AC13, AC14 | "The stage2 session entry point" is `scripts/stage2.py session` (scripts/stage2_session.py). It dispatches an interactive Codex or Pi session into a new macOS Terminal window. It refuses to run outside `<main checkout>/.claude/worktrees/<change>`, needs a change name and a handover, and exits 0 as soon as Terminal accepts the command. Reading A: the launcher calls that verb as it is. Then the launcher never sees the Codex or Pi child end, so AC12 (overlay removed at exit), AC13 (128 plus the child's signal) and AC14 (the session ends) cannot hold for those hosts. Every night session would also need a dedicated change worktree and a handover. Reading B: the session verb gains an unattended foreground mode that runs the CLI without Terminal and waits for it. That is a redesign of stage2_session.py, and the spec does not name it. AC4's refutation ("a direct alternative invocation") also reads differently under each: if the launcher builds the `cli_argv` form itself and runs it, that may or may not count as "direct". | Opus | open | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC5, AC6 | "A runner model call" does not say whether `stage2.py session` counts. Research H-5 lists `stage2_session::cli_argv` among the runner's starts, and the session helper builds its child environment from the runner's `foreign_env`. Reading A: every start through stage2.py carries `HARNESS_UNATTENDED=1`, `session` included. Then a daytime Codex or Pi Terminal session that the maintainer is attending gets every policy ask denied (AC6). Reading B: only the headless runner calls (run_codex, run_reviewer, run_work_model and the like) and sessions started by the night launcher carry the marker. Then `session` needs an input that says whether a run is unattended, and the spec names none. | Opus | open | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC2, AC1, AC18; intro (supersedes night-stall-guard criterion 7) | Today's documented command is the installed copy, `python3 ~/.claude/night.py`. `tools/claude-code/install.sh` ships `night.py` together with `night-settings.json`, and the copy reads that fragment from beside itself. "Either existing launcher" does not say whether this copy counts. Reading A: install.sh stops shipping it. Then the copy already installed in the home directory stays as an independent launch path, and the change may not touch it (Protected areas: personal home settings). That refutes AC1 and AC2 until someone removes it by hand. Reading B: install.sh ships a thin wrapper. From `~/.claude` that wrapper can reach the scripts/ launcher in only two ways. Through the current Git root, which fails in any repository without the kit. Or through a checkout path baked in at install time, which is a fixed home path and is forbidden by AC18. Night-stall-guard criterion 7 (install participation) is superseded, and nothing replaces it. | Opus | open | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC1, AC9, AC17 | The spec does not say how OpenCode models are requested. Reading A: there is an `opencode` host with its own adapter, which today delegates to the Pi adapter, so a later switch to the OpenCode program only swaps that adapter (Q-1: "one adapter per harness"). Then AC17 requires CAN_ASK, parser and registration entries for a host that has no hook protocol of its own. Reading B: there is no `opencode` host, and the caller selects `pi` with an `opencode-go/<model>` id. Then a request for host `opencode` is an unknown host, and AC9 must refuse it. AC3's test ("the selected model reaches Pi") is built differently in each reading. | Opus | open | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC4, AC6, AC10, AC11, AC19 | The spec does not say how Pi is protected at night. For Codex, Q-2 requires a pre-tool guard, a sandbox and a live proof, because the 2026-11-25 decision admits only hosts with a verified hook before each tool call. For Pi, the spec names no guard, no live proof and no host check (AC19 names only Claude Code and Antigravity). It also does not say whether Pi may start unattended without them. Today Pi asks for no approval and has no sandbox. Its session policy extension (scripts/stage2_session_policy.mjs) has its own list of dangerous patterns, and the shared rule list does not render it. The extension reads no HARNESS_UNATTENDED and blocks an ask only when there is no UI. A Terminal session has a UI, so the ask waits for an answer. An implementer would have to decide three things the spec leaves open: whether that extension becomes Pi's rendered guard, whether Pi needs a proof before night use, and whether a Pi without proof is refused. | Opus | open | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC11, AC19; Non-goals bullet 3; Definition of Done bullet 5 | "Enabled for night use", "count as supported" and "cannot start at night" have no stated mechanism. Reading A: the launcher refuses any host whose recorded proof or host check is missing. That needs a machine-readable record for the launcher to read, and the spec names none. It also means that once merged, the launcher refuses Claude Code, today's working night host, until its host check is recorded; the research shows that check as "not yet recorded". Reading B: support is only a state in the documentation, and the launcher starts every known host. Then nothing stops Codex before its proof exists. AC11's refutation ("Codex is enabled without recorded live proof") has no state a test can set, and the DoD sentence "Codex without its guard proof cannot start at night" is not enforced. | Opus | open | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, intro (supersedes only agent-policy-list 10 and 11); AC11, AC19 | Criteria 17 and 18 of plans/changes/agent-policy-list/spec.md stay in force. Criterion 18 requires the host table to list Codex as unsupported, with a follow-up bead for its missing pre-tool hook. Criterion 17 allows a host to be declared supported only after a host check shows that a hook timeout and an abnormal hook exit are both blocked. Reading A: Codex becomes supported once AC11's proof is recorded (the guard blocks one forbidden command). That turns agent-policy-list criterion 18 red, and the proof is weaker than the evidence criterion 17 asks for. Reading B: the Codex row stays "unsupported" while Codex is enabled for night use. Then "supported" and "enabled" are two states with no defined relation. AC19's "host checks" for Claude Code and Antigravity have no stated content either: it is unclear whether they mean the criterion-17 evidence or something else. | Opus | open | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC10 | AC10 says "its sandbox" but names no sandbox mode, network access or writable roots. Codex's modes differ in exactly what a night run needs. Read-only cannot edit. Workspace-write has no network by default, which blocks `git push`, `gh pr` and `tools/bd dolt push`. It also limits writes to the workspace, which blocks the run state under `${XDG_STATE_HOME}/coding-harness/night/`, and commits from a linked worktree, which write into the main checkout's `.git`. Full access is no sandbox at all. Whichever mode the implementer picks decides whether a Codex night run can open a pull request at all, and whether the sandbox protects anything. | Opus | open | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, AC10 refutation | "Codex starts without either protection" can be read literally as "without both". In that reading, a start with the sandbox but no registered guard, or the reverse, does not refute AC10. The other reading is "without one of them", which matches Q-2 ("the guard hook plus the sandbox"). A test written to the literal reading passes when only one protection is active. | Opus | open | — |
| S-10 | MAJOR | SPEC | base | spec.md, AC9 | The spec does not list the flags on "the shared forbidden bypass flag" list. Today only the Claude Code launcher refuses flags (`--settings`, `--permission-mode`, `--dangerously-skip-permissions`); the Antigravity launcher refuses none. For Codex, the flags that would undo AC10 are not named, for example `--dangerously-bypass-approvals-and-sandbox`, `-s`/`--sandbox`, `-a`/`--ask-for-approval`, and `-c`/`--config` overrides of the sandbox, approval or hooks settings. Pi's flags that drop its extension are not named either. "One shared list" also has two readings. In one, every entry applies to every host, which would refuse `--settings` for agy too. In the other, it is one registry with separate entries per host. Without the list's contents, no test can make AC9 fail for Codex or Pi. | Opus | open | — |
| S-11 | MAJOR | SPEC | base | spec.md, AC20, AC12 | Once the agy-night function is replaced, the spec does not say where an Antigravity night run gets its settings. Today (docs/WORKFLOW.md, Night runs, rule 5) agy starts with `HARNESS_UNATTENDED=1` and a hand-maintained run settings file outside the repository, in which every ask is a deny. There are three options. The adapter could render that file from the shared list as a temporary overlay (AC12). The launcher could keep accepting a settings file from the caller, in which case that flag cannot be on the shared bypass list. Or the run could rely on the hook alone. Each option gives a 72-hour Antigravity run a different policy. | Opus | open | — |
| S-12 | [AMBIGUITY] | SPEC | base | spec.md, AC8 | "Cannot express a shared rule" does not say where that is judged. Reading A: at the host's pre-tool guard, which calls the shared `decide` function. Every rule can be expressed there, so AC8 adds nothing beyond the existing CAN_ASK rule that turns asks into denies. Reading B: in the host's native configuration (Codex config and execpolicy prefix rules, Pi's extension list, Antigravity settings). Then a rule the native form cannot express needs a broader native deny, and the spec does not say how broad: the matching prefix, the whole shell tool, or the whole host. If it is the whole shell tool, Codex and Pi cannot work at night. | Opus | open | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC12, AC16 | The spec does not say, host by host, whether the rendered configuration is a committed file or a temporary overlay. `agent-policy-drift` runs `python3 scripts/agent_policy.py check` against committed files (`.claude/settings.json`, `.agents/hooks.json`). Reading A: each new host's configuration (Codex's guard registration in `.codex/hooks.json`, Pi's policy) is committed and rendered, so the gate covers it. Reading B: it is rendered at launch into the temporary overlay of AC12. Then nothing is committed for the gate to compare, and AC16 cannot go red for that host. | Opus | open | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md, AC14 | The spec does not say how the session comes to an end. Reading A: the launcher detects a waiting prompt, for example with an idle or output timeout, and stops the child. That needs a detection rule and a timeout value, and the spec gives neither. Reading B: each adapter starts its host in a mode where a prompt it cannot deny makes the host itself fail or exit (like Claude Code's `dontAsk`), with no detection needed. The refutation "the session remains waiting for approval" has no time limit, so no observed wait can prove it false. As written, AC14 cannot go red. | Opus | open | — |
| S-15 | MAJOR | SPEC | base | spec.md, AC14; Non-goals bullet 2 | AC14 relies on "the external watchdog" to restart an ended session. The repository documents a watchdog only for Antigravity: a 2-hour sidecar under `~/.gemini/config/sidecars/`, which is personal home configuration and a protected area. For Claude Code, docs/WORKFLOW.md says no independent heartbeat exists, and ADR 0026 keeps automatic restart excluded. The 30-minute wake is delivered to the orchestrating session, so it ends with that session. For Claude Code, Codex and Pi, the spec does not say whether this change must supply or require a watchdog, or whether an ended session simply stays down. | Opus | open | — |
| S-16 | [AMBIGUITY] | SPEC | base | spec.md, AC15 | docs/WORKFLOW.md (The 30-minute wake) delivers the wake through the host session's own scheduler wake or a background tool job. ADR 0026 quotes "delivery uses the harness's existing scheduling or background-completion facility". Reading A: "outside the harness" means outside this repository's code, so the documented wake delivered by the host stays. Then the refutation "a host self-wake replaces the external wake" describes the documented mechanism itself. Reading B: it means outside the host agent, so the wake must move to the operating system. That contradicts WORKFLOW and ADR 0026. AC15 also names no input or state that would make a test go red. As written, it repeats the "harness self-wake" non-goal. | Opus | open | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md, AC18 | scripts/kit/manifest.yaml gives `.claude/`, `.codex/`, `.agents/` and `tools/` the role `bestand`, with the D3 question still open. So the hook registrations and the pinned Pi (`tools/pi/`) do not travel with the kit. Reading A: "required components" means only the scripts/ modules. Then in a receiving repository the Codex guard is not registered, so AC10 fails there, and the OpenCode route of AC3 finds no pinned Pi. Reading B: the registrations and the pinned Pi are required. Then this change gives those directories a new role in the manifest and thereby settles the open D3 question, which the spec does not mention. | Opus | open | — |
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, AC18 ("without … home paths") | The Claude Code launcher reads user settings from `$CLAUDE_CONFIG_DIR`, falling back to `~/.claude/settings.json`, and repeats their deny rules in the overlay. Reading A: only fixed absolute paths specific to the maintainer are forbidden, and looking up the home directory remains allowed. Reading B: the launcher must not depend on any home path. Then the user-level deny rules drop out of the night overlay, which makes the profile weaker than today's. | Opus | open | — |
| S-19 | MINOR | SPEC | base | spec.md, AC12, AC13 | "A catchable termination signal" names no set of signals. SIGHUP (a closed Terminal or tmux window), SIGQUIT and SIGPIPE are all candidates besides SIGINT and SIGTERM. The spec also does not say what the launcher does with the child when the launcher itself receives a signal. It could forward the signal and wait, so the overlay is not removed while the child is still running, or it could remove the overlay and exit. Nor does it say which exit code the launcher returns when it, rather than the child, receives the signal; AC13 covers only the child. Today's launcher relies only on a `finally` block, and a default SIGTERM skips it. | Opus | open | — |
| S-20 | [AMBIGUITY] | SPEC | base | spec.md, AC17, AC1 | AC17 ("when a host is registered") ties together three inventories (CAN_ASK, PARSERS, REGISTRATIONS), but not the launcher's own adapter list from AC1. Reading A: the launcher's host list is a fourth inventory under the same test. Then Pi, and an `opencode` adapter if there is one, needs a hook parser and a registration, but Pi's guard is an extension, not a hook protocol. Reading B: the launcher's list stays separate. Then a host can be launched with no CAN_ASK entry, parser or registration, and AC17 does not catch it. | Opus | open | — |
| S-21 | MAJOR | SPEC | base | spec.md, AC22; Definition of Done | The repository has no protected-input check for hooks: no gate, test or rule protects hook files against an edit, and docs/architecture/2026-09-17-gap-analysis.md records protected controls as missing. So AC22 names neither the check nor the gate, and no "unprotected launcher edit" can be constructed to refute it. Q-9 also puts the decisions/gates.yaml edit in a separate decision pull request. AC16 and AC22 depend on that pull request, but the DoD does not say whether this change waits for it. | Opus | open | — |
| S-22 | MINOR | SPEC | base | spec.md, AC19 | "The table states each host limitation" has no reference list of limitations. Examples would be the asks a host cannot express, the AC8 rules it cannot render, the missing self-wake, and the open question of whether the hook sees the environment. Without such a list, no refuting case for "a host limitation is omitted" can be built; the criterion only records an intention. | Opus | open | — |
| S-23 | MINOR | SPEC | base | spec.md, AC21 | "Launcher inputs" are not listed: the command-line arguments, the environment, the settings files, and the per-repository model and route declarations that Q-3 adds for the kit. The refutation covers only input being executed as shell syntax. A receiving repository's route declaration that points the launcher at another executable or path, or a settings file that is a symlink, passes AC21 as written, even though Q-14 treats every launcher input as untrusted. | Opus | open | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1484 files, 7002 commits, 12 rules.
