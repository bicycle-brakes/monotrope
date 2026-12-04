---
title: "Findings — research-synthesis"
category: findings
status: draft
implementation_status: none
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-0yui
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — research-synthesis

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1404 files, 6575 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6576 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:a3e08215f66d95a061d7d2dfa0d316a4fa877774d2921d961867045c12db5679

Spec review commit: a2c88f4614452fa6c7456baf8683b2abc00893d5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | BLOCKER | SPEC | base | Criteria 4, 6 and 14 | These three criteria together make every sidecar publication unreadable once its change is archived. Criterion 14 makes the sidecar a registry artefact. `scripts/archive_closed_changes.py` rewrites `status`, `implementation_status`, `updated` and `last_reviewed` in every registry artefact of the folder, nested files included. Criterion 4 digests the whole file, header included, so the digest no longer matches and criterion 6 refuses to measure. The folder also moves, so a repository-relative evidence path in `research.md` points to nothing. The `frontmatter-current` gate has the same effect earlier: a sidecar still uncommitted the day after publication is reported stale, and its `--stamp` repair changes the digested bytes. No criterion covers an archived sidecar publication; criterion 7 covers only legacy inline records. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | Criterion 13; Non-goals; `decisions.md`, "The Markdown gate stays as it is" | The spec and the decisions disagree on whether sidecars are linted. Reading A follows criterion 13: sidecars are excluded by some means other than `decisions/gates.yaml`, and their violations never appear. Reading B follows the decision: the gate stays as it is because it only reports, so its `**/*.md` glob keeps linting the sidecars and reports their violations. Reading B makes criterion 13 red. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | Criterion 1, "existing claim IDs and sources" | The reconciliation holds no sources: `supported_facts` is a list of prose strings that cite claim IDs. Reading A: the cited claim IDs are the sources, and each string is printed as it stands. Reading B: the renderer looks up every cited claim in the reports and prints its `evidence` entries (file references or URLs), which adds several sources per fact. The spec also does not say what happens to a fact that cites no claim ID or an unknown one. `validate_judge` accepts such a fact, because it checks only that each item is a string. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | Criterion 2, "failed slots" | Reading A: only slots that ran and failed. Reading B: every slot without a valid result, including those never started. In the measured example, run `78d86db6…` has one `failed` slot (`merge`) and 38 `not-started` slots, so the line names either 1 slot or 39. The spec also does not say whether a slot rescued by a correction or substitute counts, or whether optional free seats count. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | Criterion 8 | The criterion goes red only when a changed or missing sidecar is reused. It stays green if resume never reuses anything, and that is the likely default. The stored binding lists the files frozen before the run, so it lacks the sidecar that the run then publishes. `changed_against_stored` counts any path absent from the stored binding as changed, so the next run would report "binding changed" and repeat every model call. No criterion requires that an incomplete run with an unchanged sidecar can still be resumed. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | Criterion 5 | The spec does not say what marks a swarm publication in `research.md` once the records have moved, and two readers outside the three named consumers depend on the current marker. First, `scripts/stage2_research_store.py` (lines 453 and 571) looks for `research-swarm/v2 run <id> -->` in `research.md` to decide whether a run was published. Without it, a published complete run counts as unpublished and can be resumed. Second, `BLOCK` in `scripts/stage2_research_run.py` removes earlier run envelopes from the brief of a fresh run. A synthesis outside such an envelope would show earlier conclusions to seats that should research independently. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | Criteria 3, 4 and 6 | The spec does not cover a sidecar that `research.md` does not reference, or a publication interrupted between its two files. Today one atomic replacement publishes everything. With two files, a crash leaves either a reference without a file, which criterion 6 refuses to measure, or a sidecar without a reference, which no criterion mentions. Deleting the reference line has the second effect too: if the reader then finds no runs, the handoff gate reports the change as "exempt - legacy" although its evidence and open items are still on disk. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | Criterion 3; criterion 9 | Only the fenced records must be preserved, but a run envelope holds more: the `## Research swarm — <day>` heading, the public topic, the audit list and the status line. An implementation that drops the audit list passes every criterion. The heading also carries the day the census reads today. The sidecar's new header adds other dates, and the spec does not say which one is the publication day. They differ when a run is resumed on a later day, because the heading keeps the original day. | Opus | in spec | — |
| S-9 | MINOR | SPEC | base | Criterion 1; criterion 5 | Judge prose currently sits inside JSON fences, where its line breaks are escaped. The synthesis puts it into `research.md` as live Markdown, next to a new kind of evidence reference. The spec does not say whether model text that contains a run marker, a record fence or an evidence reference is made inert. `quote_research_records` does this today for a single explorer's answer, for run markers and record fences only. Criterion 1 counts a changed item as a failure, so the implementer would have to choose between the two. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6577 commits, 12 rules.
