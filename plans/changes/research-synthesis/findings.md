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

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6578 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:5d9b8703e0964e4afc3588d037bd5f85acfa0e9d66e304bca65fbe96a1971eba

Spec review commit: 4dcf29ce22e9f5ca0875609a19317c48decb4ef0

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-10 | [AMBIGUITY] | SPEC | base | `spec.md`, criteria 4 and 16 | It is not settled whether the one-line summary of an incomplete run stands inside the `research-swarm/v2` run envelope. Inside: the marker lines surround it, so the block has at least three lines, and criterion 4's "spans multiple lines" can refute it. Outside: exactly one line is added, but a fresh run's brief strips only envelopes (`scripts/stage2_research_run.py:615`), so the earlier run's status and failed slots enter the new prompts, and the run store no longer finds its marker. Criterion 16 and decision S-6 settle this only for a synthesis, which criterion 1 gives to complete runs alone. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | `spec.md`, criteria 2 and 3 | A supported fact that cites one known and one unknown claim falls under both criteria. Reading A: the known claim's evidence is printed and the fact is also marked `no claim cited`, which is then false. Reading B: the marker replaces the evidence, and valid evidence is lost. The case is realistic: facts are free strings, and `validate_judge` does not check the claim IDs inside them. Decision S-3 repeats the wording without settling the mixed case. | Opus | in spec | — |
| S-12 | MAJOR | SPEC | base | `spec.md`, criteria 14 and 22 | Registry frontmatter makes every sidecar a new row in `plans/INDEX.md`, and the registry check blocks until the index is regenerated. The resume binding compares every tracked file except `research.md` (`changed_against_stored`). Case: an incomplete run publishes, `make index` runs, the result is committed, the run resumes. The binding reports `plans/INDEX.md` as changed and all valid work is repeated. That is the outcome criterion 14 forbids, but a test without an index passes. The spec does not say who regenerates the index or how the binding treats it. | Opus | in spec | — |
| S-13 | MAJOR | SPEC | base | `spec.md`, criteria 9, 11, 12 and 14 | Recovery from an interrupted publication is missing. If the `research.md` write fails after the sidecar is written, an orphan remains. The next run gets a new run ID and its own sidecar, so nothing ever references the old one. Criterion 11 then refuses the change permanently, and one refusal makes the `research-handoff` gate exit 3 for the whole tree. The spec does not say whether the runner deletes the orphan, adds its reference later, or leaves it to a person. It also does not say whether the runner, which must use the same reader, may start at all in this state, although criterion 14 expects the resume to reuse the work. | Opus | in spec | — |
| S-14 | MAJOR | SPEC | base | `spec.md`, criteria 6 and 9 | A fourth reader of the envelopes is not covered. `tests/test_provenance.py` scans every tracked Markdown file for undated journal citations and exempts run envelopes only in a change's `research.md`, and only when `parse_text` reads that file. Case: a report quotes an undated `docs/journal/handover/` path. Today it is exempt. In `research-evidence/<run>.md` it turns `make verify` red, and criterion 6 forbids changing the text. The exemption for the synthesis in `research.md` is also lost if `parse_text` refuses an envelope without a manifest. The builder would have to decide whether the exemption moves with the records. | Opus | in spec | — |
| S-15 | MAJOR | SPEC | base | `spec.md`, criteria 8, 14 and 15 | Criterion 15 does not say whether a frontmatter-only change makes a bound sidecar "changed". Criterion 8 protects the digest against stamping, but not the resume binding, which hashes the raw bytes of every file except `research.md`. Case: a run publishes before midnight, the commit the next day restamps `updated:`, and the resume then repeats all valid work. `decisions.md` points to the treatment of `research.md`, which ignores `updated:`, but no criterion carries that, and a test that changes any byte would enforce the opposite. | Opus | in spec | — |
| S-16 | MINOR | SPEC | base | `spec.md`, criteria 4 and 5 | Two slot outcomes fit neither "ran and failed" nor "never started" clearly. A `refused` slot was stopped by the leak check before launch: it may be the reason the run ended, yet it would only be counted, not named. A `cancelled` slot can have been running when the runner stopped it: it did not fail by itself, and it did start. The builder would have to choose where each one appears. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6579 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6580 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:e383a027a09f0d96dca519eede1f0653e103f8d30d5dcd29c34a954b0ee2e8cd

Spec review commit: dd0ca8aadb8012275cd4b5762dc8af9c5b2f0241

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-17 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 27 | "Republishes from the run store" has two readings. Reading A: the runner publishes the interrupted run itself, under its own run ID and status, without model calls. The run store cannot supply this alone: it holds slot results, but the audit lines exist only in memory and in the orphan sidecar, which the criterion removes first. Criterion 6 requires that audit text. Reading B: the runner starts a normal resume under a new run ID, reuses the stored slots and publishes that run. The interrupted run then never appears, an incomplete run makes new model calls, and a run with a refused slot cannot be recovered, because `resume_source` reuses nothing from it. | Opus | open | — |
| S-18 | MAJOR | SPEC | base | `spec.md`, criteria 15 and 27 | The two criteria conflict after an interrupted publication if recovery goes through resume. The resume binding is stored before `research.md` is written. Case: the binding names the sidecar, the sidecar is written, and the process dies before the reference lands. At the next start the runner removes the orphan (criterion 27). The bound sidecar is now missing, so criterion 15 forbids reuse and all valid work is repeated. The spec does not distinguish a sidecar that was never referenced from one deleted after publication. | Opus | open | — |
| S-19 | MAJOR | SPEC | base | `spec.md`, criteria 11 and 27 | The spec does not say what the runner does with an orphan that has no stored run. Criterion 11 names reference deletion as a second cause of orphans. A complete publication clears the run store, and the store is also separate for each worktree path. Case: someone deletes the reference of a complete run, or opens the change in another worktree, and then starts the runner. Removing every unreferenced sidecar with a report passes criterion 27, but it deletes the evidence from the worktree and nothing can republish it. | Opus | open | — |
| S-20 | [AMBIGUITY] | SPEC | base | `spec.md`, criteria 9, 10 and 15 | It is not settled what the runner does at its start when a referenced sidecar is missing or altered, for example because `research.md` was committed without it. Reading A: the runner uses the shared reader, which refuses (criteria 9 and 10), so the run stops before any model call until a person restores the file. Reading B: only reuse is refused (criterion 15), so a fresh run starts and repeats every model call. Its result lands in a change that the handoff gate still refuses to measure. Both readings satisfy criterion 15. | Opus | open | — |
