---
title: "Research — census-attribution-forms"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-w5wi
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# census attribution forms — Research

## Topic (bead coding-harness-w5wi)

> Lens-2 rows L2-2, L2-3, L2-5 of change census-producer-kind (bead coding-harness-4bhp), 2026-12-12, reviewer claims not reproduced by the night session. scripts/research_census.py model_attribution reads the loaded value of produced_by: a field written twice keeps the later copy (settled there as out of scope, S-1), and !!omap or !!set values are not Mappings. Such a file can stay without any finding. Also L2-4/L2-6 (MINOR): the finding text 'opening skeleton notice over published research' is emitted for files with no publication evidence.

Stage-2 call, 2026-12-14: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1694 files, 8092 commits, 12 rules.

## Runner exploration — 2026-12-14

Phase 1 (explore) for `census-attribution-forms`, as the read-only explorer. I did not run `prepare-explore` or `explore`: this seat has no shell, so the runner steps are the orchestrator's to run. Below is the research content for `research.md`, ready to append.

## What exists today

- **The topic and its source.** `plans/changes/census-attribution-forms/research.md` is a skeleton with the topic (bead coding-harness-w5wi). It cites reviewer rows L2-2, L2-3, L2-5 and MINOR rows L2-4/L2-6 of change `census-producer-kind` (bead coding-harness-4bhp, 2026-12-12). The reviewer claims were not reproduced by the night session. The topic names three defects: a `produced_by` field written twice, `!!omap`/`!!set` values, and the opening-notice finding.
- **The census code.** `scripts/research_census.py`:
  - `model_attribution(producer)` (line 181) is true when a producer record has a `model` key of any value or `kind: llm-session`. It accepts a single mapping or a list, and skips non-Mapping records.
  - `metadata_problems(header, raw_header, program, publication_day)` (line 101) runs the metadata checks. It counts the owned top-level keys and reports `expected exactly one field` for each duplicate. It also walks duplicate keys inside `produced_by` and `review`. Per record it checks kind, name, version and the `model` value.
  - `_file_findings` (line 219) runs the checks only when there is publication evidence (`program`), a model attribution, or `provenance: ai-drafted-reviewed`. When they run, it also emits `opening skeleton notice over published research` if `stage2.research_opening_notices` matches. The notice therefore appears under the same trigger, not only with publication evidence.
  - The header is read with `yaml.safe_load`, so the trigger sees the loaded value. Where `produced_by` is written twice, the later copy wins.
- **The neighbour spec.** `plans/changes/census-producer-kind/spec.md` (`class: bounded`, `implementation_status: done`) defines model attribution with seven criteria. Open decision S-1 says the trigger reads the loaded value of `produced_by`, that the later of two written copies counts, and that reading every copy is out of scope. S-2 and S-3 name the regression combination: a `model` key, no `kind: llm-session`, provenance other than `ai-drafted-reviewed`, and no publication evidence.
- **Tests.** `tests/test_explore_provenance.py` covers the census. It has cases for `opening skeleton notice over published research` (around lines 209, 705 and 733). `tests/test_findings_per_model.py:152` tests a different `model_attribution`, a function of the same name in another module.
- **Index.** `plans/INDEX.md:1002` lists this change as `draft`, `implementation_status: none`.

## What is unclear

- **Not found:** no test in `tests/` exercises `!!omap` or `!!set` as a `produced_by` value for the census. The `!!set` hit in `tests/test_stage2_research_refs.py:221` concerns a different reader.
- **Not read:** the L2-2 to L2-6 rows in `census-producer-kind/findings.md` (the file exceeds the read limit). The topic's wording is the only record of them here. Their exact reproduction steps are an open question.
- **Behaviour of `!!omap` and `!!set` (from the code, not run):** `yaml.safe_load` returns a list of tuples for `!!omap` and a set for `!!set`. Neither is a Mapping, so `model_attribution` returns false and the trigger does not fire. That fits the topic's claim that such a file can stay without a finding. A run is needed to confirm it.
- **Opening notice on files without publication evidence:** the code path emits it whenever the trigger holds, including `ai-drafted-reviewed` provenance without publication evidence. Whether L2-4 and L2-6 are a defect or intended is a question for the spec.
- **Header gaps:** `research.md` carries no `class:` and no `neighbours:` header. The phase-1 runner requires both, so `prepare-explore` and `explore` will refuse until they are added. This is a fact about the artifact, not a decision.

## Files a change would have to touch (from reading)

- `scripts/research_census.py`: `model_attribution`, `metadata_problems`, `_file_findings`, and possibly the duplicate-key handling for `produced_by`.
- `tests/test_explore_provenance.py`: regression cases for the trigger and the opening notice.
- `plans/changes/census-attribution-forms/`: the spec, decisions and findings this change would write.

Next step for the orchestrator: add `class:` and `neighbours:` to the `research.md` header, then run `python3 scripts/stage2.py prepare-explore census-attribution-forms`. Its report goes to the maintainer before `explore ... --availability-reported <id>`.
