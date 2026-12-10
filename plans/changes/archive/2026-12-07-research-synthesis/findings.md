---
title: "Findings — research-synthesis"
category: findings
status: accepted
implementation_status: done
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-07
updated: 2026-12-07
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
| S-17 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 27 | "Republishes from the run store" has two readings. Reading A: the runner publishes the interrupted run itself, under its own run ID and status, without model calls. The run store cannot supply this alone: it holds slot results, but the audit lines exist only in memory and in the orphan sidecar, which the criterion removes first. Criterion 6 requires that audit text. Reading B: the runner starts a normal resume under a new run ID, reuses the stored slots and publishes that run. The interrupted run then never appears, an incomplete run makes new model calls, and a run with a refused slot cannot be recovered, because `resume_source` reuses nothing from it. | Opus | answered — Q-1 (decisions.md, maintainer 2026-12-04) | — |
| S-18 | MAJOR | SPEC | base | `spec.md`, criteria 15 and 27 | The two criteria conflict after an interrupted publication if recovery goes through resume. The resume binding is stored before `research.md` is written. Case: the binding names the sidecar, the sidecar is written, and the process dies before the reference lands. At the next start the runner removes the orphan (criterion 27). The bound sidecar is now missing, so criterion 15 forbids reuse and all valid work is repeated. The spec does not distinguish a sidecar that was never referenced from one deleted after publication. | Opus | answered — [DETAIL] settled by Q-1 (decisions.md) | — |
| S-19 | MAJOR | SPEC | base | `spec.md`, criteria 11 and 27 | The spec does not say what the runner does with an orphan that has no stored run. Criterion 11 names reference deletion as a second cause of orphans. A complete publication clears the run store, and the store is also separate for each worktree path. Case: someone deletes the reference of a complete run, or opens the change in another worktree, and then starts the runner. Removing every unreferenced sidecar with a report passes criterion 27, but it deletes the evidence from the worktree and nothing can republish it. | Opus | answered — [DETAIL] settled by Q-1 (decisions.md) | — |
| S-20 | [AMBIGUITY] | SPEC | base | `spec.md`, criteria 9, 10 and 15 | It is not settled what the runner does at its start when a referenced sidecar is missing or altered, for example because `research.md` was committed without it. Reading A: the runner uses the shared reader, which refuses (criteria 9 and 10), so the run stops before any model call until a person restores the file. Reading B: only reuse is refused (criterion 15), so a fresh run starts and repeats every model call. Its result lands in a change that the handoff gate still refuses to measure. Both readings satisfy criterion 15. | Opus | answered — Q-2 (decisions.md, maintainer 2026-12-04) | — |

Stage-2 call, 2026-12-05: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6670 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `.gitattributes` +4 -0
> - `plans/changes/research-synthesis/plan.md` +28 -28
> - `scripts/check_research_handoff.py` +20 -367
> - `scripts/plans_registry.py` +13 -7
> - `scripts/research_census.py` +26 -4
> - `scripts/research_records.py` +596 -0
> - `scripts/stage2.py` +21 -2
> - `scripts/stage2_research_run.py` +485 -26
> - `scripts/stage2_research_snapshot.py` +143 -4
> - `scripts/stage2_research_store.py` +80 -9
> - `tests/test_provenance.py` +38 -10
> - `tests/test_research_synthesis.py` +921 -0
> - `tests/test_stage2_swarm.py` +66 -37
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed `scripts/check_research_handoff.py`, `scripts/research_records.py`, `scripts/stage2_research_run.py`, `scripts/stage2_research_snapshot.py`, `scripts/stage2_research_store.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_swarm.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2_research_run.py:486:14: PTH123 `open()` should be replaced by `Path.open()`
>     |
> 484 |     temporary = path.with_name(f"{path.name}.tmp-{secrets.token_hex(6)}")
> 485 |     try:
> 486 |         with open(temporary, "wb") as handle:
>     |              ^^^^ PTH123
> 487 |             handle.write(data)
> 488 |             handle.flush()
>     |
>
> scripts/stage2_research_run.py:490:9: PTH105 `os.replace()` should be replaced by `Path.replace()`
>     |
> 488 |             handle.flush()
> 489 |             os.fsync(handle.fileno())
> 490 |         os.replace(temporary, path)
>     |         ^^^^^^^^^^ PTH105
> 491 |     except BaseException:
> 492 |         temporary.unlink(missing_ok=True)
>     |
>
> tests/test_research_synthesis.py:862:5: F841 Local variable `end` is assigned to but never used
>     |
> 860 |     new_before = new_sidecar.read_bytes()
> 861 |     start = text.index(f"<!-- research-swarm/v2 run {new_run} -->")
> 862 |     end = text.index("<!-- /research-swarm/v2 -->", start) + len("<!-- /research-swarm/v2 -->")
>     |     ^^^ F841
> 863 |     sworld.research.write_text(text[:start].rstrip("\n") + "\n", encoding="utf-8")
> 864 |     capsys.readouterr()
>     |
>     = help: Remove assignment to unused variable `end`
>
> tests/test_stage2_swarm.py:2885:5: F841 Local variable `text` is assigned to but never used
>      |
> 2883 |     sworld.complete()
> 2884 |     assert sworld.run() == 0
> 2885 |     text = sworld.research.read_text(encoding="utf-8")
>      |     ^^^^ F841
> 2886 |     block = json.loads(
> 2887 |         re.search(r"```research-swarm/v2 reconciliation\n(.*?)\n```", evidence_of(sworld), re.S).group(1)
>      |
>      = help: Remove assignment to unused variable `text`
>
> Found 4 errors.
> No fixes available (2 hidden fixes can be enabled with the `--unsafe-fixes` option).
> ````

Stage-2 call, 2026-12-05: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1417 files, 6677 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/research-synthesis/plan.md` +28 -28
> - `scripts/research_records.py` +7 -2
> - `scripts/stage2_research_run.py` +2 -2
> - `tests/test_research_synthesis.py` +29 -17
> - `tests/test_stage2_swarm.py` +0 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_research_synthesis.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> swarm: eleven reconciled topics appended to plans/changes/demo/research.md · run 3adc262f92b682a2aeedef482f534b46
> =========================== short test summary info ============================
> FAILED tests/test_research_synthesis.py::test_complete_synthesis - AssertionE...
> FAILED tests/test_research_synthesis.py::test_publication_regenerates_index
> FAILED tests/test_research_synthesis.py::test_resume_changed[missing] - FileN...
> FAILED tests/test_research_synthesis.py::test_resume_unchanged - assert (None)
> FAILED tests/test_research_synthesis.py::test_resume_changed[changed] - FileN...
> FAILED tests/test_research_synthesis.py::test_synthesis_envelope - AssertionE...
> FAILED tests/test_research_synthesis.py::test_orphan_reference_is_restored - ...
> FAILED tests/test_stage2_swarm.py::test_only_the_runner_appends_research - At...
> FAILED tests/test_stage2_swarm.py::test_swarm_publication_corrects_research_provenance
> FAILED tests/test_stage2_swarm.py::test_volatile_fact_governance_remains_a_human_proposal
> ERROR tests/test_research_synthesis.py::test_resume_after_index_and_header_updates
> 10 failed, 52 passed, 1 error in 51.94s
> ```

Stage-2 call, 2026-12-05: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1417 files, 6680 commits, 12 rules.

Stage-2 call, 2026-12-05: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6683 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `.gitattributes` +4 -0
> - `plans/changes/research-synthesis/plan.md` +28 -28
> - `scripts/check_research_handoff.py` +58 -79
> - `scripts/ci_gates.py` +4 -0
> - `scripts/plans_registry.py` +13 -7
> - `scripts/research_census.py` +15 -4
> - `scripts/research_records.py` +297 -0
> - `scripts/stage2.py` +42 -1
> - `scripts/stage2_research_run.py` +364 -21
> - `scripts/stage2_research_snapshot.py` +73 -4
> - `tests/test_provenance.py` +17 -4
> - `tests/test_research_synthesis.py` +698 -0
> - `tests/test_stage2_swarm.py` +80 -51
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/research_records.py`, `scripts/stage2.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_swarm.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_research_synthesis.py:44:1: E402 Module level import not at top of file
>    |
> 42 |       store_dir,
> 43 |   )
> 44 | / from test_stage2_swarm import (
> 45 | |     status_line as published_status_line,
> 46 | | )
>    | |_^ E402
> 47 |
> 48 |   RUN = "cd" * 16
>    |
>
> Found 1 error.
> ```

Stage-2 call, 2026-12-05: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1417 files, 6695 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/research-synthesis/plan.md` +28 -28
> - `tests/test_research_synthesis.py` +2 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> 211 | def test_sidecar_envelope(sworld: SwarmWorld) -> None:
>     |                           ^^^^^^ F811
> 212 |     # Criterion 6. Planted fault: envelope content is lost, changed, compressed or stored elsewhere.
> 213 |     sworld.complete()
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:360:28: F811 Redefinition of unused `sworld` from line 43
>     |
> 360 | def test_publication_order(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
>     |                            ^^^^^^ F811
> 361 |     # Criterion 12. Planted fault: the reference becomes visible before its sidecar exists on disk.
> 362 |     seen: list[str] = []
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:399:27: F811 Redefinition of unused `sworld` from line 43
>     |
> 399 | def test_resume_unchanged(sworld: SwarmWorld) -> None:
>     |                           ^^^^^^ F811
> 400 |     # Criterion 14. Planted fault: a run repeats valid work because its own published sidecar exists.
> 401 |     sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]})
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:415:25: F811 Redefinition of unused `sworld` from line 43
>     |
> 415 | def test_resume_changed(sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]) -> None:
>     |                         ^^^^^^ F811
> 416 |     # Criterion 15. Planted fault: a run starts calls or reuses work on changed or missing evidence bytes.
> 417 |     fault = {"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]}
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:442:29: F811 Redefinition of unused `sworld` from line 43
>     |
> 442 | def test_synthesis_envelope(sworld: SwarmWorld) -> None:
>     |                             ^^^^^^ F811
> 443 |     # Criterion 16. Planted fault: the store misses the publication, or a fresh brief carries the synthesis.
> 444 |     sworld.complete()
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:486:29: F811 Redefinition of unused `sworld` from line 43
>     |
> 486 | def test_census_attribution(sworld: SwarmWorld) -> None:
>     |                             ^^^^^^ F811
> 487 |     # Criterion 18. Planted fault: the census misses the sidecar publication or names another program/day.
> 488 |     sworld.complete()
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:623:40: F811 Redefinition of unused `sworld` from line 43
>     |
> 623 | def test_publication_regenerates_index(sworld: SwarmWorld) -> None:
>     |                                        ^^^^^^ F811
> 624 |     # Criterion 25. Planted fault: publication leaves the generated plans index stale.
> 625 |     (sworld.root / "plans" / "INDEX.md").write_text("stale\n", encoding="utf-8")
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:633:48: F811 Redefinition of unused `sworld` from line 43
>     |
> 633 | def test_resume_after_index_and_header_updates(sworld: SwarmWorld) -> None:
>     |                                                ^^^^^^ F811
> 634 |     # Criterion 26. Planted fault: regenerating the index or restamping a header repeats valid work.
> 635 |     sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]})
>     |
>     = help: Remove definition: `sworld`
>
> tests/test_research_synthesis.py:651:39: F811 Redefinition of unused `sworld` from line 43
>     |
> 651 | def test_orphan_reference_is_restored(sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]) -> None:
>     |                                       ^^^^^^ F811
> 652 |     # Criterion 27. Planted fault: an interrupted publication blocks recovery, deletes, or restores silently.
> 653 |     sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]})
>     |
>     = help: Remove definition: `sworld`
>
> Found 11 errors.
> ```

Stage-2 call, 2026-12-05: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1417 files, 6695 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_research_synthesis.py` +4 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_research_synthesis.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> =========================== short test summary info ============================
> FAILED tests/test_research_synthesis.py::test_relative_reference_digest - Typ...
> FAILED tests/test_research_synthesis.py::test_invalid_sidecars - TypeError: c...
> FAILED tests/test_research_synthesis.py::test_archive_and_stamp - TypeError: ...
> FAILED tests/test_research_synthesis.py::test_shared_reader - TypeError: cann...
> FAILED tests/test_research_synthesis.py::test_incomplete_summary - research_r...
> FAILED tests/test_research_synthesis.py::test_publication_order - research_re...
> FAILED tests/test_research_synthesis.py::test_synthesis_envelope - research_r...
> FAILED tests/test_research_synthesis.py::test_sidecar_header - AssertionError...
> FAILED tests/test_research_synthesis.py::test_resume_unchanged - research_rec...
> FAILED tests/test_research_synthesis.py::test_publication_regenerates_index
> FAILED tests/test_research_synthesis.py::test_complete_synthesis - research_r...
> FAILED tests/test_research_synthesis.py::test_sidecar_envelope - research_rec...
> FAILED tests/test_stage2_swarm.py::test_all_outputs_scrub_every_used_credential
> FAILED tests/test_research_synthesis.py::test_resume_changed - research_recor...
> FAILED tests/test_research_synthesis.py::test_census_attribution - research_r...
> FAILED tests/test_research_synthesis.py::test_resume_after_index_and_header_updates
> FAILED tests/test_stage2_swarm.py::test_failed_free_seat_is_named_without_failing_completion
> FAILED tests/test_stage2_swarm.py::test_claude_finder_audit_reports_final_outcome
> FAILED tests/test_stage2_swarm.py::test_claude_finder_stdout_excludes_envelope_on_all_paths[no-structured]
> FAILED tests/test_stage2_swarm.py::test_claude_finder_stdout_excludes_envelope_on_all_paths[failed]
> FAILED tests/test_stage2_swarm.py::test_claude_finder_stdout_excludes_envelope_on_all_paths[half-envelope]
> FAILED tests/test_research_synthesis.py::test_orphan_reference_is_restored - ...
> FAILED tests/test_research_synthesis.py::test_journal_citation_exemption - Ty...
> FAILED tests/test_stage2_swarm.py::test_a_judge_answer_with_unhashable_members_is_a_malformed_contribution[unhashable-verdict]
> FAILED tests/test_stage2_swarm.py::test_failed_pi_calls_preserve_partial_evidence[nonzero-repository]
> FAILED tests/test_stage2_swarm.py::test_a_leak_in_the_first_prompt_starts_no_model
> FAILED tests/test_stage2_swarm.py::test_claude_finder_stdout_excludes_envelope_on_all_paths[success]
> FAILED tests/test_stage2_swarm.py::test_a_finder_output_survives_a_failed_terminal_write
> FAILED tests/test_stage2_swarm.py::test_concurrent_slots_keep_distinct_audits_and_outcomes
> FAILED tests/test_stage2_swarm.py::test_failed_pi_calls_preserve_partial_evidence[timeout-online]
> FAILED tests/test_stage2_swarm.py::test_filtered_finder_output_survives_failed_terminal_write
> FAILED tests/test_stage2_swarm.py::test_failed_pi_calls_preserve_partial_evidence[nonzero-online]
> FAILED tests/test_stage2_swarm.py::test_failed_pi_calls_preserve_partial_evidence[empty-online]
> FAILED tests/test_stage2_swarm.py::test_a_judge_answer_with_unhashable_members_is_a_malformed_contribution[unhashable-claims]
> FAILED tests/test_stage2_swarm.py::test_every_failed_slot_keeps_partial_output_before_cleanup
> FAILED tests/test_stage2_swarm.py::test_a_receipt_without_output_survives_a_complete_run
> FAILED tests/test_stage2_swarm.py::test_finder_filtered_record_is_reused_on_resume
> FAILED tests/test_stage2_swarm.py::test_failed_pi_calls_preserve_partial_evidence[empty-repository]
> FAILED tests/test_stage2_swarm.py::test_failed_pi_calls_preserve_partial_evidence[timeout-repository]
> FAILED tests/test_stage2_swarm.py::test_finder_filtered_entries_stay_out_of_map_gaps
> FAILED tests/test_stage2_swarm.py::test_finder_filtered_gaps_are_published - ...
> FAILED tests/test_stage2_swarm.py::test_leak_block_cancels_queued_dispatch - ...
> FAILED tests/test_stage2_swarm.py::test_filtered_success_partial_fence_omits_raw_answer[pi-finders-0-1]
> FAILED tests/test_stage2_swarm.py::test_finder_first_answer_filters_without_retry
> FAILED tests/test_stage2_swarm.py::test_finder_resume_reuses_filtered_claude_with_old_version
> FAILED tests/test_stage2_swarm.py::test_given_and_suggested_neighbours_keep_their_provenance
> FAILED tests/test_stage2_swarm.py::test_map_resolution_excludes_unresolved_and_inserts_given_neighbours
> FAILED tests/test_stage2_swarm.py::test_no_call_starts_once_the_run_deadline_is_spent
> FAILED tests/test_stage2_swarm.py::test_preparatory_failure_prevents_dependent_stages[finder-exit]
> FAILED tests/test_stage2_swarm.py::test_only_the_runner_appends_research - re...
> FAILED tests/test_stage2_swarm.py::test_filtered_success_partial_fence_omits_raw_answer[claude-finders-0-3]
> FAILED tests/test_stage2_swarm.py::test_preparatory_failure_prevents_dependent_stages[finder-bad-json]
> FAILED tests/test_stage2_swarm.py::test_required_slots_precede_free_and_reserve_judge_time[None]
> FAILED tests/test_stage2_swarm.py::test_preparatory_failure_prevents_dependent_stages[merge-exit]
> FAILED tests/test_stage2_swarm.py::test_neighbour_artifacts_normalize_to_change_specs_or_no_spec_gaps
> FAILED tests/test_stage2_swarm.py::test_model_scores_name_the_claims_they_count
> FAILED tests/test_stage2_swarm.py::test_required_slots_are_dispatched_before_any_free_slot
> FAILED tests/test_stage2_swarm.py::test_preparatory_failure_prevents_dependent_stages[sentence-exit]
> FAILED tests/test_stage2_swarm.py::test_swarm_publication_corrects_research_provenance
> FAILED tests/test_stage2_swarm.py::test_research_carries_practice_architecture_and_adjacent_spec_comparisons
> FAILED tests/test_stage2_swarm.py::test_required_slots_precede_free_and_reserve_judge_time[5.0]
> FAILED tests/test_stage2_swarm.py::test_the_inventory_is_persisted_in_the_fenced_run_block
> FAILED tests/test_stage2_swarm.py::test_report_template_refuses_missing_fields_and_eighth_claim
> FAILED tests/test_stage2_swarm.py::test_topic_report_refuses_ambiguous_or_malformed_objects[duplicate-keys-<lambda>]
> FAILED tests/test_stage2_swarm.py::test_topic_correction_audit_names_the_corrected_attempt
> FAILED tests/test_stage2_swarm.py::test_topic_correction_keeps_security_and_time_boundaries
> FAILED tests/test_stage2_swarm.py::test_topic_correction_persists_attempts_and_resumes_final_report
> FAILED tests/test_stage2_swarm.py::test_topic_report_refuses_ambiguous_or_malformed_objects[non-finite-<lambda>]
> FAILED tests/test_stage2_swarm.py::test_topic_report_refuses_ambiguous_or_malformed_objects[two-fences-<lambda>]
> FAILED tests/test_stage2_swarm.py::test_topic_report_refuses_ambiguous_or_malformed_objects[truncated-<lambda>]
> FAILED tests/test_stage2_swarm.py::test_unresolved_dissent_and_human_questions_survive_reconciliation
> FAILED tests/test_stage2_swarm.py::test_topic_report_refuses_ambiguous_or_malformed_objects[malformed-json-<lambda>]
> FAILED tests/test_stage2_swarm.py::test_volatile_fact_governance_remains_a_human_proposal
> FAILED tests/test_stage2_swarm.py::test_unsupported_claims_are_retained_and_report_requires_evidence
> FAILED tests/test_stage2_swarm.py::test_wrapped_and_corrected_seats_complete_explore
> 75 failed, 11 passed in 68.62s (0:01:08)
> ```

Stage-2 call, 2026-12-05: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05 · leak check clean over 1417 files, 6709 commits, 12 rules.

> Attempt 1 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2_research_run.py` +26 -1
> - `tests/test_stage2_swarm.py` +5 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_atomic_test_log.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_standin_call_counter.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>     ) -> None:
>         """Warnings first emitted at dispatch survive each caller, including midnight and changed day counts."""
>         world = request.getfixturevalue("sworld" if preparation == "research-run" else "world")
>         if preparation == "research-run":
>             world.complete()
>             prepare = world.run
>             model = "mimo-v2.6-pro"
>         elif preparation == "review":
>             world.write_record([("L1-1", FIXED, "no")], state=loop_state(("free",)))
>             world.script(pi=[{"stdout": rows(1)}] * 3)
>     
>             def prepare():
>                 return world.run("review-loop")
>     
>             model = TEST_LADDER[0]
>         elif preparation == "research":
>             from test_stage2_research_availability import Fixture
>     
>             fx = Fixture(world, monkeypatch)
>             prepare, read_receipt = fx.prepare, fx.receipt
>             model = "deepseek-v4.1-flash"
>         else:
>             enable(world)
>     
>             def prepare():
>                 return world.run("prepare-loop")
>     
>             def read_receipt():
>                 return receipt(world)
>     
>             model = TEST_LADDER[0]
>         set_terms(world, model, valid_until=expiry)
>         day = dt.date(2026, 10, 27)
>         monkeypatch.setattr(stage2, "terms_today", lambda: day)
>         dispatch = stage2.dispatch_go
>     
>         def cross_midnight(root, ident, send, *args, **kwargs):
>             nonlocal day
>             if ident == model:
>                 day = dt.date(2026, 10, 28)
>             result = dispatch(root, ident, send, *args, **kwargs)
>             # By evidence creation even this dispatch's warning is out of date:
>             # recomputing only at the end cannot recover what was printed.
>             day = dt.date(2026, 10, 29) if ident == model else day
>             return result
>     
>         monkeypatch.setattr(stage2, "dispatch_go", cross_midnight)
>         assert prepare() == 0
>         output = capsys.readouterr().out
>         emitted = list(
>             dict.fromkeys(
>                 line.removeprefix("Terms warning: ") for line in output.splitlines() if line.startswith("Terms warning: ")
>             )
>         )
>         days = (dt.date.fromisoformat(expiry) - dt.date(2026, 10, 28)).days
>         warning = f"the data terms of {model} expire on {expiry} ({days} days left)"
>         assert warning in emitted, "the synthetic probe did not print the midnight warning"
>         if preparation == "research-run":
>             evidence = world.research.read_text(encoding="utf-8")
> >           assert emitted and all(item in evidence for item in emitted), "research publication lost dispatch warnings"
> E           AssertionError: research publication lost dispatch warnings
> E           assert (['the data terms of mimo-v2.6-pro expire on 2026-10-31 (3 days left)'] and False)
> E            +  where False = all(<generator object _check_dispatch_time_warning_evidence.<locals>.<genexpr> at 0x1107f4520>)
>
> tests/test_stage2_terms_expiry.py:660: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2_research_deep_review.py::test_an_unresolved_claim_outside_every_disagreement_fails_the_judge
> FAILED tests/test_stage2_research_deep_review.py::test_a_tight_judge_limit_is_announced_before_any_topic_call
> FAILED tests/test_stage2_research_deep_review.py::test_a_pi_answer_without_its_measured_model_is_a_failed_slot
> FAILED tests/test_stage2_research_deep_review.py::test_an_empty_neighbour_packet_always_names_its_gap
> FAILED tests/test_stage2_research_substitute.py::test_failure_and_exhaustion_record_reason
> FAILED tests/test_stage2_research_substitute.py::test_history_records_original_replacement_and_reason
> FAILED tests/test_stage2_research_substitute.py::test_claims_and_scores_credit_substitute
> FAILED tests/test_stage2_swarm.py::test_volatile_fact_governance_remains_a_human_proposal
> FAILED tests/test_stage2_research_substitute.py::test_dispatch_checks_admission_terms_and_leaks
> FAILED tests/test_stage2_research_substitute.py::test_expired_persisted_substitute_fails_without_reswap
> FAILED tests/test_stage2_swarm.py::test_only_the_runner_appends_research - As...
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-11-04-research-run]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-10-31-research-run]
> 13 failed, 1084 passed in 256.27s (0:04:16)
>
> Standard error, last lines:
> Exception ignored in atexit callback: <function cleanup_numbered_dir at 0x1064fd580>
> Traceback (most recent call last):
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 372, in cleanup_numbered_dir
>     try_cleanup(path, consider_lock_dead_if_created_before)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 341, in try_cleanup
>     maybe_delete_a_numbered_dir(path)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 293, in maybe_delete_a_numbered_dir
>     rm_rf(garbage)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 168, in rm_rf
>     shutil.rmtree(str(path), onexc=onerror)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 759, in rmtree
>     _rmtree_safe_fd(stack, onexc)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 674, in _rmtree_safe_fd
>     topfd = os.open(name, os.O_RDONLY | os.O_NONBLOCK, dir_fd=dirfd)
>             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "<repo>/tests/stand_in_log_guard.py", line 134, in os_open
>     check(path, "os.open")
>   File "<repo>/tests/stand_in_log_guard.py", line 119, in check
>     raise RawStandInLogAccess(message)
> stand_in_log_guard.RawStandInLogAccess: raw os.open of the declared stand-in counter calls.jsonl.counts.json at <repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:168: use atomic_test_log.append_counted
> ```

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1417 files, 6740 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6740 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6740 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1417 files, 6741 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6743 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1417 files, 6743 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6743 commits, 12 rules.

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6743 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `.gitattributes` +2 -2
> - `scripts/check_research_handoff.py` +3 -0
> - `scripts/research_records.py` +8 -2
> - `scripts/stage2_research_run.py` +6 -4
> - `tests/test_research_synthesis.py` +41 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `.gitattributes` is an input kind the targeted selector does not cover
> - L1-1: no fixed line
> - L1-2: no fixed line
> - L1-6: no fixed line
> - L1-7: no fixed line
> - L1-10: no fixed line
> - L1-11: no fixed line
> - L1-12: no fixed line
> - L1-13: no fixed line
> - L1-14: no fixed line
> - L1-17: no fixed line
> - L1-19: no fixed line
> - L1-21: no fixed line
> - L1-22: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-1-20261205T151417859878Z-bc089170.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6743 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `.gitattributes` is an input kind the targeted selector does not cover
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-2-20261205T151417859878Z-bc089170.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6743 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/research-synthesis/plan.md` +2 -2
> - `scripts/check_research_handoff.py` +10 -2
> - `scripts/research_census.py` +17 -10
> - `scripts/research_records.py` +5 -2
> - `scripts/stage2_research_run.py` +162 -74
> - `tests/test_research_synthesis.py` +226 -0
> - `tests/test_stage2_swarm.py` +7 -5
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `.gitattributes` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 270 lines of this gate left out …]
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 28 files, 1 commits, 1 rules, 1 prompt texts
> swarm: eleven reconciled topics appended to plans/changes/demo/research.md · run 9fb1187bf6191c5a158fc58a68901cae
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=76984) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29119: DeprecationWarning: This process (pid=76987) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2_swarm.py::test_a_run_killed_after_staging_the_clear_is_recovered_on_resume
> 1 failed, 7944 passed, 17 skipped, 6 warnings in 957.11s (0:15:57)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76412 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-3-20261205T151417859878Z-bc089170.md
> ````

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6746 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-1-20261205T164430767673Z-6349a834.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6746 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_research_synthesis.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-2-20261205T164430767673Z-6349a834.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6746 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_research_synthesis.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-3-20261205T164430767673Z-6349a834.md
> ```

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6747 commits, 12 rules.

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6748 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/research_records.py` +1 -1
> - `scripts/stage2.py` +2 -1
> - `scripts/stage2_research_run.py` +10 -11
> - `tests/test_research_synthesis.py` +39 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-2: no fixed line
> - L2-4: no fixed line
> - L2-5: no fixed line
> - L2-6: no fixed line
> - L2-11: no fixed line
> - L2-13: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-1-20261205T170139689140Z-2145029d.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6750 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-2-20261205T170139689140Z-2145029d.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6750 commits, 12 rules.

Runner restoration, 2026-12-05: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6753 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> failed: the research run 371c63de8998db5c21ed7e70cfb95b2f is incomplete: incomplete - required topic slots did not finish with a valid report: topic 2 opencode-go:mimo-v2.6-pro (invalid-report); no judge starts.
> =========================== short test summary info ============================
> FAILED tests/test_research_synthesis.py::test_resume_after_index_and_header_updates
> 1 failed, 27 passed in 18.91s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-1-20261206T154618374793Z-9c2adb35.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6753 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/research_records.py` +2 -2
> - `scripts/stage2_research_run.py` +2 -2
> - `tests/test_research_synthesis.py` +19 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L2-2: no fixed line
> - L2-3: no fixed line
> - L2-4: no fixed line
> - L2-5: no fixed line
> - L2-6: no fixed line
> - L2-7: no fixed line
> - L2-9: no fixed line
> - L2-10: no fixed line
> - L2-11: no fixed line
> - L2-12: no fixed line
> - L2-13: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-2-20261206T154618374793Z-9c2adb35.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6760 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/research_records.py` +27 -0
> - `scripts/stage2.py` +4 -1
> - `scripts/stage2_research_run.py` +107 -61
> - `scripts/stage2_research_store.py` +11 -6
> - `tests/test_research_synthesis.py` +195 -10
> - `tests/test_stage2_research_store.py` +1 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `tests/test_research_synthesis.py`.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-13: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/research-synthesis/attempt-3-20261206T154618374793Z-9c2adb35.md
> ```

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6767 commits, 12 rules.

Stage-2 call, 2026-12-06: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1422 files, 6773 commits, 12 rules.

## Phase 6 — Codex, 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | `scripts/stage2_research_run.py` — `_evidence_entry_line` | A supported fact citing a known claim loses fields from its report evidence entries: a supported page entry’s excerpt and truncation flag are omitted, and an unsupported entry’s reason is omitted. The synthesis therefore does not retain each evidence entry unchanged. [Criterion 2] | Codex | fixed — tests/test_research_synthesis.py::test_evidence_entries_retain_all_fields | — |
| P6-2 | MAJOR | SPEC | base | `scripts/research_records.py` — `read_sidecar` | If `research-evidence/<run>.md` is a symlink to a file outside the change’s evidence directory and its bytes match the recorded digest, the reader follows it and accepts the evidence. The reader must refuse evidence outside that directory. [Criterion 10] | Codex | fixed — tests/test_research_synthesis.py::test_sidecar_symlink_outside_evidence_refused | — |
| P6-3 | MAJOR | SPEC | base | `scripts/research_census.py` — `publication_evidence` | If the heading in the referenced evidence envelope says one publication day and the slim envelope in `research.md` says another, the census reports the slim envelope’s day. It must attribute the publication to the day in the evidence envelope. [Criterion 18] | Codex | fixed — tests/test_research_synthesis.py::test_census_uses_evidence_envelope_day | — |
| P6-4 | MAJOR | SPEC | base | `docs/WORKFLOW.md`; `prompts/01-explore.md` | Neither document changes in this branch, although the definition of done requires both to move with the code. Readers are therefore left with the previous workflow documentation for research publication. [Definition of Done] | Codex | fixed — not a test — docs/WORKFLOW.md and prompts/01-explore.md describe the split publication (orchestrator hand step for the runner-held prompt, 2026-12-06) | no — documentation only |

Reviewed commit: 3e729c3c61a10777087669a84f874f8a2456430c

Phase 6 verdict: codex 01a24c68-fb13-7e41-a99a-9689497704c8, 2026-12-06
Reviewer session: codex 01a24c68-fb13-7e41-a99a-9689497704c8 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | SPEC | base | scripts/stage2_research_run.py | An interrupted complete publication is never recovered. recover_orphans runs before resume_source, the only caller of Store.recover_staged; a process killed between stage_clear and publish_research leaves its run in a discard-* staging directory, so stored_reference finds no run and leaves the orphan unreferenced. resume_source restores the run afterwards, too late: the sidecar stays orphaned and the handoff gate refuses the change permanently, which criterion 27 forbids. | deepseek-v4.1-flash | fixed — tests/test_research_synthesis.py::test_repair_interrupted_complete_publication_is_recovered | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — `recover_orphans` calls `recover_staged` before looking up stored references. |
| L1-2 | MAJOR | SPEC | base | scripts/stage2_research_run.py | Recovery replays a stored run's append bytes, which are the whole slim envelope, and never rebuilds the missing reference from the sidecar. (a) Once a complete run has cleared the store, a deleted reference leaves a sidecar no stored run can explain, so it is only reported and left; decisions S-19 and Q-1 require the reference back. (b) When only the reference line was deleted from an existing envelope, appending the stored envelope puts the run id in research.md twice and check_change refuses with \"a run id appears twice\". Both leave the change permanently unmeasurable. | deepseek-v4.1-flash | fixed — tests/test_research_synthesis.py::test_repair_reference_rebuilt_from_sidecar | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — Recovery rebuilds a reference without a stored run and inserts it into an existing envelope without duplicating it. |
| L1-3 | MAJOR | SPEC | base | scripts/stage2_research_run.py | The failed-slots field names only outcomes equal to failed or refused. A required slot that ran and timed out has outcome timed-out, and one whose report fails validation has outcome invalid-report (invalidate sets it), yet both are omitted from the field; the summary then prints \"failed slots: none\" while counting the same slots under \"not completed\". Criterion 5 requires every unrescued slot that ran and failed to be named. | deepseek-v4.1-flash | fixed — tests/test_research_synthesis.py::test_repair_failed_outcomes | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — `failed_slot_names` includes both `timed-out` and `invalid-report`. |
| L1-4 | MAJOR | MAINT | base | scripts/research_records.py REFERENCE | The evidence-reference pattern is LF-only: its trailing [ \t]*$ cannot consume the CR before an LF, unlike lines() and _FRONTMATTER_BYTES which deliberately accept CRLF and CR. On a CRLF checkout reference_lines returns nothing, so verify_evidence stops checking a changed or missing sidecar (criterion 15 is silently skipped), check_change counts the sidecar as an orphan and refuses the whole tree (criterion 11), and recover_orphans appends a duplicate envelope. | deepseek-v4.1-flash | fixed — tests/test_research_synthesis.py::test_repair_reference_line_endings | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The reference pattern accepts both CR and LF as line boundaries. |
| L1-5 | MAJOR | SPEC | base | scripts/stage2_research_run.py | An incomplete run's one-line summary does not carry what criterion 4 lists. The status line holds status, failed slots and the not-completed count, while the evidence path and digest sit on a separate evidence: line above it, so the one line promised by the criterion and by the topic (status, failed slots, evidence path) is missing both path and digest. | deepseek-v4.1-flash | fixed — tests/test_research_synthesis.py::test_incomplete_summary | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The incomplete status line includes the evidence path and digest. |
| L1-6 | MINOR | SPEC | base | scripts/stage2_research_run.py | A failed publication deletes the sidecar it just wrote. Criterion 27 says recovery deletes nothing and decisions S-18 and Q-1 say the sidecar is never removed, yet withdraw_evidence unlinks it and test_a_failed_publication_keeps_the_results_reusable asserts the deletion. The documented flow leaves an orphan for the next start to reference; deleting it in-process is a behaviour no criterion asks for. | deepseek-v4.1-flash | fixed — tests/test_stage2_swarm.py::test_a_failed_publication_keeps_the_results_reusable | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The publication failure path leaves the sidecar in place. |
| L1-7 | MAJOR | SPEC | base | scripts/stage2_research_run.py · plans/changes/research-synthesis/decisions.md | decisions.md settles S-19 with "A sidecar without a stored run gets its reference back as well" and Q-1 answers "the runner adds the missing reference and deletes nothing", but recover_orphans restores a reference only while the store still holds that run's stored reference bytes; for a sidecar with no stored run (reference deleted after the store cleared, the change opened in another worktree, or the process dies between `write_evidence` and `bind`) it only prints "has no reference and no stored run to restore it from" and leaves the file unreferenced, so criterion 11's gate refuses the change and criterion 27's refutation "the orphan permanently blocks recovery" holds; the digest is computable from the sidecar itself, and no test covers the runless case (`test_orphan_reference_is_restored` keeps the store intact). | mimo-v2.6-flash | fixed — tests/test_research_synthesis.py::test_repair_reference_rebuilt_from_sidecar | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — Recovery computes the digest and rebuilds a reference when no stored run exists. |
| L1-8 | MAJOR | SPEC | base | scripts/stage2_research_run.py · plans/changes/research-synthesis/spec.md | Criterion 4 and the plan ledger require the incomplete-run summary on one line to carry status, failed slots, the not-completed count, evidence path and digest; `status_line` emits only the first three, the evidence path and digest sitting on the separate `evidence:` reference line, so the summary omits two of the five fields; `test_incomplete_summary` asserts the reference on a different line from the status line and never enforces the criterion as written. | mimo-v2.6-flash | fixed — tests/test_research_synthesis.py::test_incomplete_summary | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The incomplete status line includes the evidence path and digest. |
| L1-9 | MINOR | SPEC | base | `scripts/check_research_handoff.py`, `check_change` | Criterion 11 refuses and names any evidence sidecar that `research.md` does not reference, but `check_change` returns "exempt - no research.md, so no v2 evidence" before the orphan scan, so sidecars left in a change whose `research.md` is absent are silently ignored and never identified; no test exercises that state. | mimo-v2.6-flash | fixed — tests/test_research_synthesis.py::test_repair_orphan_without_research | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — `check_change` scans for orphans before returning the no-research exemption. |
| L1-10 | MINOR | MAINT | base | `scripts/stage2_research_run.py`, `recover_orphans` and `verify_evidence` | Both methods wrap `research_records.reference_lines` in `try/except research_records.EvidenceProblem` and raise `CallFailed("... references are unusable")`, but `reference_lines` is a plain `finditer` that never raises; the dead branch advertises an invariant the reader does not enforce, and a maintainer will hunt for a failure that cannot happen. | mimo-v2.6-flash | fixed — tests/test_research_synthesis.py::test_repair_reference_reader_has_no_dead_guard | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The described dead branches are not present in the current methods. |
| L1-11 | MINOR | MAINT | base | scripts/stage2_research_run.py | `regenerate_index()` runs after `publish_research` and `commit_clear`, outside every `try/except`; an `OSError` from `write_atomic` escapes once `research.md` is already published and the store cleared, leaving the index stale with no runner-reported reason and no fallback, so criterion 25's regeneration has no failure path. | mimo-v2.6-flash | fixed — tests/test_research_synthesis.py::test_repair_index_failure_is_reported | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — `report_index` catches and reports index regeneration failures. |
| L1-12 | MINOR | MAINT | base | `plans/changes/research-synthesis/plan.md`, step 4 and "Verification and boundaries" | The plan promises updates to `tests/test_research_handoff.py`, `tests/test_explore_provenance.py`, `tests/test_stage2_research_store.py` and `tests/test_ci.py` that do not appear in the diff, while its verification command omits the three test files the change does modify (`tests/test_stage2_terms_expiry.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`); a maintainer running the plan's command covers neither set. | mimo-v2.6-flash | fixed — tests/test_research_synthesis.py::test_repair_plan_names_the_changed_tests | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The plan’s file list does not establish a correctness fault or a missing acceptance test by itself. |
| L1-13 | MAJOR | SPEC | base | scripts/stage2_research_run.py · plans/changes/research-synthesis/spec.md | Criterion 27 and the recorded resolutions Q-1/S-19 promise that at its next start the runner restores the missing reference of an unreferenced sidecar, deletes nothing, and that a sidecar without a stored run gets its reference back as well. The implementation restores only sidecars whose run is still in the store, and a complete publication clears the store, so for a deleted reference on a completed run (criterion 11 names reference deletion as an orphan cause) no stored run exists: the runner only prints a note and leaves the sidecar unreferenced, the handoff gate then refuses the change on every later start, and recovery is impossible without a person editing research.md, although the digest needed for a restored reference is computable from the sidecar itself. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_reference_rebuilt_from_sidecar | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — Recovery rebuilds a reference from a sidecar when no stored run explains it. |
| L1-14 | MAJOR | MAINT | base | scripts/stage2_research_run.py `publish` (index regeneration after the clear) and its call site at the end of the run | The index regeneration runs after the publication and the store clearing, outside the try/except that restores state; the caller's `except OSError` assumes an OSError means nothing was published and re-marks the stored run incomplete. A failure while reading a plans file or writing the index (or any non-OSError from rendering the index) escapes after research.md and the sidecar are fully published and the store cleared: the caller then treats a published complete run as failed and incomplete, and the generated index stays stale, exactly the state criterion 25 forbids. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_index_failure_is_reported | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — `report_index` catches and reports exceptions after publication. |
| L1-15 | MINOR | SPEC | base | scripts/stage2_research_run.py · plans/changes/research-synthesis/plan.md | Criterion 4 lists the evidence path and digest among the fields of the incomplete run's one-line summary inside the run envelope; the implementation deliberately puts them only on the separate reference line beside it and its ledger test checks only status, failed slots and the count on that line, so a test written to criterion 4 as worded would fail. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_incomplete_summary | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The incomplete status line includes the evidence path and digest. |
| L1-16 | MINOR | SPEC | base | scripts/stage2_research_run.py `failed_slot_names` | The summary's failed-slots list names only the literal outcomes `failed` and `refused`; a required slot that ran and produced an invalid report carries outcome `invalid-report` in the manifest slots and is counted under not-completed but never named in the list, while criterion 5 says unrescued slots that ran and failed are named. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_failed_outcomes | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — `failed_slot_names` includes `invalid-report`. |
| L1-17 | MINOR | MAINT | base | scripts/stage2_research_run.py `publish`, failure path | When the first bind succeeded and the suppressed recomposition then partially fails (sidecar overwritten, rebind refused), the store keeps the first binding's evidence record and append bytes while the on-disk sidecar and the published slim envelope carry the recomposed ones; a later reference restore or resume comparison then compares against bytes that no longer match the publication, so recovery or reuse refuses on internally inconsistent state. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_failed_rebinding_keeps_store_and_disk_in_step | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | agree |
| L1-18 | MINOR | MAINT | base | scripts/research_records.py `read_sidecar` | After the digest check the sidecar body is decoded with errors replaced, so a sidecar containing bytes that are not valid UTF-8 is measured over lossily rewritten text instead of being refused as malformed; a corrupted record can be measured silently although its digest is valid. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_sidecar_invalid_utf8 | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — Invalid UTF-8 raises an error and is refused. |
| L1-19 | MINOR | MAINT | base | scripts/research_records.py `orphan_sidecars`; scripts/stage2_research_run.py `recover_orphans` | When the evidence directory cannot be listed, orphan detection returns an empty list, so possible orphans are silently ignored, which is what criterion 11 forbids; the recovery path likewise skips silently on an unreadable research file. The try/except around reference extraction in recovery is dead code: that function never raises the evidence problem it guards against, so the guard suggests a strictness that does not exist. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_unlistable_evidence_directory | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — An unlistable evidence directory and unreadable research file both produce errors. |
| L1-20 | MINOR | MAINT | base | .gitattributes | The sidecar bytes are digest-pinned, but the new rules only mark them generated and do not suppress text handling; on a checkout that normalizes line endings every sidecar is rewritten, every digest in research.md breaks, and runs stop and the gate refuses on that checkout, a failure mode criterion 8 covers for neither since it names only stamping and archiving. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_sidecars_preserve_bytes | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The attributes include `-text`, disabling Git text conversion for sidecars. |
| L1-21 | MINOR | MAINT | base | scripts/research_census.py `publication_evidence` | When the shared reader refuses the visible text, the census silently falls back to its own marker regex and still attributes the publication, so a change whose evidence the reader refuses (orphan sidecar, digest mismatch) receives a census attribution the handoff gate denies; the two consumers can disagree on the same text, and neither criterion 9 nor a test covers the fallback. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_census_refuses_what_the_reader_refuses | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — The census raises an error when the shared reader refuses evidence; it does not fall back to a marker regex. |
| L1-22 | MINOR | MAINT | base | scripts/stage2_research_run.py `publish`, store-failure branch | A failure writing the evidence sidecar is caught together with state-store failures and republished under the store's unwritable reason, so the published record names the state store as the failing component when the evidence file write failed, misleading whoever debugs the incomplete run. | glm-5.3-flash | fixed — tests/test_research_synthesis.py::test_repair_evidence_write_failure_is_named | yes — red on 216e9004f (implementation), green on 00e48aa8c (orchestrator hand check, 2026-12-05) | disagree — Sidecar write failures are handled separately and identify the evidence sidecar. |
| L2-1 | BLOCKER | SPEC | base | scripts/stage2_research_run.py | Criterion 17 says evidence references inside model text are made inert; they are not. `inert()` splits the text with `text.split("\n")` only, so a carriage return inside a judge string survives into the published synthesis, and `research_records.REFERENCE` accepts `\r` as a line start (`(?<=[\r\n])`). A `supported_facts` item containing `...\revidence: research-evidence/<32 hex>.md · sha256 <64 hex>` therefore forges a second reference at apparent column 0. Consequence: `read_sidecar` raises "carries 2 evidence reference lines", `check_change` makes the blocking `research-handoff` gate exit 3 for the whole tree, and `Run.verify_evidence` stops every later run with "the referenced evidence sidecar is missing" for a file that never existed — no path recovers it. `test_inert_model_text` joins its forged text with `"\n"` only, so the hole is untested; split with `research_records.lines()` (or refuse CR) and plant the fault. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_carriage_return_forged_reference_is_inert | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — `inert` uses `research_records.lines`, which splits on CR as well as LF. |
| L2-2 | MAJOR | SPEC | base | scripts/stage2_research_run.py | The store-failure path can leave the evidence and the publication contradicting each other permanently. `write_evidence(text)` runs before `bind`, so the sidecar carries the status line and manifest of the status *before* `fail()` rewrites it. When the clearing or binding then fails and the rebinding inside `recompose` also fails (`bound` true), the function returns `self.compose_public(status, first)` — research.md says `incomplete - ... state-store-unwritable` while the sidecar it references still says `run <id> status: complete.` and its manifest record says `complete`. Criteria 6 and 8 forbid changing those bytes, so the reader of the evidence sees a different outcome than the reader of `research.md`, and the gate measures the sidecar's complete manifest (requiring reconciliation and inventory agreement) for a run the runner ends as incomplete. `test_repair_failed_rebinding_keeps_store_and_disk_in_step` compares digests only, never the two status lines. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_failed_rebinding_keeps_store_and_disk_in_step | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — `recompose` rewrites the sidecar to match the new status, or publishes the original status if that rewrite fails. |
| L2-3 | MAJOR | SPEC | base | scripts/stage2_research_run.py | Criterion 25 promises the runner regenerates `plans/INDEX.md` as part of a sidecar publication, but recovery skips it. A run killed inside `publish_research` dies before `regenerate_index()`, so the sidecar it wrote has no index row; `recover_orphans()` restores its reference and `run()` returns immediately at the `restored_complete` branch, never calling `regenerate_index()`. The blocking `plans-registry` gate is then red after a "recovered" publication and `make verify` fails with no runner-side remedy, which is exactly what criterion 25 was added for. No test touches the index on this path (`test_repair_interrupted_complete_publication_is_recovered` checks only the reference and the orphan set). | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_recovery_regenerates_the_index | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — Recovery calls `report_index` after restoring a reference and before the complete-run return. |
| L2-4 | MAJOR | MAINT | base | scripts/stage2_research_run.py | Recovery of a *complete* run silently loses the synthesis. The branch that rebuilds an envelope from the sidecar alone emits only the heading, the reference line and the status line — no `### Synthesis`, no identity line, no public topic. A successful publication clears the run store (the normal path), so any later loss of the reference (a merge-conflict resolution, `git checkout -- plans/changes/<c>/research.md`, an archive edit) reaches this branch for a run the store no longer explains, and criterion 1's synthesis disappears from `research.md` while the gate keeps measuring the run from its sidecar and stays green. The only test that asserts a restored complete publication carries `### Synthesis` (`test_repair_interrupted_complete_publication_is_recovered`) works because the store still holds the staged run there. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_recovered_complete_run_keeps_its_synthesis | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — The sidecar-only recovery path rebuilds the synthesis, identity and public topic when present. |
| L2-5 | MAJOR | MAINT | base | scripts/stage2_research_run.py | The runner checks its own subset of the reader's rules instead of calling `research_records.read_sidecar`: existence, readable bytes, frontmatter present, digest equal. A sidecar that the gate refuses for structural reasons — no envelope, two envelopes, an envelope of another run id, or one carrying a reference of its own — matches the digest, so the run starts its ~39 paid model calls and publishes, after which the handoff gate reports the change unmeasurable (exit 3). Criterion 9 exists precisely to keep one reader's verdict for the gate, the census and the runner, and criterion 15 promises a stop before any model call. The digest check alone satisfies the criterion's letter while the paid work is wasted. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_runner_reads_sidecars_through_the_shared_reader | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — `verify_evidence` calls `research_records.read_sidecar` before model calls. |
| L2-6 | MAJOR | MAINT | base | scripts/stage2_research_store.py | The state store is a fourth reader of the publication marker that the change leaves untouched: it decides "was published" with the substring test `f"research-swarm/v2 run {run_id} -->" in research_text`, not through the shared reader, so an envelope the shared reader refuses (missing sidecar, digest mismatch, doubled reference) still counts as a publication and the run is reported "was published complete" and never reused. `plan.md` step 1 names the gate, the census, `stage2.py` and `stage2_research_run.py` as the consumers to convert, and `stage2_research_store.py` is not among them although round 1's S-6 named its two marker searches as the reason the synthesis had to stay inside the envelope. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_store_decides_publication_through_the_reader | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — The store uses `research_records.is_published`, which validates referenced sidecars. |
| L2-7 | MINOR | SPEC | base | scripts/stage2_research_run.py | The synthesis renders two sections nobody asked for: "Assumptions" and "Applicability". The bead topic and criterion 1 name supported facts, disagreements, gaps, open handoff items and the three comparisons; no criterion, decision or test covers these two (the tests assert only that they are absent when empty). The extra prose lands in `research.md` on every complete run. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_synthesis_renders_only_the_named_sections | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — The renderer does not add assumptions or applicability sections. |
| L2-8 | MINOR | MAINT | base | scripts/stage2_research_run.py | The escape destroys text instead of neutralising it: `f"{matched.group(1)}\\{line[matched.end():]}"` starts the replacement after the fence characters, so "```python" is published as "\python" and "```" as "\". Criterion 1 refutes an item "altered beyond making control syntax inert", and the backticks are exactly the content a reader would want to see quoted. Escaping the first fence character (`\`` + rest) keeps the words and the syntax inert. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_fence_escape_keeps_the_fence_text | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — The escape retains the fence characters and prefixes them with a backslash. |
| L2-9 | MINOR | MAINT | base | scripts/stage2_research_run.py | An empty category vanishes rather than reading as empty. `Open handoff items` is always printed, with the module's own comment that "an empty one says so, so a reader never mistakes a missing section for an unread one", while `if rows` drops "Supported facts", "Gaps", "Disagreements" and "Human questions" entirely when their lists are empty. A reader of a published synthesis cannot tell a run with no gaps from a render that lost them, and no criterion covers the difference. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_empty_categories_read_as_empty | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — Empty categories are rendered with an explicit none marker. |
| L2-10 | MINOR | MAINT | base | scripts/research_records.py · scripts/stage2.py | Reference detection is document-wide for orphans but envelope-scoped for reading, and the gap is reachable from model text. `referenced_paths(text)` accepts any matching line anywhere, while `parse_text` only honours references inside a run envelope; so a bare `evidence: research-evidence/<hex>.md · sha256 <hex>` line standing in ordinary prose suppresses the orphan report for that sidecar (criterion 11: "the orphan is ignored"). `quote_research_records` makes run markers and record fences inert but not evidence references, contrary to `decisions.md` S-9, which says evidence references inside model text are made inert "as for a single explorer today". | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_prose_reference_does_not_hide_orphan | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — Orphan reference detection is envelope-scoped, and single-explorer text quotes evidence reference lines. |
| L2-11 | MINOR | MAINT | base | scripts/research_records.py · scripts/stage2_research_run.py | The runner never stamps its own sidecars, so a publication that crosses midnight fails a blocking gate. `frontmatter-current` holds every `plans/` file with `frontmatter: required` to an `updated:` of at least today for uncommitted files; the sidecar's header is frozen at `publication_day` and only `self.ctx.research` is stamped. A run finishing at 23:55 and committed the next morning leaves `plans/changes/<change>/research-evidence/<run>.md: stale` and `make verify` red, with a human stamp as the only remedy; no criterion, plan file or test covers the interaction. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_runner_stamps_its_sidecar | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — The runner stamps sidecars after publication and recovery. |
| L2-12 | MINOR | MAINT | base | scripts/stage2_research_run.py | `slot_rows()` obtains the slot list by calling `self.manifest_record("summary")` and discarding everything else: the whole manifest (slots, swaps, failures, resume, catalog) is rebuilt under a status string that is never a real run status, and `publish()` builds the same manifest two further times per publication. A status value the record's own contract would not accept is passed into a record builder purely to reach one key, which breaks the moment `manifest_record` validates its argument. | qwen3.8-flash | fixed — tests/test_research_synthesis.py::test_repair_summary_does_not_rebuild_the_manifest | yes — red on 00e48aa8c, green on the round-2 repair tree (orchestrator hand check, 2026-12-06) | disagree — `slot_rows` constructs the slot rows directly. |
| L2-13 | MINOR | MAINT | base | plans/changes/research-synthesis/findings.md | The record contradicts the decisions it sits beside: rows S-17, S-18, S-19 and S-20 keep `Status` = `open`, while `decisions.md` records Q-1 and Q-2 as answered by the maintainer on 2026-12-04 and states that S-18 and S-19 are settled by Q-1. Criteria 15, 27 and the "stops before any model call" rule rest on those answers, so a maintainer reading the review record alone sees four unresolved ambiguities behind the shipped behaviour. | qwen3.8-flash | fixed — not a test — findings.md S-17 to S-20 marked answered by Q-1 and Q-2 (orchestrator hand repair, 2026-12-06) | no — a record edit, no code changed | disagree — The listed rows record the decisions as answered. |
| L3-1 | MINOR | MAINT | fix-r2 | scripts/stage2.py | The function silently returns an empty list when `diff --git` headers cannot be parsed (e.g., quoted paths for files with special characters like spaces or non-ASCII). While evidence paths contain only hex characters and slashes (never triggering this case), the function provides no signal that it skipped a header. A maintainer extending evidence exclusion to other file types might not realize that quoted paths pass through unfiltered, potentially including large generated files in review diffs without warning. | qwen3.7-plus | rejected — unreachable by the finding's own account: evidence paths hold only hex digits and slashes, so no quoted header occurs; a speculative extension is no defect of this change |  | disagree — The stated case concerns a hypothetical future extension and identifies no current fault. |
| L3-2 | MINOR | MAINT | fix-r2 | scripts/stage2_research_run.py | The S-19 fallback path (no stored run explains the sidecar) extracts envelope parts using four independent regex searches for heading, identity, topic, and status. If any part is missing from the sidecar, the rebuilt envelope silently omits it without a log message or warning. A maintainer debugging a recovered envelope with a missing heading or identity line would need to trace through multiple regex patterns in the code to understand why that part was absent, as the failure mode is indistinguishable from intentional omission. | qwen3.7-plus | rejected — the sidecar passes the shared envelope parser first (parse_envelopes, one envelope with the run id, else EvidenceProblem refuses); the rebuild only copies parts of a validated envelope, and a missing optional part is what the sidecar holds |  | disagree — The stated case does not establish a failure for a valid published envelope. |

Rounds run: 3

Record digest: sha256:cd6e9d7fd50ec307b15c993b00ca9748cd7cb2809d6b1074c458797881a97a1a

Record identity: sha256:1ae846dc83f1d22f3f3704b67b3257162b9ca3ef49d6739a41db6f39272e8a62

Cut rounds: 2, 3

Loop state: {"availability": {"checked_at": "2026-12-05T14:50:20+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-flash-free": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k2.7-code": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model kimi-k2.7-code isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "glm-5.2": "absent from the fresh provider catalog", "hy4": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": []}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-05T14:44:55+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796481895217, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: hy4, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen4-max.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 4514 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From qwen3.8-flash:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> I have enough to report. Key issues verified in the worktree: the `inert()` CR bypass against `REFERENCE`'s `(?<=[\r\n])`, the stale-sidecar path in `recompose()`, the missing index regeneration on the `restored_complete` return, the minimal-envelope rebuild, and `verify_evidence`'s duplicated partial check.
> 
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 5088 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From qwen3.7-plus:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> After thorough analysis of this extensive diff implementing research synthesis with evidence sidecars, I've identified the following findings:

<!-- End of released loop record -->

Stage-2 call, 2026-12-06: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1422 files, 6773 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-06

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- P6-4 — `prompts/01-explore.md` — runner-held path

Each row's Status and `Broke a test` cells live in: P6-4 in findings.md.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1422 files, 6773 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-06: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1428 files, 6777 commits, 12 rules.

## Phase 6 — Codex, 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-5 | MAJOR | SPEC | base | `scripts/stage2_research_run.py` — `_render_items` | A supported fact citing an unknown claim ending in `C8` is marked `no claim cited` instead of naming the unknown claim. The judge accepts the fact as a free string, but the renderer only recognizes claim suffixes `C1` through `C7`. [Criterion 23] | Codex | fixed — tests/test_research_synthesis.py::test_repair_unknown_claim_beyond_seven | — |
| P6-6 | MAJOR | SPEC | base | `scripts/stage2_research_run.py` — `publish` | If writing the evidence sidecar fails, the runner publishes the incomplete run inline in `research.md`. The publication then has no sidecar, relative evidence path or digest, and its incomplete summary lacks those fields. [Criteria 4, 6 and 7] | Codex | fixed — tests/test_research_synthesis.py::test_repair_evidence_write_failure_is_named | — |
| P6-7 | MAJOR | SPEC | base | `scripts/research_records.py` — `reference_lines`; `scripts/research_census.py` — `publication_evidence` | If a slim envelope contains a malformed evidence reference, such as a digest with one non-hexadecimal character, the reference parser returns no reference. The census then attributes the envelope as a swarm publication without reading or refusing its sidecar. Malformed referenced evidence must not be measured. [Criteria 9 and 10] | Codex | fixed — tests/test_research_synthesis.py::test_repair_malformed_reference_refused_by_census | — |

Reviewed commit: 88e33ec5bd8aa5dcc48272564c357aa60145bd41

Phase 6 verdict: codex 01a24c9b-6504-7592-894e-39ec92002ec8, 2026-12-06
Reviewer session: codex 01a24c9b-6504-7592-894e-39ec92002ec8 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1428 files, 6777 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-06: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1428 files, 6783 commits, 12 rules.

## Phase 6 — Codex, 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-8 | MAJOR | SPEC | base | `scripts/stage2_research_run.py` — `verify_evidence` | If `research.md` contains two envelopes for the same run, each referencing the same valid sidecar, the handoff gate refuses the duplicate but the runner validates each reference independently and can start model calls. The runner must refuse the duplicated evidence as the shared reader does. [Criteria 9 and 10] | Codex | fixed — tests/test_research_synthesis.py::test_runner_refuses_duplicate_evidence | — |

Reviewed commit: b712abde9c96f04d85f9339fb1d828c4046b90f0

Phase 6 verdict: codex 01a24cc6-bec4-78b3-b87f-31230f36b457, 2026-12-06
Reviewer session: codex 01a24cc6-bec4-78b3-b87f-31230f36b457 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1428 files, 6786 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-06: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1433 files, 6795 commits, 12 rules.

## Phase 6 — Codex, 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | scripts/stage2_research_run.py::Run.restored_research | If publication of an incomplete run is interrupted after its sidecar is written but before its reference is stored, recovery rebuilds the envelope from the sidecar’s original status line. That line lacks the failed slots, not-completed count, evidence path and digest required in the incomplete summary. Mechanism: incomplete-recovery-summary; Choke point: Run.restored_research (criteria 4, 27) | Codex | fixed — tests/test_research_synthesis.py::test_recovery_rebuilds_incomplete_summary | — |
| P6-2 | MAJOR | SPEC | base | scripts/research_census.py::publication_evidence | If two run envelopes reference the same sidecar, the census reads each reference independently and attributes the publication, although the handoff gate refuses the duplicate. The census therefore measures evidence that must be refused. Mechanism: duplicate-reference-validation; Choke point: publication_evidence (criteria 9, 10) | Codex | fixed — tests/test_research_synthesis.py::test_census_refuses_duplicate_sidecar_reference | — |

Reviewed commit: 3d91cd522accc60d34a9fa11808fcc57b97bda65

Phase 6 verdict: codex 01a24d03-4ce4-7f02-b060-9daa5ec3686e, 2026-12-06
Reviewer session: codex 01a24d03-4ce4-7f02-b060-9daa5ec3686e — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1433 files, 6796 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-06: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1439 files, 6800 commits, 12 rules.

## Phase 6 — Codex, 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | `scripts/research_records.py::reference_lines`; `scripts/research_census.py::publication_evidence`; `scripts/stage2_research_run.py::Run.verify_evidence` | If an envelope uses carriage returns as line separators and its evidence reference has a malformed digest, `reference_lines` returns no reference instead of refusing it. The census can then attribute the envelope without validating the sidecar, and the runner can proceed without validating that reference before model calls. The shared reader must refuse malformed references. Mechanism: carriage-return-reference-validation; Choke point: `reference_lines` (criteria 9, 10, 15) | Codex | fixed — tests/test_research_synthesis.py::test_cr_malformed_reference_reader, tests/test_research_synthesis.py::test_cr_malformed_reference_census, tests/test_research_synthesis.py::test_cr_malformed_reference_runner | — |

Reviewed commit: 3b579799349f03861dc59aafbcfd4f4c2c551c1e

Phase 6 verdict: codex 01a24d44-31fc-7cc2-80fc-acd8ba0f940b, 2026-12-06
Reviewer session: codex 01a24d44-31fc-7cc2-80fc-acd8ba0f940b — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1439 files, 6800 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-06: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1439 files, 6816 commits, 12 rules.

## Phase 6 — Codex, 2026-12-06

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R-1 | MAJOR | SPEC | base | `scripts/research_records.py::reference_lines`; `scripts/check_research_handoff.py::_parsed`; `scripts/research_census.py::publication_evidence`; `scripts/stage2_research_run.py::Run.verify_evidence` | A valid legacy inline envelope can contain a line such as `evidence: explanation` inside a fenced text block. The shared reference reader examines that line as publication syntax and rejects it as malformed, although the previous envelope reader treated it as fenced content. The handoff and census results therefore need not remain equivalent for valid legacy publications. Mechanism: fenced-reference-parsing; Choke point: `reference_lines` (criterion 13) | Codex | fixed — tests/test_research_synthesis.py::test_repair_fenced_legacy_evidence_is_inert | — |
| R-2 | MAJOR | SPEC | base | `scripts/stage2_research_run.py::Run.open`; `scripts/stage2_research_run.py::Run.recover_orphans` | If recovery restores an orphan belonging to a complete run while another referenced sidecar is missing or altered, `open` returns before `verify_evidence` runs. The command reports successful recovery instead of stopping and naming the damaged sidecar. Mechanism: recovery-bypasses-validation; Choke point: `Run.open` (criteria 9, 10, 15) | Codex | fixed — tests/test_research_synthesis.py::test_repair_recovery_checks_other_evidence | — |
| R-3 | MAJOR | MAINT | base | `scripts/stage2_research_run.py::Run.restored_research` | If a sidecar has lost its reference and its envelope has also changed, recovery computes a new digest and publishes a reference to the changed bytes even when the run store retains the original digest. The resulting reference makes the altered evidence appear valid instead of reporting the mismatch. Mechanism: orphan-digest-replacement; Choke point: `Run.restored_research` | Codex | fixed — tests/test_research_synthesis.py::test_repair_orphan_preserves_stored_digest | — |

Reviewed commit: 2c5d288e2c68d5b0147ff78c6ffe9825c61bb3be

Phase 6 verdict: codex 01a24d7b-d48a-7a03-85ed-3ddc46cb6472, 2026-12-06
Reviewer session: codex 01a24d7b-d48a-7a03-85ed-3ddc46cb6472 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1439 files, 6819 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-07: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1444 files, 6828 commits, 12 rules.

## Phase 6 — Codex, 2026-12-07

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | `scripts/research_records.py::read_sidecar`; `scripts/stage2_research_run.py::Run.verify_evidence`; `scripts/research_census.py::publication_evidence`; `scripts/check_research_handoff.py::_build` | A sidecar can contain a correctly delimited run envelope with no manifest record and have a matching digest. The handoff gate rejects it, but the runner accepts it and can start model calls; the census also attributes it as a publication. The shared reader must refuse malformed records consistently. Mechanism: inconsistent-record-validation; Choke point: shared sidecar reader (criteria 9, 10) | Codex | fixed — tests/test_research_synthesis.py::test_missing_sidecar_manifest_refused_by_every_consumer | — |

Reviewed commit: 19160279dceca54162e8bf13c137243198ec2ee4

Phase 6 verdict: codex 01a24da7-d430-7eb0-8250-33749913e9eb, 2026-12-07
Reviewer session: codex 01a24da7-d430-7eb0-8250-33749913e9eb — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1444 files, 6829 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-07: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1446 files, 6834 commits, 12 rules.

## Phase 6 — Codex, 2026-12-07

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | `scripts/research_records.py::read_sidecar`; `scripts/stage2_research_run.py::Run.verify_evidence`; `scripts/research_census.py::publication_evidence`; `scripts/check_research_handoff.py::_build` | A sidecar can contain a manifest fence whose body is invalid JSON, with a matching digest. The shared reader checks only that the fence exists: the runner can start model calls and the census can attribute the publication, while the handoff gate rejects it. A malformed sidecar must be refused by every consumer. This differs from the earlier finding about a missing manifest: the manifest fence is present. Mechanism: inconsistent-record-validation; Choke point: shared sidecar reader (criteria 9, 10, 15) | Codex | fixed — tests/test_research_synthesis.py::test_invalid_sidecar_manifest_refused_by_every_consumer | — |

returning mechanism: inconsistent-record-validation (first seen in F-1)

Reviewed commit: cee28d1c952163f5e084c43f0230e59d2b97837a

Phase 6 verdict: codex 01a24e5a-6afe-78c0-8bc7-4549df1a1887, 2026-12-07
Reviewer session: codex 01a24e5a-6afe-78c0-8bc7-4549df1a1887 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1446 files, 6834 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-07: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1446 files, 6839 commits, 12 rules.

## Phase 6 — Codex, 2026-12-07

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | scripts/stage2.py::_diff_header_paths, scripts/stage2.py::drop_evidence_files | An evidence sidecar under a change folder containing a space is not excluded from the paid review diff: the header parser truncates both paths at the space. The evidence file section then occupies the bounded diff and can displace eligible changes. Mechanism: diff-path-truncation; Choke point: _diff_header_paths (criterion 19) | Codex | rejected — unreachable: a change folder name cannot hold a space; scripts/new_change.py admits only ^[a-z0-9]+(-[a-z0-9]+)*$, and the evidence path below it is runner-generated hex (orchestrator, 2026-12-07) | — |
| P6-2 | MAJOR | SPEC | base | scripts/research_records.py::read_sidecar | A sidecar can contain arbitrary text before or after its single valid run envelope and still pass validation when the reference digest matches those bytes. The reader counts the envelope but never requires it to cover the sidecar body, so malformed evidence is measured. Mechanism: sidecar-envelope-boundary; Choke point: read_sidecar (criterion 10) | Codex | fixed — tests/test_research_synthesis.py::test_sidecar_rejects_text_outside_envelope | — |

Reviewed commit: da66f2db24e710562a8ad5ebe0ad22f5906371c0

Phase 6 verdict: codex 01a24e88-74e8-70b0-9eed-febff5778c0f, 2026-12-07
Reviewer session: codex 01a24e88-74e8-70b0-9eed-febff5778c0f — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1446 files, 6839 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-07: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1446 files, 6849 commits, 12 rules.

## Phase 6 — Codex, 2026-12-07

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-R1 | MAJOR | SPEC | base | `scripts/check_research_handoff.py::_parsed`, `scripts/research_records.py::read_sidecar`, `scripts/research_census.py::publication_evidence`, `scripts/stage2_research_run.py::Run.verify_evidence` | If a run envelope contains both inline records and a valid sidecar reference, the handoff gate refuses it, but the census attributes the publication and the runner accepts it before model calls. All three consumers must refuse the same ambiguous publication. Mechanism: mixed-publication-validation; Choke point: `research_records.read_sidecar` (criterion 9) | Codex | fixed — tests/test_research_synthesis.py::test_mixed_publication_refused_by_shared_reader | — |

Reviewed commit: 5985b7d06edde96dac4879ce2e4401885ab9032f

Phase 6 verdict: codex 01a24ea9-11e9-7ad2-b950-7a68e0039c4e, 2026-12-07
Reviewer session: codex 01a24ea9-11e9-7ad2-b950-7a68e0039c4e — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

P6-R1 is repaired in this pull request before it merges (maintainer, 2026-12-07):
`read_sidecar` refuses an envelope that holds both inline records and a sidecar
reference, so the runner, the census and the handoff gate refuse alike, the
runner before any model call. The wider shared validation stays with the
follow-up bead `coding-harness-n387`.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1453 files, 6902 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-synthesis/plan.md, plans/changes/research-synthesis/spec.md — unchanged

Stage-2 call, 2026-12-07: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1453 files, 6907 commits, 12 rules.

## Phase 6 — Codex, 2026-12-07

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Reviewed commit: 7a2a30e41e5bc1217342be9393338052858136bf

Phase 6 verdict: codex 01a250cd-0cd3-7040-9c24-97289f2b758f, 2026-12-07
Reviewer session: codex 01a250cd-0cd3-7040-9c24-97289f2b758f — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
