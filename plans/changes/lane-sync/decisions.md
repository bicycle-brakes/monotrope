---
title: "Decisions — lane-sync"
class: feature
status: draft
implementation_status: none
date: 2026-12-11
created: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-xq5p
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-11", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — lane-sync

The watch session asked the questions group by group in its window on
2026-12-11. They came from research run 820f57c7d88eb750c80e86b4f1b318da, using
its sorting file `xq5p-sortierung-79-punkte.md` in the state folder of night
run 2026-12-10-a. The answers below are relayed by the watch session, labels
verbatim. Further groups follow.

## Q-1 · Group A — may a model resolve a merge conflict without a finding row

asked: 2026-12-11
answer: '"Ja, eng begrenzt (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 820f57c7d88eb750c80e86b4f1b318da/H-2
  - 820f57c7d88eb750c80e86b4f1b318da/H-15
  - 820f57c7d88eb750c80e86b4f1b318da/H-18
  - 820f57c7d88eb750c80e86b4f1b318da/H-20
  - 820f57c7d88eb750c80e86b4f1b318da/H-22
  - 820f57c7d88eb750c80e86b4f1b318da/H-29
  - 820f57c7d88eb750c80e86b4f1b318da/H-34
  - 820f57c7d88eb750c80e86b4f1b318da/H-55
  - 820f57c7d88eb750c80e86b4f1b318da/H-59
  - 820f57c7d88eb750c80e86b4f1b318da/H-66
context: |
  Topic: the question "Darf der Runner nach einem Merge mit main ein Modell einen Konflikt auflösen lassen, obwohl kein Review dazu einen Befund geschrieben hat?" — house rule 9, ADR 0017 and docs/WORKFLOW.md §4 allow a model repair only for a finding row.
  Answer as relayed, with the option's text: an exception only for the merge with main and only in the conflicted files; afterwards a test run and a review of the result; an amendment to ADR 0017.
  Repository change: an ADR 0017 amendment by decision PR; the runner change follows the spec.
  Architecture change: one narrow exception to "repair only for a finding row".

In the context of lanes that fall behind main and conflict, facing a rule that lets a model repair only what a review found, we decided on a narrow exception for the merge with main, limited to the conflicted files and followed by a test run and a review, to keep lanes current without hand merges, accepting an ADR 0017 amendment. — 2026-12-11

## Q-2 · Group B — own command or a parameter

asked: 2026-12-11
answer: '"ja" (to the watch session: "Soll ich ‚Parameter von merge-main, Auflösung als eigenes Modul' als deine Antwort weitergeben?")'
answered_by: maintainer
status: answered
research_items:
  - 820f57c7d88eb750c80e86b4f1b318da/H-4
  - 820f57c7d88eb750c80e86b4f1b318da/H-17
  - 820f57c7d88eb750c80e86b4f1b318da/H-23
  - 820f57c7d88eb750c80e86b4f1b318da/H-32
  - 820f57c7d88eb750c80e86b4f1b318da/H-50
  - 820f57c7d88eb750c80e86b4f1b318da/H-56
context: |
  Topic: whether the conflict resolution becomes an own runner command or a parameter of the existing merge. The maintainer asked "was passt besser zum priinzip modularität und zentralität"; the watch session answered "ein Einstieg (merge-main mit Schalter), dahinter ein eigenes Modul für die Konflikt-Auflösung, das Modell startet wie immer der Runner", and he confirmed that wording with "ja".
  Answer: the conflict resolution is a declared parameter of the existing `scripts/pr_sync.py merge-main` — no fourteenth verb, house rule 9 untouched, "Thirteen verbs exist" stays; its code lives in a module of its own.
  The watch session's explanation, not yet asked as group C (H-30, H-41): the model is started, as always, by the runner. Group C is recorded only once it has been put to the maintainer explicitly.
  Architecture change: one entry point (merge-main with a switch) and one module for the resolution.

In the context of a runner with a fixed set of verbs, facing a new capability to resolve merge conflicts, we decided on a declared parameter of merge-main with the resolution in its own module, to keep one entry point and a modular core, accepting a switch on an existing command. — 2026-12-11

## Q-3 · Group D — conflicts in held paths

asked: 2026-12-11
answer: '"Bleibt Handarbeit (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 820f57c7d88eb750c80e86b4f1b318da/H-3
  - 820f57c7d88eb750c80e86b4f1b318da/H-6
  - 820f57c7d88eb750c80e86b4f1b318da/H-25
  - 820f57c7d88eb750c80e86b4f1b318da/H-60
  - 820f57c7d88eb750c80e86b4f1b318da/H-63
  - 820f57c7d88eb750c80e86b4f1b318da/H-67
context: |
  Topic: what happens when a merge with main conflicts in a path the model may not write.
  Answer as relayed by the watch session: the model resolves conflicts only in files that are not held; conflicts in paths the maintainer writes or the runner holds (AGENTS.md, prompts, templates, .github) stay a reported hand step, as today.
  Architecture change: none; the existing held-path rules bound the exception of Q-1.

In the context of the narrow conflict-resolution exception of Q-1, facing conflicts in held paths, we decided that those stay a reported hand step, to keep the held paths with their owners, accepting that some merges still stop for a person. — 2026-12-11
