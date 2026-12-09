---
title: "Spec — research-synthesis"
status: accepted
implementation_status: done
date: 2026-12-04
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-0yui
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research]
class: bounded
appetite: 8
adr_files: []
---

# Spec — research-synthesis

A research publication exposes its useful reconciliation without burying it in evidence, while retaining verifiable records (bead `coding-harness-0yui`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At the exploration recorded on 2026-12-04, the detached-job-launcher research was 65,590 lines; three incomplete runs contributed about 33,500 lines, obscuring the reconciliation (`research.md`, “The measured example”).
- At that exploration, the handoff gate, census and runner used separate envelope readers; the paid review diff included all evidence and could exhaust its 4,000-line limit (`research.md`, “Three readers” and “Exclusion mechanisms”).

## Acceptance criteria

1. When a complete swarm run is published, `research.md` contains a code-rendered synthesis of its supported facts, disagreements, gaps, open handoff items and three comparisons without an additional model call.
   *Refuted by:* An item is omitted or altered beyond making control syntax inert, or rendering calls a model.
2. When a supported fact cites known claims, the synthesis prints each cited claim ID and its report evidence entries below the fact.
   *Refuted by:* A cited ID or evidence entry is missing or changed.
3. If a supported fact cites no claim, the synthesis prints the fact and marks it `no claim cited`.
   *Refuted by:* The fact is omitted or lacks the marker.
4. When an incomplete run is published, `research.md` summarizes it on one line with status, failed slots, count of not-completed slots, evidence path and digest inside the run envelope, excluding the two marker lines from the one-line count.
   *Refuted by:* The summary spans multiple lines or omits a field.
5. When failed slots are summarized, unrescued slots that ran and failed and slots refused before launch are named, with refused slots identified as `refused`, excluding optional free seats.
   *Refuted by:* A rescued or optional free slot is named, or an eligible failed or refused slot is omitted or mislabelled.
6. When a run is published, its complete original envelope, including unchanged fenced records, heading, audit and status line, is preserved as plain text in `research-evidence/<run>.md`.
   *Refuted by:* Any envelope content is lost or changed, compressed, or stored elsewhere.
7. When a run is published, `research.md` references its sidecar by a path relative to the change folder and a SHA-256 digest of the complete original envelope bytes, excluding the sidecar frontmatter.
   *Refuted by:* The reference is missing, resolves differently after the folder moves, or its digest does not match the envelope bytes.
8. When the sidecar frontmatter is stamped or the change is archived, the referenced envelope remains readable and its digest remains valid.
   *Refuted by:* A header update or folder move makes an unchanged envelope fail validation.
9. When swarm records are read, the handoff gate, census and runner use one shared reader for inline records and referenced sidecars.
   *Refuted by:* A consumer bypasses the shared reader or rejects either supported form.
10. If a referenced sidecar is missing, altered, malformed, duplicated or outside the change evidence directory, the reader refuses to measure it.
   *Refuted by:* Such evidence is silently accepted or ignored.
11. If an evidence sidecar has no reference in `research.md`, the reader refuses to measure and identifies the sidecar.
   *Refuted by:* The orphan is ignored, including after interrupted publication or reference deletion.
12. When a run is published, its sidecar is written before the `research.md` reference.
   *Refuted by:* A reference becomes visible before its sidecar.
13. When an archived legacy change contains inline records, its handoff and census results remain equivalent to those before this change.
   *Refuted by:* A valid legacy publication loses its existing result or invalid records become valid.
14. When an incomplete run resumes with unchanged research and its own published sidecar, the unchanged sidecar does not prevent reuse of valid prior work.
   *Refuted by:* The run repeats valid work solely because its own unchanged sidecar was published.
15. If a referenced sidecar is changed or missing when the runner starts, it stops before any model call and names the file; resume never reuses the run as though its evidence were unchanged.
   *Refuted by:* The run calls a model, or reuses prior work, despite changed or missing envelope bytes.
16. When a synthesis or incomplete summary is published, it remains inside the existing `research-swarm/v2` run envelope in `research.md`.
   *Refuted by:* The run store cannot recognize the publication or a fresh run brief includes the earlier synthesis.
17. When model text is rendered into the synthesis, embedded run markers, record fences and evidence references are made inert.
   *Refuted by:* Model text is interpreted as publication control syntax.
18. When the census reads a sidecar publication, it attributes the publication to the producing program and publication day named by the evidence envelope heading.
   *Refuted by:* The census misses the publication or reports a different program or day.
19. When a paid review diff is prepared, evidence sidecars are excluded before the diff size limit is applied.
   *Refuted by:* Evidence occupies the review diff or displaces another eligible change.
20. When a leak check runs, it scans the plain-text evidence sidecars.
   *Refuted by:* A known leak placed in a sidecar is missed.
21. When GitHub displays a change, evidence sidecars in active and archived change folders are marked generated.
   *Refuted by:* Either path form lacks the generated attribute.
22. When a sidecar is created, it carries the required plans registry frontmatter with provenance `ai-drafted-reviewed`.
   *Refuted by:* The registry rejects its header or the provenance value differs.
23. When a supported fact cites an unknown claim, the synthesis names that claim as unknown while retaining evidence for any known cited claims.
   *Refuted by:* An unknown ID is not identified, known evidence is lost, or a mixed citation is labelled `no claim cited`.
24. When an incomplete run is summarized, cancelled and never-started slots are counted as not completed, excluding optional free seats.
   *Refuted by:* Either outcome is omitted from the count or an optional free seat is counted.
25. When a sidecar publication changes the plans registry, the runner regenerates `plans/INDEX.md` as part of publication.
   *Refuted by:* The registry check reports a stale index immediately after publication.
26. When a run resumes, changes to generated `plans/INDEX.md` or sidecar frontmatter alone do not prevent reuse of valid prior work.
   *Refuted by:* Regenerating the index or restamping a header alone causes valid work to be repeated.
27. When the runner next starts for a change after an interrupted publication left an unreferenced sidecar, it adds the missing reference to `research.md`, reports this and deletes nothing.
   *Refuted by:* The orphan permanently blocks recovery, the sidecar is deleted, or the reference returns without a report.
28. When provenance checks inspect research evidence and synthesis envelopes, the existing exemption for undated journal citations inside run envelopes applies to both.
   *Refuted by:* A previously exempt citation in either location causes the provenance check to fail.

## Non-goals

- Migrating legacy inline records, changing swarm model policy, or adding a model call for synthesis.
- Changing the Markdown gate declaration, provenance policy, or the plans registry's requirements.

## Protected areas

Customer material is out of bounds. Maintainer-reserved policy files are unchanged; held implementation paths are assigned to the orchestrator in the plan.

## Definition of Done

- `make verify` green; the pull request identifies the verification commit.
- `docs/WORKFLOW.md` and `prompts/01-explore.md` move with the code; no ADR changes.
- The pull request file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes `coding-harness-0yui` and its last commit carries `Closes-Bead: coding-harness-0yui`.
- Special runs: none.

## Open decisions

[DETAIL] The synthesis groups items by their reconciliation category and preserves their source order: this is readable and can be revised without changing the contract. The digest covers the envelope without frontmatter and paths are relative to the change folder so stamping and archiving preserve evidence identity. The phase-4 appetite is eight hours including repairs; neither input prescribes one. Round-2 details follow the recorded resolutions in `decisions.md`: the summary remains inside its envelope; mixed citations retain known evidence; refused and cancelled slots are distinguished; the generated index and frontmatter do not invalidate resume; orphan recovery uses the run store; and the citation exemption follows the records.
