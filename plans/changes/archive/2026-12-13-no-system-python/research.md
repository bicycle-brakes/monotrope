---
title: "Research — no-system-python"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-nysb
class: bounded
neighbours: [plans/changes/archive/2026-11-26-venv-guard/spec.md, plans/changes/archive/2026-11-06-verify-absolute-python/spec.md, plans/changes/archive/2026-12-07-commit-hook-stamp/spec.md, plans/changes/cloud-env-python-312/spec.md, plans/changes/night-allow-list/spec.md]
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# no system python — Research

## Topic (bead coding-harness-nysb)

> Maintainer, 2026-12-10 (night run 2026-12-09-a): .venv/bin/python may be used to open change folders, and the cause is to be solved durably. Measured 2026-12-10 on main checkout: python3 is 3.9.6, .venv/bin/python is 3.12.15. Texts that prescribe python3 scripts/... (grep on feat/pi-pin-1-8-0 at 6a16fb28d, 16 files): AGENTS.md, docs/WORKFLOW.md, Makefile, .claude/commands/workflow-start.md, tools/claude-code/night-settings.json, tools/claude-code/skills/handover/SKILL.md, prompts 01-explore, 02-spec, 02a-spec-review, 02b-design, 03-plan, 04-implement, 04b-review-loop, 06-review, 07-commit, research-recheck. Seen this night: workflow-start could not be run by the night session; the commit hook prints stamp_staged not measured (datetime.UTC missing under 3.9) on every commit. Related open beads, to be folded in or closed by this one: coding-harness-10mf (night allow-list, python3 is 3.9), coding-harness-trgp (commit hook stamps under the first python3 on PATH), coding-harness-6elz (venv_guard cannot re-exec under Python below 3.10). Not read: which of the 16 files hold a call that actually fails under 3.9 and which only work by venv_guard re-exec. Several of the files are held paths: the exact text goes to the maintainer.

> Bead notes, 2026-12-11. Maintainer (interview, answer "a"): the system-python3 problem is a P1 bug; the goal stated in the question is that hooks and skills call `.venv/bin/python` and fail loudly when it is missing. Evidence of night run 2026-12-10-a: no commit of the run was stamped by the hook (`stamp_staged` "not measured", `datetime.UTC` missing under 3.9); `/workflow-start` failed with "No module named yaml". Scope set by the run plan of night run 2026-12-11-a: this change leaves `scripts/stage2.py` alone while the runner is being split (bead coding-harness-vg9); the runner's own usage and hint texts that say `python3 scripts/stage2.py <verb>` become a follow-up after stage 1 of the split has merged. Open for the explore: which of the 16 named files hold a call that actually fails under Python 3.9, and which only work through the re-exec of `scripts/venv_guard.py`.

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1600 files, 7745 commits, 12 rules.

## Runner exploration — 2026-12-12

Phase-1 research for `no-system-python` is below, ready to append to `plans/changes/no-system-python/research.md`. I'm the explorer here, so I ran no command. The `prepare-explore` and `explore --availability-reported` steps belong to the orchestrating session and have not been run.

## Runner exploration, 2026-12-12 (change `no-system-python`, bead coding-harness-nysb)

I read only files in this worktree. The neighbour and class header is not yet filled in (see "What is unclear").

## What exists today

**The 16 files that prescribe a bare `python3`.** Each of the 16 files named in the topic contains a `python3 scripts/...` or `python3 -m ...` instruction in this worktree: `AGENTS.md`, `docs/WORKFLOW.md`, `Makefile`, `.claude/commands/workflow-start.md`, `tools/claude-code/night-settings.json`, `tools/claude-code/skills/handover/SKILL.md`, and `prompts/` 01-explore, 02-spec, 02a-spec-review, 02b-design, 03-plan, 04-implement, 04b-review-loop, 06-review, 07-commit and research-recheck. The `/workflow-start` command (`.claude/commands/workflow-start.md`) instructs `python3 scripts/new_change.py '<name>' --bead '<id>'`.

**The allow list.** `tools/claude-code/night-settings.json` allows `Bash(python3 scripts/*)` and `Bash(.venv/bin/python *)`. Reading the pattern, the second entry covers `.venv/bin/python` followed by a space, not `.venv/bin/python3 …`. This was read from the pattern and not tested.

**The commit hook.** `.beads/hooks/pre-commit`, in the block between `BEGIN STAMP STAGED v1` and `END STAMP STAGED v1`, runs `python3 "$_stamp_root/scripts/hooks/stamp_staged.py"` when `python3` is on `PATH`, and otherwise prints "skipped". `scripts/hooks/install_stamp_hook.py` writes the same block. This hook is not in the 16 files; the topic names it under coding-harness-trgp.

**The interpreter guard.** `scripts/venv_guard.py` (module docstring; `ensure()`, `_reexec()`, `_usable()`) replaces the process with `<checkout>/.venv/bin/python3` only when all four hold: PyYAML, Jinja2 or pydantic is missing; that interpreter exists and is executable; the process is not already inside it; and `sys.orig_argv` is available (Python 3.10 or later). Otherwise it does nothing. Scripts import it before their third-party imports, including `scripts/stage2.py`, `scripts/harness.py`, `scripts/plans_registry.py`, `scripts/check_frontmatter_current.py` and `scripts/hooks/stamp_staged.py`. `scripts/new_change.py` does not import it directly; it imports `plans_registry`, which does.

**Where the 3.9 failure sits in the code.** `scripts/check_frontmatter_current.py` imports `from datetime import UTC, date, datetime, timedelta`, which needs Python 3.11 or later. `scripts/hooks/stamp_staged.py` loads this module inside a guarded import and sets `currency = None` on failure. It then prints "not measured — the currency gate is not importable". That matches the bead's report of `stamp_staged "not measured"` under 3.9. `scripts/verify_duration.py` also uses `datetime.UTC` (three places). `stamp_staged.py` says in a comment that it must load under an older interpreter.

**The `No module named yaml` case.** `new_change.py` imports `plans_registry`, which imports `venv_guard` before its own PyYAML import. If `.venv` is missing or unusable, the guard does nothing and the yaml import fails. This is the code path as read; the environment of the failed night run was not read.

**The Makefile interpreter rule.** `Makefile` lines 36–52: `PYTHON ?= $(shell command -v python3.12 || command -v python3)`. The `venv` target checks the version, builds `.venv` with `'$(PYTHON)' -m venv .venv`, and installs with `.venv/bin/python3 -m pip install --require-hashes -r requirements-ci.txt`. Other targets call plain `python3` (for example `python3 -m pytest tests/ -q -n auto` in the test target).

**The verify runner.** `docs/WORKFLOW.md` (the toolchain table) says `scripts/verify_all.sh` takes `$PYTHON` if set, otherwise the first of `.venv/bin/python3` and a `python3` on `PATH` that imports PyYAML, and exits 2 when none does. The archived change `plans/changes/archive/2026-11-06-verify-absolute-python/research.md` (status accepted, implementation done) found that a relative `PYTHON=.venv/bin/python3` turned the leerprobe gate red in a foreign run, and that exporting an absolute path was its option 1.

**Tests that pin the current text or code.**
- `tests/test_commit_hook_stamp.py` asserts the hook text `python3 scripts/hooks/stamp_staged.py || exit 1` (asserts near the hook-text tests at about lines 587, 811, 819 and 998) and exercises `install_stamp_hook.py`.
- `tests/test_venv_guard.py` covers the guard, including a scan for third-party imports without an earlier `import venv_guard` (about line 248).
- `tests/test_ci.py` (about line 1350) and `tests/test_stage2.py` (about lines 867 and 23686–23705) copy or check `venv_guard.py` as a shipped file.

**Candidate neighbours found.** `plans/changes/archive/2026-11-26-venv-guard/` (the guard's own change; listed, not read beyond its file names), `plans/changes/archive/2026-11-06-verify-absolute-python/` (read, above), and `plans/changes/cloud-env-python-312/` (an active change on interpreter pins in `tools/cloud-env/`; read, but it does not touch the `python3` text).

## Where it lives

- Prescriptions: the 16 files above, plus `.beads/hooks/pre-commit` and `scripts/hooks/install_stamp_hook.py`.
- Guard and its importers: `scripts/venv_guard.py`, and the `import venv_guard` lines in about 30 `scripts/*.py` files.
- Version-dependent code: `scripts/check_frontmatter_current.py` (`from datetime import UTC`), `scripts/verify_duration.py` (`datetime.UTC`).
- Interpreter selection: `Makefile` (`PYTHON ?=`, `venv` target), `scripts/verify_all.sh` (`$PYTHON`, per `docs/WORKFLOW.md`).
- Tests: `tests/test_commit_hook_stamp.py`, `tests/test_venv_guard.py`, `tests/test_ci.py`, `tests/test_stage2.py`.

## What is unclear

- **Which of the 16 files hold a call that fails under Python 3.9.** Not measured. The guard re-execs only when a dependency is missing, so a 3.9 interpreter that has PyYAML runs the script itself and fails only on constructs that need 3.10 or later. Only `datetime.UTC` was found by reading; the bodies of the scripts were not scanned for other 3.10+ syntax.
- **Whether the system `python3` has PyYAML, and whether `.venv` exists in the night worktrees.** These two facts decide whether the guard re-execs or the call fails. Not measured here; the 3.9.6 and 3.12.15 figures are the orchestrator's measurements, not re-run.
- **Whether `.venv/bin/python` (without the 3) exists after `make venv`.** The Makefile runs `python -m venv`; that the `python` name is created was not verified.
- **The tracker beads** coding-harness-10mf, coding-harness-trgp, coding-harness-6elz, and the split bead coding-harness-vg9 were not read. Their content is only as quoted in the topic.
- **The `research.md` header lacks `class:` and `neighbours:`.** The explore gate needs a declared class and a `neighbours:` list. The header carries neither yet; the candidates above are listed for the orchestrator to decide.
- **Whether `python3` on `PATH` resolves differently inside a worktree.** Not measured.

## Which files a change would have to touch

- The 16 files named in the topic, per the instruction text above.
- `.beads/hooks/pre-commit` and `scripts/hooks/install_stamp_hook.py`, which write the hook block. `tests/test_commit_hook_stamp.py` asserts that text, so its expectations move with it.
- `scripts/check_frontmatter_current.py` (the `datetime.UTC` import) and `scripts/verify_duration.py` (three `datetime.UTC` uses), if the change makes those modules load under 3.9 rather than fail there.
- `Makefile` (`PYTHON ?=` and the `venv` target), if the interpreter rule changes.
- `tools/claude-code/night-settings.json`, if the allow-list entries change.
- The runner's own usage and hint texts that say `python3 scripts/stage2.py` are out of scope, per the bead notes (a follow-up after stage 1 of the split, bead coding-harness-vg9).
