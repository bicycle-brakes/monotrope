---
title: "Decisions — lane-sync"
class: architectural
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

## Q-4 · Group F — what checks the resolved merge

asked: 2026-12-11
answer: '"Gezielte Prüfung plus Review (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 820f57c7d88eb750c80e86b4f1b318da/H-7
  - 820f57c7d88eb750c80e86b4f1b318da/H-11
  - 820f57c7d88eb750c80e86b4f1b318da/H-31
  - 820f57c7d88eb750c80e86b4f1b318da/H-36
  - 820f57c7d88eb750c80e86b4f1b318da/H-39
  - 820f57c7d88eb750c80e86b4f1b318da/H-57
  - 820f57c7d88eb750c80e86b4f1b318da/H-64
  - 820f57c7d88eb750c80e86b4f1b318da/H-69
  - 820f57c7d88eb750c80e86b4f1b318da/H-75
context: |
  Topic: which checks run after a model resolved a merge conflict.
  Answer as relayed by the watch session: only the tests linked to the conflicted files run, then the phase-6 review checks the new state; CI runs everything before the merge.
  Note: the watch session's sorting file had recommended "a full test run plus phase 6"; in the dialog it changed the recommendation because of the maintainer's principle of 2026-12-11 ("so wenig Testläufe wie möglich", bead coding-harness-2afq).
  Repository change: this changes require_fresh_full_verification for this case, so it depends on ADR 0025 and on bead coding-harness-2afq (local verification follows the change class).
  Architecture change: none beyond that dependency.

In the context of a model-resolved merge with main, facing a full local run after every resolution, we decided on the targeted check plus the phase-6 review with CI as the full gate, to keep test runs few, accepting that it rests on the ADR 0025 amendment of bead coding-harness-2afq. — 2026-12-11

## Q-5 · Group E — the class of the change

asked: 2026-12-11
answer: '"architectural"'
answered_by: maintainer
status: answered
research_items:
  - 820f57c7d88eb750c80e86b4f1b318da/H-1
  - 820f57c7d88eb750c80e86b4f1b318da/H-16
  - 820f57c7d88eb750c80e86b4f1b318da/H-21
  - 820f57c7d88eb750c80e86b4f1b318da/H-24
  - 820f57c7d88eb750c80e86b4f1b318da/H-45
  - 820f57c7d88eb750c80e86b4f1b318da/H-77
context: |
  Topic: the class of this change. The lane was opened as bounded and raised to feature by the night session on 2026-12-11 (research ran as feature).
  Answer as relayed by the watch session, with the option's text: because a basic rule of the workflow changes (Q-1), the strictest review level and more review rounds. The watch session had recommended feature; the maintainer chose architectural.
  Repository change: the `class:` header of research.md and of this file is set to architectural on 2026-12-11 with a reference to this entry; the raise from bounded to feature during the night is superseded.
  Architecture change: none by itself.

In the context of a change that amends ADR 0017 and a basic workflow rule, facing a choice between feature and architectural, we decided on architectural (maintainer, against the watch session's recommendation), to give the rule change the strictest review, accepting more review rounds. — 2026-12-11
