---
title: "Plan — ruff-cache-ignored"
status: draft
implementation_status: done
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-dt11
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, ruff-cache]
---

# Plan — ruff-cache-ignored

```text
For you: Ruff's untracked cache no longer stops an attempt's scope or leak check.
Done when: Isolated cache regressions pass and make verify is green.
Appetite: 2 hours for phase 4 including repairs; stop at the limit.
Not now: Other caches, cache relocation and changes to the runner or leak-check implementation.
Pre-mortem: suppose it failed: most likely because a machine-local ignore rule masks a missing repository rule.
Starts unless you say stop.
```

## Steps

1. Add `.ruff_cache/` to the root `.gitignore`.
2. In `tests/test_stage2.py`, add isolated regressions using the actual repository root ignore rules in a temporary Git repository with local and global excludes disabled. Run Ruff to create its cache after the scope baseline; check Git ignores its contents even after removing its own ignore file, and check `attempt_new_files` excludes the generated cache including that ignore file. Ensure the tests fail if the root rule is removed.
3. In `tests/test_leakcheck.py`, use the actual root ignore rules in the isolated repository, create a real Ruff cache, remove its own ignore file, plant a denylist match in it and assert a clean verdict; assert a comparable unignored match blocks so the test cannot pass because scanning is disabled.
4. Run `python3 -m pytest tests/test_stage2.py -k ruff_cache tests/test_leakcheck.py -k ruff_cache` and the full verification below. Do not edit `scripts/stage2.py`, `scripts/leakcheck.py`, other cache rules, or Ruff configuration.

The Explore record names route `haiku`, endpoint `claude-code-plan` and model `claude-haiku-5-5`; it does not state a Stage-1 fallback or its reason. This spec, plan and `findings.md` record the change; no design is due for a bounded change.

```sh
python3 scripts/jobs.py start -- make verify
```

Delivery note (review row L1-1): the implementing attempt ran on a checkout whose `.git/info/exclude` already named `.ruff_cache/`, so its `make verify` says nothing about a checkout without that entry; the three criterion tests do not depend on it, because they empty the local and global excludes. On such a checkout an attempt that itself adds the rule can still be refused, as the spec's non-goals say: there the line has to stand before the attempt takes its scope baseline; adding it later in the same attempt, even before ruff first runs, does not help, because the ignore rules are frozen at the baseline. Attempts from a tree that already carries the line are covered.

## Criterion ledger

- 1: tests/test_stage2.py::test_ruff_cache_root_ignore_without_self_ignore — Git lists the cache file without the root rule
- 2: tests/test_stage2.py::test_ruff_cache_excluded_from_attempt_new_files — the scope check includes a newly generated cache file
- 3: tests/test_leakcheck.py::test_ruff_cache_excluded_from_leak_check — a planted cache match blocks the scan

## Time used

2026-12-14 08:58:44–09:00:56 UTC, 132 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-14 09:27:55–09:52:06 UTC, 1451 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `.gitignore` is an input kind the targeted selector does not cover · measured by the runner
