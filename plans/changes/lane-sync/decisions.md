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
