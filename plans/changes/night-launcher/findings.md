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
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC4; AC12, AC13, AC14 | "The stage2 session entry point" is `scripts/stage2.py session` (scripts/stage2_session.py). It dispatches an interactive Codex or Pi session into a new macOS Terminal window. It refuses to run outside `<main checkout>/.claude/worktrees/<change>`, needs a change name and a handover, and exits 0 as soon as Terminal accepts the command. Reading A: the launcher calls that verb as it is. Then the launcher never sees the Codex or Pi child end, so AC12 (overlay removed at exit), AC13 (128 plus the child's signal) and AC14 (the session ends) cannot hold for those hosts. Every night session would also need a dedicated change worktree and a handover. Reading B: the session verb gains an unattended foreground mode that runs the CLI without Terminal and waits for it. That is a redesign of stage2_session.py, and the spec does not name it. AC4's refutation ("a direct alternative invocation") also reads differently under each: if the launcher builds the `cli_argv` form itself and runs it, that may or may not count as "direct". | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC5, AC6 | "A runner model call" does not say whether `stage2.py session` counts. Research H-5 lists `stage2_session::cli_argv` among the runner's starts, and the session helper builds its child environment from the runner's `foreign_env`. Reading A: every start through stage2.py carries `HARNESS_UNATTENDED=1`, `session` included. Then a daytime Codex or Pi Terminal session that the maintainer is attending gets every policy ask denied (AC6). Reading B: only the headless runner calls (run_codex, run_reviewer, run_work_model and the like) and sessions started by the night launcher carry the marker. Then `session` needs an input that says whether a run is unattended, and the spec names none. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC2, AC1, AC18; intro (supersedes night-stall-guard criterion 7) | Today's documented command is the installed copy, `python3 ~/.claude/night.py`. `tools/claude-code/install.sh` ships `night.py` together with `night-settings.json`, and the copy reads that fragment from beside itself. "Either existing launcher" does not say whether this copy counts. Reading A: install.sh stops shipping it. Then the copy already installed in the home directory stays as an independent launch path, and the change may not touch it (Protected areas: personal home settings). That refutes AC1 and AC2 until someone removes it by hand. Reading B: install.sh ships a thin wrapper. From `~/.claude` that wrapper can reach the scripts/ launcher in only two ways. Through the current Git root, which fails in any repository without the kit. Or through a checkout path baked in at install time, which is a fixed home path and is forbidden by AC18. Night-stall-guard criterion 7 (install participation) is superseded, and nothing replaces it. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC1, AC9, AC17 | The spec does not say how OpenCode models are requested. Reading A: there is an `opencode` host with its own adapter, which today delegates to the Pi adapter, so a later switch to the OpenCode program only swaps that adapter (Q-1: "one adapter per harness"). Then AC17 requires CAN_ASK, parser and registration entries for a host that has no hook protocol of its own. Reading B: there is no `opencode` host, and the caller selects `pi` with an `opencode-go/<model>` id. Then a request for host `opencode` is an unknown host, and AC9 must refuse it. AC3's test ("the selected model reaches Pi") is built differently in each reading. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC4, AC6, AC10, AC11, AC19 | The spec does not say how Pi is protected at night. For Codex, Q-2 requires a pre-tool guard, a sandbox and a live proof, because the 2026-11-25 decision admits only hosts with a verified hook before each tool call. For Pi, the spec names no guard, no live proof and no host check (AC19 names only Claude Code and Antigravity). It also does not say whether Pi may start unattended without them. Today Pi asks for no approval and has no sandbox. Its session policy extension (scripts/stage2_session_policy.mjs) has its own list of dangerous patterns, and the shared rule list does not render it. The extension reads no HARNESS_UNATTENDED and blocks an ask only when there is no UI. A Terminal session has a UI, so the ask waits for an answer. An implementer would have to decide three things the spec leaves open: whether that extension becomes Pi's rendered guard, whether Pi needs a proof before night use, and whether a Pi without proof is refused. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC11, AC19; Non-goals bullet 3; Definition of Done bullet 5 | "Enabled for night use", "count as supported" and "cannot start at night" have no stated mechanism. Reading A: the launcher refuses any host whose recorded proof or host check is missing. That needs a machine-readable record for the launcher to read, and the spec names none. It also means that once merged, the launcher refuses Claude Code, today's working night host, until its host check is recorded; the research shows that check as "not yet recorded". Reading B: support is only a state in the documentation, and the launcher starts every known host. Then nothing stops Codex before its proof exists. AC11's refutation ("Codex is enabled without recorded live proof") has no state a test can set, and the DoD sentence "Codex without its guard proof cannot start at night" is not enforced. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, intro (supersedes only agent-policy-list 10 and 11); AC11, AC19 | Criteria 17 and 18 of plans/changes/agent-policy-list/spec.md stay in force. Criterion 18 requires the host table to list Codex as unsupported, with a follow-up bead for its missing pre-tool hook. Criterion 17 allows a host to be declared supported only after a host check shows that a hook timeout and an abnormal hook exit are both blocked. Reading A: Codex becomes supported once AC11's proof is recorded (the guard blocks one forbidden command). That turns agent-policy-list criterion 18 red, and the proof is weaker than the evidence criterion 17 asks for. Reading B: the Codex row stays "unsupported" while Codex is enabled for night use. Then "supported" and "enabled" are two states with no defined relation. AC19's "host checks" for Claude Code and Antigravity have no stated content either: it is unclear whether they mean the criterion-17 evidence or something else. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC10 | AC10 says "its sandbox" but names no sandbox mode, network access or writable roots. Codex's modes differ in exactly what a night run needs. Read-only cannot edit. Workspace-write has no network by default, which blocks `git push`, `gh pr` and `tools/bd dolt push`. It also limits writes to the workspace, which blocks the run state under `${XDG_STATE_HOME}/coding-harness/night/`, and commits from a linked worktree, which write into the main checkout's `.git`. Full access is no sandbox at all. Whichever mode the implementer picks decides whether a Codex night run can open a pull request at all, and whether the sandbox protects anything. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, AC10 refutation | "Codex starts without either protection" can be read literally as "without both". In that reading, a start with the sandbox but no registered guard, or the reverse, does not refute AC10. The other reading is "without one of them", which matches Q-2 ("the guard hook plus the sandbox"). A test written to the literal reading passes when only one protection is active. | Opus | in spec | — |
| S-10 | MAJOR | SPEC | base | spec.md, AC9 | The spec does not list the flags on "the shared forbidden bypass flag" list. Today only the Claude Code launcher refuses flags (`--settings`, `--permission-mode`, `--dangerously-skip-permissions`); the Antigravity launcher refuses none. For Codex, the flags that would undo AC10 are not named, for example `--dangerously-bypass-approvals-and-sandbox`, `-s`/`--sandbox`, `-a`/`--ask-for-approval`, and `-c`/`--config` overrides of the sandbox, approval or hooks settings. Pi's flags that drop its extension are not named either. "One shared list" also has two readings. In one, every entry applies to every host, which would refuse `--settings` for agy too. In the other, it is one registry with separate entries per host. Without the list's contents, no test can make AC9 fail for Codex or Pi. | Opus | in spec | — |
| S-11 | MAJOR | SPEC | base | spec.md, AC20, AC12 | Once the agy-night function is replaced, the spec does not say where an Antigravity night run gets its settings. Today (docs/WORKFLOW.md, Night runs, rule 5) agy starts with `HARNESS_UNATTENDED=1` and a hand-maintained run settings file outside the repository, in which every ask is a deny. There are three options. The adapter could render that file from the shared list as a temporary overlay (AC12). The launcher could keep accepting a settings file from the caller, in which case that flag cannot be on the shared bypass list. Or the run could rely on the hook alone. Each option gives a 72-hour Antigravity run a different policy. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | base | spec.md, AC8 | "Cannot express a shared rule" does not say where that is judged. Reading A: at the host's pre-tool guard, which calls the shared `decide` function. Every rule can be expressed there, so AC8 adds nothing beyond the existing CAN_ASK rule that turns asks into denies. Reading B: in the host's native configuration (Codex config and execpolicy prefix rules, Pi's extension list, Antigravity settings). Then a rule the native form cannot express needs a broader native deny, and the spec does not say how broad: the matching prefix, the whole shell tool, or the whole host. If it is the whole shell tool, Codex and Pi cannot work at night. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC12, AC16 | The spec does not say, host by host, whether the rendered configuration is a committed file or a temporary overlay. `agent-policy-drift` runs `python3 scripts/agent_policy.py check` against committed files (`.claude/settings.json`, `.agents/hooks.json`). Reading A: each new host's configuration (Codex's guard registration in `.codex/hooks.json`, Pi's policy) is committed and rendered, so the gate covers it. Reading B: it is rendered at launch into the temporary overlay of AC12. Then nothing is committed for the gate to compare, and AC16 cannot go red for that host. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md, AC14 | The spec does not say how the session comes to an end. Reading A: the launcher detects a waiting prompt, for example with an idle or output timeout, and stops the child. That needs a detection rule and a timeout value, and the spec gives neither. Reading B: each adapter starts its host in a mode where a prompt it cannot deny makes the host itself fail or exit (like Claude Code's `dontAsk`), with no detection needed. The refutation "the session remains waiting for approval" has no time limit, so no observed wait can prove it false. As written, AC14 cannot go red. | Opus | in spec | — |
| S-15 | MAJOR | SPEC | base | spec.md, AC14; Non-goals bullet 2 | AC14 relies on "the external watchdog" to restart an ended session. The repository documents a watchdog only for Antigravity: a 2-hour sidecar under `~/.gemini/config/sidecars/`, which is personal home configuration and a protected area. For Claude Code, docs/WORKFLOW.md says no independent heartbeat exists, and ADR 0026 keeps automatic restart excluded. The 30-minute wake is delivered to the orchestrating session, so it ends with that session. For Claude Code, Codex and Pi, the spec does not say whether this change must supply or require a watchdog, or whether an ended session simply stays down. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | base | spec.md, AC15 | docs/WORKFLOW.md (The 30-minute wake) delivers the wake through the host session's own scheduler wake or a background tool job. ADR 0026 quotes "delivery uses the harness's existing scheduling or background-completion facility". Reading A: "outside the harness" means outside this repository's code, so the documented wake delivered by the host stays. Then the refutation "a host self-wake replaces the external wake" describes the documented mechanism itself. Reading B: it means outside the host agent, so the wake must move to the operating system. That contradicts WORKFLOW and ADR 0026. AC15 also names no input or state that would make a test go red. As written, it repeats the "harness self-wake" non-goal. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md, AC18 | scripts/kit/manifest.yaml gives `.claude/`, `.codex/`, `.agents/` and `tools/` the role `bestand`, with the D3 question still open. So the hook registrations and the pinned Pi (`tools/pi/`) do not travel with the kit. Reading A: "required components" means only the scripts/ modules. Then in a receiving repository the Codex guard is not registered, so AC10 fails there, and the OpenCode route of AC3 finds no pinned Pi. Reading B: the registrations and the pinned Pi are required. Then this change gives those directories a new role in the manifest and thereby settles the open D3 question, which the spec does not mention. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, AC18 ("without … home paths") | The Claude Code launcher reads user settings from `$CLAUDE_CONFIG_DIR`, falling back to `~/.claude/settings.json`, and repeats their deny rules in the overlay. Reading A: only fixed absolute paths specific to the maintainer are forbidden, and looking up the home directory remains allowed. Reading B: the launcher must not depend on any home path. Then the user-level deny rules drop out of the night overlay, which makes the profile weaker than today's. | Opus | in spec | — |
| S-19 | MINOR | SPEC | base | spec.md, AC12, AC13 | "A catchable termination signal" names no set of signals. SIGHUP (a closed Terminal or tmux window), SIGQUIT and SIGPIPE are all candidates besides SIGINT and SIGTERM. The spec also does not say what the launcher does with the child when the launcher itself receives a signal. It could forward the signal and wait, so the overlay is not removed while the child is still running, or it could remove the overlay and exit. Nor does it say which exit code the launcher returns when it, rather than the child, receives the signal; AC13 covers only the child. Today's launcher relies only on a `finally` block, and a default SIGTERM skips it. | Opus | in spec | — |
| S-20 | [AMBIGUITY] | SPEC | base | spec.md, AC17, AC1 | AC17 ("when a host is registered") ties together three inventories (CAN_ASK, PARSERS, REGISTRATIONS), but not the launcher's own adapter list from AC1. Reading A: the launcher's host list is a fourth inventory under the same test. Then Pi, and an `opencode` adapter if there is one, needs a hook parser and a registration, but Pi's guard is an extension, not a hook protocol. Reading B: the launcher's list stays separate. Then a host can be launched with no CAN_ASK entry, parser or registration, and AC17 does not catch it. | Opus | in spec | — |
| S-21 | MAJOR | SPEC | base | spec.md, AC22; Definition of Done | The repository has no protected-input check for hooks: no gate, test or rule protects hook files against an edit, and docs/architecture/2026-09-17-gap-analysis.md records protected controls as missing. So AC22 names neither the check nor the gate, and no "unprotected launcher edit" can be constructed to refute it. Q-9 also puts the decisions/gates.yaml edit in a separate decision pull request. AC16 and AC22 depend on that pull request, but the DoD does not say whether this change waits for it. | Opus | rejected — the independent protected-input gate is deferred by S-29 | — |
| S-22 | MINOR | SPEC | base | spec.md, AC19 | "The table states each host limitation" has no reference list of limitations. Examples would be the asks a host cannot express, the AC8 rules it cannot render, the missing self-wake, and the open question of whether the hook sees the environment. Without such a list, no refuting case for "a host limitation is omitted" can be built; the criterion only records an intention. | Opus | in spec | — |
| S-23 | MINOR | SPEC | base | spec.md, AC21 | "Launcher inputs" are not listed: the command-line arguments, the environment, the settings files, and the per-repository model and route declarations that Q-3 adds for the kit. The refutation covers only input being executed as shell syntax. A receiving repository's route declaration that points the launcher at another executable or path, or a settings file that is a symlink, passes AC21 as written, even though Q-14 treats every launcher input as untrusted. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1484 files, 7002 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1484 files, 7006 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:590517eb85edd766a2c5fb08e52fbbae081931692084bf9652ed11bb26b7f56b

Spec review commit: afaca984195a3d2a3e5a16069f5f45688db718c9

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-31 | BLOCKER | SPEC | base | spec.md AC1, AC3, AC4, AC10, AC11; decisions.md Q-15 | Q-15 (2026-12-08) decides that the launcher reads a machine-readable host admission file, refuses every host without a recorded proof, and ships with Codex and Pi disabled. No criterion in the spec names that file or that refusal. AC11 covers Codex only and names no mechanism. AC1, AC3, AC4 and AC10 describe Codex, Pi and OpenCode starts as if they go ahead. So a launcher that never reads an admission file passes every criterion as written. The builder must then decide: the fields of an entry (the host, the level from Q-16, a reference to the proof); whether `opencode` has its own entry or follows Pi's (S-4 makes it a host of its own that runs Pi); what the launcher does when the file is missing or malformed; and the exit status of a refusal. | Opus | in spec | — |
| S-32 | [AMBIGUITY] | SPEC | base | spec.md AC2, AC19; Definition of Done bullet 5; decisions.md Q-15, S-27 | The spec does not say which admission entries this pull request itself writes. Q-15 says only the maintainer changes the file, while the Definition of Done has the pull request record the Claude Code and Antigravity host checks. Reading A: the pull request ships Claude Code and Antigravity as admitted, based on those checks. Then the implementing agent is the first to write a file declared maintainer-only. Reading B: the pull request ships every host disabled, and the maintainer admits hosts after the merge. Then from the merge on, the delegating wrappers of AC2 refuse Claude Code and Antigravity, and the night runs that work today stop until the maintainer edits the file. A second point is open as well. docs/WORKFLOW.md already records an Antigravity host check (agy 1.5.17, 2026-11-25). It was taken on the old launch path, with the hand-maintained settings file that S-27 removes. The spec does not say whether that check counts or must be repeated through the new launcher and its rendered overlay. | Opus | in spec | — |
| S-33 | BLOCKER | SPEC | base | spec.md AC8, AC10, AC21; decisions.md Q-16, S-23, S-24, S-25 | Q-16 decides on one night profile for every host. It sets where a run may write, turns the network on, lists the forbidden switches, makes the sandbox mandatory where a host has one, and states each host's level in the admission file. A receiving repository keeps its own copy of the profile. No criterion names the profile, so an adapter that ignores it fails nothing. Three things are left for the builder to invent. First, whether Antigravity has a sandbox: Q-16 records it as "not read", and if it has one, the 72-hour Antigravity run must start sandboxed. Second, how a guard-only host (Claude Code per S-24, and Pi) holds the writable places and the network setting: through overlay permission rules, through the guard, or not at all. Third, whether the launcher refuses a project profile that is looser than the kit's. Q-16 says a project "may be stricter", and S-23 counts per-repository declarations as untrusted. Without a floor, a profile with writable root `/` or a shortened forbidden-switch list is accepted. | Opus | in spec | — |
| S-34 | [AMBIGUITY] | SPEC | base | spec.md AC4, AC10; decisions.md Q-16, S-1, S-25 | Q-16's profile makes "the change's worktree" writable. But S-1 says an unattended start takes no change name, and a night run serves several lanes, each in its own worktree (docs/WORKFLOW.md, The 30-minute wake). Reading A: the writable root is the caller's working directory. A run started from the main checkout can then write the main checkout and every lane under `.claude/worktrees/`, and the Codex sandbox bounds nothing inside the repository. Reading B: the launcher takes a change name and limits writes to that one worktree. Then one night session can serve only one lane, which reverses S-1. Codex's two extra writable roots (S-25) also need inputs the launcher lacks: the shared git directory has to be resolved, and no launcher argument names the run state directory `<run-id>`. | Opus | in spec | — |
| S-35 | [AMBIGUITY] | SPEC | base | spec.md AC4, AC14; decisions.md Q-12, S-1, S-14, S-25; scripts/stage2_session.py:467 | AC4 and S-1 tie Codex and Pi to the `cli_argv` forms. That function declares "the one interactive form per transport: no headless verb, no fallback, no extra writable directory". Its Codex form passes `--sandbox workspace-write --ask-for-approval on-request`, and its Pi form is interactive with no print mode. S-14 requires a non-interactive mode in which a prompt the host cannot deny ends the call. S-25 requires network access and two extra writable roots. Reading A: the launcher uses the declared forms unchanged. Codex then raises on-request approvals that wait, which turns AC14 red, and it can neither push nor write the git directory or the run state. Reading B: `cli_argv` gains a night form. That breaks the function's one-form contract, and AC4's refutation ("a direct alternative invocation") no longer has a fixed form to compare against. | Opus | in spec | — |
| S-36 | [AMBIGUITY] | SPEC | base | spec.md AC12, AC13, AC14; decisions.md S-14; docs/WORKFLOW.md The night profile, The 30-minute wake; tools/antigravity/night.py | For Claude Code and Antigravity, S-14's "non-interactive mode in which a prompt it cannot deny ends the call" has two readings. Reading A: a print or exec mode, such as `claude -p` for Claude Code. The session then ends when its turn ends. The 30-minute wake that docs/WORKFLOW.md delivers into the orchestrating session can no longer return control, and the night loop turns into a series of watchdog restarts. Reading B: today's interactive start (`--permission-mode dontAsk` for Claude Code). Then the authentication and external policy dialogs that WORKFLOW lists as not covered still wait for a person, and AC14 is red for these hosts. Separately, tools/antigravity/night.py records as unknown whether `agy` hands its work to a process that is already running. If it does, the launcher never sees the session end, and AC12, AC13 and AC14 cannot hold for Antigravity. | Opus | in spec | — |
| S-37 | BLOCKER | SPEC | base | spec.md AC14, Non-goals bullet 2, Protected areas; decisions.md Q-17, S-26 | Q-17 decides on one host-neutral watchdog in the repository, started by the operating system's scheduler, that restarts an ended or stalled session through the launcher. The spec has no criterion for it, and AC14 refers to "the external watchdog" as if it already existed. Left to the builder: (1) whether this change builds the watchdog; (2) which signs of life it reads, and with what check period and stall threshold; (3) how it learns which host, model and arguments to restart, given that the launcher takes no change name (S-1); (4) what it does after a refused start (admission, AC9) or repeated launch failures, where restarting every period would loop; (5) how its scheduler entry is installed without touching personal home settings (Protected areas) or personal shell configuration (Non-goals); (6) whether it replaces or runs beside the 2-hour Antigravity sidecar under `~/.gemini/config/sidecars/`. If both run, two restarters can start two sessions on one run. | Opus | in spec | — |
| S-38 | [AMBIGUITY] | SPEC | base | spec.md AC15, Non-goals bullet 2; decisions.md Q-11, Q-17, S-16 | "Outside the harness" and "harness self-wake" can be read two ways. Reading A: the harness is this repository. Then Q-17's watchdog, a repository program that restarts sessions on a schedule, is exactly the harness-side mechanism that the non-goal and AC15 exclude. Reading B: the harness is the host agent. Then the documented wake is itself a host self-wake: it is a host scheduler wake, or a background job whose completion the host delivers, and S-16 keeps it unchanged. AC15's refutation would then describe today's mechanism. Under neither reading does AC15 name an input or state that a test could set to make it go red. | Opus | in spec | — |
| S-39 | MAJOR | SPEC | base | spec.md AC6, AC8, AC16, AC17; decisions.md Q-15, Q-16, S-4, S-20; scripts/stage2_session_policy.mjs | The launcher is built for Pi, and for OpenCode through Pi (Q-15, S-4). Q-16 requires a host without a sandbox to have "its proven guard", but the spec does not say what Pi's guard is. Pi's only guard today is scripts/stage2_session_policy.mjs. It keeps its own DANGEROUS list, which the shared rule list does not render. It reads no HARNESS_UNATTENDED and asks whenever a UI exists. Its file tools refuse every path outside the worktree, including the git directory and the run state directory that Q-16 makes writable. S-20 requires Pi and `opencode` to carry a CAN_ASK entry, a parser and a registration. But REGISTRATIONS in scripts/agent_policy.py holds PreToolUse hook groups written into host settings files, and Pi has no hook protocol. The builder must decide whether this change routes the extension through the shared check, what Pi's parser and registration are, and how AC6, AC8 and AC16 are tested for Pi. | Opus | in spec | — |
| S-40 | MAJOR | SPEC | base | spec.md AC11, AC19; Definition of Done bullet 5; decisions.md Q-2, Q-15; plans/changes/agent-policy-list/spec.md criterion 17 | AC11 cannot go red. Under Q-15 the admission file is both the switch and the record, and it is written by hand; nothing ties an entry to evidence of a run. The spec does not say what a recorded proof contains (the forbidden command, the host version, the sandbox mode, the unattended marker, the commit or log) or where it is kept. So no check can tell an entry backed by a proof from one without. The bar also differs between hosts. AC11 asks Codex for one blocked command. Agent-policy-list criterion 17, which stays in force, asks for a blocked hook timeout and a blocked abnormal hook exit before a host counts as supported. The spec also leaves open whether an entry is bound to a host version, although the existing proofs are tied to specific versions (agy 1.5.17, codex-cli 0.171.0). | Opus | in spec | — |
| S-41 | MAJOR | SPEC | base | spec.md AC22; decisions.md Q-9, S-29 | AC22 cannot go red. The repository has no protected-input check for hooks, so "the protected-input checks required for hooks" and "the gate" name nothing, and no unprotected edit can be built to refute the criterion. S-29 also removes this criterion from the change ("this change builds no part of it"), but the spec still lists it. A builder following the spec would build what S-29 excludes. | Opus | rejected — the independent protected-input gate is deferred by S-29 | — |
| S-42 | MAJOR | SPEC | base | spec.md AC21; decisions.md Q-15, Q-16, Q-17, S-29 | Neither the spec nor the decisions say whether a night session may edit the admission file, the night profile, the forbidden-switch list or the launcher. They also do not say which copy the launcher reads: the main checkout's, or the one in the caller's worktree. Q-15 says "only the maintainer changes it", and Q-17 says the watchdog "never loosens" the rules. But S-29 moved file protection out of this change, and no criterion requires the shared rule list to deny such edits. The watchdog restarts sessions through the launcher, which reads those files again. So a session that edits them can admit an unproven host or widen its own writable places for its next start. | Opus | in spec | — |
| S-43 | [AMBIGUITY] | SPEC | base | spec.md AC18, front matter neighbours; decisions.md Q-15, Q-16, S-28, S-30; scripts/kit/manifest.yaml | Q-15, Q-16 and S-28 put the admission file and the night profile under `monotrope/config/`. They also rely on kit-into-instance Q-18 and Q-20 (host folders shipped as templates, Pi travels with the kit). This repository has no `monotrope/` directory. scripts/kit/manifest.yaml still gives `.claude/`, `.agents/`, `.codex/` and `tools/` the role `bestand`, and the kit change is not among the spec's neighbours. Reading A: this change waits for the kit change, which S-30 says merges first, and builds on its layout. Then the spec has a prerequisite it does not name. Reading B: this change creates `monotrope/config/` and changes the manifest roles itself, which settles the open D3 question along the way. AC18's "required components" differ between the two readings. | Opus | in spec | — |
| S-44 | MINOR | SPEC | base | spec.md front matter adr_files; Definition of Done bullet 2; decisions.md S-30 | The spec names `docs/adr/0027-one-night-launcher.md`, but S-30 gives this change number 0029, because the model registry has claimed 0027. A Definition of Done check against the spec's adr_files passes only with the colliding number. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1484 files, 7043 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0028-one-night-launcher.md` +48 -0
> - `plans/changes/night-launcher/design.md` +9 -5
> - `plans/changes/night-launcher/findings.md` +24 -24
> - `plans/changes/night-launcher/plan.md` +41 -32
> - `plans/changes/night-launcher/spec.md` +77 -27
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-night-launcher.md`, `docs/adr/0028-one-night-launcher.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1485 files, 7043 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-night-launcher.md`, `docs/adr/0028-one-night-launcher.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 3 · route glm · endpoint glm-coding-plan · model glm-5.4 · reason two Codex draft attempts failed · leak check clean over 1485 files, 7043 commits, 12 rules.

> Attempt 3 (glm) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0029-one-night-launcher.md` +74 -0
> - `plans/changes/night-launcher/design.md` +84 -19
> - `plans/changes/night-launcher/findings.md` +13 -13
> - `plans/changes/night-launcher/plan.md` +164 -47
> - `plans/changes/night-launcher/spec.md` +244 -134
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-one-night-launcher.md`, `docs/adr/0028-one-night-launcher.md`, `docs/adr/0029-one-night-launcher.md`
> ```

Hand acceptance, 2026-12-08 (orchestrator): the three draft attempts after Q-18 to Q-24 were rejected by the runner for one reason only — more than one new ADR file. The branch carried the earlier draft as `docs/adr/0027-one-night-launcher.md`; the attempts wrote the record under a new number (0028, then 0029) because 0027 and 0028 are claimed by other open changes (model registry, kit boundary), and left the old files in place, as the plan's first step says to remove them. The orchestrator removed 0027 and 0028 and keeps the third attempt's text (GLM 5.4) with `docs/adr/0029-one-night-launcher.md`. The document gates ran by hand; spec-review round 3 reads the result.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1484 files, 7055 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:2b46ed94705820440ffacabfcc3dc308eae2936516c04470aa71e8d2c93407a9

Spec review commit: f67f472ddc51c691d60c21336bd3d13ec03d1975

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-45 | [AMBIGUITY] | SPEC | base | spec.md AC30, AC56, AC46, AC47 with AC5; S-42; scripts/agent_policy_hooks.py:86-92 | AC30 leaves two things open: which copies of the protected files it covers, and which runs count as unattended for it. AC5 gives the marker to every headless model call of the runner, and these include the phase-4 implementation and repair calls that write in a lane worktree. The hook loads the rule list from the copy beside itself, in the worktree the host runs in. Reading A: the rule matches the repository-relative paths in every checkout and applies to every process that carries the marker. Once the rule is in a worktree, no runner attempt and no night lane can edit `scripts/agent_policy.py`, the launcher, `scripts/night_hosts/`, the hook adapters, the watchdog or `monotrope/config/`. That includes this change's own repair rounds, and every later change to these files has to be built in an attended session. Reading B: the rule covers only the main checkout's copies, which AC26 already makes read-only at night. A lane's copies then stay writable. One of them is the lane's copy of the launcher, which holds AC46's hand-off to the main checkout; another is the lane's copy of the rule list, which the lane's own hook loads. A session can then rewrite exactly what AC46 and AC30 are meant to protect. | Opus | in spec | — |
| S-46 | [AMBIGUITY] | SPEC | base | spec.md AC55, AC40, AC31, AC14, AC51; S-36; scripts/jobs.py:547-555 | AC55 runs a session that the watchdog restarts "in the job's tmux window", and AC14 makes Claude Code and Antigravity interactive. The job launcher, however, starts its command with stdin from /dev/null and stdout going into the job log. The tmux window holds the job wrapper; the command gets no terminal. Reading A: the watchdog starts the launcher as a job, as the job launcher stands today. A restarted Claude Code or Antigravity session then has no terminal to run interactively in. AC31 fails for both admitted hosts, and three such starts end the run under AC51. Reading B: the job launcher gains a mode that hands the command the window's terminal. That changes `scripts/jobs.py`, both how it logs and how it contains a job, and the spec names neither change. A third option, a non-interactive restart form, contradicts AC14 and S-36. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-47 | MAJOR | SPEC | base | spec.md AC31, AC40, AC42, AC54, AC55; S-37; docs/WORKFLOW.md "The 30-minute wake" | The spec does not say how a supervision comes into being or how it is tied to a session. Arming refuses with the marker set (AC54), so the session cannot arm itself. Yet the session itself chooses the run id and creates the run directory that holds `lane-watch.log` and `watch.json`, and it does so only after it has started (WORKFLOW, The 30-minute wake). Four things are left open: who arms the supervision, and when; whether the launcher or the arming command records the host, model, prompt and working directory that AC31 replays; how the watchdog identifies the session process it judges alive (AC40, AC42); and when "its start" begins the two-hour count. The first session runs "where the launcher was called" (AC55), so it is not a job. Under AC40 the watchdog can then only report a stall of that session and leave it running, which is the case of run 2026-12-07-a that the Problem section names. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-48 | MAJOR | SPEC | base | spec.md AC21, AC23, AC31, AC45, AC51; S-23; scripts/jobs.py:16, 479 | The spec does not say how the launcher turns a registered program name into an executable. S-23 says only "the adapter resolves itself", and AC45 forbids a fixed home path. The watchdog runs from launchd, and the job launcher passes the caller's whole environment to the job. A restart therefore sees the scheduler's minimal PATH, which normally lacks the directories where `claude`, `agy` and `codex` are installed. Every restart then ends with 127, and AC51 stops the run after three. The spec also does not say whether PATH is on the launcher's allow-list. If it is, a changed PATH swaps the executable, and AC21's refutation does not catch that. If it is not, the launcher has no way to find a host installed for one user. AC23's version read also has to reach the same binary that is then started. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-49 | [AMBIGUITY] | SPEC | base | spec.md AC22, AC25, AC36, AC46, Definition of Done bullet 5; S-32, S-40 | AC25 and AC36 name no actor. Reading A: the launcher checks both at every start, as part of "malformed" in AC22. The provisional, uncommitted entry of S-32 has no check record yet, so its start is refused. No host check can then be taken through the launcher, although the Definition of Done requires exactly that. Reading B: only a test or a gate checks the committed file. The launcher then starts any enabled entry whose version matches, whatever its proof reference holds, and AC36 adds nothing to the refusals of AC22. A related question comes from AC46. It reads "that checkout's admission file", but does not say whether that is the working-tree file or the committed one, and only the working-tree file can see S-32's uncommitted entry. | Opus | in spec | — |
| S-50 | [AMBIGUITY] | SPEC | base | spec.md AC26, AC35, AC27; S-33; decisions.md Q-16 | S-33 and Q-16 let a project's profile be stricter, and Q-16 names "network off" and fewer hosts as examples. Any start with the network off refutes AC35, and a refused write into one of the three places refutes AC26. Reading A: the three places and the network setting are fixed for every repository, so a stricter profile is refused or ignored, against S-33. Reading B: a stricter profile applies. AC26 and AC35 then go red in such a repository, and a test cannot tell whether they bind the shipped profile or every profile. | Opus | in spec | — |
| S-51 | [AMBIGUITY] | SPEC | base | spec.md AC26, AC10, AC46, AC52, AC55; decisions.md Q-20 | AC26's "nothing else" has no stated limits. Codex's `workspace-write` mode makes its working directory writable, and by default the temporary directories too. AC55 starts the host "where the launcher was called", which is the main checkout unless the call comes from a lane (AC46). Reading A: "nothing else" is literal. The Codex adapter must then move the working directory off the main checkout, against AC55, and exclude the temporary directories. The guard on Claude Code and Antigravity must also deny named writes into /tmp and $TMPDIR. Tests and `make verify` write there, so they then fail in a night session. Reading B: the temporary directories and the host's working directory are tacitly writable. A Codex session started from the main checkout can then write the main checkout, against Q-20, and no test can tell which unnamed places are allowed. | Opus | in spec | — |
| S-52 | [AMBIGUITY] | SPEC | base | spec.md AC26, AC40, AC56; S-36, S-42; decisions.md Q-20; scripts/jobs.py:220-223 | "The run state directory" has two readings. Reading A: Q-20's `~/.local/state/coding-harness/` as a whole. An unattended session may then write the job records under `jobs/`. The watchdog reads those records to tell that a session has "ended" (S-36), and the job stop of AC40 acts on them. The session may also write other runs' directories. S-42 protects none of these, although its reason, that a session must not write its own supervision record, applies to them just the same. Reading B: the run's own `night/<run-id>/`. The runner verbs that a night session starts through `scripts/jobs.py`, as WORKFLOW requires, then cannot write their job records under Codex's sandbox. | Opus | in spec | — |
| S-53 | MAJOR | SPEC | base | spec.md AC12, AC26, AC30, AC34; S-42; Protected areas (run state) | The Protected areas put "the settings of one start" into the run state. AC26 makes the run state writable, and S-42 does not list the rendered settings among the protected inputs. Nothing says whether an unattended session may rewrite the overlay it was started under. A host that re-reads its settings file while it runs would take such a rewrite at once. Whether Claude Code and Antigravity do so is recorded neither in the spec nor in the host table. The spec also does not say whether the overlay must lie in a place the session cannot write. | Opus | in spec | — |
| S-54 | MAJOR | SPEC | base | spec.md AC26, AC30, AC56, AC16; Protected areas (held `.claude/`, `.agents/`); scripts/agent_policy_hooks.py:101-133; .claude/settings.json; .agents/hooks.json; docs/WORKFLOW.md:953 | AC26, AC30 and AC56 require the guard on Claude Code and Antigravity to deny a write through a file tool by its target path. Today both registrations match only the shell tool and the merge tools, and the parsers pass a file tool on by name, without its path. The agent-policy-list spec says outright that file-writing tools are outside these hooks. The spec does not say where the widened registration lives. If it goes into the committed `.claude/settings.json` and `.agents/hooks.json`, those are held paths the attempt may not edit, and the drift gate of AC16 compares them, so `make verify` stays red until the orchestrator edits them. If it goes into the overlay of each start, the runner calls that carry the marker under AC5 are not covered. Antigravity's file-writing tool names and payload fields are recorded nowhere, because its recorded host check covers `run_command` only. Phase 4 has no stated source for them. | Opus | in spec | — |
| S-55 | [AMBIGUITY] | SPEC | base | spec.md AC51, AC31, AC32; S-37; [DETAIL] exit codes | "A failed start" has no definition. Reading A: the launcher exits with a code other than 0 and 2. Three sessions that each worked for hours and then ended with exit 1 then stop the run. A session that ends at once with 0, for example because it is usage-limited, is restarted at every check until the stated end. Reading B: a start that ends before its first sign of life, or within a set time. A quick exit with 0 then counts, and a long session's crash does not. The two readings guard against different loops, and AC51's refutation can only be built once one of them is chosen. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-56 | MAJOR | SPEC | base | spec.md AC54, AC43, AC7; S-37 | Only the marker refuses arming, moving an end (AC54) and writing the scheduler entry (AC43). The watchdog's commands read the marker from the environment of the command, and the session sets that environment for its own shell commands. A command such as `env -u HARNESS_UNATTENDED python3 scripts/night_watchdog.py arm …` arms or extends a supervision from inside a night session. The same works with the prefix `HARNESS_UNATTENDED=0`, which AC7 makes attended. The spec does not say whether the rule list denies a shell command that unsets or overrides the marker. As written, this case never meets AC54's refutation ("with the marker set"), so the criterion holds only for a session that does not try. S-37's rule that a session "may end its supervision and never extend it" is left unenforced. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-57 | MAJOR | SPEC | base | spec.md AC4, AC15, AC31, AC40; S-36; [DETAIL] Decision Q-12 | Codex and Pi start at night in a non-interactive form (AC4), and such a call ends when its turn ends. S-36 gives the reason Claude Code stays interactive: "a print-mode session cannot receive the wake". That reason applies to Codex and Pi as well. The spec does not say how a Codex or Pi night run goes on after its first call. If the watchdog's restart at its next check is meant to serve as the wake, AC31 replays the original prompt about every 30 minutes, and AC40's two-hour stall measure never comes into play. AC15 cannot go red for these hosts either: its refutation checks only scheduling switches and the documentation's wording, not whether the wake reaches a Codex or Pi session. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-58 | [AMBIGUITY] | SPEC | base | spec.md AC27, AC25, AC28, AC52; S-33; decisions.md Q-16 | The spec does not settle which file holds a host's protection level. AC25, AC52 and Q-16 put it in the admission entry. AC27 refuses a night profile with "a lower protection level for a host", so the profile carries a level too. Reading A: only the admission entry holds a level. AC27's "lower level" case then cannot be built. Reading B: both files hold one. The spec then does not say which one a start uses, or what happens when the two differ. AC28 names no actor either. It does not say whether the launcher refuses a sandbox host admitted at guard only with no open test, or whether only a test checks the file. If the launcher does not refuse it, a Codex entry at guard only starts without its sandbox, against S-33. | Opus | in spec | — |
| S-59 | MINOR | SPEC | base | spec.md AC12, AC33, AC40; scripts/job_containment.py:38, 286-312 | The job stop that AC40 prescribes sends SIGTERM to the whole job, waits 5 seconds, then sends SIGKILL to every member that is still alive, the launcher included. If a stalled host does not end within those 5 seconds, the launcher is killed. It then cannot remove its rendered settings (AC12, "interrupted") or exit with 128 plus the signal (AC33). The spec does not say who removes the leftover settings in that case. | Opus | rejected — moved to watchdog change (Q-25) | — |
| S-60 | MINOR | SPEC | base | spec.md AC13, AC33 | AC13 and AC33 conflict when the launcher receives a signal, forwards it, and the child then ends normally with a code of its own, for example 0. AC13 then requires the child's code, and AC33 requires 128 plus the signal number. A test of one turns the other red. | Opus | in spec | — |
| S-61 | MINOR | SPEC | base | spec.md AC16, AC18, AC29, AC50; S-17, S-39 | S-39 renders Pi's guard into "the extension's data block". S-17 keeps "the runner with its session module and its policy extension" at home, while AC18 ships Pi's guard renderer with the kit. The spec does not say whether Pi's night guard is the runner's `scripts/stage2_session_policy.mjs` or a file of the Pi adapter. If it is the runner's file, the renderer has no target in a receiving repository, and the drift gate, which AC16 extends to Pi's guard, checks a file that is not there. If it is a file of the Pi adapter, the attended session of AC50 and the night session load different extensions, and AC29 does not say which one it binds. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1484 files, 7062 commits, 12 rules.
