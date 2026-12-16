<!--
Template for a spec. Copy it to `plans/changes/<change>/spec.md` and fill it in.
This comment is not copied.

1. The yaml block below is the header of the copy: put its lines between two
   `---` lines at the top of the file and replace every `<...>`. It carries no
   header of its own here (`provenance.yaml`, prefix `templates/`). In the body
   a placeholder stands in backticks, so that GitHub shows it: replace it,
   backticks included.
2. The header is a feature's, the form with the most keys. `change` and
   `adr_question` belong to a `feature` only: delete both for any other class.
   `adr_files` belongs to every class: list each file under `docs/adr/` the
   change creates, changes or removes, or leave `[]`.
   What the four classes mean: `docs/WORKFLOW.md`, "Change classes, the ADR
   question and decision pull requests".
3. The rules for each section are in `prompts/02-spec.md`. Replace the
   instruction paragraphs below with your own text; delete "Terms" if no word
   needs defining.
-->

```yaml
title: "Spec — <change>"
status: draft
implementation_status: none
date: <YYYY-MM-DD>
last_reviewed: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
supersedes: null
superseded_by: null
bead: <bead id>
owner: <role>
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: <agent>, version: "<YYYY-MM-DD>"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, <topic>]
class: feature  # spike | bounded | feature | architectural
appetite: <hours>  # hours of phase 4, repair rounds included — a stop, not an estimate
change: <change>  # a feature only
adr_question: {proposed: "<yes|no>", reason: "<one sentence>"}  # a feature only, the quotes kept
adr_files: []  # every class: the files under docs/adr/ this change creates, changes or removes
neighbours: []  # optional: spec paths given or confirmed through a research swarm (the gate research-handoff compares it)
```

# Spec — `<change>`

The goal in one sentence: what holds after this change that does not hold
today (bead `<bead id>`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

What does not work today, with evidence from `research.md`: one point per
failure, each with where it was read and on which commit or date.

## Terms

Optional. One line per word this spec uses in a special sense: the word in
bold, then what it means here. Delete the section when no word needs one.

## Acceptance criteria

Each criterion is one checkable sentence with its *Refuted by:* line. The
failure mode is that line: what a wrong result looks like. There is no section
for it. A criterion that cannot go red is not one.

One condition per criterion, beginning the sentence with When, While or If, is
recommended, not required: it becomes the rule once pull request #60 merges,
and until then the rule is `prompts/02-spec.md`. After a research swarm
(`docs/WORKFLOW.md`, phase 1) every criterion also carries a `*Basis:*` line
and the header `neighbours:` is kept in step with the interview. A recommended
research item without an answer is followed, or the departure and its reason
stand under Open decisions.

1. When `<trigger>`, `<what holds>`.
   *Refuted by:* `<the result that shows it does not hold>`.
   *Basis:* `<optional; after a research swarm required: decisions.md#Q-<n> and/or supported claim ids <run>/<n>/<seat>/C<k>>`.

## Non-goals

What explicitly does not belong to this change, so that the scope does not grow
during implementation. A part postponed rather than refused says what brings
it back.

A `feature` without a `design.md` says here, in one sentence, why it does
without the design phase 2b (`prompts/02b-design.md`).

## Protected areas

The paths or areas this change must not touch, each with its reason. If there
are none, write the single line: None beyond the non-goals.

## Definition of Done

- `verify` green.
- Moved in the same pull request: the documents, models and ADRs that change
  with the code, each by name — or "none".
- The protected areas untouched and the non-goals unbuilt, shown by the pull
  request's file list.
- Bead: the pull request closes `<bead id>`, and its last commit carries the
  trailer `Closes-Bead: <bead id>` (`prompts/07-commit.md`).
- Special runs, each with its commit in the pull request body — or "none".

## Open decisions

Classify first, then ask (`prompts/02-spec.md`): a `[DECISION]` in the form the
prompt gives, a `[DETAIL]` with its reason. If nothing is open, write: None
open.
