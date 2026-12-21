---
title: "Spec — harness-schema-crate"
status: draft
implementation_status: none
date: 2026-12-21
last_reviewed: 2026-12-21
updated: 2026-12-21
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-21", model: "claude-opus-5-6"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, rust, findings]
class: bounded
appetite: 4
adr_files: []
neighbours:
  - plans/changes/archive/2026-12-13-supervisor-skeleton/spec.md
---

# Spec — harness-schema-crate

A Rust library crate holds the types of a review finding, refuses every malformed answer, and exports its JSON Schema, built and tested on three operating systems (first cut of bead coding-harness-yv9i.5). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Read at `0f66faa84` (2026-12-21); its code equals `origin/main` at `32c4c56a1`.

- A reviewer answers with Markdown table rows, and code reads their meaning back out of free text: the location by two different patterns (`where_locations` in `scripts/stage2.py`, `LOCATION` in `scripts/stage2_review_lenses.py`), the mechanism name out of the last words of the finding (`mechanism_suffix`), a decision out of a status sentence (`parse_status` in `scripts/findings_reader.py`).
- No code states the allowed values in one place. Severity and dimension are free text for the reader, and Origin is checked only once a row is taken (`research.md`, section 1).
- The draft of a typed answer in pull request 594 would lose findings and refuse forms that are valid today (`decisions.md`, the measured list).
- No gate runs a Rust linter, so a rule against `unsafe` or `unwrap` would hold on paper only (`research.md`, section 2).

## Terms

- **Answer:** what one reviewer returns for one review, as one JSON document.
- **Defect:** a finding that reports something wrong. **Ambiguity:** a finding that asks an open question, today marked `[AMBIGUITY]`.
- **Refused:** reading the JSON into the type ends in an error and yields no value.
- **Fixture:** a JSON file under `tools/harness/crates/harness-schema/fixtures/`, in a folder `accept/` or `refuse/` per type.

## Acceptance criteria

1. An answer is either `{"verdict": "no_finding"}` or `{"verdict": "findings", "findings": [...]}` with at least one finding; every other document is refused.
   *Refuted by:* an accepted `no_finding` that also carries `findings`, an accepted empty findings list, an accepted unknown verdict or a missing one.
2. A finding is either a defect or an ambiguity, named by `kind`. Both carry a dimension (`spec` or `maint`), at least one location and a summary. A defect also carries a severity (`blocker`, `major` or `minor`) and a mechanism name, and may carry a choke point. An ambiguity may carry a severity and carries neither a mechanism name nor a choke point.
   *Refuted by:* an accepted defect without severity or mechanism, an accepted ambiguity with a mechanism, an accepted finding without a location, or a refused ambiguity without a severity.
3. If an answer names a field the reviewer does not own, it is refused: `id`, `origin`, `reviewer`, `status`, `decision` and `broke_test`, or any other unknown field, at any level.
   *Refuted by:* an accepted answer that carries one of these fields in the document, a finding or a location.
4. A location is a repository path and a line, with an optional end line. The path is relative, uses `/`, has no empty, `.` or `..` part, and holds no control character, whitespace, backtick, colon, comma, semicolon, parenthesis, bracket, pipe or backslash. Line 0 names an absent item. An end line is allowed only when the line is above 0 and is not smaller than it.
   *Refuted by:* an accepted `../x`, `/x`, `a//b`, `a b.py` or `a.py:3` as a path; an accepted end line 3 for line 9, or an end line beside line 0; a refused line 0 without an end line; a refused end line equal to its line.
5. Texts keep today's limits. A mechanism name matches `[a-z0-9]+(-[a-z0-9]+)*` and has 2 to 64 characters; a choke point has 1 to 120 characters without `;` or `|`; a summary is not blank. None of them, nor the reason of a decision, is blank or holds a line break or another control character.
   *Refuted by:* an accepted `State_Loss`, a one-letter mechanism name, a choke point of 121 characters, a summary of blanks only, or a line break in any of these texts.
6. An origin is exactly `base` or `fix-r<N>` with N from 1 to 4294967295 and no leading zero.
   *Refuted by:* an accepted `fix-r0`, `fix-r01`, `BASE`, `diff` or an empty text; a refused `fix-r1`.
7. A decision is one of `taken`, `taken_not_a_test`, `taken_guard_test` and `rejected`, each with a reason. The three taken forms carry an origin; `rejected` carries none, and may name one or more findings it duplicates, each once.
   *Refuted by:* an accepted taken form without an origin, an accepted `rejected` with an origin, a taken form that names duplicates, an accepted repeated duplicate, or a refused `rejected` with two different duplicates.
8. When a value of these types is written as JSON and read again, the same value comes back.
   *Refuted by:* a fixture under `accept/` whose value differs after writing and reading.
9. The crate exports the JSON Schema of the answer and of the decision, and both files are committed. A test generates them again and fails when a committed file differs.
   *Refuted by:* a changed type with an unchanged schema file and green tests.
10. While a rule can be stated in JSON Schema for one field, the exported schema states it: the closed value lists, required fields, no unknown fields, the minimum lengths, and the patterns of criteria 4 to 6. The rules it cannot state (an end line against its line, a duplicate named twice counted by value) are named in the crate's documentation.
    *Refuted by:* a schema in which severity, a mechanism name or a path is a plain string without its list or pattern, or one that allows unknown fields; a rule only the code knows and the documentation does not name.
11. The workspace pins Rust to the version of `tools/supervisor/rust-toolchain.toml` and has exactly three direct dependencies, `serde`, `serde_json` and `schemars`. Every package in `Cargo.lock` that is not the crate itself comes from crates.io and carries a checksum.
    *Refuted by:* a different toolchain version, a fourth direct dependency (test dependencies included), or a locked package from another source or without a checksum.
12. The workspace forbids `unsafe` code, and its product code may not call `unwrap`, `expect`, `panic!`, `todo!` or `unimplemented!`. Each platform run checks formatting and lints, with every warning an error, for this workspace and for the supervisor crate.
    *Refuted by:* a platform run that stays green with an `unwrap` in the product code, an unformatted file or a clippy warning in either crate.
13. When CI runs on a push, a pull request or a merge group, it builds and tests the workspace on macOS, Linux and Windows, and a failed run on any of them fails the required check `verify`. A repository without `tools/harness/Cargo.toml` keeps a green job, and the local `make verify` needs no Rust.
    *Refuted by:* a missing platform or event, a red platform run under a green `verify`, a kit repository that goes red for the absent folder, or a local run that calls cargo.

## Non-goals

- A program to call from a shell, the store of findings, the Markdown rendering, the leak check: later cuts of the same bead.
- Any change to what the runner, the prompts or the reviewers do today. The switch to typed answers belongs to beads coding-harness-k7tv and coding-harness-np8z, the latter with an ADR amendment.
- Prebuilt programs and their way into other repositories: the delivery cut of this bead, needed before anything calls Rust.
- Whether a path is tracked by git and whether a line exists in the file: the crate reads no file.
- Reading today's Markdown tables or converting old findings.

## Protected areas

- `scripts/stage2*.py` and `scripts/findings_reader.py`: no Python code is replaced, and two open branches edit them (`fix/origin-cell-form`, `fix/where-cell-grammar`).
- `tools/supervisor/`: its crate stays free of dependencies (`tests/test_supervisor_skeleton.py`).
- `prompts/`, `scripts/kit/`: the crate does not travel; the catch-all `tools/` classifies it as staying here.

## Definition of Done

- `verify` green, both platform gates included, on the pull request's commit.
- Moved in the same pull request: `decisions/gates.yaml` (by the orchestrating session, held path), the generated `.github/workflows/ci.yml` and `docs/governance/gate-catalog.md`. No ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request is a decision pull request, because it changes the gate list. It carries no `Closes-Bead` trailer: bead coding-harness-yv9i.5 stays open for its later cuts, and the body names it.
- Special runs: none.

## Open decisions

None open.
