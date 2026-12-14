---
title: "Research — watch-enqueue-command"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-uzos
owner: Data Architect
provenance: human-written
tags: [research]
neighbours:
  - plans/changes/archive/2026-12-07-enqueue-pr/spec.md
  - plans/changes/archive/2026-12-07-enqueue-pr-rulesets/spec.md
  - plans/changes/archive/2026-12-07-agent-policy-list/spec.md
  - plans/changes/archive/2026-12-13-night-allow-list/spec.md
---

# watch enqueue command — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-uzos)

> Asked for by the maintainer on 2026-12-14 11:41 UTC through the watch session, verbatim 'A' (file the bead; not the option with a rule in AGENTS.md). Their own sentence from about 08:45 UTC, as relayed: 'Okay, ich denke es macht Sinn, dass die night watcher Session wieder maintsiner wird in Zukunft, und einen eingeben Befehl bekommt.' Occasion: the maintainer released pull requests 577, 578 and 579 in chat, and scripts/agent_policy.py denies enqueue_pr.py with --maintainer in an unattended run for both sessions (06:17 UTC night session, 11:32 UTC watch session), so three finished pull requests wait for the maintainer's own terminal. Open, for the maintainer to decide in the spec: how the command verifies the maintainer's word (a message relayed by another session is not proof of it), which pull requests it covers (decision pull requests, reserved files, phase-6 disagreements), and the priority. It changes a protection rule: nothing is loosened before that spec is accepted. P2 is the default, not the maintainer's word.
