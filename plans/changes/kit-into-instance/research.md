---
title: "Research — kit-into-instance"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-2uk
class: feature
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# kit into instance — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-2uk)

> Class: feature (proposed 2026-10-27, to confirm). Adds new kit install and update commands for other repositories, after exploring how the instance drifted.
>
> Maintainer, 2026-10-13: the approach of this repository should carry over to other projects, and soon be used in lakeswitch-ai.
>
> Today: scripts/kit/manifest.yaml classifies every file (travels or stays home; unclassified blocks), scripts/kit/probe.py runs the set in a throwaway repository (--list shows what would be copied), and scripts/export/ produced lakeswitch-ai's clean-room instance. There is no command that installs the kit into a target repository, and no way to bring later improvements of coding-harness into an instance without copying by hand.
>
> Want: one command (e.g. 'harness.py kit install <target>' and 'kit update <target>') that copies the classified set, never overwrites what the target owns (its AGENTS.md, decisions, tracker, adoption days), reports what changed, and ends with the target's make verify. Explore first how lakeswitch-ai's instance has drifted from the kit (it runs its own floor, its own prefix lakeswitch-ai-, its own D-numbered decisions and a human-decided AGENTS.md), and whether update means three-way merge, a pinned kit version, or a vendored copy.
>
> Related: coding-harness-jc3 (change-artefact validator as a kit entry), coding-harness-fdz (kit probe misses untracked files), lakeswitch-ai-6sj (Python 3.12 in lakeswitch; the kit's floor moves to 3.12 with coding-harness-cac).

## Scope decided on 2026-12-07 (maintainer, chat; recorded in the notes of bead coding-harness-2uk)

The bead text above is of October. The maintainer set the direction on 2026-12-07; this is what the research serves:

- **Goal and date.** The kit is used in `lakeswitch-ai` by 2026-12-21. The proof (bead `coding-harness-04fj.1`): one real change of `lakeswitch-ai` goes from phase 1 to its pull request through the installed kit, without anyone copying files by hand, and a friction log records what did not carry. Afterwards the kit is released to others as a product.
- **An existing repository.** `lakeswitch-ai` is no fresh repository: it has its own verification (`lakeswitch verify`, no Makefile), its own `decisions/gates.yaml`, `docs/WORKFLOW.md`, `ruff.toml`, change folders and tracker. Measured on 2026-12-07: of the 129 travelling files (`scripts/kit/probe.py --list` at `028a1700c`) the local checkout at `e19df17` holds 5, and three of those carry its own content. The decision Q-1 of the earlier change `kit-install` (2026-10-13) stands: an existing instance adopts piece by piece; nothing the target owns is overwritten.
- **The runner travels.** The stage-2 runner (`scripts/stage2*.py`, 21 files, 27,216 lines on `origin/main` `122dfd932`) travels with the kit as code; today the manifest leaves it home (`scripts/` catch-all, `bestand`). Its large test file `tests/test_stage2.py` (38,540 lines) stays home: the target runs a runner tested here and pinned by commit, and tests only that the runner starts there and finds the target's own models.
- **Mechanics travel, models are the target's.** Each repository decides which models it uses (its own `model-endpoints.yaml`, its own data classes and data terms, its own leak-check denylist). The runner names models in code today (`CODEX`, `SONNET`, `OPUS`, `HAIKU`, `GLM` in `scripts/stage2.py`); the parked change `one-model-registry` (bead `coding-harness-wq1m`) is the declared remedy.
- **Providers in the proof.** For the proof `lakeswitch-ai` may use every provider the workflow uses here (Claude, Codex, OpenCode Go): reviews across model families are the core of the approach. `lakeswitch-ai` records its own disclosure decision (its `docs/workflow.md`, stage 2).
- **A reference folder layout travels.** The kit names one basic, well-founded layout (where change folders, decisions, prompts, ADRs, handovers, scripts and tests live); install creates it in a fresh repository and reports differences in an existing one without moving files. What that layout should be, and why, is a research question.

Questions the research should answer: what the runner needs in a target that it finds here (files it reads, tools, state directories, credentials, hard-coded paths and names); how the runner's verification step can call the target's own verification instead of `make verify`; what a minimal travelling test set for the runner is; how the earlier draft on branch `feat/kit-install` (spec, plan, three review rounds, merged with main at `5c48054ee`) can be reused; and what outside practice says about a reference repository layout for agent workflows.
