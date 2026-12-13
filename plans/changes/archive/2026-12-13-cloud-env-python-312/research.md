---
title: "Research — cloud-env-python-312"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-uxx
class: bounded
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-07", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# cloud env python 312 — Research

## Topic (bead coding-harness-uxx)

> Class: bounded (proposed 2026-10-27). Small installer update to Python 3.12 in an existing script, to be done after a dependency merges.
>
> tools/cloud-env/ installs lakeswitch-ai's interpreter (>=3.11,<3.12). It goes stale when lakeswitch-ai-6sj (enforce Python 3.12, P0) lands. Found during the replanning of change ci-minutes (coding-harness-cac), 2026-10-13; left out of that change on purpose. Do after lakeswitch-ai-6sj merges.

Stage-2 call, 2026-12-07: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1463 files, 6931 commits, 12 rules.

## Runner exploration — 2026-12-07

Research for `cloud-env-python-312` (class `bounded`), ready to append to `research.md`. I read only files inside this worktree and ran no commands, since the explorer role has read-only tools.

## What exists today

**The interpreter pins in the cloud setup script.** `tools/cloud-env/setup.sh` is the script pasted into the Claude Code cloud environment's Setup script field. It has three Python-version touchpoints:
- Lines 13–14: a comment and `uv python install 3.11 3.12`. The comment says lakeswitch-ai requires `>=3.11,<3.12` and coding-harness requires `>=3.12`.
- Line 41: `uv venv --allow-existing --python 3.11 "$R/.venv"` for the lakeswitch-ai checkout at `/home/user/lakeswitch-ai`.
- Line 48: `uv venv --allow-existing --python 3.12 "$R/.venv"` for the coding-harness checkout at `/home/user/coding-harness`. This line already uses 3.12.

**The cloud README.** `tools/cloud-env/README.md` repeats the same pins in prose: lines 17–19 ("Python 3.11 and 3.12 … lakeswitch-ai requires `>=3.11,<3.12`, coding-harness requires `>=3.12`, and the image ships 3.13") and lines 24–25 (the coding-harness `.venv` on Python 3.12, "what `make venv` builds"). Lines 22–23 describe the lakeswitch-ai `.venv` without naming its version.

**The repository floor is already 3.12.** `pyproject.toml:17` declares `requires-python = ">=3.12"` and `ruff.toml:14` declares `target-version = "py312"`. The lakeswitch-ai interpreter in the cloud script is therefore the only remaining 3.11 pin in this repository's cloud path.

**Tests that cover the script.**
- `tests/test_ci.py:833` `test_the_cloud_environment_builds_the_venv_with_the_floor` reads the coding-harness block of `setup.sh`, finds its single `uv venv` line, and asserts it names the oldest declared interpreter (`_declared()[0]`, defined at `tests/test_ci.py:748`). It checks only the coding-harness block, not the lakeswitch-ai one.
- `tests/test_beads_install.py:34` points `SETUP` at `setup.sh`. Its BD_SHA256 checks (around lines 292–297 and 660–663) match the digest line and the checksum file. They do not look at the Python lines.

**Earlier decisions on the same lines.** The archived change `plans/changes/archive/2026-11-06-ci-minutes/decisions.md:103–106` records `tools/cloud-env/` as not touched, because it installs lakeswitch's interpreter, which "changes with lakeswitch-ai-6sj". The same entry, amended 2026-10-13, says the coding-harness `.venv` is already built with 3.12 and that `setup.sh` installs 3.12 beside 3.11, and that the README says so. The archived `ci-minutes/research.md:233–236` and `spec.md:104–105` say the same.

**The change's own research file.** `plans/changes/cloud-env-python-312/research.md` holds a skeleton header (`neighbours: []`, `class: bounded`, `bead: coding-harness-uxx`) and the topic text, with no findings yet. `plans/INDEX.md:709` lists the change.

## Where it lives

- `tools/cloud-env/setup.sh` and `tools/cloud-env/README.md`: the only files that name the lakeswitch-ai interpreter version.
- `tests/test_ci.py` (`test_the_cloud_environment_builds_the_venv_with_the_floor`) and `tests/test_beads_install.py`: tests that read `setup.sh`.
- `scripts/kit/probe.py:202` and `:304–305`: a probe table that names `test_the_cloud_environment_builds_the_venv_with_the_floor` and says it reads `tools/cloud-env/setup.sh`. It is a classification of the test, not a version pin.
- Neighbouring specs that touched the same two files, all archived: `plans/changes/archive/2026-11-06-ci-minutes/` (the decision above), `plans/changes/archive/2026-11-26-bd-1-3-4/` (bumped BD_VERSION and BD_SHA256 in `setup.sh` and the README, lines 9–10 and 20–21 of the README's neighbour text), and `plans/changes/archive/2026-11-26-venv-guard/research.md:42` (describes the 3.11 and 3.12 lines in `setup.sh`).

## What is unclear

- **Whether lakeswitch-ai-6sj has merged.** The bead lives in the lakeswitch-ai repository and its tracker, which I did not read. The topic says the change should follow that merge. Until its state is known, I cannot say whether the lakeswitch-ai 3.11 pin in `setup.sh` is still required.
- **The exact lakeswitch-ai requirement now.** The `>=3.11,<3.12` text is quoted from the change's own topic and from `setup.sh`'s comment. I did not read the lakeswitch-ai `pyproject.toml`, so the current pin there is not confirmed.
- **Whether the cloud environment has run the current script.** `tools/cloud-env/README.md:44–50` says the 1.3.4 script has not yet run in a cloud session, and that whether the repositories are already cloned at setup time was not observed. Both affect what a change to lines 41 and 13–14 would be verified against.
- **Whether `test_the_cloud_environment_builds_the_venv_with_the_floor` can see a lakeswitch-ai change.** It reads only the coding-harness block. Nothing in the tests checks the lakeswitch-ai `uv venv` line (line 41) or the `uv python install` line (line 14).

## Which files a change would have to touch

- `tools/cloud-env/setup.sh`: line 13 (comment), line 14 (`uv python install`), and line 41 (`--python 3.11` for the lakeswitch-ai `.venv`), depending on what lakeswitch-ai-6sj sets.
- `tools/cloud-env/README.md`: lines 17–19 and 22–23 (the version prose).
- Possibly `tests/test_ci.py` and `tests/test_beads_install.py`, if a check is wanted for the lakeswitch-ai line.
- `plans/changes/cloud-env-python-312/research.md` itself, for the header and the findings above.

## Measured by the orchestrator — 2026-12-07

The local checkout of `lakeswitch-ai` at `e19df17` (2026-11-26, not fetched) states `requires-python = ">=3.12,<3.13"` in `pyproject.toml` line 10. The precondition the bead waited for (lakeswitch-ai-6sj, enforce Python 3.12) has therefore landed in that checkout; the 3.11 pin for `lakeswitch-ai` in `tools/cloud-env/setup.sh` (lines 13, 14 and 41) and the `>=3.11,<3.12` statement in `tools/cloud-env/README.md` are out of date.

## Kit probe at the head — 2026-12-08 (orchestrator, detached job `20261207T234605Z-e60d58`, commit `e41a055e7`)

`PYTHON=<checkout>/.venv/bin/python .venv/bin/python scripts/kit/probe.py --strict`: no BLOCK, exit 0; 1,754 of 1,806 cases carry into a foreign repository (97 %). The nine cloud-setup tests live in `tests/test_cloud_env.py`, which stays home, so they are not among the probe's cases.
