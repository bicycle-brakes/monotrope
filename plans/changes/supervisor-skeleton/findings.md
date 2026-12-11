---
title: "Findings — supervisor-skeleton"
category: findings
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.10
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — supervisor-skeleton

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1534 files, 7465 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1537 files, 7468 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1537 files, 7468 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1537 files, 7468 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1537 files, 7468 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1537 files, 7469 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-10

Flash round record: {"fingerprint": "sha256:69d84d41f044f87892ea67bcb8c98c68faa91c2efae338796926731431245d8f", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F2-1", "F2-2", "F2-3", "F2-4", "F3-1", "F3-2", "F3-3", "F3-4", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F4-6", "F4-7", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5", "F5-6"]}

- pass 1 (ambiguity): 6 rows
- pass 2 (testability): 4 rows
- pass 3 (contradiction): 4 rows
- pass 4 (gap): 7 rows
- pass 5 (role-free): 6 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md criterion 6 ("a failed, cancelled or skipped platform leg and a successful `verify` check"); criterion 8 ("generated without the supervisor crate"); Non-goals ("does not travel in the kit"); decisions.md `[DETAIL]` "The kit carries nothing"; scripts/kit/manifest.yaml:196-198 (`ci.yml` travels as `mechanismus`, paired with `decisions/` at :193-195), :434-436 (`tools/` catch-all `bestand`), :416-418 (`tests/` catch-all `bestand`); scripts/kit/probe.py:440-446 (the probe copies, it never regenerates); scripts/ci_gates.py:823-825 (`test "${{ needs.gates.result }}" = success`) | The spec does not say how a crate-absent kit keeps its CI green, and the two readings are mutually exclusive. Reading A, suppression at generation time: the generator emits the Rust job only when `tools/supervisor/Cargo.toml` exists. In this repository it does, so the generated `ci.yml` carries the job, and the kit receives that file as a copy — the kit's CI then runs cargo in a directory the crate does not travel to, so criterion 8 is refuted by the shipped artefact even while a generator unit test with a simulated absent crate stays green. Reading B, a runtime guard: the emitted job carries a presence condition, the kit's legs are skipped, and the kit's `verify` must stay green — while criterion 6's own refuting input makes a skipped platform leg plus a successful `verify` a failure. The two also decide different things for the travelling test file: `tests/test_ci.py` travels (:273-275), so a case asserting the Rust job in the generated workflow goes red inside the probe copy under A and needs a `skipif` or a `REIST_NICHT` entry that neither criterion mentions. Input that separates them: generate `ci.yml` for a tree without `tools/supervisor/` and run the probe; A gives a red kit leg, B gives a green kit but a `verify` that must ignore a skipped leg, which criterion 6 forbids (pass: ambiguity) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F1-1 in spec.md, Open decisions | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md criterion 3 ("prints its name and version"); criterion 1 ("pins Rust to exactly `1.100.1`"); decisions.md `[DETAIL]` "The toolchain is pinned to an exact version, `1.100.1`" | "Its version" has two referents and the output shape is unstated. Reading A: the crate's own version from `Cargo.toml`, printed in cargo's shape, so `harness-supervisor --version` writes `harness-supervisor 0.1.0`. Reading B: the pinned toolchain, since criterion 1 makes `1.100.1` the identity of the skeleton and the phrase pairs name with version as one identity, so the same invocation writes `harness-supervisor 1.100.1`. A test written against A fails on B and the reverse, and the choice also fixes the string the refusal test and any `env!("CARGO_PKG_VERSION")` use. A second, smaller split in the same sentence: one line `name space version`, cargo's usual shape, versus a name line followed by a version line, which criterion 4's "one-line refusal" rule forbids for the refusal but not for the version. Input: `harness-supervisor --version` on the same binary (pass: ambiguity) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F1-2 in spec.md, Open decisions | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 4 ("prints a one-line refusal"; Refuted-by "a missing or multiline refusal") | Neither the stream nor what counts as one line is fixed, and the two readings make the refusal unobservable on the same input. Reading A: the refusal goes to standard output, one line terminated by a newline, so a test reads `stdout` and finds exactly one line. Reading B: it goes to standard error, the conventional channel for a usage error, and a test reads `stderr`, treating `splitlines()` length 1 as one line regardless of the trailing newline. A binary that refuses on `stderr` with a trailing newline satisfies B and refutes A as "missing output", and a binary that writes the refusal without a terminator satisfies A's stricter count and may fail a test that splits on a newline. Input: `harness-supervisor --bogus` (pass: ambiguity) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F1-3 in spec.md, Open decisions | — |
| F1-4 | [AMBIGUITY] | SPEC | base | spec.md criterion 2 ("declares one binary named `harness-supervisor` and no dependencies"; Refuted-by "a dependency"); decisions.md `[DETAIL]` "The crate has no dependencies" and "no dependency means no supply-chain question yet" | "No dependencies" can be read as the dependency tables of the crate or only the binary's. Reading A: no `[dependencies]` entries; `[dev-dependencies]` is free, so a test crate such as `assert_cmd` is admissible and the committed `Cargo.lock` criterion 2 also demands then lists it and its transitive packages. Reading B: no dependency of any kind, dev and build included, so the unit tests must spawn the binary through `env!("CARGO_BIN_EXE_harness-supervisor")` and `std::process::Command`, and the lockfile holds only the package itself. The readings differ in the lockfile contents, in whether the supply-chain question decisions.md defers is in fact opened, and in which assertion `test_crate_manifest_and_lock` can make. Input: a crate with an empty `[dependencies]` and one `[dev-dependencies]` entry, built and tested with `cargo test --locked` (pass: ambiguity) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F1-4 in spec.md, Open decisions | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md criterion 5 ("When CI runs on a push, pull request or merge group"); Refuted-by "a missing platform, event, command"; scripts/ci_gates.py:850-857 (`push: branches: [main]`, `pull_request`, `merge_group: types: [checks_requested]`) | The existing trigger restricts `push` to `main`, so no workflow starts for a push to the change's own branch. Reading A: criterion 5 inherits that filter; the Rust job only has to appear under the same three `on:` keys as the Python matrix, and its pushes are measured on `main` alone. Reading B: criterion 5 requires a Rust leg on every push, so the generator must lift the branch filter at least for the new leg, changing a trigger the whole workflow shares. The readings produce different `ci.yml` content and different tests, and under A the criterion cannot go red for the case a reader would try first — a push to the branch the legs are to pass on. Input: push a commit to a non-`main` branch (pass: ambiguity) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F1-5 in spec.md, Open decisions | — |
| F1-6 | MINOR | SPEC | base | spec.md criterion 5 (both commands run on each of the three runner images); criterion 1 (the pinned version and the `rustfmt` and `clippy` components); scripts/ci_gates.py:770-802 (the generated toolchain steps install Python and Pi only, and no Rust step exists) | The spec never says how a runner comes to have the pinned toolchain, so an implementer must invent it, and nothing afterwards can tell the choices apart. One implementation relies on the images' preinstalled rustup discovering `tools/supervisor/rust-toolchain.toml` and fetching `1.100.1`; another adds an explicit install or marketplace step to the generated job. Both satisfy criterion 5 as worded, because it names no toolchain, so a job that installs a plain `stable` explicitly would still be green while criterion 1 measures the toolchain file alone. The same silence covers the two components: nothing in the criteria, the tests or CI runs `cargo fmt --check` or `cargo clippy`, so a pinned component has no consumer and no input refutes its absence from the leg. Input: remove `clippy` from the pinned components, or install `stable` in the leg and never read the toolchain file — both leave every criterion green (pass: ambiguity) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-5 in spec.md, Open decisions | — |
| F2-1 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("prints its name and version"); AC1 ("exactly `1.100.1`"); decisions.md, "The crate has no dependencies" | "Its version" has two readings. Reading A: the crate's own `version` in `tools/supervisor/Cargo.toml`, printed as `harness-supervisor <crate version>` on one line. Reading B: the pinned Rust toolchain's `1.100.1`. Nothing in spec or decisions names the crate version, so the expected string is invented at build time and AC3's refutation "a different version" can only be applied to whatever `Cargo.toml` happens to hold; a builder that prints `harness-supervisor\n0.1.0` (name and version, two lines) passes A's wording while a builder that prints `harness-supervisor 0.1.0` passes the other, and AC4 forbids a multiline refusal but AC3 forbids nothing about the shape, separator or trailing newline of the version output. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-2: the same question, answered there | — |
| F2-2 | [AMBIGUITY] | SPEC | base | spec.md, AC4 ("prints a one-line refusal"); scripts/_verdict.py (refusals go to `sys.stderr`, `Verdict.render` to stdout) | AC4 does not say which stream carries the refusal. Reading A: stderr — the harness's own refusals do (`check_verdict` prints `MISSING:`/`STALE:` to stderr; the motto is that a red run's message must be visible when stdout is piped). Reading B: stdout — the other writers here render to stdout and a test can then compare one line. Both satisfy "exits 2 and prints a one-line refusal"; a unit test asserting `readouterr().err` is red under B and one asserting `.out` is red under A, so the criterion's refutation ("a missing or multiline refusal") can neither be built nor checked until the stream is fixed. Also unstated: whether a trailing newline makes the output multiline. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-3: the same question, answered there | — |
| F2-3 | MAJOR | SPEC | base | spec.md, AC5 (three platforms) and AC6 ("the required `verify` check fails"); decisions.md, "The CI matrix is a gate in `decisions/gates.yaml`"; scripts/ci_gates.py, `generate_ci` and `_summary_job` | A decision is left to the builder that the spec is silent about. The gate file has no way to say "macOS, Linux and Windows": `generate_ci` derives one `gates` job per declared Python interpreter with `runs-on: ubuntu-latest` hard-coded, and the required check `verify` is a separate summary job that runs `test "${{ needs.gates.result }}" = success` and sees nothing else. AC5 and AC6 therefore need, at minimum, a new field in `decisions/gates.yaml` (and a `schema_version` bump, since `gate-schema` holds the file to its own schema), a second generated job, and a change to the summary job's `needs`. Whether the Rust legs join the existing `gates` matrix (which would put every Python gate, including the bash-based ones, on macOS and Windows) or get a job of their own, and which field name carries the OS list, is not stated. (pass: testability) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F2-3 in spec.md, Open decisions | — |
| F2-4 | MAJOR | SPEC | base | spec.md, AC8; decisions.md, "The kit carries nothing of the supervisor in this slice"; scripts/kit/manifest.yaml (`decisions/`, `.github/workflows/ci.yml`) | AC8 requires a kit's generated CI not to need the absent crate, but the mechanism it relies on contradicts that: `decisions/` and `.github/workflows/ci.yml` both travel ("sie reist paarweise mit `decisions/gates.yaml`"), while `tools/` is a `bestand` catch-all that carries nothing. A gate declared in the gate file therefore lands in every kit instance whose `tools/supervisor/` is not there, and the closed placement vocabulary (`hosted`, `writer`, `both`) has no member for "hosted in this repository only" — `hosted` is exactly what the generated kit CI runs. The decision that no manifest entry is needed answers the wrong question; the spec makes no decision on what actually keeps the gate out of a kit's workflow (a new placement value or skip field, a step conditional on the crate's presence, or dropping `ci.yml`/`gates.yaml` from what travels), so AC8's refutation is what a correct implementation has to undo, and how is left to the builder. (pass: testability) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F2-4 in spec.md, Open decisions | — |
| F3-1 | [AMBIGUITY] | SPEC | base | spec.md:37 (AC3) | AC3 fixes neither which version the binary prints nor the shape of the line, so it admits two readings: (a) the crate version from tools/supervisor/Cargo.toml — which nothing fixes, so 0.1.0 and 1.100.1 are both admissible — printed as "harness-supervisor 0.1.0"; or (b) the pinned toolchain version 1.100.1 of AC1, which the repository's existing convention nudges towards (tools/pi/pi --version prints the bare pin the repository pins). The readings differ in Cargo.toml's version and in the literal AC3's own refutation test needs, so "a different version" cannot be applied until one is chosen. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-2: the same question, answered there | — |
| F3-2 | [AMBIGUITY] | SPEC | base | spec.md (AC8, with AC6) | AC8 requires the kit's generated CI not to require the absent crate, but never says how a kit tree is produced or how that CI learns the crate is absent, and it admits two readings: (a) the generator omits the matrix job at generation time when tools/supervisor/Cargo.toml is missing — then the ci.yml generated here carries the job, while every kit copy holds that same ci.yml plus the same decisions/gates.yaml and scripts/ci_gates.py (all mechanismus in scripts/kit/manifest.yaml), regenerates a ci.yml without the job, and fails the kit's own ci-drift gate; or (b) the job is declared in every copy and guards itself with an if: on the crate's presence — then a platform leg is skipped while verify stays green, exactly the state AC6 declares refuted. The readings produce different generators, and the spec settles neither that choice nor whether AC6 is scoped to this repository rather than to any copy. (pass: contradiction) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F3-2 in spec.md, Open decisions | — |
| F3-3 | MAJOR | SPEC | base | spec.md (AC5 and Definition of Done) | How the three-OS matrix is declared in decisions/gates.yaml is left open: the file allows exactly one command or one action per entry and has no platform axis (scripts/ci_gates.py validates the keys it knows and ignores unknown ones, and schema_version must stay 3), so an implementer must invent vocabulary, decide whether the schema version moves — a governance act on a floor: true, enforcement: block gate — and how the verify summary learns the aggregate. AC5 and the DoD ("its gate declaration") presuppose that declaration without describing it, so the decision will be taken silently in phase 4. (pass: contradiction) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F3-3 in spec.md, Open decisions | — |
| F3-4 | MINOR | SPEC | base | spec.md (Definition of Done, item 5) | "Local locked release build and tests are recorded with their commit" names no artifact, so an implementer must choose where the record goes (plan ledger, findings, pull request body) and no criterion or test can check that the record exists and belongs to the final commit; the hosted half of the same item has a check, the local half has none. (pass: contradiction) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F3-4 in spec.md, Open decisions | — |
| F4-1 | [AMBIGUITY] | SPEC | spec.md AC5 | spec.md AC5; decisions/gates.yaml header schema; scripts/ci_gates.py:407-480 and generate_ci:829-885 | Two readings of "runs on each of macOS, Linux and Windows". A gate today becomes a single step inside one `ubuntu-latest` job whose only matrix is the declared Python interpreters, and no schema field names a runner or an OS matrix. Reading A: a new gate field and a second generated job, so `schema_version`, the gate catalogue, the `gate-schema` validator's field list and the summary job's `needs` all move; reading B: a job hardcoded in `generate_ci()` outside `decisions/gates.yaml`, which then appears in neither `make gates`, the cost ordering, nor the local runner's declared skips. The two produce different files, different schema version and different local behaviour, and AC5's refutation ("a missing platform") is only a refutation in one of them. (pass: gap) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-1 in spec.md, Open decisions | — |
| F4-2 | MAJOR | SPEC | spec.md AC8; decisions.md "kit carries nothing" | spec.md AC8 and Non-goals; scripts/kit/manifest.yaml:194-196; scripts/kit/probe.py:6-8 | AC8 demands that a kit's generated CI not require the absent crate, but both `decisions/gates.yaml` and the derived `ci.yml` travel verbatim and the crate stays home (`tools/` is the `bestand` catch-all), so the same workflow would carry cargo steps into an instance without the crate. The spec does not decide the mechanism: a condition on the generated job (skip where `tools/supervisor/Cargo.toml` is absent), a kit-only generation path that drops the gate, or a declaration in the kit manifest/filter — nothing generates a per-instance `ci.yml` today. Nor does any existing check measure it: the probe copies the files and runs `pytest`, never the workflow. Implementer must invent both the mechanism and the observation. (pass: gap) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-2 in spec.md, Open decisions | — |
| F4-3 | [AMBIGUITY] | SPEC | spec.md AC3, AC4 | spec.md acceptance criteria 3 and 4 | The crate's version is named nowhere in the spec, yet AC3 is refuted by "a different … version"; there is no intended value against which a wrong one can go red. Likewise the exact `--version` bytes (reading A: one line `harness-supervisor 0.1.0` in cargo style; reading B: the name and the version on separate lines, or a `v` prefix) and the stream the refusal in AC4 is printed to (reading A: stdout for both; reading B: stderr for the refusal, as a diagnostic). `0.1.0` and `0.0.0` are equally admissible today, and AC3/AC4 accept or reject different outputs under each reading. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-2 and F1-3: the same question, answered there | — |
| F4-4 | [AMBIGUITY] | SPEC | spec.md AC3, AC4; decisions.md "one unit test each" | spec.md AC3, AC4; decisions.md Decided by the agent, crate paragraph | How AC3 and AC4 are observed is undecided, and the decisions' wording points two ways. Reading A: `main` is reduced to a function returning a status code and the message is captured in-process, so the tested thing is a return value, never the binary's exit status or argv behaviour that the criteria describe. Reading B: an integration target under `tests/` that spawns the built binary through `CARGO_BIN_EXE_harness-supervisor` — the only way to see a real exit status with no dependencies, but not a "unit test each". The two give different file layouts, and only B gives evidence for the criteria as written; a spec reader cannot tell which is owed. (pass: gap) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-4 in spec.md, Open decisions | — |
| F4-5 | [AMBIGUITY] | SPEC | spec.md AC1 with AC5 | spec.md acceptance criteria 1 and 5; scripts/ci_gates.py:_schritt:682-716; decisions.md toolchain paragraph | The generated step carries no `working-directory`, so the cargo command's text decides whether AC1's pin ever applies. Reading A: `cd tools/supervisor && cargo build --release --locked` — rustup reads `tools/supervisor/rust-toolchain.toml` and 1.100.1 with `rustfmt` and `clippy` is what runs. Reading B: `cargo build --release --locked --manifest-path tools/supervisor/Cargo.toml` from the root — rustup picks the toolchain from the working directory, so the runner's default toolchain builds the crate and the pin is decoration, while AC5 stays green exactly as its refutation reads. The spec does not say which command CI runs, and the difference is invisible to every criterion of the change. (pass: gap) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-5 in spec.md, Open decisions | — |
| F4-6 | MINOR | SPEC | spec.md AC1, AC2 | spec.md acceptance criteria 1 and 2 | Neither criterion has an enforcer named or implied. AC1 is refuted by "a different or moving toolchain version", but a `rust-toolchain.toml` reading `channel = "stable"` still builds and tests green in CI and locally, so nothing goes red; AC2's "one binary … and no dependencies" is likewise only visible to a reader of `Cargo.toml`/`Cargo.lock`. The only way to make them red is a test in this repository's own suite that parses the two files, which the spec neither names nor requires — so as written both are statements of intent, not criteria that can fail. (pass: gap) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-4 in spec.md, Open decisions | — |
| F4-7 | MINOR | SPEC | spec.md AC5, AC6; decisions.md CI paragraph | spec.md AC5, AC6; decisions/gates.yaml schema comment on `cost`; tests/test_ci.py:4303 | The new gate's declaration is left open where the existing rules make each choice consequential: `cost` (`seconds` runs it outside the machine's verify slot and loads the machine unadmitted, `minutes` does not), `enforcement`, `floor`, and the new gate's id, catalogue row and mutation test. `tests/test_ci.py::test_every_gate_step_has_a_mutation_test` fails a new gate without a `*_goes_red_when_*` test or a ratchet entry, and the committed catalogue is held by `tests/test_gate_catalog.py`; the spec names no repository test that proves AC5 or AC6 before the hosted run, so an implementer chooses all of these silently while satisfying the letter of the criteria. (pass: gap) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-7 in spec.md, Open decisions | — |
| F5-1 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("its name and version"); AC1; AC2 | Reading A: the printed version is the crate's own `version` from `Cargo.toml` — a value the spec never fixes (0.1.0, 1.0.0, anything). Reading B: it is the pinned toolchain `1.100.1`, the only version the spec names anywhere, so a reader can take "its version" from AC1. Products: A prints `harness-supervisor <crate version>` and makes the manifest's `version` field the source of truth; B prints `harness-supervisor 1.100.1`, and a build printing its crate version then refutes AC3 ("a different ... version"). The separator and trailing newline are likewise unstated, so an exact-output test cannot be written without inventing them. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-2: the same question, answered there | — |
| F5-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC4 | Reading A: both the version line and the refusal go to stdout. Reading B: the version goes to stdout and the refusal to stderr, the ordinary CLI convention. Products: under B a test that captures stdout alone sees an empty refusal, and AC4's refutation "a missing ... refusal" fires on a correct build; under A the same test passes. The spec names neither the stream nor whether a check must capture both, so the check and the binary are invented together and always agree. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-3: the same question, answered there | — |
| F5-3 | MAJOR | SPEC | base | spec.md, AC3, AC4 against AC5 and AC7 | AC3 and AC4 cannot go red. Their refutations are states of the binary, and nothing in the spec invokes it: AC7 keeps Rust out of the local run, and AC5's only execution channel is `cargo test --locked`, over a suite whose content no criterion constrains. A crate whose `main` ignores its arguments — printing nothing and exiting 0 for every invocation — passes AC1, AC2, AC5 and AC7, and `cargo test` over an empty suite is green. No input and state refutes AC3 or AC4 in any automated run the spec requires; the criteria are statements of intent. (pass: role-free) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F4-4 in spec.md, Open decisions | — |
| F5-4 | [AMBIGUITY] | SPEC | base | spec.md, AC5; Definition of Done ("its gate declaration") | The spec does not say where the three platform legs are declared. Reading A: in `decisions/gates.yaml`, as a gate — so `--list`, the committed catalog (`docs/governance/gate-catalog.md`, held by `tests/test_gate_catalog.py`), `scripts/ci_gates.py --check-schema` and `placement: hosted` (the only field that can express AC7's local suppression) all move with it, and an OS axis needs a schema change (`schema_version: 3` has no such field). Reading B: no gate and no schema change — the generator emits `macos-latest`/`ubuntu-latest`/`windows-latest` for this one job as a special case, and the catalog keeps a single row for a single command. Products: A is a governance-visible schema bump plus a catalog regeneration; B hides three runners inside the generator, which is the second list D-10 exists against. (pass: role-free) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F5-4 in spec.md, Open decisions | — |
| F5-5 | [AMBIGUITY] | SPEC | base | spec.md, AC8; Non-goals ("The supervisor crate does not travel in the kit in this slice") | "When the kit is generated without the supervisor crate" admits two mechanisms. Reading A: the kit's `ci.yml` is regenerated inside the kit tree, so the generator omits the job when `tools/supervisor/` is absent from the tree it runs in (the shape `_toolchain` already uses for `tools/pi`) — but `scripts/kit/manifest.yaml` today copies `decisions/gates.yaml` and `.github/workflows/ci.yml` verbatim ("sie reist paarweise"), and no kit step regenerates, so the copy would keep the job and AC8 stays red. Reading B: the travelled workflow keeps the job, whose steps do nothing when the crate is absent, so the kit names the crate without requiring it — what AC8 literally says, and what A does not produce. The spec also does not say whether the kit's own pytest run (which travels with `tests/test_ci.py`) must stay green with the crate absent, which is what the probe actually measures. (pass: role-free) | deepseek-v4.1-flash | taken — answered by the orchestrator as [DETAIL] F5-5 in spec.md, Open decisions | — |
| F5-6 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("no dependencies") | Reading A: only `[dependencies]` must be empty; an integration test may pull dev-dependencies (`assert_cmd`, `predicates`) under `[dev-dependencies]`, and `cargo build --locked`/`cargo test --locked` then fetch a registry graph in every hosted leg. Reading B: no dependency of any table, so the contract test must use `std` and `env!("CARGO_BIN_EXE_harness-supervisor")`. Products: under A the legs need the network and a lock with checksums, and AC2's refutation "a dependency" misses it if the check reads only `[dependencies]`; under B the crate builds offline. The decision is invisible in the refutation as worded, so it is taken silently while building. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-4: the same question, answered there | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

From pass 1 (ambiguity):

> Reading done. Six findings.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1568 files, 7555 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:788dad216398443384ad8493473a2a37e04da4baabb525a6a45ec429374b1c34

Spec review commit: 85c47cf920e3efb816488b5b35a08d293017af88

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S1-1 | MAJOR | SPEC | base | spec.md [DETAIL] F4-7 ("a mutation test `test_supervisor_platforms_goes_red_when_a_platform_leg_fails` in `tests/test_ci.py`"); scripts/mutation_evidence.py:27-43 (`pruefling`); tests/test_ci.py:4266-4279 (`OHNE_MUTATIONSTEST`, "may shrink, never grow"), :4303-4329 | The ratchet the spec relies on cannot count the test the spec names. `test_every_gate_step_has_a_mutation_test` finds a gate's subject only through a `scripts/…/*.py`, `docs/patterns/…/*.py` or `tests/*.py` path in its `command`. A cargo command contains none, so `pruefling` returns empty and the gate is reported as "no script recognisable", however its mutation test is named. The F4-7 test therefore cannot be the evidence, and the gate is red unless the builder picks one of three different repairs the spec does not choose between: (a) add `supervisor-platforms` to the exemption list that the comment says must never grow; (b) teach `scripts/mutation_evidence.py` a new rule for command gates without a script, which changes a floor-adjacent analyzer; (c) wrap the leg's commands in a `scripts/*.py` that the mutation test reaches, which puts Python into each Windows and macOS leg. Input: the spec's gate as declared, with the F4-7 test present. `make verify` stays red, or turns green only through a choice the spec never made. | Opus | taken — answered by the orchestrator as [DETAIL] S1-1 in spec.md, Open decisions | — |
| S1-2 | MAJOR | SPEC | base | spec.md [DETAIL] F4-7 (`cost: minutes`), F3-3 and F4-1 (`schema_version: 4`); Definition of Done ("`make verify` green"); tests/test_ci.py:1252-1276; plans/changes/archive/2026-11-16-verify-cheap-first/plan.md:63 and :76 | `test_repository_gate_schema_is_v3` makes two assertions on the real gate file: `schema_version == 3`, and every gate other than `pytest` and `leerprobe` has `cost: seconds`. The spec's new gate breaks both. The test is named in the criterion ledger of an archived plan, for criteria 1 and 10, and the `criterion-ledger` gate holds archived ledgers too. Renaming or deleting the test turns that gate red. Keeping the name leaves a test called `_is_v3` that asserts 4, with its cost assertion loosened, and that changes what an archived criterion's evidence proves. The spec says nothing about this test, so the builder has to choose silently between editing an archived plan and keeping a misnamed, weakened ledger test. Input: the spec's gate list as declared. `test_repository_gate_schema_is_v3` is red. | Opus | taken — answered by the orchestrator as [DETAIL] S1-2 in spec.md, Open decisions | — |
| S1-3 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] F3-3 ("refuses a schema_version 3 file that uses them"); scripts/ci_gates.py:82, :425-427; tests/test_ci.py:1272-1276; tests/test_verify_cheap_first.py:379-387; fixtures with `schema_version: 3` in tests/test_gate_machinery.py (8), test_verify_before_admission.py (4), test_verify_cheap_first.py (5), test_stage2.py:846, test_ci.py:1361 | It is not stated whether schema 3 stays a valid version. Reading A, following F3-3's wording: the validator accepts 3 and 4, and refuses `runners`/`workdir` only under 3. The ~20 schema-3 fixtures across five test files, three of which travel into the kit, stay valid unchanged. Reading B, following the precedent of the 2→3 move, whose tests assert that the older version is refused once the new one is active: the validator accepts exactly 4. Every one of those fixtures must move, and a plain schema-3 file without the new keys is refused too, so F3-3's sentence separates nothing. The two readings give different validators and test diffs of very different size inside a three-hour appetite. Input: `validate_schema` on a schema-3 document with no `runners` and no `workdir`. A says valid, B says invalid. | Opus | taken — answered by the orchestrator as [DETAIL] S1-3 in spec.md, Open decisions | — |
| S1-4 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] F1-1, F2-3, F4-2, F5-5 (the guard on `tools/supervisor/Cargo.toml`; the schema gains only `runners` and `workdir`); decisions.md Q-1 (option (b), a hard-coded job, not chosen) | The guarded path is named, but its source in a generic schema is not. Reading A: the generator derives the guard from `workdir`, for example by skipping when `<workdir>/Cargo.toml` or `<workdir>` is absent. Every later `runners` gate then inherits a silent green skip, and a mistyped or moved `workdir` in this repository turns all three legs green without building anything. Reading B: `tools/supervisor/Cargo.toml` is written into the generator, which is the special case that Q-1 declined, or it comes from a third field that the spec does not name. The guard also cannot sit inside the gate's own command once `workdir` is applied, because a step whose `working-directory` is missing fails rather than skips. So the choice also decides how many steps the generated job has. Input: a gate with `runners` and `workdir: tools/supervisr`, a typo, in this repository. Under A all three legs pass without building; under B the generator refuses it or builds nothing different. | Opus | taken — answered by the orchestrator as [DETAIL] S1-4 in spec.md, Open decisions | — |
| S1-5 | MAJOR | SPEC | base | spec.md AC5, AC6, [DETAIL] F4-5 (version check, then build, then test, all in `tools/supervisor`); scripts/ci_gates.py:444-445 (exactly one `command` per gate), :691-726 (`_schritt` emits one `run:` with no `shell:`) | The leg must do three things: check `rustc --version`, build and test. A gate holds exactly one `command`, and the generator emits it as a single `run:` step with the runner's default shell. The spec says neither whether the three actions are one chained command string in `decisions/gates.yaml` or separate generated steps, nor which shell runs them. On `windows-latest` the default shell is pwsh. In a multi-line pwsh script only the last native command's exit code decides the step, and `grep` and `test` do not exist there. Under bash on all three runners, a `&&` chain behaves the same everywhere. The test named for AC6 only inspects the generated YAML, so it cannot see the difference. Input: on Windows, a build that fails followed by a test that passes, in one pwsh step. The leg is green, `verify` is green, and every named test is green. | Opus | taken — answered by the orchestrator as [DETAIL] S1-5 in spec.md, Open decisions | — |
| S1-6 | MAJOR | SPEC | base | spec.md AC7 (only local `make verify`), [DETAIL] F5-4 (`placement: hosted`); scripts/ci_gates.py:576-592 (`selection_at(ci=True)`), :849 (`pruefe` takes every verify gate measuring in ci); scripts/verify_all.sh:21 and :91; README.md:22, :213, :347 | AC7 covers `make verify`, but `bash scripts/verify_all.sh --ci` also runs locally, and the README tells external clones to use it as the three-minute first run. That mode selects every command gate whose placement is not `writer`, so a `hosted` cargo gate is selected. `verify_run.py` knows no working directory, so it would run cargo from the repository root. Likewise `generate_ci` puts every verify gate measuring in ci as a step into the ubuntu `gates` job. The spec does not say that a `runners` gate leaves either selection, or how `--commands` and `--list` render its `workdir`. Input: an external clone without cargo runs `bash scripts/verify_all.sh --ci`. A blocking gate fails on `cargo: command not found`, or on a missing `Cargo.toml` at the root, and no criterion goes red. | Opus | taken — answered by the orchestrator as [DETAIL] S1-6 in spec.md, Open decisions | — |
| S1-7 | MINOR | SPEC | base | spec.md [DETAIL] F2-3, F3-3 ("validates `runners` and `workdir` as known keys"), F4-7 (catalogue row); scripts/ci_gates.py:416-489, :626-660 | The validator rules for the two new keys have to be invented while building. Unstated: whether `runners` is a closed vocabulary of the three images or any string; whether `workdir` is allowed without `runners`, for example on a `both` gate that the local runner would then run from the root; whether `runners` is allowed on `job: drift`, on an `action` gate, or with `placement: both` or `writer`; and whether the catalogue gains a column, since "the reader must see what runs where". Each choice changes what the floor gate `gate-schema` accepts. Input: a gate with `workdir: x` and `placement: both`, without `runners`. The spec does not say whether `--check-schema` is green or red. | Opus | taken — answered by the orchestrator as [DETAIL] S1-7 in spec.md, Open decisions | — |
| S1-8 | [AMBIGUITY] | SPEC | base | spec.md Definition of Done item 5; [DETAIL] F3-4 ("one line naming the commit … The phase-6 review checks that line against the reviewed head"); Definition of Done item 4 (last commit carries `Closes-Bead`) | A committed line cannot name the commit that contains it, so "checks that line against the reviewed head" has two readings. Reading A: the named commit must equal the reviewed head. That can never hold, because committing the record line, or the `Closes-Bead` commit that comes after it, creates a different hash, so phase 6 always rejects. Reading B: the named commit must be an ancestor of the head, and later commits are tolerated only within some limit, such as no change under `tools/supervisor/` or no change at all. That can be satisfied, but which later changes are tolerated is not stated. Input: the record names commit X, and the head is X plus one commit that adds the record line. A rejects; B accepts or rejects depending on a limit nobody has fixed. | Opus | taken — answered by the orchestrator as [DETAIL] S1-8 in spec.md, Open decisions | — |
| S1-9 | MINOR | SPEC | base | spec.md AC4 ("any other argument list … exits 2 and prints a one-line refusal"); [DETAIL] F1-3 ("names the refused argument list"), F4-4 (cases: no argument, `--bogus`) | How the refused arguments are rendered is not fixed, and two common choices refute AC4 for inputs it explicitly covers. On Unix, `std::env::args()` panics with exit 101 on an argument that is not valid UTF-8, and a verbatim rendering of an argument that contains a newline gives a refusal of two lines. The two named test cases cannot tell `args()` from `args_os()`, nor a verbatim rendering from an escaped one. The exact bytes the test compares for the refusal are also left to the builder. Inputs: `harness-supervisor "$(printf 'a\nb')"`, which gives a multi-line refusal, and `harness-supervisor $'\xff'`, which exits 101. Both refute AC4, and every named test stays green. | Opus | taken — answered by the orchestrator as [DETAIL] S1-9 in spec.md, Open decisions | — |
| S1-10 | MINOR | SPEC | base | spec.md AC2 (refuted by "another binary"); [DETAIL] F4-4 ("there must be one `[[bin]]` named `harness-supervisor`") | The named check cannot see the second binary that AC2's refutation names. Cargo discovers `src/bin/*.rs` as extra binaries unless `autobins = false`, and the spec does not require that setting. The repository test only counts `[[bin]]` tables in `Cargo.toml`. Input: add `tools/supervisor/src/bin/extra.rs`. `cargo build --release --locked` produces a second binary, while the Python test, `cargo test --locked` and the lock check all stay green. | Opus | taken — answered by the orchestrator as [DETAIL] S1-10 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-11: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1586 files, 7594 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-11

Spec fingerprint: sha256:f5350e7b9f6af6f7b87c45f2a658f9c455ff3913b392df73cf7f046dd503bef1

Spec review commit: ea7ec8d2cdef8559a15092d7ee8419378f135579

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S2-1 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] S1-4 ("`generate_ci` and `--check-schema` refuse, in this repository, a `runners` gate whose `workdir` does not exist"), F3-2 and F5-5 (the gate and `ci.yml` travel; a kit's ci-drift stays green); scripts/kit/manifest.yaml:193-198, :437-439 (`tools/` is a `bestand` catch-all); scripts/kit/probe.py:440-461, :498-521 (the probe copies the travelling files and runs pytest in the copy), :507; tests/test_ci.py:314, :346, :808, :1084, :4709 and others (travelled tests that call `generate_ci()` on the copied gate file); scripts/venv_guard.py:87-88 | The spec does not say how the generator and `--check-schema` tell "this repository" from a receiving one, and the two readings give opposite results. Reading A: the existence check is unconditional. Every kit copy holds the `supervisor-platforms` gate with `workdir: tools/supervisor`, but `tools/` does not travel. The kit's floor gates `gate-schema` and `ci-drift` then go red, which contradicts F3-2 and AC8. If the check sits in `validate_schema`, which `gates()` calls, every `ci_gates.py` call in the kit fails, the runner included. The same happens in the probe copy: the travelled `tests/test_ci.py` calls `generate_ci()` at more than a dozen sites, each becomes a red case with no `REIST_NICHT` reason, and `leerprobe` blocks `make verify` in this repository. Reading B: the check is conditional, but on a signal the spec does not name. `HARNESS_KIT_PROBE` keeps the probe green while every real kit instance stays red. The framework-checkout marker (`pyproject.toml` plus `requirements-ci.txt`, both `bestand`) spares both. A git remote is absent in the probe. Input: `python3 scripts/ci_gates.py --check-schema` and `--check-ci`, run first in the probe copy and then in a kit instance without `HARNESS_KIT_PROBE`. Reading A gives red in both. Reading B gives green in both, or green in the probe and red in the kit, depending on the signal chosen. | Opus | taken — answered by the orchestrator as [DETAIL] S2-1 in spec.md, Open decisions | — |
| S2-2 | MAJOR | SPEC | base | spec.md [DETAIL] F4-7 (the mutation test lives in `tests/test_ci.py`), S1-1 ("its mutation test reaches it"), S1-5; decisions.md "The kit carries nothing of the supervisor in this slice"; scripts/kit/manifest.yaml:273-275 (`tests/test_ci.py` is `mechanismus`), :416-418 (`scripts/` catch-all is `bestand`); scripts/kit/probe.py:575-579, :597-604 | The spec does not decide whether `scripts/supervisor_leg.py` travels into the kit, and every answer breaks a rule the spec does not address. The script falls under the `scripts/` catch-all, which is `bestand`. Every gate script that travels has its own `mechanismus` entry ("the gate file travels, so its script does"), and decisions.md says the kit carries nothing of the supervisor. The mutation test that F4-7 places in `tests/test_ci.py`, a travelling file, reaches this script. In the probe copy the script is missing. Any case that expects a green leg, or imports the script, then goes red with no `REIST_NICHT` reason, and the floor gate `leerprobe` blocks `make verify` here. A case that only expects a non-zero exit instead turns green there against a missing file. The builder must pick one of three repairs the spec does not choose between. (a) A `mechanismus` entry for the script, which puts a supervisor file into every kit against decisions.md. (b) A new `REIST_NICHT` entry, which raises a cap that "may only shrink". (c) A non-travelling test file, against F4-7. Input: the change as specified, then `python3 scripts/kit/probe.py --strict`. | Opus | taken — answered by the orchestrator as [DETAIL] S2-2 in spec.md, Open decisions | — |
| S2-3 | MAJOR | SPEC | base | spec.md [DETAIL] S1-1 ("the gate's one `command` is `python3 scripts/supervisor_leg.py`, which runs the three actions in the gate's `workdir`"), F4-5, S1-4, S1-7; scripts/ci_gates.py:712-747 (`_schritt` emits a `run:` with no `working-directory`) | The spec does not say how the script learns the gate's `workdir`. The gate's command carries no argument, and the obvious choices give different code or a leg that cannot start. (a) The generator sets `working-directory: tools/supervisor` on the step. The relative path `scripts/supervisor_leg.py` then no longer resolves, and all three legs fail before any cargo command runs. (b) The script hard-codes `tools/supervisor`. `workdir` then steers nothing, and S1-4's typo check guards a field with no effect. (c) The generator passes the value in an environment variable. Its name and what happens when it is missing are unstated, and the mutation test must supply it. (d) The script reads `decisions/gates.yaml` itself. That needs PyYAML, so `venv_guard` and the hash-checked install must run on macOS and Windows as well. Input: change `workdir` in `gates.yaml` to another existing crate directory. Under (b) the legs still build `tools/supervisor`; under (c) and (d) they build the new directory. | Opus | taken — answered by the orchestrator as [DETAIL] S2-3 in spec.md, Open decisions | — |
| S2-4 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] F4-5 ("must fail unless the output starts with `rustc 1.100.1`"), S1-5 ("stops with the first non-zero exit as its own exit"), S1-1 (one script, generic over the gate's `workdir`) | The spec gives two readings of what makes the version step red. Reading A: S1-5 describes the whole script. `rustc --version` exits 0 for every version, so a leg that runs `rustc 1.99.0` carries on and passes. F4-5's protection is then gone, and no named test covers it: S1-5's test is a failing build followed by a passing test. Reading B: the script also compares the printed version, but the spec does not say against what. One option is a literal `1.100.1` inside a script that S1-1 makes generic over `workdir`. The other is the `channel` read from `<workdir>/rust-toolchain.toml` with `tomllib`. When the pin moves, the first goes stale and the second follows. Input: a stub `rustc` on `PATH` that prints `rustc 1.99.0` and exits 0, with passing `cargo` stubs. Reading A exits 0; reading B exits non-zero. | Opus | taken — answered by the orchestrator as [DETAIL] S2-4 in spec.md, Open decisions | — |
| S2-5 | MAJOR | SPEC | base | spec.md AC5 (refuted by "a skipped build or test"), AC8, [DETAIL] F1-1 ("the platform job's first step … ends the job successfully"), F4-2, S1-4; Definition of Done item 1; scripts/ci_gates.py:835-856 (the summary reads only job results) | No check the spec names can turn AC5's refutation ("a skipped build or test") or AC8 red. In GitHub Actions no step can end a job early with success. The guard must therefore be a condition on each later step, through a step output or `hashFiles()`, because `hashFiles` is not available in a job-level `if`. The spec fixes neither form and names no test of the condition. The guard turns skipped cargo steps into a successful job, and `verify` sees only job results. So a guard that evaluates false while the crate is present passes everything: the three hosted legs, `verify`, S1-4's workdir check and the repository test are all green. An example is a condition that reads a misspelled step id, whose missing output evaluates to empty. The crate-absent branch that AC8 describes runs in no required run at all, because the DoD measures only this repository, where the crate exists. Input for AC5: a generated guard that evaluates false here gives three green legs and no cargo call. Input for AC8: a leg step left without the condition is green here and runs the leg against a missing crate in a kit. Neither goes red anywhere. | Opus | taken — answered by the orchestrator as [DETAIL] S2-5 in spec.md, Open decisions | — |
| S2-6 | MAJOR | SPEC | base | spec.md AC6, [DETAIL] F4-7 (`test_supervisor_platforms_goes_red_when_a_platform_leg_fails`), S1-1 (that test reaches `scripts/supervisor_leg.py`), F2-3 and F3-3 (the `verify` summary needs the new job); tests/test_ci.py:957-985, :1136-1144 (the summary checks look only for `needs.gates.result`) | AC6 has no named check that can see the summary side. The one test named for it reaches the leg script, so it shows that a failed build gives a non-zero exit. It does not show that `verify` reads the new job's result. The existing summary tests look only for the `needs.gates.result` placeholder, and run the step only with values substituted for it. Input: a generated summary whose `needs` lists both jobs but whose step still tests only `needs.gates.result`. With a failed Windows leg, `verify` reports success. The F4-7 test and every existing summary test stay green; only the exact-`needs` assertion at :961 changes, and that assertion does not look at the step. | Opus | taken — answered by the orchestrator as [DETAIL] S2-6 in spec.md, Open decisions | — |
| S2-7 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] S1-8 ("no later commit changes a file under `tools/supervisor/`, `decisions/gates.yaml` or `.github/workflows/ci.yml`"), F3-4; this branch's history (ea7ec8d2c and 85c47cf92 merge origin/main into it) | "A later commit" has two readings once `origin/main` is merged into the branch, which this branch has already done twice. Reading A: every commit reachable from the head but not from the recorded commit counts, including the main-side commits a merge brings in. Any gate added on main, together with its regenerated `ci.yml`, then makes phase 6 refuse, and the local cargo record must be redone after each such merge, although neither file affects a local cargo build. Reading B: only the branch's own commits, or the merge's own conflict resolution, count, so main-side changes pass. Input: record commit X, then merge an `origin/main` that changed `decisions/gates.yaml` and `ci.yml` for another gate. Reading A refuses; reading B accepts. | Opus | taken — answered by the orchestrator as [DETAIL] S2-7 in spec.md, Open decisions | — |
| S2-8 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] S1-6 ("leaves the local `verify_all.sh --ci` selection …; `--commands` and `--list` show it with its runners and its `workdir`"); scripts/ci_gates.py:597-613 (`selection_at`, "the same chain as `--commands --tsv`"), :1027-1048 (`--commands` prints id, enforcement and command); tests/test_verify_cheap_first.py:369-373 | `--commands` has two readings. Reading A: it lists the runners gate in every mode, with its runners and `workdir` added. `--commands --placement ci` then selects a gate that `selection_at(ci=True)` drops, which breaks the stated same-chain rule. The TSV either gains columns that its readers split on, or carries the extra data inside the command field. Reading B: only the unfiltered human listing shows the extra data, and the filtered and TSV modes drop the gate exactly as `selection_at` does. Input: `python3 scripts/ci_gates.py --commands --placement ci --tsv` on the new gate file. Under A, `supervisor-platforms` appears, possibly with more than three fields; under B it is absent. | Opus | taken — answered by the orchestrator as [DETAIL] S2-8 in spec.md, Open decisions | — |
| S2-9 | MINOR | SPEC | base | spec.md [DETAIL] S1-1 ("GitHub's three images ship Python 3"), F4-5 (no separate Rust install step), F2-3 (one generated job per `runners` gate); scripts/ci_gates.py:800-832 (`_toolchain` puts setup-python, the hash-checked install of `requirements-ci.txt`, setup-node and `bash tools/pi/install.sh` into every generated job); research.md (the hosted images are not examined) | The spec does not say which steps come before the guard and the leg in the new job, so the builder has to choose. One option reuses `_toolchain`: every macOS and Windows leg then installs the Python lock, Node and Pi (through `bash` on Windows) before any cargo command, so a leg can go red for a reason that has nothing to do with Rust. The other option is checkout only, relying on the image's own interpreter. S1-1's parenthesis assumes this, but research never checked that `python3` resolves under the Windows image's default shell. The generated file, what `ci-drift` expects and the generator tests all differ between the two. Input: the generated job for `windows-latest`. It has four or more setup steps under the first option and none under the second, and nothing in the spec picks one. | Opus | taken — answered by the orchestrator as [DETAIL] S2-9 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-11: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1586 files, 7604 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-11

Spec fingerprint: sha256:9bd79d87c84d781d53d226a23b4bf75b9a7d9826894f075e41e1b8d4790d92df

Spec review commit: d0e3737dbb22c82cbf85924f03ab48a639c10449

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S3-1 | MAJOR | SPEC | base | spec.md [DETAIL] S2-5 ("one leg step whose `if:` is exactly `hashFiles('<workdir>/Cargo.toml') != ''`"), S1-6 (the runners gate runs only in its own job); tests/test_ci.py:435-476 (`test_every_gate_step_runs_even_after_a_failing_gate`); scripts/ci_gates.py:712-726 (`_schritt`, every gate step carries `if: ${{ !cancelled() }}`); scripts/kit/manifest.yaml (`tests/test_ci.py` travels as `mechanismus`) | The spec gives the leg step a condition that an existing travelling test refuses, and it does not say which of the two gives way. For every job except `verify`, the test requires three things over the gates that measure in CI. (a) The job holds at least one step whose id is such a gate's id. (b) The number of those steps equals the number of those gates. (c) Each of those steps has an `if` exactly equal to `${{ !cancelled() }}`. `supervisor-platforms` is `placement: hosted`, so the test counts it. If the leg step carries the id `supervisor-platforms`, (c) fails on S2-5's exact condition. If it carries another id or none, (a) fails for the new job and (b) fails on the count. A combined `${{ !cancelled() && hashFiles(...) != '' }}` fails (c) too and breaks S2-5's "exactly". So the bl2 guard test, in a file that travels into every kit, must be amended. The builder has to choose how without guidance: exempt runners jobs, accept any condition that contains `!cancelled()`, or require the exact pair. Each choice loosens a different part of the bl2 guarantee for every later gate. Input: the generated workflow exactly as S2-5 specifies it. `pytest tests/test_ci.py::test_every_gate_step_runs_even_after_a_failing_gate` is red. | Opus | taken — answered by the orchestrator as [DETAIL] S3-1 in spec.md, Open decisions | — |
| S3-2 | MAJOR | SPEC | base | spec.md Definition of Done item 5, [DETAIL] F3-4 (the local locked build and tests run in `tools/supervisor/`), S1-8 and S2-7 (the tree of `tools/supervisor/` at the reviewed head must equal its tree at the named commit); .gitignore (no entry covers `tools/supervisor/target/`); scripts/stage2.py:11893 (the runner checkpoint stages with `git add -A`), :11940-11944 (it refuses a dirty worktree, untracked files included); scripts/pr_sync.py:191-196 (`ensure_clean` refuses untracked files) | The spec does not say where cargo's build output goes or that git ignores it. Cargo writes `tools/supervisor/target/` beside the manifest, and nothing in `.gitignore` covers that path. The local build that F3-4 requires, and any cargo run in a night attempt, therefore leaves hundreds of untracked files, binaries among them. The next runner checkpoint stages them with `git add -A` and commits them, so the pull request carries build artefacts. If nothing stages them, `pr_sync.ensure_clean` refuses the dirty checkout. If they are committed after the recorded commit X, S1-8's tree check for `tools/supervisor/` between X and the head fails, and phase 6 refuses. The builder must pick silently among a root `.gitignore` entry, a crate-local `.gitignore`, and a `CARGO_TARGET_DIR` outside the tree. The spec names none of them and no test checks the result. Input: at commit X, run `cargo build --release --locked` and `cargo test --locked` in `tools/supervisor/`, write the record line in `plan.md`, and let the checkpoint commit it. The head's `tools/supervisor/` tree now contains `target/` and differs from X's. | Opus | taken — answered by the orchestrator as [DETAIL] S3-2 in spec.md, Open decisions | — |
| S3-3 | MINOR | SPEC | base | spec.md [DETAIL] F2-3 ("one job with that runner matrix per such gate"), F1-5 (pushes to `main`, pull requests and merge groups), S2-5 (the job's steps), S2-9 ("Python 3.12"); scripts/ci_gates.py:897-905 (the `gates` job's event `if` and `fail-fast: false`), :921-929 (the drift job takes the last declared interpreter); tests/test_ci.py:854-867 (exact event conditions for `gates` and `verify` only), :971 (`fail-fast` is asserted only for `gates`) | The spec lists the new job's steps but not its job-level keys, so the builder decides three of them and no named test catches a wrong choice. (1) Event condition: without the `gates` job's `if`, the new job also runs on the nightly `schedule` and on `workflow_dispatch`, so three legs, macOS among them, run every night. `test_the_schedule_runs_only_the_drift_job` checks exact conditions only for `gates` and `verify` and stays green. (2) `strategy.fail-fast`: GitHub's default is true, so a red Linux leg cancels the macOS and Windows legs before their build and test run. The existing matrix sets it to false for bl2's reason, and the summary test asserts that only for `gates`. (3) Where S2-9's `3.12` comes from: either a literal in the generator or `tools.python`, the way the drift job takes its last entry. When the interpreter list moves, the literal becomes a second list. Input: a generated runners job with no `if`, no `strategy.fail-fast` and a literal `"3.12"`. Every test the spec names stays green. | Opus | taken — answered by the orchestrator as [DETAIL] S3-3 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-11: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1597 files, 7635 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-11

Spec fingerprint: sha256:88d80cd6f52e0110112603a59d88606c4aa2f71234728e20b4eb2f7482bb1dac

Spec review commit: 131d5cc9982b4feca7deb99e8af1dffe8a255eb4

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S4-1 | MAJOR | SPEC | base | spec.md [DETAIL] S1-6 (the runners gate leaves the ubuntu `gates` job), F2-3 and S2-6 (`verify` needs the runners job, and its step tests `needs.<id>.result` for every needed id), S3-1 (the only travelling test the spec amends); tests/test_ci.py:788-805 (`test_every_declared_interpreter_gets_a_leg`), :961, :983-999 (`test_the_summary_check_passes_only_when_every_leg_passed`), :1136-1144 and :1180 (`test_merge_groups_require_a_successful_summary`); scripts/kit/manifest.yaml (`tests/test_ci.py` travels as `mechanismus`) | The design the spec fixes turns three more travelling tests red, and the spec does not say how any of them should change. (1) `test_every_declared_interpreter_gets_a_leg` requires that every `job: verify` gate for which `misst_in(g, "ci")` holds is a step of the `gates` job. `supervisor-platforms` is a hosted verify gate, and S1-6 moves it out of that job. (2) The summary test asserts `needs == [gates]` exactly. (3) Both summary tests run the step through `sh` after replacing only `${{ needs.gates.result }}`. The `${{ needs.supervisor-platforms.result }}` that S2-6 requires stays literal, and `sh` stops on a bad substitution. The `success` case therefore exits non-zero, and the clean precondition of the merge-group test fails. The builder has to choose a fix for each without guidance. For (1): filter `runners` gates out, or make `misst_in(g, "ci")` false for them; that one rule is shared by `selection_at`, `generate_ci` and the bl2 test. For (3): give every placeholder the same value, or vary one and hold the others at `success`. Each choice decides what a travelling guard of the required check still proves. Input: the generated workflow exactly as S1-6, F2-3 and S2-6 specify it. All three tests are red, and so is `make verify`. | Opus | taken — answered by the orchestrator as [DETAIL] S4-1 in spec.md, Open decisions | — |
| S4-2 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] S3-1 ("counts for the `gates` job only the gates `selection_at(ci=True)` selects"); scripts/ci_gates.py:601-617 (under `ci=True`, `selection_at` drops gates with `via_local_equivalent` and gates that are not `local_runnable`), :874-921 (`generate_ci` puts every `job: verify` gate that measures in CI into the `gates` job, actions included); decisions/gates.yaml:314-339 (`markdownlint`, an action with a local equivalent; `lychee`, an action without one); tests/test_ci.py:455-476 | S3-1 names a set that differs from the `gates` job's gate steps by more than the runners gate, so it has two readings. Reading A, the literal one: the test counts and checks `selection_at(REPO_ROOT, "verify", ci=True)`. That set also drops `markdownlint` and `lychee`, and both are still steps of the `gates` job. Their `if: ${{ !cancelled() }}` is then no longer asserted, and the count still matches. Reading B, the stated intent ("which drops a runners gate"): the test checks what it checks today, every gate for which `misst_in(g, "ci")` holds, minus the `runners` gates. Both action steps stay checked. Input: a generator that emits the two action steps without the `if`. Under reading A the test stays green; under reading B it is red. Reading A quietly drops a travelling bl2 guarantee for every action gate. | Opus | taken — answered by the orchestrator as [DETAIL] S4-2 in spec.md, Open decisions | — |
| S4-3 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] S2-6 ("runs the step with `supervisor-platforms` set to `failure` and every other job `success`" against "the test is generic over job ids, so it travels without naming the supervisor") | S2-6 says two things about the new test that cannot both hold. Reading A: the test sets the literal id `supervisor-platforms` to `failure`. A travelling file then names the supervisor, and the failure path is run for that one job only. Reading B: the test is generic. For each id in `needs`, it sets that id to `failure` and every other id to `success`, and expects a non-zero exit each time. Input: a gate file with a second `runners` gate whose generated summary line reads `test "${{ needs.<id>.result }}" != cancelled`. The placeholder-presence assertion and reading A stay green; reading B is red. | Opus | taken — answered by the orchestrator as [DETAIL] S4-3 in spec.md, Open decisions | — |
| S4-4 | [AMBIGUITY] | SPEC | base | spec.md [DETAIL] S2-5 ("AC8's crate-absent branch is covered by a generator test on a fixture gate whose workdir has no `Cargo.toml`, run with the hashFiles semantics stated in that test's docstring"), S2-1 (`generate_ci` is a pure function of `decisions/gates.yaml`); AC8 | The spec does not say what this test actually runs, and the two readings give different tests. Reading A: the test only compares the generated `if` string, and the docstring states in prose that `hashFiles` returns `''` when nothing matches. By S2-1 the generator never looks at the file system, so its output is identical whether or not the fixture's `Cargo.toml` exists. The crate-absent fixture then decides nothing, and the test repeats the exact-string assertion of S2-5 and S3-1. Reading B: the test evaluates the generated expression against a fixture tree. That needs an evaluator for `${{ }}`, `!cancelled()`, `&&`, `!=` and `hashFiles`, and the spec states neither its scope nor its fidelity. Input: run the test once with the fixture's `Cargo.toml` absent and once with it present. Under reading A the result is the same both times; under reading B it flips. | Opus | taken — answered by the orchestrator as [DETAIL] S4-4 in spec.md, Open decisions | — |
| S4-5 | MINOR | SPEC | base | spec.md [DETAIL] F2-3 ("an optional `workdir`"), S1-7 ("`workdir` is allowed only together with `runners`"), S2-3 (the generator appends the gate's `workdir` as the script's one argument), S2-5 (the guard is built from `<workdir>/Cargo.toml`) | The spec does not say whether a `runners` gate may omit `workdir`, and the generator's output for such a gate is undefined. S1-7 constrains `workdir` in one direction only. If `workdir` is optional, the builder has to invent both the `run:` line and the guard. One choice leaves the argument out, and S2-3's script then refuses with exit 2 on every leg. Another defaults to `.` and guards on `./Cargo.toml` at the root. A third builds `hashFiles('/Cargo.toml')` literally. Input: a gate with `runners: [ubuntu-latest]`, `placement: hosted` and no `workdir`. The spec settles neither whether `--check-schema` is green or red nor what `--generate-ci` emits. | Opus | taken — answered by the orchestrator as [DETAIL] S4-5 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-11: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1597 files, 7644 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `.gitignore` +4 -0
> - `plans/changes/supervisor-skeleton/plan.md` +8 -8
> - `scripts/ci_gates.py` +127 -17
> - `scripts/supervisor_leg.py` +86 -0
> - `tests/test_ci.py` +293 -7
> - `tests/test_supervisor_skeleton.py` +275 -0
> - `tools/supervisor/Cargo.lock` +7 -0
> - `tools/supervisor/Cargo.toml` +10 -0
> - `tools/supervisor/rust-toolchain.toml` +3 -0
> - `tools/supervisor/src/main.rs` +77 -0
> - `tools/supervisor/tests/cli.rs` +57 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ......................F..........                                        [100%]
> =================================== FAILURES ===================================
> _____________________ test_supervisor_gate_is_hosted_only ______________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6847/popen-gw2/test_supervisor_gate_is_hosted0')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x1087abc80>
> capsys = <_pytest.capture.CaptureFixture object at 0x1087ab0b0>
>
>     def test_supervisor_gate_is_hosted_only(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
>         """Criterion 7: neither the local run nor the ubuntu job selects a gate with `runners`.
>     
>         A local `make verify` without Rust must stay green, so the gate is declared
>         `placement: hosted`; the schema refuses `runners` on any other placement, and
>         the filtered and TSV listings drop it exactly as `selection_at` does.
>         """
>         root = tmp_path / "root"
>         (root / "decisions").mkdir(parents=True)
>         path = _point_at_gate_doc(tmp_path, monkeypatch, _gate_doc_with_runners())
>         (root / "decisions" / "gates.yaml").write_bytes(path.read_bytes())
>     
>         gate = next(g for g in ci_gates.gates_at(root) if g["id"] == SUPERVISOR_GATE_ID)
>         assert gate["placement"] == "hosted" and gate["runners"] == PLATFORM_RUNNERS
>         assert not misst_in(gate, "lokal")
>         for ci in (False, True):
>             chosen = [g["id"] for g in ci_gates.selection_at(root, "verify", ci=ci)]
>             assert chosen and SUPERVISOR_GATE_ID not in chosen, f"ci={ci}: {chosen}"
>     
>         filtered = (["--commands", "--placement", "lokal"], ["--commands", "--tsv"], ["--commands", "--placement", "ci"])
>         for argv in filtered:
>             monkeypatch.setattr(sys, "argv", ["ci_gates.py", *argv])
>             assert ci_gates.main() == 0
>             assert "supervisor_leg" not in capsys.readouterr().out, argv
>         monkeypatch.setattr(sys, "argv", ["ci_gates.py", "--list"])
> >       assert ci_gates.main() == 0
>
> tests/test_ci.py:1480: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> scripts/ci_gates.py:1163: in main
>     print(f"{len(alle)} Gates in {GATE_FILE.relative_to(REPO_ROOT)} — {len(lokal)} lokal ausfuehrbar\n")
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6847/popen-gw2/test_supervisor_gate_is_hosted0/gates.yaml')
> other = PosixPath('<repo>')
> walk_up = False, _deprecated = (), step = 0
>
>     def relative_to(self, other, /, *_deprecated, walk_up=False):
>         """Return the relative path to another path identified by the passed
>         arguments.  If the operation is not possible (because this is not
>         related to the other path), raise ValueError.
>     
>         The *walk_up* parameter controls whether `..` may be used to resolve
>         the path.
>         """
>         if _deprecated:
>             msg = ("support for supplying more than one positional argument "
>                    "to pathlib.PurePath.relative_to() is deprecated and "
>                    "scheduled for removal in Python {remove}")
>             warnings._deprecated("pathlib.PurePath.relative_to(*args)", msg,
>                                  remove=(3, 14))
>         other = self.with_segments(other, *_deprecated)
>         for step, path in enumerate([other] + list(other.parents)):
>             if self.is_relative_to(path):
>                 break
>             elif not walk_up:
> >               raise ValueError(f"{str(self)!r} is not in the subpath of {str(other)!r}")
> E               ValueError: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6847/popen-gw2/test_supervisor_gate_is_hosted0/gates.yaml' is not in the subpath of '<repo>'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:682: ValueError
> =========================== short test summary info ============================
> FAILED tests/test_ci.py::test_supervisor_gate_is_hosted_only - ValueError: '/...
> 1 failed, 32 passed in 1.36s
> ```

Stage-2 call, 2026-12-11: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1604 files, 7646 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/supervisor-skeleton/plan.md` +8 -8
> - `tests/test_ci.py` +1 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `.gitignore` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 167 lines of this gate left out …]
> _______ test_schema_success_reports_validated_version_without_rereading ________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-fy9j76gc/pytest-of-mikypiky/pytest-1/popen-gw4/test_schema_success_reports_va0')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10c53ee40>
> capsys = <_pytest.capture.CaptureFixture object at 0x10c53f890>
>
>     def test_schema_success_reports_validated_version_without_rereading(
>         tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
>     ) -> None:
>         """A file disappearing after validation cannot change the reported schema."""
>         tree = _tree_files(tmp_path / "schema")
>         _write_gate_file(tree, [_gate(tree, "seed", "seconds")])
>         gate_file = tree / "decisions" / "gates.yaml"
>         monkeypatch.setattr(ci_gates, "GATE_FILE", gate_file)
>         validated_gates = ci_gates.gates()
>         validate = ci_gates.validate_schema
>     
>         def validate_then_remove():
>             errors = validate()
>             assert not errors
>             gate_file.unlink()
>             return errors
>     
>         monkeypatch.setattr(ci_gates, "gates", lambda: validated_gates)
>         monkeypatch.setattr(ci_gates, "validate_schema", validate_then_remove)
>         monkeypatch.setattr(sys, "argv", ["ci_gates.py", "--check-schema"])
>         assert ci_gates.main() == 0
> >       assert "Schema 3." in capsys.readouterr().out, "success must report the validated schema version"
> E       AssertionError: success must report the validated schema version
> E       assert 'Schema 3.' in 'Gate-Datei ok: 1 Gates, Schema 4.\n'
> E        +  where 'Gate-Datei ok: 1 Gates, Schema 4.\n' = CaptureResult(out='Gate-Datei ok: 1 Gates, Schema 4.\n', err='').out
> E        +    where CaptureResult(out='Gate-Datei ok: 1 Gates, Schema 4.\n', err='') = readouterr()
> E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x10c53f890>.readouterr
>
> tests/test_verify_cheap_first.py:290: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=60775) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30386: DeprecationWarning: This process (pid=60781) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason
> FAILED tests/test_verify_cheap_first.py::test_schema_success_reports_validated_version_without_rereading
> 2 failed, 9208 passed, 17 skipped, 6 warnings in 1047.68s (0:17:27)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 120785 earlier lines left out …]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ```

## Orchestrator note — implement job 71afc6, before the next attempt (2026-12-11)

Attempt 2 is kept as a patch on branch `wip/supervisor-skeleton-implement-attempt-2`
(commit e47ddb8d2, `plans/changes/supervisor-skeleton/implement-attempt-2.patch`,
byte-identical to the lane's diff before the reset). It failed `make verify` on two
tests only (2 failed, 9208 passed); the next attempt must close both:

1. `tests/test_verify_cheap_first.py::test_schema_success_reports_validated_version_without_rereading`
   asserts `"Schema 3." in` the success line, and the implementation printed
   `Gate-Datei ok: 1 Gates, Schema 4.` The spec decides for 4: `decisions/gates.yaml`
   moves to `schema_version: 4` ([DETAIL] F2-3, F3-3) and existing tests assert 4
   ([DETAIL] S1-2; S4-1: every placeholder replaced). The test's expectation moves
   with the schema, not the implementation back to 3.
2. `tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason` fails for
   the new `scripts/supervisor_leg.py`: it needs a caller or a declared reason, in the
   form that test reads.

Stage-2 call, 2026-12-11: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1599 files, 7684 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `.gitignore` +3 -0
> - `plans/changes/supervisor-skeleton/plan.md` +8 -8
> - `scripts/ci_gates.py` +138 -11
> - `scripts/supervisor_leg.py` +78 -0
> - `tests/test_ci.py` +242 -3
> - `tests/test_supervisor_skeleton.py` +242 -0
> - `tools/supervisor/Cargo.lock` +7 -0
> - `tools/supervisor/Cargo.toml` +10 -0
> - `tools/supervisor/rust-toolchain.toml` +3 -0
> - `tools/supervisor/src/main.rs` +69 -0
> - `tools/supervisor/tests/cli.rs` +57 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/ci_gates.py`, `tests/test_ci.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ...................F............                                         [100%]
> =================================== FAILURES ===================================
> _________ test_supervisor_platforms_goes_red_when_a_platform_leg_fails _________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6876/popen-gw0/test_supervisor_platforms_goes0')
>
>     @posix_only
>     def test_supervisor_platforms_goes_red_when_a_platform_leg_fails(tmp_path: Path) -> None:
>         """The planted fault: one of the two commands fails; the leg exits non-zero and stops at it.
>     
>         A failing build followed by a passing test must still be red, and a failing test must be red.
>         """
> >       done, calls, _ = _leg(tmp_path / "build", fail="build")
>
> tests/test_supervisor_skeleton.py:218: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> tests/test_supervisor_skeleton.py:164: in _leg
>     stubs.mkdir(exist_ok=True)
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6876/popen-gw0/test_supervisor_platforms_goes0/build/bin')
> mode = 511, parents = False, exist_ok = True
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileNotFoundError: [Errno 2] No such file or directory: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6876/popen-gw0/test_supervisor_platforms_goes0/build/bin'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileNotFoundError
> =========================== short test summary info ============================
> FAILED tests/test_supervisor_skeleton.py::test_supervisor_platforms_goes_red_when_a_platform_leg_fails
> 1 failed, 31 passed in 1.11s
> ```

Stage-2 call, 2026-12-11: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1606 files, 7685 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7690 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1606 files, 7690 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1606 files, 7690 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1606 files, 7690 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1606 files, 7690 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1606 files, 7691 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7697 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1606 files, 7697 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7699 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1606 files, 7699 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7701 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1606 files, 7701 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7705 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1606 files, 7706 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7712 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1606 files, 7712 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1606 files, 7713 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1606 files, 7713 commits, 12 rules.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1606 files, 7729 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/governance/gate-catalog.md` +30 -29
> - `scripts/ci_gates.py` +33 -20
> - `scripts/supervisor_leg.py` +4 -1
> - `tests/test_ci.py` +11 -0
> - `tests/test_gate_catalog.py` +18 -3
> - `tests/test_supervisor_skeleton.py` +21 -0
> - `tests/test_verify_cheap_first.py` +9 -10
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/supervisor-skeleton/plan.md, plans/changes/supervisor-skeleton/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/ci_gates.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 197 lines of this gate left out …]
>             time.sleep(1.0)
>             holder.terminate()
>     
>         monkeypatch.setattr(stage2, "VERIFY_SECONDS", 30.0)
>         monkeypatch.setattr(stage2, "launch", launch)
>         _real_gate_shell(monkeypatch)
>         monkeypatch.setattr(stage2.verify_lock, "hold_admission", hold_admission)
>         releaser = threading.Thread(target=release_when_queued)
>         releaser.start()
>         try:
>             _holder_acquired(ready)
>             uncovered_implementation(world)
>             assert world.run("implement") == 0, "the queue wait starved the shared allowance"
>             assert marker.read_text(encoding="utf-8").strip() == "done"
>         finally:
>             releaser.join(timeout=90)
>             if holder.poll() is None:
>                 holder.kill()
>                 holder.wait(timeout=10)
>     
>         # Three gate launches: the slow cheap gate, the document subset, then the protected full check.
>         assert len(deadlines) == 3, deadlines
> >       assert len(waits) == 1 and waits[0] > 0.8, waits
> E       AssertionError: [0.007285375148057938]
> E       assert (1 == 1 and 0.007285375148057938 > 0.8)
> E        +  where 1 = len([0.007285375148057938])
>
> tests/test_stage2.py:4518: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 4 commits, 1 rules, 1 prompt texts
> implement: verified and committed · route sonnet · attempt 1
> next: prepare-loop demo
> ----------------------------- Captured stderr call -----------------------------
> preflight: implement · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=18525) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30386: DeprecationWarning: This process (pid=18495) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free
> 1 failed, 9215 passed, 17 skipped, 6 warnings in 1556.06s (0:25:56)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 120925 earlier lines left out …]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/supervisor-skeleton/attempt-1-20261211T171748458058Z-317399a8.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1606 files, 7733 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/supervisor-skeleton/plan.md, plans/changes/supervisor-skeleton/spec.md — unchanged
