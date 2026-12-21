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

- **Answer:** what one reviewer returns for one review, as one JSON document. **Decision:** what the orchestrator settles for one finding, as a second JSON document of its own.
- **Defect:** a finding that reports something wrong. **Ambiguity:** a finding that asks an open question, today marked `[AMBIGUITY]`.
- **Refused:** reading the JSON into the type ends in an error and yields no value.
- **Text:** a JSON string that is not blank (at least one character outside Unicode `White_Space`) and holds no control character (Unicode category Cc, line breaks and tab included) and neither U+2028 nor U+2029. Lengths count Unicode scalar values, as JSON Schema does.
- **Optional:** the field may be absent or `null`; both mean the same, and writing leaves the field out. A field that a form does not have is refused, `null` included.
- **Finding id:** the grammar of `ROW_ID` in `scripts/findings_reader.py`: ASCII letters, digits, `.`, `_` and `-`, beginning with a letter or digit, with at least one digit (`L1-2`, `F-3`).
- **Fixture:** a JSON file under `tools/harness/crates/harness-schema/fixtures/<document>/accept/` or `.../refuse/`, where `<document>` is `reviewer-output` or `triage-decision` and names the type that reads it.
- **Product code:** everything under `src/` outside `#[cfg(test)]`. Tests, in `src/` or in `tests/`, are not product code.

## The two documents

The keys are fixed as written here, all lowercase.

```text
answer    {"verdict": "no_finding"}
          {"verdict": "findings", "findings": [<finding>, ...]}
finding   {"kind": "defect", "severity", "dimension", "locations", "summary", "mechanism", "choke_point" (optional)}
          {"kind": "ambiguity", "severity" (optional), "dimension", "locations", "summary"}
location  {"path", "line", "end_line" (optional)}
decision  {"decision": "taken" | "taken_not_a_test" | "taken_guard_test", "reason", "origin"}
          {"decision": "rejected", "reason", "duplicate_of" (optional): [<finding id>, ...]}
```

## Acceptance criteria

1. An answer is one of the two forms above, and `findings` holds at least one finding; every other document is refused.
   *Refuted by:* an accepted `no_finding` that also carries `findings`, an accepted empty findings list, an accepted unknown or missing verdict.
2. A finding is one of the two forms above. `severity` is `blocker`, `major` or `minor` in both forms, `dimension` is `spec` or `maint`, `locations` holds at least one location, and `summary` is a text.
   *Refuted by:* an accepted defect without severity or mechanism, an accepted ambiguity with a mechanism or a choke point, an accepted severity `high`, an accepted finding without a location, or a refused ambiguity without a severity.
3. If a document carries a field its form does not have, at any level, it is refused. For the answer this covers the fields a reviewer does not own: `id`, `origin`, `reviewer`, `status`, `decision` and `broke_test`.
   *Refuted by:* an accepted answer with one of these six fields in the document, a finding or a location; an accepted decision with a `status` field.
4. A location has a `path` and a `line`. The path is relative, uses `/`, has no empty, `.` or `..` part, and holds none of these: control character, whitespace, backtick, colon, comma, semicolon, parenthesis, bracket, pipe, backslash. The line is a JSON integer from 0 to 4294967295, where 0 names an absent item. The end line is an integer in the same range, allowed only when the line is above 0, and not smaller than the line.
   *Refuted by:* an accepted `../x`, `/x`, `a//b`, `a b.py` or `a.py:3` as a path; an accepted line `-1`, `1.5` or `"1"`, or a missing one; an accepted end line 3 for line 9, or an end line beside line 0; a refused line 0 without an end line; a refused end line equal to its line.
5. A mechanism name matches `[a-z0-9]+(-[a-z0-9]+)*` and has 2 to 64 characters. A choke point is a text of 1 to 120 characters without `;` or `|`. A reason is a text.
   *Refuted by:* an accepted `State_Loss`, a one-letter mechanism name or one of 65 characters, a choke point of 121 characters, a summary of blanks only, or a line break, U+0085 or U+2028 in a summary, a choke point or a reason; a refused choke point of 120 characters that are not ASCII.
6. An origin is the string `base` or `fix-r<N>` with N from 1 to 4294967295 and no leading zero.
   *Refuted by:* an accepted `fix-r0`, `fix-r01`, `BASE`, `diff` or an empty text; a refused `fix-r1`.
7. A decision is one of the forms above. When `duplicate_of` is given it holds at least one finding id, and no id twice, compared as written.
   *Refuted by:* an accepted taken form without an origin or with `duplicate_of`; an accepted `rejected` with an `origin`, `null` included; an accepted `"duplicate_of": []`, `[""]`, `["no id"]` or `["L1-1", "L1-1"]`; a refused `["L1-1", "L1-2"]`.
8. When a value of these types is written as JSON and read again, the same value comes back, compared as a value and not as bytes. Every case named in the refutations of criteria 1 to 7 is a fixture, and so is each form of the two documents.
   *Refuted by:* a fixture under `accept/` whose value differs after writing and reading; a named case or a form without a fixture; a test run that finds a fixture folder empty and stays green.
9. The crate exports the JSON Schema (draft 2020-12) of both documents as `schema/reviewer-output.schema.json` and `schema/triage-decision.schema.json` in the crate's folder, both committed. A test generates them again and fails when a committed file differs.
   *Refuted by:* a changed type with an unchanged schema file and green tests.
10. The exported schema states every rule of criteria 1 to 7 except those the crate's top-level documentation (`src/lib.rs`) lists as held by the code alone: an end line against its line, and the largest N of an origin. That includes the value lists, required fields, no unknown fields, least and greatest lengths and numbers, the patterns, and `uniqueItems` for `duplicate_of`.
    *Refuted by:* a schema in which one of these is missing, for example a mechanism name without its pattern or its greatest length; a third rule that only the code holds.
11. The workspace carries `tools/harness/rust-toolchain.toml` with the same channel and components as `tools/supervisor/rust-toolchain.toml`, a committed `Cargo.lock`, and exactly three direct dependencies: `serde`, `serde_json` and `schemars`. Every package in the lock that is not the crate itself comes from crates.io and carries a checksum.
    *Refuted by:* a different channel or a missing component, an untracked lock, a fourth direct dependency (test and build dependencies included), or a locked package from another source or without a checksum.
12. The workspace forbids `unsafe` code everywhere and `unwrap`, `expect`, `panic!`, `todo!` and `unimplemented!` in product code, at the lint level `forbid`, which no `allow` in the code can lift. The leg script checks formatting and lints, with every warning an error, before it builds and tests; each crate is checked by its own platform gate through the one workdir argument.
    *Refuted by:* a run of the leg script that stays green for a crate with an unformatted file or a clippy warning; an `unwrap` in this workspace's product code that passes, with or without `#[allow(clippy::unwrap_used)]`; a lint at the level `deny` or below.
13. A second platform gate, `harness-platforms`, runs `python3 scripts/supervisor_leg.py tools/harness` on macOS, Linux and Windows on the workflow's existing triggers (pushes to `main`, pull requests, merge groups). The leg builds and tests with `--locked`, and a failed run on any platform fails the required check `verify`. A repository without `tools/harness/Cargo.toml` keeps a green job, and the gate is hosted only, so the local `make verify` calls no cargo.
    *Refuted by:* a missing platform or trigger, a build or test without `--locked`, a red platform run under a green `verify`, a kit repository that goes red for the absent folder, or the gate in the local run's list.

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
- Moved in the same pull request: `decisions/gates.yaml` (by the orchestrating session, held path), the generated `.github/workflows/ci.yml`, `docs/governance/gate-catalog.md`, the ignore line for `tools/harness/target/`, and `tests/test_supervisor_skeleton.py`, whose list of platform gates grows to the two ids and whose leg commands grow by the two checks. No ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request is a decision pull request, because it changes the gate list. It carries no `Closes-Bead` trailer: bead coding-harness-yv9i.5 stays open for its later cuts, and the body names it.
- Special runs: none.

## Open decisions

None open.
