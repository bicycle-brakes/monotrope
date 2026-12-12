---
title: "Plan — commit-hook-test-locale"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-2mou
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, tests]
---

# Plan — commit-hook-test-locale

```text
For you:     Commit-hook tests use a stable locale, even when your session uses another language.
Done when:   The helper and Git abort diagnostic are tested, and the test file passes with conflicting locale settings.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     Production hook behavior and unrelated test failures.
Pre-mortem:  suppose it failed: most likely because an inherited language setting still changes Git's diagnostic.
Starts unless you say stop.
```

## Steps and files

1. `tests/test_commit_hook_stamp.py`: set `LC_ALL=C` in `_env`; add a test with inherited conflicting `LC_ALL`, `LANG` and `LANGUAGE` that checks the helper's environment and a real empty-message Git abort. Preserve the existing tests and environment settings.
2. `plans/changes/commit-hook-test-locale/plan.md`: record phase-4 time and replace the ledger placeholders with the actual test names. `plans/changes/commit-hook-test-locale/findings.md` and `spec.md`: retain settled review rows and the resulting yardstick.

Targeted verification: `env LC_ALL=de_DE.UTF-8 LANG=de_DE.UTF-8 LANGUAGE=de .venv/bin/python -m pytest tests/test_commit_hook_stamp.py -q`

Full verification: `python3 scripts/jobs.py start -- make verify`

Do not change the production hook or installer. This bounded change has no design phase. Exploration ran on 2026-12-12 on the Haiku route, model `claude-haiku-5-5`; its fallback reason was not recorded in `research.md`.

## Criterion ledger

- 1: not yet written tests/test_commit_hook_stamp.py::test_git_environment_forces_c_locale — inherited non-C `LC_ALL` survives in the helper environment.
- 2: not yet written tests/test_commit_hook_stamp.py::test_git_abort_uses_c_locale — the empty-message abort lacks the English diagnostic under conflicting inherited locale settings.
- 3: not a test — run the targeted command above; any failing test in the file refutes it.

## Time used

2026-12-12 00:04:03–00:06:03 UTC, 120 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
