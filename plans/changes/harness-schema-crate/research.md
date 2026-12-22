---
title: "Research — harness-schema-crate"
status: draft
implementation_status: none
date: 2026-12-21
last_reviewed: 2026-12-21
updated: 2026-12-21
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.5
class: bounded
neighbours:
  - plans/changes/archive/2026-12-13-supervisor-skeleton/spec.md
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: [{kind: llm-session, name: claude-code, version: "2026-12-21", model: "claude-opus-5-6"}, {kind: llm-session, name: claude-code, version: "2026-12-21", model: "claude-haiku-5-5"}]
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# harness schema crate — Research

## Topic (bead coding-harness-yv9i.5)

> Maintainer, 2026-12-08 (chat), on runner-modules (bead coding-harness-vg9): first chose 'a first core as a Rust program in this change', then 'Ich möchte nicht, dass mehrere Sachen gleichzeitig gepflegt werden', then 'Rust erst, wenn der Lieferweg steht'. So: exactly one implementation per runner core, never a Python and a Rust version side by side as a standing state.
>
> This change follows runner-modules, which delivers the seam rule (cores without side effects that exchange plain data) and the measurement of where the runner's cores spend time. It builds (1) the delivery path: CI builds the Rust programs for macOS and Linux with checksums, the kit fetches the fitting one, no receiving repository needs a Rust toolchain; (2) the most expensive core as a Rust program with a JSON contract (the maintainer: measure first, then choose); the Python version of that core is removed in the same step. If the core is the leak check, both versions are compared on the same inputs before the switch, as a step of the change and not as a standing second version. Not measured: whether Rust saves run time here — the measured time lies in tests and model calls. Nothing is built.

## Scope of this change (first cut of the bead)

> Class: bounded. The maintainer decided on 2026-12-21 (chat, verbatim: 'Mache Rust jetzt') that the
> Rust work starts now, before the LakeSwitch proof (bead coding-harness-04fj.1). The downside
> was shown with the question: the proof comes later. This replaces the order in which Rust waits for that proof.
>
> In scope: a Cargo workspace under `tools/harness/` with one library crate, `harness-schema`. It holds
> the types of a review finding (the reviewer's answer, a location, the origin, the triage decision),
> refuses invalid JSON, and exports the JSON Schema. The three hosted platforms build and test it.
>
> Out of scope: a command-line program, any call from `scripts/stage2.py`, the findings store, the
> Markdown renderer, the leak check, prebuilt binaries and their delivery through the kit. No Python
> code is replaced, so no core exists in two languages after this change.
>
> Source of the proposed shape: section B of the handover in pull request 594 (unmerged on 2026-12-21).
> The maintainer chose Python plus Rust and this first piece in that session on 2026-12-18.
>
> Two unmerged branches change the rules for the same cells: `fix/origin-cell-form` (Origin) and
> `fix/where-cell-grammar` (Where). Their specs are not on `main` and are not neighbours by path.

What phase 1 has to establish, as facts with their source:

1. Which values the Python code accepts today for severity, dimension, origin, status and location of a
   findings row, and where each rule lives.
2. Which tests, gates and generated files name `tools/supervisor` or assume exactly one crate, one
   platform gate or a crate without dependencies.
3. Which rules of this repository apply to new third-party packages, and whether any covers Rust.
4. What the kit manifest and the kit probe require for a new folder under `tools/`.

Stage-2 call, 2026-12-21: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1751 files, 8491 commits, 12 rules.

## Runner exploration — 2026-12-21

## Research: harness-schema-crate (phase 1, facts only)

Everything below is read from this worktree at HEAD `0f66faa84`. Each statement names its file and symbol. Nothing here is a design or a recommendation.

### 1. Findings-row vocabulary in the Python code

The reader and the runner split the work. `scripts/findings_reader.py` states in its module docstring (around lines 72–86) that the reader does not enforce severity, dimension or origin vocabulary ("the reader measures, a gate enforces", maintainer, 2026-11-20). It does enforce the row shape: width, a non-blank cell set, and the status cell.

- **Columns.** `ROW_COLUMNS` in `scripts/findings_reader.py` and `scripts/stage2.py`: ID, Severity, Dimension, Origin, Where, Finding, Reviewer, Status, Broke a test. Released rows add Phase 6 (`RELEASED_COLUMNS`). The template's seven-column phase-6 table is `TEMPLATE_COLUMNS`. Widths are fixed by `ROW_WIDTHS` in `scripts/findings_reader.py`.
- **Severity.** `SEVERITIES = {"BLOCKER", "MAJOR", "MINOR"}` in `scripts/stage2.py`. `review_severity()` in `scripts/stage2.py` accepts those three, or a cell beginning with the `[AMBIGUITY]` mark. `SEVERITY_ORDER` in `scripts/stage2_review_lenses.py` orders them. `DETAIL_ELIGIBLE_SEVERITIES` in `scripts/stage2.py` is `("MINOR", "[AMBIGUITY]")`.
- **Dimension.** No closed set is declared in code. The prompts name the values: `prompts/04b-review-loop.md` (line 59) and `prompts/06-review.md` (lines 99–103) give `SPEC` and `MAINT`. `prompts/02a-spec-review.md` (line 9) writes `SPEC`. `scripts/stage2.py` (line 3426, inside the review prompt text) and `scripts/stage2.py` (line 17762, `MAINT` read as maintainability) use the same two. Nothing in the reader or the runner rejects another value.
- **Origin.** `ORIGIN_VALUE = re.compile(r"base|fix-r[1-9][0-9]*")` in `scripts/stage2.py` (line 7132). It is checked only for accepted rows (`taken` or `fixed`) by `origin_refusal()` and `target_origin_refusal()` in the same file. The reader does not check it.
- **Where.** Two grammars exist on `main`:
  - Repair and Where-cell handling: `where_locations()` in `scripts/stage2.py` (around line 13599). Each token must be an exact tracked path, with an optional `:line`, `:line-line`, `#L<n>` or `#L<n>-L<n>` suffix (`_WHERE_LOCATION`, line 13763). Otherwise it raises `Refused`. Prose and URLs contribute nothing.
  - Review answers: `LOCATION = re.compile(r"([^\s`:,;()\[\]|]+):(\d+)")` in `scripts/stage2_review_lenses.py` (line 52), with `LOCATION_SENTENCE` beside it. A test pair holds them together, per the comment at that line.
- **Status.** Reader: `STATUS_CELL` in `scripts/findings_reader.py` (line 316) is a closed set of kinds: `accepted limit —`, `closed —`, `in spec`, `open`, `taken`, `fixed`, `resolved`, `answered`, `rejected`, with a free suffix. Runner: `TRIAGE_STATUSES = ("taken", "rejected", "taken — not a test", "taken — guard test")` in `scripts/stage2.py` (line 13593). `LEGACY_DUPLICATE_STATUSES` in `scripts/findings_reader.py` freezes historical cells.
- **Not read.** The `fix/origin-cell-form` and `fix/where-cell-grammar` branches are not on this branch, so their grammar is not read here (see section 5).

### 2. Tests, gates and generated files that name `tools/supervisor` or assume one crate

A Rust crate already exists on `main` at `tools/supervisor/`: `Cargo.toml` (package `harness-supervisor` 0.1.0, one `[[bin]]`, `autobins = false`, no dependencies), `rust-toolchain.toml` (channel `1.100.1`, components `rustfmt`, `clippy`), `Cargo.lock`, `src/main.rs`, `tests/cli.rs`. The change's scope text does not mention it.

- **Gate.** `decisions/gates.yaml` (lines 355–365): id `supervisor-platforms`, `command: python3 scripts/supervisor_leg.py`, `runners: [macos-latest, ubuntu-latest, windows-latest]`, `workdir: tools/supervisor`, `placement: hosted`, `enforcement: block`.
- **Generated CI.** `.github/workflows/ci.yml` (lines 164–181): the job `supervisor-platforms` with the step guard `hashFiles('tools/supervisor/Cargo.toml') != ''` and `run: python3 scripts/supervisor_leg.py tools/supervisor`. The `verify` job (lines 182–191) needs `[gates, supervisor-platforms]`. The file is derived from `decisions/gates.yaml` by `scripts/ci_gates.py`; `ci-drift` fails on a hand edit.
- **Generator.** `scripts/ci_gates.py` loops over all runners gates (line 1042–1043: `for g in runner_gates: zeilen.extend(_runners_job(g, ...))`). Each gate gets its own job, keyed by `g["id"]`. Schema 4 (`RUNNERS_SCHEMA_VERSION`, lines 83–85) validates `runners` and `workdir`. `_runners_fehler()` (line 448) refuses a `workdir` with `..` or an absolute path. The generator is therefore not limited to one crate.
- **Leg script.** `scripts/supervisor_leg.py` takes exactly one argument, the workdir. It requires `Cargo.toml` there, reads `toolchain.channel` from `rust-toolchain.toml`, checks that `rustc --version` starts with `rustc <channel>`, then runs `cargo build --release --locked` and `cargo test --locked` (`COMMANDS`, line 24). Standard library only.
- **Skeleton tests.** `tests/test_supervisor_skeleton.py`:
  - `CRATE` and `BIN = "harness-supervisor"` (line 31) are fixed to `tools/supervisor`.
  - `test_toolchain_is_pinned` (line 43) asserts the exact key set and channel `1.100.1`.
  - `test_crate_manifest_and_lock` (line 53) asserts the manifest tables are exactly `package` and `bin`, that `dependencies`, `dev-dependencies` and `build-dependencies` are absent, and that `Cargo.lock` lists only the package with no `dependencies`, `source` or `checksum` keys. A crate with a dependency would fail this test as written.
  - `test_cargo_output_is_ignored` (line 73) checks `git check-ignore tools/supervisor/target/x`.
  - `test_every_runners_gate_names_an_existing_crate` (line 81) asserts `[gate["id"] for gate in ci_gates.gates() if gate["runners"]] == ["supervisor-platforms"]` (line 85). Any second runners gate fails this assertion.
- **CI tests.** `tests/test_ci.py`: line 1044 uses the fixture `"workdir": "tools/supervisor"`; line 118 asserts `gate["workdir"] == "tools/supervisor"`; lines 118–121 assert the exact leg `run` string; line 1097 asserts the same string; line 1183 parametrises over `tools/supervisor` and `tools/absent-crate`.
- **Ignore rule.** `.gitignore` line 38 is `tools/supervisor/target/`. It is the only Cargo-related ignore; no generic `target/` pattern exists. A second crate's `target/` directory would be untracked unless a new line is added.
- **Catalogue.** `docs/governance/gate-catalog.md` line 86 has a row for `supervisor-platforms`. Its drift guard is `tests/test_gate_catalog.py` (named in `scripts/kit/manifest.yaml`).
- **Toolchain lookup.** The archived decision `plans/changes/archive/2026-12-13-supervisor-skeleton/decisions.md` (lines 33–37) records that rustup reads `rust-toolchain.toml` from the working directory and its parents, which is why the file sits under `tools/supervisor/`. No `rust-toolchain*` or `Cargo.toml` exists at the repository root or under `tools/harness/` on this branch (Glob found none).
- **Not found.** No occurrence of `tools/supervisor` in `Makefile`, `pyproject.toml`, `scripts/kit/probe.py` or `scripts/export/manifest.yaml`. No occurrence of `supervisor` in `scripts/kit/probe.py`. The `Makefile` and `make verify` do not call cargo (archived decision, lines 53–58).

### 3. Rules that apply to new third-party packages, and whether any covers Rust

- **ADR 0019** (`docs/adr/0019-repository-pinned-pi-and-contract-tests.md`, lines 45 and 65–67) covers npm only. Drivers: "dependency integrity and relied-on Pi behaviour must be reproducible". Decision: `tools/pi/package.json` pins the exact version; the npm lock records the graph and integrity values; `tools/pi/install.sh` runs `npm ci --ignore-scripts`; no installed dependencies are committed.
- **Requirements.** `requirements-ci.txt` pins the Python CI dependencies (`docs/WORKFLOW.md` line 3163; the kit manifest classifies the file as `bestand`, `scripts/kit/manifest.yaml` line 484).
- **Supervisor skeleton.** The archived decision (lines 44–48) says: "The crate has no dependencies … no dependency means no supply-chain question yet." The question is stated as deferred, not answered.
- **Binary delivery precedent.** `tools/beads/checksums/beads_<version>_<platform>.tar.gz.sha256` and `tools/beads/install.sh` carry checksum-verified pinned binaries. `tests/test_beads_install.py` (lines 666 and 683) reads those files. This is not a Rust rule; it is an existing pattern.
- **Not found.** No file in `docs/adr/`, `docs/governance/`, `decisions/`, `AGENTS.md` or `docs/WORKFLOW.md` names crates, `cargo`, `crates.io` or a Rust dependency rule. A search for `Rust`, `rust`, `cargo` and `Cargo` in `docs/` found hits only in research notes and handovers.

### 4. What the kit manifest and the kit probe require for a new folder under `tools/`

- **Manifest.** `scripts/kit/manifest.yaml` (lines 440–442) has one catch-all rule, `prefix: tools/`, `rolle: bestand`. Its reason text is "catch-all — this repository's tracker pin …". The header (lines 9–10) says the longest matching prefix wins. A new `tools/harness/` folder is therefore classified `bestand` by that rule unless a longer prefix is added.
- **Unclassified files block.** The header (lines 3–4) says an unclassified file is a BLOCK. `tests/test_kit.py` (around line 342–357) asserts that unclassified files block. The `tools/` prefix means a new folder is classified, so it does not block by default.
- **Roles.** `mechanismus` must travel and pass the empty-repository probe, or be listed with a reason in `probe.REIST_NICHT` (`scripts/kit/manifest.yaml` lines 43–49; `scripts/kit/probe.py` line 195). `bestand` stays in the repository.
- **Probe.** `scripts/kit/probe.py` `REIST_NICHT` (line 195) has a cap `DECKEL`, checked around line 630. The value of `DECKEL` was not read in this pass.
- **Existing crate.** Neither `scripts/kit/manifest.yaml` nor `scripts/kit/probe.py` names `tools/supervisor`. Its classification is the `tools/` catch-all.
- **Export manifest.** `scripts/export/manifest.yaml` contains no `tools/` line (grep: no match for `tools/`, `supervisor`, `rust` or `cargo`). Its default rule for an unlisted path was not read.
- **Other scans of `tools/`.** A grep of `tests/` for `rglob`/`glob` over `tools` found only fixed paths (`tools/bd`, `tools/beads/`, `tools/claude-code/`, `tools/omnigent/`). No test globs all of `tools/`.

### 5. What is unclear, and what was not read

- **Handover section B (PR 594).** The change cites it as the source of the proposed shape. A grep of `docs/` for `harness-schema`, `tools/harness`, `yv9i.5` and "schema crate" returns no match on this branch. Its content is not read here.
- **Unmerged branches.** `fix/origin-cell-form` and `fix/where-cell-grammar` are named as changing the Origin and Where cell rules. Their specs are not on this branch. Whether they change `ORIGIN_VALUE` (`scripts/stage2.py:7132`) or `where_locations()` (`scripts/stage2.py:13599`) is not established.
- **Dimension set.** No closed list exists in code. Whether a `harness-schema` type would need a closed or an open set is a question of what the code accepts today. The code accepts any text in that cell; the prompts name `SPEC` and `MAINT`.
- **Two Where grammars.** The code has two (repair-scope `where_locations` and review-answer `LOCATION`). Which one a finding row's Where cell is meant to follow is not stated in the scope text.
- **Crate placement.** `tools/supervisor/` already holds a Rust crate on `main`. Whether `tools/harness/` is a second crate or a neighbour to it is not stated in the scope text. A second crate needs its own `rust-toolchain.toml`, `Cargo.lock` and `.gitignore` line, and the existing skeleton tests assume one crate (section 2).
- **`DECKEL` value and export-manifest default.** Not read (section 4).
- **Runtime behaviour.** Nothing was run. The cargo build, the gates and the probe were not executed; all statements are from reading source.

### Neighbours

Listed in the change's `neighbours:` header: `plans/changes/archive/2026-12-13-supervisor-skeleton/spec.md`. Read here: that spec's decisions (`plans/changes/archive/2026-12-13-supervisor-skeleton/decisions.md`) and the tests named in section 2. Not listed but read as closely related: `tools/supervisor/` itself (section 2) and ADR 0019 (section 3).
