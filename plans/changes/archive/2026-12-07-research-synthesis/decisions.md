---
title: "Decisions — research-synthesis"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-04
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-0yui
owner: Data Architect
provenance: ai-drafted-reviewed
review: {status: pending, approved_by: null, approved_at: null}
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-04"}
tags: [decisions]
---

# research synthesis — Decisions

## SKIP · interview

status: skipped
reason: "Bounded change whose content the maintainer set in the bead (2026-11-25, coding-harness-0yui): the rendered synthesis, the sidecar evidence files and the one shared reader; run under the standing grant for bounded changes of 2026-11-25."

## Details decided by the orchestrator

- **[DETAIL] Evidence files carry the registry header.** Every
  `research-evidence/<run>.md` gets the required front matter with class
  `ai-drafted-reviewed`. `provenance.yaml` and `scripts/plans_registry.py`
  therefore need no exception, and no file reserved for the maintainer changes.
- **[DETAIL] The Markdown gate stays as it is.** It reports and does not block;
  `decisions/gates.yaml` is the maintainer's and is not edited here. The
  decision pull request is not needed for this change.
- **[DETAIL] Review diffs leave the evidence out.** The diff a paid review round
  reads skips `research-evidence/`; the leak check reads it.
- **[DETAIL] Old records stay where they are.** Archived changes keep their
  records inside `research.md`; nothing is migrated, and the shared reader
  accepts both forms.
- **[DETAIL] Resume freezes the sidecar too.** A resumed run binds the bytes of
  its evidence file the same way it binds `research.md` today.
- **[DETAIL] The census reads the sidecar through the shared reader.** A run
  counts for the day and program its evidence file names.

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-2..S-9, 2026-12-04)

The BLOCKER S-1 is no detail: the redraft has to solve it, and the next spec
review judges the solution. The digest and the reference must survive a changed
file header and a moved change folder.

- **[DETAIL] S-2 (Markdown lint):** reading B. The gate only reports and stays
  as it is; criterion 13 is dropped.
- **[DETAIL] S-3 (sources):** reading B. Below each fact the renderer prints the
  evidence entries of the claims it cites; a fact that cites none or an unknown
  one is printed and marked "no claim cited".
- **[DETAIL] S-4 (failed slots):** reading A. Only slots that ran and failed are
  named; a slot rescued by a correction or a substitute is not. Slots that never
  started are given as one number, and optional free seats do not count.
- **[DETAIL] S-5 (resume):** the sidecar a run published itself belongs to its
  binding. An unchanged sidecar never prevents a resume; a criterion says so.
- **[DETAIL] S-6 (marker):** the synthesis stands inside the existing
  `research-swarm/v2` run envelope in `research.md`, so the run store and the
  brief of a fresh run keep recognizing it.
- **[DETAIL] S-7 (two files):** the sidecar is written first, `research.md`
  after it. A sidecar without a reference is refused by name, never read as a
  change without runs.
- **[DETAIL] S-8 (envelope and day):** the sidecar keeps the whole envelope,
  audit list and status line included. The day in its heading is the
  publication day.
- **[DETAIL] S-9 (model text):** run markers, record fences and evidence
  references inside model text are made inert, as for a single explorer today;
  criterion 1 names that exception.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-10..S-16, 2026-12-04)

- **[DETAIL] S-10 (one line):** the one summary line of an incomplete run stands
  inside the run envelope; the two marker lines do not count as summary lines.
- **[DETAIL] S-11 (mixed citations):** evidence of the known claims is printed and
  each unknown claim id is named as unknown. "no claim cited" appears only when a
  fact cites no claim at all.
- **[DETAIL] S-12 (index):** the runner regenerates `plans/INDEX.md` in the same
  publication, and the resume binding ignores that generated file.
- **[DETAIL] S-13 (interrupted publication):** the records still stand in the run
  store. At its next start for the change, the runner removes a sidecar that no
  envelope references, says so, and publishes again from the store.
- **[DETAIL] S-14 (journal citations):** the exemption of `tests/test_provenance.py`
  moves with the records: it covers evidence sidecars and the synthesis envelope.
- **[DETAIL] S-15 (header changes):** digest and resume binding cover the content
  below the front matter; a restamped header is no change.
- **[DETAIL] S-16 (slot outcomes):** a refused slot is named with the word
  "refused"; a cancelled slot is counted with those that never started, as "not
  completed".

## Q-1 · Ambiguity S-17

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (AskUserQuestion): the runner adds the missing reference and deletes nothing."
answered_by: maintainer
status: answered
context: |
  Topic: an evidence file exists, its reference in research.md is missing.
  Intention: unblock implement; round 3 was the last allowed spec review.
  Today: everything stands in one file, so the case does not exist.
  Repository change: criterion 27 of spec.md.
  Architecture change: none.

In the context of an evidence file without its reference, facing a choice between restoring the reference and starting again, we decided to restore it, to lose no evidence, accepting that a reference deleted on purpose comes back — 2026-12-04

## Q-2 · Ambiguity S-20

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (AskUserQuestion): the runner stops before any model call and names the file."
answered_by: maintainer
status: answered
context: |
  Topic: a referenced evidence file is missing or changed.
  Intention: unblock implement; round 3 was the last allowed spec review.
  Today: everything stands in one file, so the case does not exist.
  Repository change: criterion 15 of spec.md.
  Architecture change: none.

In the context of a missing or changed evidence file, facing a choice between stopping and starting again, we decided to stop, to avoid paying for every model call twice, accepting that a person restores the file — 2026-12-04

- **[DETAIL] S-18:** settled by Q-1. The sidecar is never removed, so a bound sidecar is not missing after an interrupted publication.
- **[DETAIL] S-19:** settled by Q-1. A sidecar without a stored run gets its reference back as well.
