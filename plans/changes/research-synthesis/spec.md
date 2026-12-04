---
title: "Spec — research-synthesis"
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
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

1. When a complete swarm run is published, `research.md` contains a code-rendered synthesis of its supported facts with their existing claim IDs and sources, disagreements, gaps, open handoff items and all three comparisons, without an additional model call.
   *Refuted by:* An item, its claim ID or source is missing or changed, or rendering calls a model.
2. When an incomplete swarm run is published, `research.md` represents it on one line containing its status, failed slots, evidence path and digest.
   *Refuted by:* An incomplete run occupies multiple summary lines or omits any of those fields.
3. When a swarm run is published, its unchanged fenced records are preserved as plain text in `research-evidence/<run>.md` within the change folder.
   *Refuted by:* A record is altered, omitted, compressed, or stored at another path.
4. When a swarm run is published, `research.md` names its evidence path and SHA-256 digest of the evidence file bytes.
   *Refuted by:* The path is absent or the digest differs from the file's bytes.
5. When a consumer reads swarm records, the handoff gate, census and runner use one shared reader for inline records and referenced sidecars.
   *Refuted by:* A consumer uses independent record parsing or fails to read either supported form.
6. If a referenced sidecar is missing, altered, malformed, duplicated or outside the change's evidence directory, the reader refuses to measure it.
   *Refuted by:* Such evidence is silently accepted or ignored.
7. When an archived legacy change contains inline records, its handoff and census results remain equivalent to those before this change.
   *Refuted by:* A valid legacy publication loses its existing result or invalid records become valid.
8. When a run resumes, its binding includes the evidence bytes as well as the research bytes.
   *Refuted by:* A changed or missing bound sidecar is reused as though unchanged.
9. When the census reads a sidecar publication, it attributes the publication to the producing program and day carried by that evidence.
   *Refuted by:* The census reports another program or day, or misses the publication.
10. When a paid review diff is prepared, evidence sidecars are excluded before the diff size limit is applied.
    *Refuted by:* Evidence occupies the review diff or displaces another eligible change.
11. When a leak check runs, it scans the plain-text evidence sidecars.
    *Refuted by:* A known leak placed in a sidecar is missed.
12. When GitHub displays a change, evidence sidecars in active and archived change folders are marked generated.
    *Refuted by:* Either path form lacks the generated attribute.
13. When Markdown lint runs, evidence sidecars in active and archived change folders are excluded.
    *Refuted by:* A lint violation confined to either sidecar path is reported.
14. When a sidecar is created, it carries the required plans registry frontmatter with provenance `ai-drafted-reviewed`.
    *Refuted by:* The registry rejects its header or the provenance value differs.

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

[DETAIL] The synthesis groups items by their reconciliation category and preserves their source order: this is readable and can be revised without changing the contract. The phase-4 appetite is eight hours including repairs; neither input prescribes one.
