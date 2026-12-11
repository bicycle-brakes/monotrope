---
title: "Research — no-system-python"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-nysb
owner: Data Architect
provenance: human-written
tags: [research]
---

# no system python — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-nysb)

> Maintainer, 2026-12-10 (night run 2026-12-09-a): .venv/bin/python may be used to open change folders, and the cause is to be solved durably. Measured 2026-12-10 on main checkout: python3 is 3.9.6, .venv/bin/python is 3.12.15. Texts that prescribe python3 scripts/... (grep on feat/pi-pin-1-8-0 at 6a16fb28d, 16 files): AGENTS.md, docs/WORKFLOW.md, Makefile, .claude/commands/workflow-start.md, tools/claude-code/night-settings.json, tools/claude-code/skills/handover/SKILL.md, prompts 01-explore, 02-spec, 02a-spec-review, 02b-design, 03-plan, 04-implement, 04b-review-loop, 06-review, 07-commit, research-recheck. Seen this night: workflow-start could not be run by the night session; the commit hook prints stamp_staged not measured (datetime.UTC missing under 3.9) on every commit. Related open beads, to be folded in or closed by this one: coding-harness-10mf (night allow-list, python3 is 3.9), coding-harness-trgp (commit hook stamps under the first python3 on PATH), coding-harness-6elz (venv_guard cannot re-exec under Python below 3.10). Not read: which of the 16 files hold a call that actually fails under 3.9 and which only work by venv_guard re-exec. Several of the files are held paths: the exact text goes to the maintainer.

> Bead notes, 2026-12-11. Maintainer (interview, answer "a"): the system-python3 problem is a P1 bug; the goal stated in the question is that hooks and skills call `.venv/bin/python` and fail loudly when it is missing. Evidence of night run 2026-12-10-a: no commit of the run was stamped by the hook (`stamp_staged` "not measured", `datetime.UTC` missing under 3.9); `/workflow-start` failed with "No module named yaml". Scope set by the run plan of night run 2026-12-11-a: this change leaves `scripts/stage2.py` alone while the runner is being split (bead coding-harness-vg9); the runner's own usage and hint texts that say `python3 scripts/stage2.py <verb>` become a follow-up after stage 1 of the split has merged. Open for the explore: which of the 16 named files hold a call that actually fails under Python 3.9, and which only work through the re-exec of `scripts/venv_guard.py`.
