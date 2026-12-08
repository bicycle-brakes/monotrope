---
title: "Spec — restore-keeps-runner-entries"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-7awf
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, runner]
class: bounded
appetite: 2
adr_files: []
---

# Spec — restore-keeps-runner-entries

Runner-authored findings survive restoration while attempt-authored edits do not (bead `coding-harness-7awf`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `5e5313ce`, the research traces a credential scan writing a skipped-scan record after an attempt and before restoration of the attempt's findings edit; restoring the pre-call snapshot can erase that record. A later scan currently masks one observed case, while the research does not establish whether an audit line is lost.

## Acceptance criteria

1. When the runner restores findings.md — including each `put_findings_back` exit, the direct restore after an attempt edit, the parent-gone or aliased-parent batch restore, and the `CheckpointRolledBack` restore — every line the runner wrote to findings.md before that restore survives it, whether or not the attempt edited the file. Excepted are the `fixed —` status cells written for a rolled-back commit and the hand-step listing removed by repair's hand-off restore on a red gate (decisions.md Q-2). The front-matter `updated:` line is no runner record of its own: after the restore it carries the date of the last runner write, as every append stamps it (S-13).
   *Refuted by:* checked on the file directly after the restore and before any later scan, a genuine scan or audit record, restoration notice or restoration line the runner wrote in that interval is absent — including when the attempt did not touch findings.md (S-10) and after the restore at `:12570` on an attempt that is then accepted, where the committed file must hold the scan record written at `:12524` (S-11); or a rolled-back `fixed —` cell or the hand-off listing survives its respective restore.
2. When an attempt edits findings, restoration removes the attempt's edits.
   *Refuted by:* an attempt-authored line, including one imitating a runner record, survives.
3. When the runner alone writes a findings record after an attempt, that record is not attributed to the attempt as an edit.
   *Refuted by:* a runner-only scan record triggers the attempt-edit notice.
4. When recovery refuses restoration for safety, the runner does not write findings after that refusal to preserve a record; a scan record written before the refusal remains.
   *Refuted by:* the refusal results in an additional findings write.
5. When implement or repair restores findings, the same preservation and attribution rules apply, subject to criterion 1's exceptions (repair writes restoration notices and lines under `protect_lifecycle=True`, so it is covered; S-8 reading A, superseding S-4).
   *Refuted by:* either verb loses a genuine record or retains an attempt-authored edit in the same circumstances.
6. When implement or repair writes a runner record identical to one already written since that attempt's own snapshot, it is not appended a second time, including on an accepted attempt without a restore: the scans at `:12524`, `:12807` and the checkpoint scan at `:9865` leave one copy of the same skip record under one audit line (decisions.md Q-3: the criterion is limited to implement and repair). Records from earlier attempts or runs do not suppress a new one (S-9, reading B). A rolled-back attempt keeps one restoration line per distinct report: the line written at `:12883` survives the `CheckpointRolledBack` restore, and the line at `:12934` carries only the rollback's own part (`rollback_report` and `broken`), not the lifecycle report again (S-14).
   *Refuted by:* the same record appears twice for one implement or repair attempt; an attempt's own scan record is missing because an earlier attempt wrote the same text; or a rolled-back attempt shows the lifecycle report in two restoration lines, including when both reports are identical (decisions.md Q-4).

## Non-goals

Changing credential scanning policy, attempt acceptance, audit or scan record formats, or draft-verb scan recording is outside this change (decisions.md Q-3).

## Protected areas

The runner's recovery preflight and safety refusals retain their protective behavior; protected paths remain under the existing ownership rules.

## Definition of Done

- `make verify` green.
- No associated documents, models or ADRs beyond this change's artifacts.
- The protected areas retain their behavior and the non-goals remain unbuilt, shown by tests and the pull request's file list.
- The pull request closes bead `coding-harness-7awf` and its last commit carries `Closes-Bead: coding-harness-7awf`.
- Special runs: none.

## Open decisions

[DETAIL] Preserve trusted runner writes separately from attempt output and restore them through the shared recovery path; this reversible choice avoids trusting lines merely because they resemble a runner record. No maintainer decision is open.

[DETAIL] Spec-review S-1..S-6 (round 1, decided by the orchestrator under the bounded standing grant, 2026-11-28): S-1 reading B — every line the runner itself writes to findings.md (restoration notices and lines, scan and audit records, attempt records) is a runner-written record and survives subject to criterion 1's exceptions; model content is reverted. S-2 — every restoration is covered: `put_findings_back` on any failure (credential found, verifier refusal, any other failure), the parent-gone batch, and the `CheckpointRolledBack` restore, subject to criterion 1's exceptions, whether or not the attempt touched findings.md. S-3 — criterion 1 is checked on the file directly after the restore and before any later scan; the refuting test plants a record that the scan writes exactly once, so a re-append cannot hide the loss. S-4 — repair writes no scan record (`key = None`), so criterion 5 covers the draft and implement paths only; repair is named as out of scope for it. S-5 — a record the scan produced is written before the preflight, as today, and stays after a safety refusal (criterion 4 forbids only writes after the refusal). S-6 — a runner record identical to one already present after the restore is not appended a second time.

[DETAIL] Spec-review S-7..S-10 (round 2, orchestrator under the bounded standing grant, 2026-11-28): S-7 reading B — the rolled-back `fixed —` cells are excluded from preservation (criterion 1); the stamp follows the last runner write; S-8 reading A — repair stays in criterion 5, superseding S-4; S-9 reading B — duplicates are compared within one attempt's interval only (new criterion 6); S-10 — criterion 1 now covers restores of an untouched findings.md and is checked right after the restore.
