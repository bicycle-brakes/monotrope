---
title: "Plan — commit-hook-test-locale"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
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
For you:     Commit-hook test launches using _env receive a stable default locale even when your session uses another language.
Done when:   A regression test checks the inherited settings and explicit override, and the full verification passes.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     Production hook behavior and unrelated test failures.
Pre-mortem:  suppose it failed: most likely because an inherited language setting still reaches the helper's environment.
Starts unless you say stop.
```

## Steps and files

1. `tests/test_commit_hook_stamp.py`: in `_env`, set `LC_ALL=C` and remove inherited `LANGUAGE` before `env.update(extra)`; leave `LANG` and other `LC_*` settings inherited. Add one test using `monkeypatch` for inherited `LC_ALL=de_DE.UTF-8`, `LANG=de_DE.UTF-8`, `LC_MESSAGES=de_DE.UTF-8`, `LANGUAGE=de`; assert `LC_ALL` is `C`, `LANGUAGE` is absent, and `_env(LC_ALL="de_DE.UTF-8")` retains the explicit value.
2. `plans/changes/commit-hook-test-locale/plan.md`: record phase-4 time and replace the ledger placeholders with the actual test name.

Targeted verification: `.venv/bin/python -m pytest tests/test_commit_hook_stamp.py -q`

Full verification: `python3 scripts/jobs.py start -- make verify`

Do not change the production hook or installer, or launches that omit `_env`: the installer runs in `_install_hook` and the tests at lines 591, 806 and 1013 continue to inherit the session environment. If full verification fails for an unrelated reason, stop and report it. This bounded change has no design phase. Exploration ran on 2026-12-12 on the Haiku route, model `claude-haiku-5-5`; its fallback reason was not recorded in `research.md`.

## Criterion ledger

- 1: tests/test_commit_hook_stamp.py::test_git_environment_forces_c_locale — inherited `LC_ALL` survives.
- 2: tests/test_commit_hook_stamp.py::test_git_environment_forces_c_locale — inherited `LANGUAGE` survives.
- 3: tests/test_commit_hook_stamp.py::test_git_environment_forces_c_locale — the explicit override is lost.
- 4: tests/test_commit_hook_stamp.py::test_git_environment_forces_c_locale — the regression test omits a required assertion or depends on a locale installation.

## Time used

2026-12-12 00:04:03–00:06:03 UTC, 120 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 00:19:17–00:21:06 UTC, 109 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 00:44:24–00:45:18 UTC, 54 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_commit_hook_stamp.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-12 11:19:25–11:20:38 UTC, 72 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
