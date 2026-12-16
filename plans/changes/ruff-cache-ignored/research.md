---
title: "Research — ruff-cache-ignored"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-dt11
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# ruff cache ignored — Research

## Topic (bead coding-harness-dt11)

> Measured 2026-12-09 on identity-window-from-anchor-date, twice (jobs 78a98a, afe916): a model ran ruff without the runner's cache setting, .ruff_cache/ appeared untracked in the worktree; the first repair failed with 'left new files outside its scope', the second was refused by the leak check, which matched secret rules inside the cache file. .gitignore names no .ruff_cache and pyproject sets no cache-dir. Mitigation in place: '.ruff_cache/' in the shared .git/info/exclude of this machine (local only). Wanted: .gitignore carries .ruff_cache/ (or ruff's cache-dir points outside the tree), and the scope check and the leak check skip ignored caches.

Stage-2 call, 2026-12-14: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1694 files, 8092 commits, 12 rules.

## Runner exploration — 2026-12-14

Findings for `ruff-cache-ignored`, written as text for the runner to append to `plans/changes/ruff-cache-ignored/research.md`. I did not run the `prepare-explore` or `explore` commands; as the explorer I only have read-only tools, and the runner executes steps 1 to 3.

## What exists today

- **No ignore rule for the cache.** `.gitignore` names `.dolt/`, `.venv/`, `__pycache__/`, `.claude/worktrees/`, `lychee/` and others, but no `.ruff_cache` (`.gitignore`). `ruff.toml` sets no `cache-dir` and nothing else about the cache. The pin is `ruff==0.9.10` (`pyproject.toml`).
- **The runner's own calls turn the cache off.** The cheap checks and the model prompts use `--no-cache` with `--force-exclude`: the constants `RUFF_CHECK` and `RUFF_FORMAT_CHECK` and the `ruff` invocations in `scripts/stage2.py`, and the prompt text that names `ruff check --force-exclude --no-cache` (`scripts/stage2.py`; `docs/WORKFLOW.md`, the cheap-checks step, bead coding-harness-5tyh). The incident reported a model running ruff without that flag.
- **The verify path accepts the cache.** `scripts/verify_run.py` (module docstring, tree comparison) states that ruff and pytest write a `.gitignore` of `*` into `.ruff_cache/` and `.pytest_cache/` themselves, and that the comparison leaves out what git ignores. `tests/test_verify_before_admission.py`, `test_real_tool_caches_keep_the_baseline_stable`, asserts this with real ruff and pytest runs.
- **The gates.** `decisions/gates.yaml` (`ruff-check`, `ruff-format`) and the ruff steps in `.github/workflows/ci.yml` run `python3 -m ruff ... scripts/ tests/` without `--no-cache`. These run in CI on a fresh checkout.
- **The scope guard.** `attempt_new_files` in `scripts/stage2.py` takes the new files of an attempt, then removes those that `git check-ignore --no-index` would ignore under the rules that existed before the attempt (`rules_before`, read in a temporary repository). An ignore file ruff writes during the attempt is therefore not part of that set. Indexed additions always count.
- **The leak check.** `scripts/leakcheck.py` lists the tree with `git ls-files --cached --others --exclude-standard` in the function that prepares the check.
- **The incident record.** `plans/changes/archive/2026-12-13-identity-window-from-anchor-date/findings.md` records the two failures (jobs 78a98a and afe916): the repair scope guard removed `.ruff_cache/.gitignore`, `.ruff_cache/0.9.10/…` and `CACHEDIR.TAG`; the leak check matched inside the cache. `docs/journal/handover/2026-12-09-afternoon-claude-run-2026-12-07-a.md` records bead coding-harness-dt11 and the local workaround: `.ruff_cache/` in the shared `.git/info/exclude`, which is per machine.
- **Earlier notes.** `plans/changes/archive/2026-11-26-verify-cheap-before-admission/seconds-gate-audit.md` classes `ruff-check` and `ruff-format` as writing `.ruff_cache/` inside the checkout, ignored per checkout. The archived `2026-09-30-stage-2-codex-glm` spec and findings name `.ruff_cache/` among the stray caches.

## What is unclear

1. **Why the leak check saw the cache.** From the code, `--exclude-standard` should skip files under a `*` ignore file that ruff writes. The incident record does not say whether the ignore file existed when the check ran. Not settled by reading; a real ruff run in a worktree, followed by the leak-check listing, would settle it.
2. **Whether a root rule is enough for the scope guard.** Reading `attempt_new_files`, a `.ruff_cache/` line in the root `.gitignore` puts the cache into `rules_before`, so the guard would skip it. This is not verified by running.
3. **Which path ran ruff without the flag.** The incident does not say whether it was a model run, a repair or a manual call. The prompt text covers the model-run path.
4. **`.pytest_cache/`.** It has the same self-written ignore file and the same exposure in principle. Whether it goes into this change is the maintainer's call; the topic names only ruff.
5. **The header.** The existing `research.md` has no `class:` and no `neighbours:` header. The class is not stated anywhere in the change, and the swarm refuses without `neighbours:`. Both are the runner's to write; I did not write them.

## Files a change would touch

- `.gitignore`: add `.ruff_cache/`. This is the smallest option and the one the topic asks for first.
- `scripts/stage2.py` (`attempt_new_files`): only if the guard should ignore caches regardless of the root rules.
- `scripts/leakcheck.py`: only if item 1 shows that the leak check sees the cache.
- `tests/test_stage2.py` near the `attempt_new_files` tests (a nested `.gitignore` case already exists there), and `tests/test_leakcheck.py`.
- `plans/changes/ruff-cache-ignored/research.md`: the header, then this text.

## Neighbours known

- `plans/changes/archive/2026-12-13-identity-window-from-anchor-date/findings.md`
- `plans/changes/archive/2026-11-26-verify-cheap-before-admission/seconds-gate-audit.md`
- `plans/changes/archive/2026-11-06-stage2-format/research.md`
- `plans/changes/archive/2026-11-06-stage2-format/spec.md`
- `plans/changes/archive/2026-09-30-stage-2-codex-glm/spec.md`

No living spec under `plans/specs/` mentions ruff or its cache.

## For the orchestrator

Run `python3 scripts/stage2.py prepare-explore ruff-cache-ignored`, show its report to the maintainer unchanged, then `python3 scripts/stage2.py explore ruff-cache-ignored --availability-reported <id>`. Add the `class:` and `neighbours:` headers first, or the run will refuse. This explorer produced only the text above.
