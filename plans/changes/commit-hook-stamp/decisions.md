---
title: "Decisions — commit-hook-stamp"
category: decisions
status: draft
implementation_status: none
date: 2026-11-23
created: 2026-11-23
last_reviewed: 2026-11-23
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.2
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, commit-hook]
---

# commit-hook-stamp — Decisions

Class: bounded (bead coding-harness-yv9i.2).

## Q-1 · Build this layer now, as its own bounded change

asked: 2026-11-23
answer: 'A — two small bounded P1 beads beside coding-harness-7ftj (maintainer, 2026-11-23, dialog in session c820a13d); this one: the commit hook runs check_frontmatter_current.py --stamp on the staged held documents and re-stages them, for every harness and every human commit.'
answered_by: maintainer
status: answered
context: |
  Topic: preventing the failure of 2026-11-23, when an orchestrator hand edit of plans/changes/isolated-attempts/decisions.md left updated: stale and a draft spent three model attempts on a starting tree no draft may change.
  Intention: the fault should not depend on the orchestrator's care.
  Today: the pre-commit hook in .beads/hooks/ does not check frontmatter; the gate frontmatter-current only reports after the fact.
  Repository change: the pre-commit hook stamps staged held documents; a test with a temporary repository.
  Architecture change: none.

In the context of a stale document date that cost three model attempts, facing a choice between two bounded layers, one note in bead coding-harness-7ftj, or the hook layer alone, we decided on two bounded P1 changes, of which this is one, to achieve a fix that holds for every harness and saves model calls, accepting two small changes instead of one larger feature — 2026-11-23

## Provisional agent decisions on the spec review (2026-11-23, night run 2026-11-23-a)

Decided by the orchestrator by its recommendation, marked provisional; the plan card lists them for the maintainer.

- [DETAIL] **S-1 (provisional agent decision):** 'stampable' means the gate's existing STAMPABLE set (MISSING, UNREADABLE, STALE, FUTURE) — one definition, imported, not copied.
- [DETAIL] **S-2 (provisional agent decision):** a staged held document with no frontmatter or two updated: lines is not stamped; the hook refuses the commit and names the file and the gate's fix.
- [DETAIL] **S-3 (provisional agent decision):** the hook stamps every commit, the runner's checkpoint commits included; the runner already stamps derived fields, so a stamp there is a no-op, and a test shows a checkpoint commit stays unchanged when it is current.
- [DETAIL] **S-4 (provisional agent decision):** the local date is the one check_frontmatter_current.py uses today (date.today() on the host); no second source.
- [DETAIL] **S-5 (provisional agent decision):** when the measurement itself refuses (shallow clone, empty held set), the hook lets the commit through unchanged and prints the reason on stderr; it never blocks a commit for its own inability to measure.
- [DETAIL] **S-6 (provisional agent decision):** a refused commit leaves the index exactly as the user staged it: the hook stamps into a temporary copy and re-stages only when every stamp succeeded.
- [DETAIL] **S-7 (provisional agent decision):** the stamping step lives in a tracked script (scripts/hooks/stamp_staged.py) that the tracked pre-commit entry calls; the bd-generated hook gets one call line through the repository's hook installer, so a regenerated bd hook keeps it (tested).
- [DETAIL] **S-8 (provisional agent decision):** 'future' uses the gate's own FUTURE threshold (later than tomorrow UTC); one definition.
- [DETAIL] **S-9 (provisional agent decision):** the hook script travels into kit copies through scripts/kit/manifest.yaml beside check_frontmatter_current.py; the Definition of Done names the manifest entry.

## Provisional agent decisions on spec review round 2 (2026-11-23, night run 2026-11-23-a)

- [DETAIL] **S-10 (provisional agent decision):** an unreadable `updated:` refuses the commit (criterion 4); the spec drops the second reading.
- [DETAIL] **S-11 (provisional agent decision):** criterion 12 measures the staged blobs (`git show :<path>`) with the gate's own functions, never the working tree.
- [DETAIL] **S-12 (provisional agent decision):** after stamping the index, the hook writes the same stamp to the working copy only when the working copy equals the staged blob before stamping; otherwise it leaves the working copy and prints a one-line notice. Criterion 3 is amended to allow exactly that write.
- [DETAIL] **S-13 (provisional agent decision):** a missing `python3` or PyYAML means the measurement cannot run: criterion 7 governs (commit goes through, reason on standard error).
- [DETAIL] **S-14 (provisional agent decision):** a commit aborted after stamping for another reason keeps the stamped index; the stamp is idempotent and correct; criterion 8 covers stamping failures only.
- [DETAIL] **S-15 (provisional agent decision):** the change does not rely on `bd hooks install` preserving foreign content: the repository's hook installer re-adds the call line, a test runs it after a regenerated bd hook, and the gate reports a hook without the line.

## Q-2 · Provisional decisions S-1..S-15 confirmed, round-3 ambiguities settled by them

asked: 2026-11-30
answer: "Confirmed — the maintainer confirmed the provisional agent decisions S-1..S-15 above on 2026-11-30 in the Claude Code session (\"ja, bestätigt, vierte Runde frei\"). They become spec criteria, not an appendix. The round-3 rows read through them: S-10 and S-16 by S-10 (an unreadable updated: refuses the commit; the hook stamps the gate's STAMPABLE set without UNREADABLE, derived from the imported set, so S-10 refines S-1); S-11 and S-17 by S-11 (the post-stamp check measures the staged blobs of the staged held paths only); S-13 and S-21 by S-13 (a missing python3 or PyYAML lets the commit through, reason on standard error, exit 0); S-15 and S-23 by S-15 (the repository's hook installer re-adds the call line; a test runs it after a simulated regenerated bd hook; the gate reports a hook without the line); S-18 by S-4 (the host's date.today(), the gate's own clock; a host whose zone differs from the committer offset is named as a limit); S-19 by S-3 (the hook acts on staged held documents only, so a stamp-only path the runner restored before its checkpoint commit is not staged and stays untouched); S-20 by S-2 (no frontmatter or two updated: lines refuses the commit and names the file and the gate's fix); S-22 by S-6 and S-12 (working-copy writes happen only after every stamp succeeded, so a refused commit changes no working file); S-24 by S-2 and S-13 (every notice of the hook goes to standard error and names the path)."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 of commit-hook-stamp re-raised the ambiguities the provisional decisions of rounds 1 and 2 had settled.
  Intention: one confirmed reading per question, written into the spec criteria.
  Today: the spec keeps both readings; implement refuses while a review row is an open ambiguity.
  Repository change: plans/changes/commit-hook-stamp/spec.md criteria in the final draft.
  Architecture change: none.

In the context of a spec whose third review re-raised settled questions, facing provisional decisions not yet confirmed by the maintainer, we decided that the maintainer's confirmation of S-1..S-15 settles the round-3 rows as mapped above, to achieve one reading per criterion, accepting that S-10 narrows the stampable set of S-1 by UNREADABLE — 2026-11-30

## Q-3 · Fourth spec-review round

asked: 2026-11-30
answer: "authorized — the maintainer answered on 2026-11-30 in the Claude Code session (\"ja, bestätigt, vierte Runde frei\"): one fourth spec-review round of the final draft that writes Q-2 into the criteria."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left ambiguities that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-30
