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

- **The crate:** the package `harness-schema` in `tools/harness/crates/harness-schema/`, a member of the workspace whose manifest is `tools/harness/Cargo.toml`.
- **Answer:** the findings one reviewer returns for one review of the loop (phase 4b) or of phase 6, as one JSON document. The spec review (phase 2a) and the guard evidence of phase 6 are not part of it (Non-goals). **Decision:** what the orchestrator settles for one finding, as a second JSON document of its own.
- **Defect:** a finding that reports something wrong. **Ambiguity:** a finding that asks an open question, today marked `[AMBIGUITY]`.
- **Refused:** reading the JSON into the type ends in an error and yields no value.
- **Text:** a JSON string that is not blank (at least one character outside Unicode `White_Space`) and holds no control character (Unicode category Cc, line breaks and tab included) and neither U+2028 nor U+2029. Lengths count Unicode scalar values, as JSON Schema does.
- **Optional:** the field may be absent or `null`; both mean the same, and writing leaves the field out. A field that a form does not have is refused, `null` included.
- **Finding id:** the grammar of `ROW_ID` in `scripts/findings_reader.py`: ASCII letters, digits, `.`, `_` and `-`, beginning with a letter or digit, with at least one digit (`L1-2`, `F-3`).
- **Fixture:** a named case in one of four JSON files, `fixtures/reviewer-output/accept.json`, `fixtures/reviewer-output/refuse.json`, `fixtures/triage-decision/accept.json` and `fixtures/triage-decision/refuse.json`, in the crate's folder. Each file is a list. An accept case is `{"case", "document"}`; a refuse case is `{"case", "error", "document"}`, where `error` is a part of the message that only the named rule gives. A refuse case that the schema cannot refuse also carries `"code_only"` with the name of its rule: `end-line-relation`, `origin-maximum` or `number-notation` (criterion 10).
- **Product code:** everything under `src/` outside `#[cfg(test)]`. Tests, in `src/` or in `tests/`, and examples in documentation comments are not product code.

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
   *Refuted by:* an accepted defect without severity or mechanism, an accepted ambiguity with a mechanism or a choke point, an accepted severity `high`, an accepted finding whose `locations` is missing or empty, or a refused ambiguity without a severity.
3. If a document carries a field its form does not have, at any level, it is refused. For the answer this covers the fields a reviewer does not own: `id`, `origin`, `reviewer`, `status`, `decision` and `broke_test`.
   *Refuted by:* an accepted answer with one of these six fields in the document, a finding or a location; an accepted decision with a `status` field.
4. A location has a `path` and a `line`. The path is relative, uses `/`, has no empty, `.` or `..` part, and holds none of these: control character, whitespace (Unicode `White_Space`), backtick, colon, comma, semicolon, parenthesis, square bracket, pipe, backslash. The line is an integer from 0 to 4294967295, written as plain digits, without a sign, a fraction or an exponent; 0 names an absent item. The end line is an integer in the same range, allowed only when the line is above 0, and not smaller than the line.
   *Refuted by:* an accepted `../x`, `/x`, `a//b`, `a b.py` or `a.py:3` as a path; an accepted line `-1`, `-0`, `1.0`, `1e0`, `1.5`, `"1"` or `4294967296`, or a missing one; an accepted end line 4294967296; an accepted end line 3 for line 9, or an end line beside line 0; a refused line 0 without an end line; a refused end line equal to its line; a refused path `docs/{a}.md`; an accepted path that holds U+00A0 or U+2028.
5. A mechanism name matches `[a-z0-9]+(-[a-z0-9]+)*` and has 2 to 64 characters. A choke point is a text of 1 to 120 characters without `;` or `|`. A reason is a text.
   *Refuted by:* an accepted `State_Loss`, a one-letter mechanism name or one of 65 characters, a choke point of 121 characters, a summary of blanks only, or a line feed, a carriage return, U+0085 or U+2028 in a summary, a choke point or a reason; a refused choke point of 120 characters that are not ASCII; a refused summary that is U+FEFF alone, which is not `White_Space`.
6. An origin is the string `base` or `fix-r<N>` with N from 1 to 4294967295 and no leading zero.
   *Refuted by:* an accepted `fix-r0`, `fix-r01`, `fix-r4294967296`, `BASE`, `diff` or an empty text; a refused `fix-r1` or `fix-r4294967295`.
7. A decision is one of the forms above. When `duplicate_of` is given it holds at least one finding id, and no id twice, compared as written.
   *Refuted by:* an accepted taken form without an origin or with `duplicate_of`; an accepted `rejected` with an `origin`, `null` included; an accepted `"duplicate_of": []`, `[""]`, `["no id"]` or `["L1-1", "L1-1"]`; a refused `["L1-1", "L1-2"]`.
8. When an accept case is read, written and read again, the same Rust value comes back, and the written document equals the case's document as a JSON value (key order apart, list order included) once its `null` fields are left out. When a refuse case is read, the error contains the case's `error` text. The cases cover every value and every combination that the refutations of criteria 1 to 7 name (each of the six fields at each of the three levels, each character in each text), every document form (the three taken decisions count as three), and each optional field given, absent and `null`. Beyond the named values, each listed character, each forbidden part and each clause of a grammar is a rule with a case of its own: an unknown and a missing value of every closed list, every character the path and the choke point refuse, a `.` part, a trailing `/`, a leading, trailing and doubled hyphen in a mechanism name, a finding id without a digit and one that begins with `-`.
   *Refuted by:* a rule deleted from the code while the test run stays green; a writer that emits `null`, or that sorts `duplicate_of`; a named value or combination without a case; an empty fixture file with green tests.
9. The crate exports the JSON Schema (draft 2020-12) of both documents as `schema/reviewer-output.schema.json` and `schema/triage-decision.schema.json` in the crate's folder, both committed. Two public functions return them. A test generates them again and fails when a committed file differs as text, line endings apart; the same test writes the files instead when the environment variable `HARNESS_SCHEMA_UPDATE` is `1`, and CI never sets it.
   *Refuted by:* a changed type with an unchanged schema file and green tests; a platform run that is red only because git checked the file out with other line endings.
10. Schema and code agree. The committed schema accepts the document of every accept case and refuses that of every refuse case. The one exception is a `code_only` case, which the schema must accept. It belongs to exactly one of three rules, which the crate's top-level documentation (`src/lib.rs`) lists by name:
    - `end-line-relation`: the end line is smaller than its line, or stands beside line 0;
    - `origin-maximum`: the origin fits the pattern and its N is above 4294967295;
    - `number-notation`: a line or end line is a whole number not written as plain digits (`1.0`, `1e0`, `-0`).

    A test in `tests/`, run by the local `make verify` without Rust, checks this. For a `code_only` case it works out from the document that the named rule is broken. It reads the schema with a small reader of the keywords the two files use, in the meaning of JSON Schema and ECMA-262: a number with a zero fraction is an integer, `true` is none, and `$` is the end of the text. A keyword it does not know is an error. So is a pattern that uses anything whose meaning could differ between Python and ECMA-262: the only escapes allowed are `\xHH`, `\uHHHH` and a backslash before a punctuation mark, and a bare `.` is allowed only inside a character class.
    *Refuted by:* a schema whose origin pattern admits `fix-r0`, whose mechanism name may have 65 characters, or that refuses the summary U+FEFF, with green tests, a `code_only` mark on the case included; a mark on a case whose document does not break the named rule; a keyword or a pattern escape the test passes over in silence.
11. The workspace carries `tools/harness/rust-toolchain.toml` with the same channel and components as `tools/supervisor/rust-toolchain.toml`, a committed `Cargo.lock`, and exactly three direct dependencies: `serde`, `serde_json` and `schemars`. Every package in the lock that is not the crate itself comes from crates.io and carries a checksum.
    *Refuted by:* a different channel or a missing component, an untracked lock, a lock that no longer fits the manifests under a green platform run, a fourth direct dependency (test and build dependencies included), or a locked package from another source or without a checksum.
12. The workspace forbids `unsafe` code everywhere and `unwrap`, `expect`, `panic!`, `todo!` and `unimplemented!` in product code, at the lint level `forbid`, which no `allow` in the code can lift. The leg script runs `cargo fmt --check` and `cargo clippy --locked --all-targets -- -D warnings` before it builds and tests; `tools/harness/clippy.toml` exempts tests from the bans on `unwrap`, `expect` and `panic!`; each crate is checked by its own platform gate through the one workdir argument.
    *Refuted by:* a run of the leg script that stays green for a crate with an unformatted file or a clippy warning; an `unwrap` in this workspace's product code that passes, with or without `#[allow(clippy::unwrap_used)]`; a lint at the level `deny` or below.
13. A second platform gate, `harness-platforms`, blocking, with cost `minutes` and `floor: false` like `supervisor-platforms`, runs `python3 scripts/supervisor_leg.py tools/harness` on macOS, Linux and Windows on the workflow's existing triggers (pushes to `main`, pull requests, merge groups). Every cargo command of the leg that reads the lock runs with `--locked`, and a failed run on any platform fails the required check `verify`. A repository without `tools/harness/Cargo.toml` keeps a green job, and the gate is hosted only, so the local `make verify` calls no cargo.
    *Refuted by:* a missing platform or trigger, a lint, build or test command without `--locked`, a red platform run under a green `verify`, a kit repository that goes red for the absent folder, or the gate in the local run's list.

14. No value of these types breaks a rule the reader enforces: each field with a rule is private or has a type that only a checking constructor makes, so a document the crate writes is one it reads.
    *Refuted by:* code outside the crate that compiles and builds a blank summary, a location with end line 3 for line 9, or an empty list of findings.

15. A JSON text that repeats a key in one object, or that holds an unpaired surrogate escape, is refused. Both concern the text before any schema sees it, so they are no fixtures: a Rust test hands the crate the raw text, and `src/lib.rs` names them beside the three rules.
    *Refuted by:* an accepted `{"verdict":"no_finding","verdict":"no_finding"}`, an accepted finding that names `summary` twice, or an accepted summary `"\ud800"`.

## Non-goals

- A program to call from a shell, the store of findings, the Markdown rendering, the leak check: later cuts of the same bead.
- Any change to what the runner, the prompts or the reviewers do today. The switch to typed answers belongs to beads coding-harness-k7tv and coding-harness-np8z, the latter with an ADR amendment.
- Prebuilt programs and their way into other repositories: the delivery cut of this bead, needed before anything calls Rust.
- Whether a path is tracked by git and whether a line exists in the file: the crate reads no file.
- Reading today's Markdown tables or converting old findings.
- The spec review (phase 2a): its defects carry no mechanism name, and its origins are `spec` or `research`. A typed form for it is a decision of its own.
- The guard-evidence lines a phase-6 review returns beside its findings (ADR 0023): they keep their form of today. The change that switches phase 6 to typed answers decides where they go (beads coding-harness-k7tv and coding-harness-np8z).

## Protected areas

- `scripts/stage2*.py` and `scripts/findings_reader.py`: no Python code is replaced, and two open branches edit them (`fix/origin-cell-form`, `fix/where-cell-grammar`).
- `tools/supervisor/`: its crate stays free of dependencies (`tests/test_supervisor_skeleton.py`).
- `prompts/`, `scripts/kit/`: the crate does not travel; the catch-all `tools/` classifies it as staying here.

## Definition of Done

- `verify` green, both platform gates included, on the pull request's commit.
- Moved in the same pull request: `decisions/gates.yaml` (by the orchestrating session, held path), the generated `.github/workflows/ci.yml`, `docs/governance/gate-catalog.md`, the ignore line for `tools/harness/target/`, and `tests/test_supervisor_skeleton.py`, whose list of platform gates grows to the two ids and whose leg commands grow by the two checks, `scripts/supervisor_leg.py`, and `tests/test_ci.py`, whose list of gates that cost minutes grows by one and whose helper `_runners_gate_file` takes every gate with `runners` out of its copy of the gate list, instead of the one it names today, so the tests of the platform jobs hold whatever other platform gate exists. No ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request is a decision pull request, because it changes the gate list. It carries no `Closes-Bead` trailer: bead coding-harness-yv9i.5 stays open for its later cuts, and the body names it.
- Special runs: none.

## Open decisions

None open.
