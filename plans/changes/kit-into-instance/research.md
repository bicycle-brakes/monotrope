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
neighbours:
  - plans/changes/kit-install/spec.md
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
