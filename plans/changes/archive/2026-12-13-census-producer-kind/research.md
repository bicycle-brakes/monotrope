---
title: "Research — census-producer-kind"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-4bhp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# census producer kind — Research

## Topic (bead coding-harness-4bhp)

> Class: bounded. Follow-up of phase-6 finding EP6-5 of change explore-provenance (bead coding-harness-g19n, Codex 2026-11-09, reproduced): scripts/research_census.py:126 — with provenance: human-written and produced_by without kind, the census returns no findings despite missing kind, review and dates. Fix: explicit model attribution triggers validation even when kind or provenance is defective. Maintainer 2026-11-09: PR now, MAJOR as follow-up bead.

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1622 files, 7794 commits, 12 rules.

## Runner exploration — 2026-12-12

## Research: census-producer-kind (bounded, bead coding-harness-4bhp)

**What exists today**

- `plans/changes/census-producer-kind/research.md` is the skeleton. Its frontmatter has `provenance: human-written`, no `produced_by`, no `review`, and no `neighbours:` header. Its body holds the topic (bead coding-harness-4bhp, class bounded, follow-up of phase-6 finding EP6-5 of change explore-provenance, bead coding-harness-g19n, reproduced by Codex on 2026-11-09) and one Stage-2 call line dated 2026-12-12 (explore, route haiku, model claude-haiku-5-5, leak check clean over 1622 files, 7794 commits, 12 rules).
- `plans/INDEX.md` lists this change as `draft | none | 2026-12-12 | coding-harness-4bhp`.
- The census logic is in `scripts/research_census.py`:
  - `_file_findings` decides whether a file is checked at all. It runs `metadata_problems` only when one of three conditions holds: `publication_evidence` returns a program, or `model_attribution(header.get("produced_by"))` is true, or `header.get("provenance") == "ai-drafted-reviewed"`. Otherwise the file yields no findings.
  - `model_attribution` is true only when some `produced_by` record has `kind == "llm-session"`. A `produced_by` entry without `kind` does not count.
  - `publication_evidence` attributes a publication only from a visible shared-reader envelope (`research_records.parse_envelopes`, the swarm form) or from a `## Runner exploration — <date>` heading preceded by a `Stage-2 call, … explore · … endpoint <id>` line. The skeleton has the Stage-2 call line but no `## Runner exploration` heading, so this change yields no program.
  - `metadata_problems` checks `provenance`, `produced_by` (kind, name in `PROGRAMS`, version as a day, model), and `review` (pending), plus the date ordering.
- `tests/test_explore_provenance.py` covers the census. `test_census_swarm_heading_ends_stock_exemption` (around lines 343–378) parametrises the swarm and single publication cases and the stock exemption. Other tests use headers with `provenance: human-written` and `produced_by` fields (lines 43, 135–186, 336–348, 407–408, 467–489, 524–525, 545, 567, 581). I read only the parts shown; I did not read the full test file.
- `scripts/ci_gates.py` (around lines 175–178) names `research_census.py` as a library tested by `tests/test_explore_provenance.py`, and gives the gate name `research-census`.

**Where the reported defect sits, as read from the code**

- The reproduced case is a file with `provenance: human-written` and a `produced_by` entry without `kind`, with no publication evidence in the body. For that file, all three conditions in `_file_findings` are false, so the census returns nothing. This matches the bead's description: the census is silent about missing kind, review and dates.
- The bead's fix direction (explicit model attribution triggers validation even when kind or provenance is defective) would have to change the condition at `_file_findings` (research_census.py around line 244) or `model_attribution`. I have not designed the change.

**What is unclear, and what I did not read**

- The bead's current text and acceptance criteria are in the tracker (Dolt under `.beads/`), which these tools cannot read. Whether the Codex reproduction used exactly this header shape is therefore not verified here.
- Whether the explore-provenance archived spec (`plans/changes/archive/2026-11-16-explore-provenance/spec.md`) fixes a rule for a `produced_by` entry without `kind` is not read in full. Only its header and the lines naming g19n were seen.
- `research_records.py` (envelope reader) and `stage2.producer_for`, `stage2.research_visible_text` and `stage2.research_opening_notices` were not read; their behaviour is taken from call sites only.
- The `class:` declaration is not in the frontmatter of `research.md`. The class `bounded` appears only in the body text of the topic. The `explore` runner reads the class from `--class` and from the headers of `research.md` and `spec.md`; whether a body mention counts as a declaration is not established by this read.
- No `neighbours:` header is present. It is required only for the swarm route, which this bounded change does not use.
- The skeleton's `owner: Data Architect` and `provenance: human-written` are unchanged; the research file's own note says a model-written fill must set `ai-drafted-reviewed` with `produced_by` and `review`. That is the runner's and the maintainer's concern, not part of this research.
