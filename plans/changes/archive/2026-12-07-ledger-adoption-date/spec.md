---
title: "Spec — ledger-adoption-date"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-64fa
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, gates]
class: bounded
appetite: 2
adr_files: []
---

# Spec — ledger-adoption-date

The criterion ledger gate uses each repository's recorded adoption date for its archive exemption (bead `coding-harness-64fa`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-28, research found that `scripts/check_criterion_ledger.py` hard-codes 2026-10-11, while `decisions/adoption.yaml` records 2026-10-29 for this gate. The existing adoption reader already checks that repository-specific record, but this gate does not use it. The earlier hard-coded boundary incorrectly holds archive plans without a ledger dated 2026-10-11 through 2026-10-28 under the recorded policy.

## Acceptance criteria

1. When the gate measures a repository, it uses that repository's recorded `criterion-ledger` adoption date as its exclusive archive exemption boundary.
   *Refuted by:* changing the recorded date leaves the boundary unchanged, or a ledgerless archived plan dated on the recorded day is exempt.
2. When an archived plan has no ledger and its front matter holds exactly one line that is, in full, `date: YYYY-MM-DD` (no quotes, nothing after the date, a trailing comment included) with a real calendar date before the recorded adoption date, the gate exempts it. Other header lines, a quoted `date: "…"` line among them, are not date lines and neither exempt nor count against the one date line; this is the gate's existing line rule, unchanged except for the boundary (S-6).
   *Refuted by:* such a plan is reported missing its ledger, or a plan with one such line beside a quoted `date:` line is not exempt.
3. When an archived plan has no ledger and its front matter holds no line of the exact form of criterion 2 (its only date is quoted, commented, or under another key), an impossible calendar date, or two or more lines of that form, the gate does not exempt it.
   *Refuted by:* one of those plans is exempted.
4. When a live plan has no ledger, the gate reports it regardless of its date.
   *Refuted by:* a live plan before the adoption day is exempt.
5. When an archived plan has a ledger, the gate checks it regardless of its date.
   *Refuted by:* an old archived ledger with a missing test is ignored.
6. If the adoption record or the gate's entry cannot be read as a valid recorded date, the gate reports not measured with the record's remedy and exits 3. The existing root checks (a root that is not a directory, without `plans/changes/`, or whose `plans/changes/` cannot be listed) run first and keep their own diagnostics; the record check runs only after them and before any plan is measured, so an unreadable record prints only the not-measured line with its remedy and lists no plan findings (S-3, S-5 reading A).
   *Refuted by:* a missing, unreadable, malformed, absent, quoted or impossible entry is accepted, or the diagnostic or exit differs; or a root without `plans/changes/` reports the adoption-record remedy instead of its own diagnostic; or ledger findings are listed although the record could not be read.
7. When the gate reports its exemption summary, it names the recorded adoption date.
   *Refuted by:* the summary names the old constant or another date.
8. When the workflow describes the exemption, the "Criterion tests" row of `docs/WORKFLOW.md` names the source (the `criterion-ledger` entry of `decisions/adoption.yaml`), this repository's current value 2026-10-29, and that changing it takes a decision pull request (S-1 reading A).
   *Refuted by:* the row names the old date 2026-10-11 as the boundary, omits the source file, omits the current value, or omits the decision requirement (S-2).

9. When the gate's own prose describes the exemption, the module docstring and the `exempt_by_date` docstring of `scripts/check_criterion_ledger.py` name the recorded adoption date from `decisions/adoption.yaml` as the boundary, not a fixed date (S-7).
   *Refuted by:* either docstring names 2026-10-11 or another fixed date as the boundary, does not name the `criterion-ledger` entry of `decisions/adoption.yaml` as the source of the boundary, or still cites `decisions.md` Q-2 as the source of the date (S-8).

## Non-goals

Changing adoption dates, the exemption rules apart from their date source, other gates, gate configuration, or historical ADR decisions is outside this change. This bounded change has no design phase or ADR draft.

## Protected areas

`decisions/adoption.yaml` holds the maintainer's recorded dates; this change reads it without editing it. Historical ADRs record decisions at their time and are not amended here.

## Definition of Done

- `make verify` green; `docs/WORKFLOW.md` moves with the code and tests.
- The pull request states that using 2026-10-29 expands the exemption to ledgerless archived plans dated 2026-10-11 through 2026-10-28, and that a repository whose `decisions/adoption.yaml` has no `criterion-ledger` entry now gets exit 3 from this blocking gate instead of being measured against the constant (S-4).
- Protected areas and non-goals remain untouched, as shown by the pull request's file list.
- The pull request closes bead `coding-harness-64fa` and its last commit carries `Closes-Bead: coding-harness-64fa`.
- Special runs: none.

## Open decisions

[DETAIL] Keep historical ADR wording intact: it describes the earlier arrangement, while the current workflow states the operative rule. This avoids treating a bounded fix as an ADR change. No maintainer decision is open.
