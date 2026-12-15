---
title: "Decisions — runner-modules"
class: architectural
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-08", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# runner modules — Decisions

Phase 1a for `runner-modules` (bead `coding-harness-vg9`). The maintainer answered the questions M1 to M5 of the bead notes, one follow-up and one question on the remaining research items in the conversation on 2026-12-08, in German, through the question dialog with options and their downsides. Research run: `c9f37d5ca435b7f494993dc101bc8840`; all 81 handoff items are linked below.

## Q-1 · M1: class and ADR

asked: 2026-12-08
answer: "Architectural mit eigenem ADR"
answered_by: maintainer
status: answered
research_items:
  - c9f37d5ca435b7f494993dc101bc8840/H-25
  - c9f37d5ca435b7f494993dc101bc8840/H-26
  - c9f37d5ca435b7f494993dc101bc8840/H-27
  - c9f37d5ca435b7f494993dc101bc8840/H-28
  - c9f37d5ca435b7f494993dc101bc8840/H-31
  - c9f37d5ca435b7f494993dc101bc8840/H-32
  - c9f37d5ca435b7f494993dc101bc8840/H-35
  - c9f37d5ca435b7f494993dc101bc8840/H-36
  - c9f37d5ca435b7f494993dc101bc8840/H-54
  - c9f37d5ca435b7f494993dc101bc8840/H-75
  - c9f37d5ca435b7f494993dc101bc8840/H-78
  - c9f37d5ca435b7f494993dc101bc8840/H-79
  - c9f37d5ca435b7f494993dc101bc8840/H-52
  - c9f37d5ca435b7f494993dc101bc8840/H-56
  - c9f37d5ca435b7f494993dc101bc8840/H-58
  - c9f37d5ca435b7f494993dc101bc8840/H-60
  - c9f37d5ca435b7f494993dc101bc8840/H-61
  - c9f37d5ca435b7f494993dc101bc8840/H-63
  - c9f37d5ca435b7f494993dc101bc8840/H-66
  - c9f37d5ca435b7f494993dc101bc8840/H-70
  - c9f37d5ca435b7f494993dc101bc8840/H-10
  - c9f37d5ca435b7f494993dc101bc8840/H-38
  - c9f37d5ca435b7f494993dc101bc8840/H-59
context: |
  Topic: the change's class and where its decision is recorded.
  Intention: the runner's module boundaries are a recorded architecture decision.
  Today: `scripts/stage2.py` is one file of about 16,600 lines (measured 2026-12-07: 16,582); ADR 0025 and `SHARED_INFRASTRUCTURE` name it as the unit that forces the full check, and the targeted check runs the whole `tests/test_stage2.py` "until coding-harness-vg9 splits it". One research seat assessed the class as bounded. Offered: architectural with an ADR of its own (the orchestrator's recommendation); architectural as an amendment of an existing ADR; feature without an ADR.
  Repository change: class architectural, one new ADR with the next free number at merge (0027 belongs to the model registry, 0028 to the kit boundary, 0029 to the night launcher, 0030 to review-fewer-rounds). The ADR records the module boundaries, the seam rule of Q-2 and that the full-check fallback for the runner and its test file is relaxed slice by slice: a module that is cut out, with its own test file, follows the targeted route; what is still in `scripts/stage2.py` keeps the fallback. `SHARED_INFRASTRUCTURE` and ADR 0025's wording change in the same decision pull request as the slice that relaxes them.
  Architecture change: the runner becomes a facade over modules; the module graph is the new architecture delta in `design.md`.

In the context of a 16,600-line runner whose boundaries nothing records, facing a choice between an ADR of its own, an amendment and no ADR, we decided for class architectural with its own ADR, to make the boundaries and the relaxed fallback binding, accepting a decision pull request per slice that changes the fallback. — 2026-12-08

## Q-2 · M2: seams — a facade over side-effect-free cores with a data contract

asked: 2026-12-08
answer: "Was ist der sinnvollste Weg wenn Teile mal in Rust gebaut werden sollen? […] Zusätzlich soll make verify schneller werden dadurch"
answered_by: maintainer
status: answered
research_items:
  - c9f37d5ca435b7f494993dc101bc8840/H-1
  - c9f37d5ca435b7f494993dc101bc8840/H-2
  - c9f37d5ca435b7f494993dc101bc8840/H-3
  - c9f37d5ca435b7f494993dc101bc8840/H-4
  - c9f37d5ca435b7f494993dc101bc8840/H-5
  - c9f37d5ca435b7f494993dc101bc8840/H-7
  - c9f37d5ca435b7f494993dc101bc8840/H-8
  - c9f37d5ca435b7f494993dc101bc8840/H-9
  - c9f37d5ca435b7f494993dc101bc8840/H-11
  - c9f37d5ca435b7f494993dc101bc8840/H-12
  - c9f37d5ca435b7f494993dc101bc8840/H-13
  - c9f37d5ca435b7f494993dc101bc8840/H-19
  - c9f37d5ca435b7f494993dc101bc8840/H-20
  - c9f37d5ca435b7f494993dc101bc8840/H-21
  - c9f37d5ca435b7f494993dc101bc8840/H-22
  - c9f37d5ca435b7f494993dc101bc8840/H-23
  - c9f37d5ca435b7f494993dc101bc8840/H-33
  - c9f37d5ca435b7f494993dc101bc8840/H-34
  - c9f37d5ca435b7f494993dc101bc8840/H-39
  - c9f37d5ca435b7f494993dc101bc8840/H-40
  - c9f37d5ca435b7f494993dc101bc8840/H-64
  - c9f37d5ca435b7f494993dc101bc8840/H-65
  - c9f37d5ca435b7f494993dc101bc8840/H-67
  - c9f37d5ca435b7f494993dc101bc8840/H-68
  - c9f37d5ca435b7f494993dc101bc8840/H-69
  - c9f37d5ca435b7f494993dc101bc8840/H-71
  - c9f37d5ca435b7f494993dc101bc8840/H-73
  - c9f37d5ca435b7f494993dc101bc8840/H-74
context: |
  Topic: how the new modules are joined to the runner.
  Intention: parts of the runner can later be rebuilt in Rust, and `make verify` gets faster through the split.
  Today: `stage2_session`, `stage2_swarm` and `stage2_availability` receive the running `stage2` module as a parameter; `stage2_free` and `stage2_go` are imported at module level; other scripts read names of `scripts/stage2.py` by attribute or by AST (`VERBS`, `RUNNER_HELD`, the endpoint constants, the exception family). Offered at first: a thin facade with the runner as a parameter (the earlier recommendation); modules importing each other; a package with sub-packages. The maintainer asked which way suits a later Rust rebuild; the orchestrator answered that a module then must exchange plain data and never the runner object, and offered: facade plus side-effect-free cores with a data contract (recommended); the runner as a parameter as before; every module a program with a JSON contract at once. The maintainer answered with the added goal that `make verify` gets faster. The orchestrator reads this as the recommended option plus that goal, and said so in the next question, which the maintainer answered without objection.
  Repository change: `scripts/stage2.py` stays the one entry point and becomes a thin facade: the command surface (path, flags, exit codes, output), the verb table, `main`, `RUNNER_HELD` and every name another file reads stay there. A newly cut module takes and returns plain data only — paths, text, numbers, simple records — and never the runner module or an object of it. Computing and checking live in cores without side effects; files, processes, git and the clock stay in the facade or in a thin shell around a core. One refusal vocabulary and exit-code map; registries and the clock seam move as one unit. An architecture test holds the rule: no new module imports `stage2`, none receives it, the module graph has no cycle. The modules that take the runner as a parameter today keep doing so until their own slice.
  Architecture change: the seam between facade and cores is a data contract, so a core can be replaced by another implementation behind the same contract.

In the context of a split that should allow a later Rust rebuild and a faster verify, facing a choice between passing the runner, mutual imports, a package and cores with a data contract, we decided for a facade over side-effect-free cores that exchange plain data, to make each core replaceable and testable alone, accepting more work on the signatures than passing the runner would need. — 2026-12-08

## Q-3 · M3: tests per module

asked: 2026-12-08
answer: "Eigene Testdatei je Modul, Kerntests ohne Git und Prozesse"
answered_by: maintainer
status: answered
research_items:
  - c9f37d5ca435b7f494993dc101bc8840/H-15
  - c9f37d5ca435b7f494993dc101bc8840/H-17
  - c9f37d5ca435b7f494993dc101bc8840/H-62
context: |
  Topic: how the runner's tests follow the split.
  Intention: the tests are built on the modules, and they run faster.
  Today: `tests/test_stage2.py` has 38,540 lines and takes about 22 of a 35-minute verify (measured 2026-12-07); most cases build a temporary git repository and start subprocesses. Offered: an own test file per module with core tests free of git and processes (the orchestrator's recommendation); moving tests unchanged; the first with a fixed time target per cut.
  Repository change: each module gets its own test file, moved out of `tests/test_stage2.py` in behaviour-preserving steps. A core is tested directly with data, without a temporary repository and without a subprocess; the facade keeps the end-to-end cases it needs. Red-first for an extraction is a structural test that is red while the module does not exist. Each slice measures `make verify` before and after and names both figures in its pull request; a slice that makes it slower is a finding. A differential check — the same command through the runner before and after the slice, compared on exit code and output — guards behaviour.
  Architecture change: none beyond Q-2.

In the context of a test file that takes most of the verify time, facing a choice between moving tests unchanged and rebuilding core tests on data, we decided for an own test file per module with core tests free of git and processes, to gain speed from the tests themselves, accepting that moved tests change their form and need the differential check. — 2026-12-08

## Q-4 · M4: order

asked: 2026-12-08
answer: "Spec jetzt, erster Schnitt nach beiden Registry-Scheiben"
answered_by: maintainer
status: answered
research_items:
  - c9f37d5ca435b7f494993dc101bc8840/H-6
  - c9f37d5ca435b7f494993dc101bc8840/H-41
  - c9f37d5ca435b7f494993dc101bc8840/H-43
  - c9f37d5ca435b7f494993dc101bc8840/H-45
  - c9f37d5ca435b7f494993dc101bc8840/H-46
  - c9f37d5ca435b7f494993dc101bc8840/H-51
context: |
  Topic: when the first cut starts.
  Intention: the speed gain and affected-tests-only (bead `coding-harness-s3kf`) do not wait for weeks, and the cut does not collide with the registry.
  Today: the runner order of 2026-12-08 was wq1m, then s9r (isolated attempts), then vg9; the second registry slice (model-registry-routes) touches nearly every call path of `scripts/stage2.py`. Offered: spec now, first cut after both registry slices have merged (the orchestrator's recommendation); as before, after wq1m and s9r; at once, beside the registry.
  Repository change: spec, design, ADR draft and plan are written now. The first cut starts when model-registry-admission and model-registry-routes are merged; s9r no longer has to come first. Other open changes that edit `scripts/stage2.py` merge main after each slice; the slice does not wait for them. Scrub and the shared secrets stay outside. Implement and repair run on Sonnet and Codex.
  Architecture change: none.

In the context of several changes that edit the same file, facing a choice between waiting for all, cutting at once and cutting after the registry, we decided to write the spec now and cut after both registry slices, to avoid the largest collision and still start soon, accepting merge work for the smaller open changes. — 2026-12-08

## Q-5 · M5: the kit, and a first core as a Rust program

asked: 2026-12-08
answer: "Zusätzlich ein erstes Modul als Rust-Programm"
answered_by: maintainer
status: answered
research_items:
  - c9f37d5ca435b7f494993dc101bc8840/H-37
context: |
  Topic: whether the modules travel with the kit and whether Rust is part of this change.
  Intention: the seam is proven with a real second implementation.
  Today: kit-into-instance Q-2 lets the runner travel; the kit manifest places `scripts/` under the `bestand` catch-all. No Rust code and no Rust toolchain exist in the repository, CI or the kit. Offered: the modules travel and Rust is a seam rule only (the orchestrator's recommendation); in addition a first core as a Rust program; the modules travel and Rust is no matter of the spec. The maintainer chose the second.
  Repository change: the modules travel with the runner as `mechanismus`. One core is built as a Rust program with a JSON contract in this change (which one: Q-6). The Python core stays beside it behind the same contract until the Rust program has run equal on the change's test data; which of the two the runner calls is declared in one place. The Rust toolchain enters CI; what a receiving repository needs — a built binary or the toolchain — is a criterion of the spec.
  Architecture change: the repository gains a second implementation language for runner cores.

In the context of a seam meant for a later Rust rebuild, facing a choice between a rule alone and a first Rust program, we decided to build one core as a Rust program in this change, to prove the seam early, accepting the Rust toolchain in CI and a larger change. — 2026-12-08

## Q-6 · Which core becomes the Rust program

asked: 2026-12-08
answer: "Erst messen, dann wählen"
answered_by: maintainer
status: answered
context: |
  Topic: the choice of the first Rust core (follow-up to Q-5).
  Intention: Rust serves the speed goal of Q-2, not only the proof of the seam.
  Today: where the runner spends computing time is not measured; the measured time lies in tests and model calls. Candidates: the leak check, the findings reader, the test selection. Offered: measure first, then choose (the orchestrator's recommendation); the leak check; the findings reader.
  Repository change: the first plan step measures which side-effect-free cores cost the most time in the test run; the most expensive one becomes the Rust program. If it is the leak check, the Python and the Rust version run side by side and are compared before the Rust one decides anything.
  Architecture change: none beyond Q-5.

In the context of an unmeasured runner, facing a choice between a fixed candidate and a measurement, we decided to measure first and take the most expensive core, to let Rust serve the speed goal, accepting one measuring step before the cut. — 2026-12-08

## Q-7 · The remaining research items: details, order against other changes, more web research, disputed facts and one neighbour

asked: 2026-12-08
answer: "Details entscheidest du, keine weitere Web-Recherche"
answered_by: maintainer
status: answered
research_items:
  - c9f37d5ca435b7f494993dc101bc8840/H-14
  - c9f37d5ca435b7f494993dc101bc8840/H-16
  - c9f37d5ca435b7f494993dc101bc8840/H-18
  - c9f37d5ca435b7f494993dc101bc8840/H-24
  - c9f37d5ca435b7f494993dc101bc8840/H-29
  - c9f37d5ca435b7f494993dc101bc8840/H-30
  - c9f37d5ca435b7f494993dc101bc8840/H-42
  - c9f37d5ca435b7f494993dc101bc8840/H-44
  - c9f37d5ca435b7f494993dc101bc8840/H-47
  - c9f37d5ca435b7f494993dc101bc8840/H-48
  - c9f37d5ca435b7f494993dc101bc8840/H-49
  - c9f37d5ca435b7f494993dc101bc8840/H-50
  - c9f37d5ca435b7f494993dc101bc8840/H-53
  - c9f37d5ca435b7f494993dc101bc8840/H-55
  - c9f37d5ca435b7f494993dc101bc8840/H-57
  - c9f37d5ca435b7f494993dc101bc8840/H-72
  - c9f37d5ca435b7f494993dc101bc8840/H-76
  - c9f37d5ca435b7f494993dc101bc8840/H-77
  - c9f37d5ca435b7f494993dc101bc8840/H-80
  - c9f37d5ca435b7f494993dc101bc8840/H-81
research_neighbours:
  keep:
    - plans/changes/slow-test-fixes/spec.md
  drop: []
  add: []
context: |
  Topic: the 20 handoff items the answers above do not cover.
  Intention: nothing of the research is lost, and the maintainer is asked no question the code answers.
  Today: the items are details of the build, questions about other open changes, three requests for more web research, disagreements between seats about facts, and a split vote on the neighbour slow-test-fixes. Offered: the orchestrator decides them, no further web research (its recommendation); each put to the maintainer.
  Repository change: the orchestrator settles the items below; slow-test-fixes stays a named neighbour; no further web research runs; items outside this change go into one collecting bead.
  Architecture change: none.

In the context of 20 items that are details, checkable facts or outside the change, facing a choice between one answer and about ten more questions, we decided that the orchestrator settles them with reasons, to keep the maintainer's attention for decisions, accepting that these settlements are the orchestrator's. — 2026-12-08

Details (orchestrator, 2026-12-08):

- **H-14, H-16, H-18, H-72:** no further web research; no outside standard or tool anchors the split. The cohesion rule is the repository's own (Q-2: a core computes or checks one thing and exchanges plain data).
- **H-24:** doctrine links that point at a constant in `scripts/stage2.py` are retargeted in the slice that moves the constant; a constant another file reads stays reachable on the facade.
- **H-29, H-53:** outside this change — translating German comments in `scripts/` and `tests/` (house rule 1: a pull request of its own) and the Go model status in ADR 0007's text. Both go into the change's one collecting bead.
- **H-30:** a slice is one module with its test file and its own phase 6 and pull request; the 800-line count applies per slice, and moved lines are named apart from new ones in the pull request. The number of slices is set by the module graph in `design.md`, not here.
- **H-42, H-44, H-49:** the document-gate preflight of runner-preflight-gates and the model-availability preflight are two things; the shared-secrets decision of availability-scrub-import stays outside this change (Q-4). Which single gate path the split keeps is stated in `design.md` after reading both at the head.
- **H-47:** a criterion of another change that names where a function lives binds that change; a slice that moves such a function names the criterion in its pull request.
- **H-48:** slow-test-fixes' own contradiction (decision D-1 against criterion 5 and D-7) is that change's matter and goes into the collecting bead.
- **H-50:** for the slice already built under coding-harness-vg9.2 the live code governs; the spec header there is corrected as a record, outside this change.
- **H-55, H-57:** the size baseline is measured afresh at the head before the first cut and stated with its commit; earlier figures stay as dated history.
- **H-76, H-77, H-80:** disputed facts (how verbs are dispatched, which module-level imports exist, how slow-test-fixes relates). The spec author reads the code at the head and states the fact; H-80 is answered by keeping the neighbour.

## Q-8 · One implementation per core: the Rust core follows once its delivery path stands

asked: 2026-12-08
answer: "Ich möchte nicht, dass mehrere Sachen gleichzeitig gepflegt werden […] Rust erst, wenn der Lieferweg steht"
answered_by: maintainer
status: answered
context: |
  Topic: how a Rust core reaches a receiving repository, and whether this change builds one (follow-up to Q-5 and Q-6).
  Intention: nothing is maintained twice.
  Today: Q-5 put a first Rust core into this change, with the Python core kept beside it behind the same contract; no way exists to build and ship a Rust program to a receiver. Offered at first: Python stays the default and Rust can be switched on (the orchestrator's recommendation); programs built per platform; receivers build themselves. The maintainer answered that several things must not be maintained at once. Offered then: Rust only once the delivery path stands (recommended); Rust now with programs per platform; Rust now and receivers build themselves.
  Repository change: this change builds no Rust code and brings no Rust toolchain. It delivers the seam rule of Q-2 with its architecture test and the measurement of Q-6 — which side-effect-free cores cost the most time — as a recorded result. A following change (bead `coding-harness-yv9i.5`) builds the delivery path first and then replaces the most expensive core by a Rust program, removing the Python version of that core in the same step. Every core has exactly one implementation at any time.
  Architecture change: none in this change; the second implementation language is the following change's decision.

In the context of a Rust core that would need either a second maintained version or a way to ship programs, facing a choice between two versions, shipping now and shipping later, we decided that Rust follows in a change of its own once the delivery path stands, to maintain nothing twice, accepting that the first Rust core comes one change later. This supersedes Q-5 as far as it put a Rust program into this change, and Q-6 as far as it chose the Rust core here; Q-6's measurement stays a step of this change. — 2026-12-08

## Spec review round 1 — settled by the orchestrator (2026-12-08)

Sixteen rows, all inside Q-1 to Q-8.

- **[DETAIL] S-1:** reading B. Tests are not external readers. A test that patches a name on `stage2` is rewritten in the slice that moves its target, as a data test of the core (Q-3).
- **[DETAIL] S-2 (MAJOR, settled here and in the plan):** the spec lists the external readers at the head, by name and place: `scripts/pr_sync.py` (reads `RUNNER_HELD` by AST), `scripts/run_report.py` (`Refused`, `VERBS`), `scripts/research_census.py`, `scripts/research_capture.py`, `scripts/stage2_runs.py`, and whatever else a search of the head finds. Criterion 1's check is one test that resolves every listed name on the facade and fails when a reader outside the list appears.
- **[DETAIL] S-3:** reading A for cores. A core takes and returns values that JSON can represent; it gets no callable, and a refusal is a returned value. The shell around it turns that value into `Refused` or `AdmissionRefused`. The exception family moves to one small module that every shell imports.
- **[DETAIL] S-4 (MAJOR, settled here and in the plan):** a core is a file named `*_core.py`; its shell is a sibling file. The architecture test reads the imports and calls of every `*_core.py` and fails on `subprocess`, `socket`, `shutil`, `os` process or file calls, `open`, a path read or write, the git helpers and the facade. A core test is a test file that imports only cores; it fails the same test when it starts a process or touches git.
- **[DETAIL] S-5 (MAJOR, settled here and in the plan):** the rule that changes is the facade cut: for a touched module that has its own test file, the reverse import chain stops at `scripts/stage2.py`, so `tests/test_stage2.py` is not reached through the facade and the full fallback is not forced. A touched module without its own test file is selected as today.
- **[DETAIL] S-6 (MAJOR, settled here and in the plan):** the differential check compares data, not program output. Before a core moves, the slice records at the base commit a corpus of the old function's inputs and outputs, captured as JSON from the existing tests, and commits it as a golden file. The moved core must return the same outputs for the same inputs. Run ids, timestamps and paths do not occur, because a core gets none.
- **[DETAIL] S-7:** reading B. One full `make verify` before and one after the slice, same machine, no other verify running. More than five percent slower is a MINOR finding; more than fifteen percent is MAJOR and holds the slice.
- **[DETAIL] S-8 (MAJOR, settled here and in the plan):** the measurement is a deliverable, not a condition. It profiles `tests/test_stage2.py` and reports cumulative wall time for each candidate named in Q-6, each given as its list of functions at the head, and is recorded in `design.md` under "Measurement" with commit and date. Criterion 9 is refuted when that section is missing at the pull request.
- **[DETAIL] S-9:** reading B. Any second copy of a core's logic counts, a copy left in `stage2.py` included.
- **[DETAIL] S-10:** reading B. Each slice adds a manifest entry of role `mechanismus` for the files it creates; the facade's role is the subject of kit-into-instance. The refutation names the role, not only the presence.
- **[DETAIL] S-11 (MAJOR, settled here and in the plan):** the end state of this change is: the ADR accepted, the architecture test in force, the measurement recorded, and the first core extracted with its tests moved. `design.md` lists the further slices; each is a child bead of `coding-harness-vg9` with its own change folder. The thin facade is the target the ADR states; later slices reach it. The bead closes with the last slice, not with this pull request.
- **[DETAIL] S-12:** reading B. `stage2_session`, `stage2_swarm` and `stage2_availability` stay as they are; criterion 4 binds modules this change creates.
- **[DETAIL] S-13 (MAJOR, settled here):** the ADR takes the next free number when the pull request is opened; by today's plan that is 0031 (0027 model registry, 0028 kit boundary, 0029 night launcher, 0030 review rounds). The spec names it "the runner-modules ADR" and no number. ADR and architecture test ship in this change's one pull request, with the first slice.
- **[DETAIL] S-14:** reading A. All phase-4 work waits for both registry slices, the measurement included, so it is taken on the code the slices leave.
- **[DETAIL] S-15:** reading B. The tests of the moved logic leave `tests/test_stage2.py` and are rewritten as data tests in the module's own file.
- **[DETAIL] S-16:** the refutation covers all five protected behaviours — admission, leak check, snapshots, checkpoints, rollback — and the plan names the existing tests that guard each.

## Spec review round 2 — settled by the orchestrator (2026-12-08)

Twelve rows (S-17 to S-28), inside Q-1 to Q-8.

- **[DETAIL] S-17 (MAJOR, settled here and in the plan):** external readers are also the modules that are handed the runner as an object: `scripts/stage2_research_run.py`, `scripts/stage2_session.py`, `scripts/stage2_availability.py`. The spec lists the names each reads from it, and criterion 1's test resolves every attribute these files read on `runner` on the facade.
- **[DETAIL] S-18:** reading A, bounded: this change extracts the most expensive candidate among the code of `scripts/stage2.py`. `scripts/leakcheck.py` is no candidate here; it stays one for bead `coding-harness-yv9i.5`. The core is therefore chosen in phase 4, after the measurement, and the plan says so.
- **[DETAIL] S-19:** reading B. A candidate is the side-effect-free computation inside a path, given as the functions or line ranges that hold it at the head; the measurement reports their cumulative time without the I/O around them.
- **[DETAIL] S-20:** reading A. Criterion 10 counts a copy in `scripts/stage2.py` or in a module this change creates. The mirrors in `scripts/findings_reader.py` and `scripts/enqueue_pr.py` stay, pinned by their test, and `design.md` lists them as later slices.
- **[DETAIL] S-21:** reading A. Cases that call or patch the moved functions leave `tests/test_stage2.py`; end-to-end runner cases stay (Q-3).
- **[DETAIL] S-22 (MAJOR, settled here):** criterion 14 is dropped. The data corpus of detail S-6 is the one differential check; the end-to-end cases that stay in `tests/test_stage2.py` are the check of the commands.
- **[DETAIL] S-23:** reading B. Up to five percent is noise and no finding; the sentence "any slowdown is a finding" goes.
- **[DETAIL] S-24:** reading B, as Q-2 says. A shell receives no object of the runner. The effect helpers a shell needs — git calls, the clock, the atomic write — move into one small module that the facade and the shells import; that module is neither a core nor the facade, and the architecture test names it as the only place such helpers live.
- **[DETAIL] S-25 (MAJOR, settled here and in the plan):** the architecture test also reads every public function of a `*_core.py`: its parameters and its return are annotated with JSON types only (`dict`, `list`, `str`, `int`, `float`, `bool`, `None`), no parameter is a callable, and no core raises `Refused` or `AdmissionRefused`. A contract test sends every corpus input and output through JSON and back and expects equality. Network access joins the forbidden effects.
- **[DETAIL] S-26:** reading B. The facade cut of detail S-5 applies to modules this change creates; `stage2_free.py` and `stage2_go.py` are selected as today.
- **[DETAIL] S-27:** reading A. Only new modules under `scripts/` get the role `mechanismus`; the ADR, the tests and the corpus keep their catch-all roles.
- **[DETAIL] S-28 (MAJOR, settled here and in the plan):** a slice has two commits. The first draws the pure boundary inside `scripts/stage2.py` — the computation becomes a function over JSON values, called by the code around it, with the existing tests green — and records the corpus from the existing tests at that commit. The second moves that function into its core. The differential compares the two; that the first commit changes no behaviour is carried by the existing suite.

## Spec review round 3 — settled by the orchestrator for the final draft (2026-12-09)

Eight rows (S-29 to S-36). This is the third round; the final draft carries these. The final draft works each answer into the criterion, term, non-goal, Definition-of-Done item or plan step it concerns, and adds no line that begins with the detail mark to the spec's Open decisions: after the third round the admission takes one final draft or detail answers, never both.

- **S-29 (MAJOR, settled here and in the plan):** the effect module is the one patch point. A helper that moves there is called through the module at call time (`effects.today()`), by the shells and by the facade alike. The facade keeps each moved name as a forwarding function, so `stage2_session.py`, `stage2_availability.py` and `stage2_research_run.py` read it through the runner object unchanged. A test that patched such a name on `stage2` patches the effect module instead; those tests are listed in the pull request. Only the helpers the first core's shell needs move in this change.
- **S-30:** reading A. A created module's own test file is `tests/test_<module stem>.py`; the selector gains this naming rule for the modules this change creates.
- **S-31:** reading A. `scripts/stage2.py` is a hard stop for the walk from a created module: its linked tests are not collected and its importers are not walked.
- **S-32:** the effect module and the exception module join `SHARED_INFRASTRUCTURE`; an edit to either takes the full check.
- **S-33:** reading B, bounded. The boundary commit may adapt only the tests that call or patch a changed signature directly; they are listed in the pull request, and the rest of the suite runs unmodified.
- **S-34:** the corpus holds every distinct call the full existing suite makes to the boundary function, deduplicated. Criterion 6 is also refuted when a recount at the boundary commit finds a distinct input the corpus lacks.
- **S-35:** the forbidden effects also name environment variables, randomness and mutable state of the module or the process; the architecture test fails a core that reads `os.environ`, imports `random` or `secrets`, or assigns a module-level name after import.
- **S-36:** the instrument is a wall-clock timer (`time.perf_counter`) placed for the measurement around each candidate's pure part and summed over one run of `tests/test_stage2.py` at six workers; no function profiler, because its overhead per call would reorder the candidates. The measurement section names the instrument, and the timers are not committed.

## Q-9 · Boundaries tonight, one module per pull request, and a Rust assessment per boundary

asked: 2026-12-10
answer: '"Grenzen jetzt, Code später (Empfohlen)"; "Ein Modul je PR (Empfohlen)"; "Ich, bei reinem Verschieben"; "es soll beim umbau darauf geprüft werden, was besser in rust gebaut wird"'
answered_by: maintainer
status: answered
context: |
  Topic: when the split starts, how it is cut and queued, and whether each boundary is weighed for Rust (dialog asked 2026-12-10T23:40:05Z UTC between the maintainer and the watch session, log ~/.local/state/coding-harness/night/2026-12-10-a/dialogs-2026-12-11.md; relayed by the watch session to the night session).
  Intention: the open lanes that edit `scripts/stage2.py` stop colliding, and the maintainer reads the boundaries before any code moves.
  Today: the final draft after spec-review round 3 stands (f23b9e1c7); Q-8 keeps Rust out of this change and leaves the measurement of Q-6. Offered, verbatim from the log — start: "Grenzen jetzt, Code später (Empfohlen)", "Sofort alles", "Erst alle Lanes mergen"; cut: "Ein Modul je PR (Empfohlen)", "Ein großer PR", "Neben dem alten Code"; queueing: "Du selbst (Empfohlen)", "Ich, bei reinem Verschieben", "Wie jede Lane". The fourth answer was not offered: the maintainer typed it in the watch session's chat. (Corrected on 2026-12-11 by the night session: the first version of this record gave shortened option lists and an estimated time.)
  Repository change: tonight the boundaries are researched and written into spec and design; no code moves until the open `scripts/stage2.py` lanes the maintainer named (model-registry-routes, implement-stop-report, runner-call-time-limits, no-work-lost) have merged; the maintainer reads the boundaries on 2026-12-11. Each pull request moves exactly one responsibility and changes no behaviour. The watch session may enqueue a slice with a clean phase-6 review, green CI and a demonstrably pure move (no changed test, no changed behaviour); every other slice waits for the maintainer. design.md gives, for every module boundary, an assessment of whether that part would be better built in Rust (with the supervisor of bead coding-harness-a6ns.10 as the reference); the assessment decides nothing about building it, which stays with Q-8 and bead coding-harness-yv9i.5.
  Architecture change: none beyond Q-8.

In the context of several open lanes editing the same runner file, facing a choice between moving code now and fixing the boundaries first, we decided to write the boundaries tonight, cut one module per pull request after the named lanes merge, and weigh each boundary for Rust, to end the collisions without a second wave of merges, accepting that no code moves tonight. — 2026-12-10

## Q-10 · The Rust column: what goes to Rust, over which scripts, at which seam

asked: 2026-12-10
answer: '"Prozesse und Zuverlässigkeit (Empfohlen)"; "Spalte in der Modulkarte (Empfohlen)"; "Offen lassen"; "Erst verschieben, dann portieren (Empfohlen)"; "Alle Skripte unter scripts/"'
answered_by: maintainer
status: answered
context: |
  Topic: how the Rust assessment of Q-9 is made (dialogs asked 2026-12-10T23:43:10Z and 23:45:26Z UTC between the maintainer and the watch session, same log; relayed to the night session).
  Intention: the maintainer decides per module, on evidence from the code, which parts later move to Rust; nothing is built tonight.
  Today: Q-9 asks for a Rust assessment per module boundary of `scripts/stage2.py`; Q-8 keeps Rust out of this change. Offered, verbatim from the log — criterion: "Prozesse und Zuverlässigkeit (Empfohlen)", "Alles mit festem Schema", "Nur gemessene Engpässe"; result: "Spalte in der Modulkarte (Empfohlen)", "Eigene Entscheidungsvorlage (ADR)", "Nur eine Kandidatenliste"; seam: "Eigenes Programm, JSON mit Schema (Empfohlen)", "Python-Erweiterung (PyO3)", "Offen lassen"; order: "Erst verschieben, dann portieren (Empfohlen)", "Gleich in Rust herauslösen", "Rust zuerst, Rest später"; scope: "stage2.py plus Job-Verwaltung (Empfohlen)", "Nur stage2.py", "Alle Skripte unter scripts/". (Corrected on 2026-12-11 by the night session: the first version of this record gave partly invented option lists.)
  Repository change: research and design.md carry a module map over all scripts under `scripts/`, one row per module: Python or Rust, with the reason and evidence from the code, and what the supervisor of bead coding-harness-a6ns.10 already takes over. The criterion for Rust is what runs long and must not fail — starting and ending processes, signals, time limits, locks, state on disk; prompts, review logic and text stay in Python. For each Rust candidate the research weighs both seams (a separate program exchanging schema-checked JSON; a Python extension through PyO3) and recommends one. The split first moves everything as Python modules without changed behaviour; each port is afterwards a bead of its own with its own review. The module boundaries of `scripts/stage2.py` stay the core of this change (Q-9); the map over `scripts/` is the Rust column beside them. The maintainer decides on reading the map; nothing is built.
  Architecture change: none beyond Q-8.

In the context of a Rust assessment asked for at every boundary, facing a choice between a narrow and a full map, we decided to map all scripts by the criterion of process reliability, leave the seam open per module and port only after the move, to give the maintainer one evidence-based map to decide from, accepting more research before the boundaries are final. — 2026-12-10

## Q-11 · How the boundaries are drawn: layers below, phases above; size, tests, order, place and proof

asked: 2026-12-10
answer: '"Grenzen zuerst, Karte dazu (Empfohlen)"; "Gemischt: Schichten unten, Phasen oben (Empfohlen)"; "Richtwert 1.000, Grenze 2.000 Zeilen (Empfohlen)"; "Erst Code, Tests danach teilen (Empfohlen)"; "Die Recherche schlägt vor (Empfohlen)"; "Gleich an den Kit-Ort"; "Tests unverändert plus Namensvergleich (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the weight of the boundaries against the script map, and the rules for drawing and moving the modules (dialogs asked 2026-12-10T23:49:50Z, 23:52:39Z and 23:54:31Z UTC between the maintainer and the watch session, same log; relayed to the night session).
  Intention: one cut that lanes of different phases do not share, modules small enough for a model's context, and slices whose purity a machine can show.
  Today: Q-10 asks for a map over all scripts; `scripts/stage2.py` has 19,243 lines on main (measured by the watch session on 2026-12-10). Offered, verbatim from the log — weight: "Grenzen zuerst, Karte dazu (Empfohlen)", "Beides gleichrangig", "Zwei Beads"; principle: "Gemischt: Schichten unten, Phasen oben (Empfohlen)", "Nur nach Workflow-Phase", "Nur nach technischer Schicht"; size: "Richtwert 1.000, Grenze 2.000 Zeilen (Empfohlen)", "Harte Grenze 500 Zeilen", "Keine Zahl"; tests: "Erst Code, Tests danach teilen (Empfohlen)", "Tests mit jedem Modul teilen", "Tests zuerst teilen"; first module: "Die Recherche schlägt vor (Empfohlen)", "Prozesse und Signale zuerst", "Review-Schleife zuerst"; place: "Paket scripts/stage2/, Einstieg bleibt (Empfohlen)", "Gleich an den Kit-Ort", "Die Recherche schlägt vor"; proof: "Tests unverändert plus Namensvergleich (Empfohlen)", "Nur Tests unverändert und grün", "Zusätzlich Vergleich der Befehlsausgaben".
  Repository change: the boundaries of `scripts/stage2.py` are the core and come first; the map over `scripts/` is their Rust column and may be coarser. Below, technical layers every phase uses (starting processes, model admission, state and locks, the leak check); above, one module per workflow phase (draft, spec review, implement, review, repair). Guide 1,000 lines per module, limit 2,000, and a gate reports a module above 2,000. While code moves, the test files stay unchanged and `scripts/stage2.py` passes the old names on; the test file is split per module afterwards in pull requests of their own. The research proposes the order by dependencies (what needs nothing else first), and the maintainer confirms it with the boundaries. The modules are built directly at the place the kit needs them; the option text says this mixes the split with the kit question, so a slice there is not a pure move in the sense of Q-9's queueing rule, and the spec must say how the watch session's enqueueing applies. A slice proves that it only moves by three pieces of evidence: the test files are unchanged in the pull request, the full check is green, and a small script shows that every function has the same body before and after.
  Architecture change: none beyond Q-8.

In the context of a runner file of 19,243 lines that lanes of every phase edit, facing a choice of cut, size, test handling, order, place and proof, we decided on layers below and phases above with a 2,000-line limit, unchanged tests while code moves, a research-proposed order, the kit's place and a machine-checked pure move, to give lanes separate files and the watch session a checkable rule, accepting that building at the kit's place has to be reconciled with the pure-move queueing rule in the spec. — 2026-12-10

## Q-12 · How the map is presented, and when code may move

asked: 2026-12-10
answer: '"3 und 1"; "Sobald du die Grenzen bestätigt hast"'
answered_by: maintainer
status: answered
context: |
  Topic: the form in which the maintainer reads the module map on 2026-12-11, and the start signal for moving code (dialogs asked 2026-12-10T23:57:43Z and 23:59:02Z UTC between the maintainer and the watch session, same log; relayed to the night session).
  Intention: the maintainer can read the boundaries quickly and confirm them, and the split does not wait for latecomers.
  Today: Q-9 holds code back until named lanes merge. Offered, verbatim from the log — presentation: "Eine Seite mit Tabelle, dann Fragen (Empfohlen)", "Nur als Fragen", "Als Schaubild"; start: "Wenn alle fünf gemergt sind und du die Grenzen bestätigt hast (Empfohlen)", "Mit Frist: spätestens morgen 15 Uhr", "Sobald du die Grenzen bestätigt hast". The answer "3 und 1" was typed: the third and the first option together.
  Repository change: the map is presented as one page with a diagram of the layers and phases ("Als Schaubild") and the table below it (module, content in one sentence, lines, Python or Rust, order), followed by the open points as questions. Code may move as soon as the maintainer has confirmed the boundaries: the split starts with the first module that none of the open lanes touches, even if not all named lanes have merged. This replaces Q-9's condition that the named lanes merge first.
  Architecture change: none beyond Q-8.

In the context of a module map the maintainer reads in the morning, facing a choice of presentation and start signal, we decided on a diagram with the table below and a start as soon as he confirms the boundaries, beginning with a module no open lane touches, to start the split early without new collisions, accepting more coordination with the lanes still open. — 2026-12-10

## Q-13 · How the night's answers (Q-9 to Q-12) relate to the spec of 2026-12-08 (Q-1 to Q-8)

asked: 2026-12-11
answer: '"Zwei Stufen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the frame for every other open point of this change (morning list item 2 of night run 2026-12-10-a; asked by the watch session in its window on 2026-12-11 and relayed to the night session).
  Intention: the two sets of answers do not contradict each other; each governs its own stage.
  Today: Q-1 to Q-8 (2026-12-08) ask for cores with a data contract and tests of their own; Q-9 to Q-12 (night of 2026-12-10) ask for module boundaries and pure moves. The watch session had asked the night's questions without having read the spec of 2026-12-08 (its own finding). Offered: (a) two stages: first pure moves into modules, then cores with a data contract and their own tests; (b) the night replaces the spec; (c) the spec stands and the night only adds. Both sessions recommended (a).
  Repository change: stage 1 moves code into modules under Q-9 to Q-12 and changes no behaviour; stage 2 builds the cores with a data contract and tests of their own under Q-1 to Q-8. Both sets of answers stand, each for its stage.
  Architecture change: none beyond Q-8.

In the context of two sets of answers given two days apart, facing a seeming conflict between pure moves and new cores, we decided on two stages, first pure moves, then cores with a data contract, to keep both sets of answers valid, accepting a longer path to the cores. — 2026-12-11

## Q-14 · Kit place against the enqueue rule for pure moves

asked: 2026-12-11
answer: '"Erst nach scripts/ (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-13
  - 2f033cde26f8ffe04e3a0991d2446988/H-15
  - 2f033cde26f8ffe04e3a0991d2446988/H-29
  - 2f033cde26f8ffe04e3a0991d2446988/H-51
context: |
  Topic: Q-11 chose "Gleich an den Kit-Ort" and Q-9 lets the watch session enqueue split pull requests that only move code; by its own option text the first makes a slice more than a pure move (morning list item 3 of night run 2026-12-10-a; asked by the watch session on 2026-12-11 and relayed to the night session).
  Intention: the watch session's enqueue rule stays applicable to every split pull request.
  Today: offered: (a) the split moves into `scripts/` first and the move to the kit place is a separate, later step, so the enqueue rule applies; (b) every split pull request goes to the kit place and waits for the maintainer; (c) the enqueue rule also covers pull requests that move and pick the kit place, as long as the name comparison is green. Both sessions recommended (a).
  Repository change: the modules are built under `scripts/` first; the move to the kit place is its own later step. This replaces the place answer of Q-11 ("Gleich an den Kit-Ort") for stage 1.
  Research items H-13, H-15, H-29 and H-51 of run 2f033cde (group 6 of the sorting, the kit role) are answered by this choice: in stage 1 new modules are listed as `mechanismus` (criterion 11), `scripts/stage2.py` stays what it is today, and the facade's kit role is decided by the later kit step, not by vg9 (watch session, 2026-12-11).
  Architecture change: none beyond Q-8.

In the context of a place answer that made split slices more than pure moves, facing a conflict with the enqueue rule, we decided to build under scripts/ first and move to the kit place later, to keep every split slice a checkable pure move, accepting one more move later. — 2026-12-11

## Q-15 · Research items that would change behaviour or widen the scope stay out of this change

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-1
  - 2f033cde26f8ffe04e3a0991d2446988/H-5
  - 2f033cde26f8ffe04e3a0991d2446988/H-6
  - 2f033cde26f8ffe04e3a0991d2446988/H-16
  - 2f033cde26f8ffe04e3a0991d2446988/H-34
  - 2f033cde26f8ffe04e3a0991d2446988/H-38
context: |
  Topic: research items H-1, H-5, H-6, H-16, H-34, H-38 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Not in vg9: the bead asks for a split without behaviour change. The four `Refused` classes are not unified (H-1); `stage2_review_lenses` stays untouched (H-5); the clock seams outside the runner keep their boundaries (H-6); the verb lists stay as they are (H-16); the decision on shared secrets belongs to a bead of its own (H-34, H-38). Each item wanted later gets its own bead after the split.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-1, H-5, H-6, H-16, H-34, H-38, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-16 · Confirmations that nothing changes in stage 1

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-2
  - 2f033cde26f8ffe04e3a0991d2446988/H-3
  - 2f033cde26f8ffe04e3a0991d2446988/H-4
  - 2f033cde26f8ffe04e3a0991d2446988/H-9
  - 2f033cde26f8ffe04e3a0991d2446988/H-10
  - 2f033cde26f8ffe04e3a0991d2446988/H-12
  - 2f033cde26f8ffe04e3a0991d2446988/H-14
  - 2f033cde26f8ffe04e3a0991d2446988/H-62
context: |
  Topic: research items H-2, H-3, H-4, H-9, H-10, H-12, H-14, H-62 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Everything stays as it is today: receivers keep the `runner` parameter until their own slice (H-2); callables in existing interfaces stay until a module is to be called a core in stage 2 (H-3); `RUNNER_HELD` stays defined in `scripts/stage2.py` alone (H-4); module-level effects move unchanged with the moved code in stage 1, and import safety of new modules belongs to stage 2 (H-9); the entry point keeps its `__main__` guard (H-10) and its start-up effects (H-62); `stage2_review_lenses` and the test modules that import the runner keep resolving their names through `scripts/stage2.py` (H-12, H-14).
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-2, H-3, H-4, H-9, H-10, H-12, H-14, H-62, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-17 · Disagreements between research models that the evidence already settles

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-63
  - 2f033cde26f8ffe04e3a0991d2446988/H-64
  - 2f033cde26f8ffe04e3a0991d2446988/H-65
  - 2f033cde26f8ffe04e3a0991d2446988/H-66
context: |
  Topic: research items H-63, H-64, H-65, H-66 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Take the resolution each item names: H-63, H-65 and H-66 name the evidence that decides them; H-64 (682 against 3,682 patch sites) is a missing measurement, and the plan measures the number once with a named pattern.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-63, H-64, H-65, H-66, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-18 · How the split is delivered

asked: 2026-12-11
answer: '"ADR getrennt, dann Module (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-19
  - 2f033cde26f8ffe04e3a0991d2446988/H-20
  - 2f033cde26f8ffe04e3a0991d2446988/H-23
  - 2f033cde26f8ffe04e3a0991d2446988/H-57
context: |
  Topic: research items H-19, H-20, H-23, H-57 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: The ADR and the architecture test come as a decision pull request of their own that the maintainer reads and enqueues. Then one pure-move pull request per module without a changed test, which the watch session enqueues. Stage-2 pull requests that rewrite tests wait for the maintainer (H-20). Criterion 13 (everything in one pull request) is split accordingly.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-19, H-20, H-23, H-57, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-19 · When stage 1 starts

asked: 2026-12-11
answer: '"Nach deiner Bestätigung der Grenzen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-24
  - 2f033cde26f8ffe04e3a0991d2446988/H-37
  - 2f033cde26f8ffe04e3a0991d2446988/H-40
context: |
  Topic: research items H-24, H-37, H-40 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Stage 1 starts as soon as the maintainer has confirmed the module boundaries (Q-12), with a module that no open lane changes. Criterion 8 (no start before both registry slices) falls away, because the registry routes park until after the split; the four lanes of Q-9 are overtaken by the night's course. The neighbours minor-rows-do-not-hold, review-loop-deep-a and swarm-test-speed are not in the waiting set (H-37).
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-24, H-37, H-40, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-20 · The class of the change

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-17
  - 2f033cde26f8ffe04e3a0991d2446988/H-67
context: |
  Topic: research items H-17, H-67 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Architectural stands, as the maintainer answered in Q-1; the research models call it borderline but do not contradict it.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-17, H-67, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-21 · Which model implements

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-21
context: |
  Topic: research items H-21 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: The model registry decides, following the maintainer's answers of 2026-12-11 ("Das Register gilt", "Nur Verweis aufs Register"); Q-4 names no models any more.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-21, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-22 · Superseded answers are marked

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-41
  - 2f033cde26f8ffe04e3a0991d2446988/H-44
context: |
  Topic: research items H-41, H-44 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Yes. Q-5 and Q-6 each get a line "superseded in part by Q-8"; Q-3, Q-4 and criterion 13 get a reference to Q-9 to Q-12 and Q-13 naming the stage for which they still hold.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-41, H-44, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-23 · The ADR's number and status

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-18
  - 2f033cde26f8ffe04e3a0991d2446988/H-22
  - 2f033cde26f8ffe04e3a0991d2446988/H-25
  - 2f033cde26f8ffe04e3a0991d2446988/H-26
  - 2f033cde26f8ffe04e3a0991d2446988/H-30
  - 2f033cde26f8ffe04e3a0991d2446988/H-36
  - 2f033cde26f8ffe04e3a0991d2446988/H-42
  - 2f033cde26f8ffe04e3a0991d2446988/H-43
  - 2f033cde26f8ffe04e3a0991d2446988/H-45
  - 2f033cde26f8ffe04e3a0991d2446988/H-68
  - 2f033cde26f8ffe04e3a0991d2446988/H-69
context: |
  Topic: research items H-18, H-22, H-25, H-26, H-30, H-36, H-42, H-43, H-45, H-68, H-69 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: The ADR takes the next free number on the day its decision pull request opens; until then the draft carries no number another file already has and does not lie under a duplicate number in `docs/adr/`. Its front matter says `proposed` until the pull request is merged; for an unmerged ADR the status in the text governs (H-45).
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-18, H-22, H-25, H-26, H-30, H-36, H-42, H-43, H-45, H-68, H-69, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-24 · Targeted test selection and ADR 0025

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-27
  - 2f033cde26f8ffe04e3a0991d2446988/H-28
  - 2f033cde26f8ffe04e3a0991d2446988/H-31
  - 2f033cde26f8ffe04e3a0991d2446988/H-46
  - 2f033cde26f8ffe04e3a0991d2446988/H-54
  - 2f033cde26f8ffe04e3a0991d2446988/H-56
context: |
  Topic: research items H-27, H-28, H-31, H-46, H-54, H-56 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: Stage 1 changes nothing here: while the tests stay unchanged in `tests/test_stage2.py`, the full check remains the fallback for every runner change. The relaxation (criterion 12), the ADR 0025 amendment and the `docs/WORKFLOW.md` change belong to stage 2, when a module has its own test file, and come there together in one decision pull request.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-27, H-28, H-31, H-46, H-54, H-56, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

Superseded in part by Q-39 (2026-12-11): the relaxation comes before stage 1, as its own decision pull request.

## Q-25 · Guards, inventories and evidence for new modules

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-7
  - 2f033cde26f8ffe04e3a0991d2446988/H-8
  - 2f033cde26f8ffe04e3a0991d2446988/H-11
  - 2f033cde26f8ffe04e3a0991d2446988/H-47
  - 2f033cde26f8ffe04e3a0991d2446988/H-48
  - 2f033cde26f8ffe04e3a0991d2446988/H-49
  - 2f033cde26f8ffe04e3a0991d2446988/H-50
  - 2f033cde26f8ffe04e3a0991d2446988/H-52
  - 2f033cde26f8ffe04e3a0991d2446988/H-53
  - 2f033cde26f8ffe04e3a0991d2446988/H-55
  - 2f033cde26f8ffe04e3a0991d2446988/H-58
  - 2f033cde26f8ffe04e3a0991d2446988/H-59
  - 2f033cde26f8ffe04e3a0991d2446988/H-60
  - 2f033cde26f8ffe04e3a0991d2446988/H-61
context: |
  Topic: research items H-7, H-8, H-11, H-47, H-48, H-49, H-50, H-52, H-53, H-55, H-58, H-59, H-60, H-61 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: H-7: no package entry points, ordinary imports. H-8: no new dependency-boundary tool; the repository's architecture test checks the boundaries. H-11, H-61: the one tertiary source and the general pattern catalogue get no weight. H-47, H-55: the clock guard is widened in the slice that moves the clock helper. H-48, H-49: for stage 1 the evidence of Q-11 carries (tests unchanged, full check green, name comparison per function); criteria 7 and 9 belong to stage 2. H-50: no new exemptions in `OHNE_AUFRUFER` and `OHNE_TEST`; every new module is named by a test file. H-52: no red test in a pull request; the red state stays local. H-53: new modules do not enter `RUNNER_HELD`. H-58: the condition "no other check run" is shown by the verify lock, not by a session. H-59: no comparison of recorded output; the chosen evidence is the name comparison. H-60: layers below, phases above; the split into pure logic and effect is stage 2.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-7, H-8, H-11, H-47, H-48, H-49, H-50, H-52, H-53, H-55, H-58, H-59, H-60, H-61, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-26 · The neighbours of the change

asked: 2026-12-11
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - 2f033cde26f8ffe04e3a0991d2446988/H-32
  - 2f033cde26f8ffe04e3a0991d2446988/H-33
  - 2f033cde26f8ffe04e3a0991d2446988/H-35
  - 2f033cde26f8ffe04e3a0991d2446988/H-39
  - 2f033cde26f8ffe04e3a0991d2446988/H-70
  - 2f033cde26f8ffe04e3a0991d2446988/H-71
  - 2f033cde26f8ffe04e3a0991d2446988/H-72
research_neighbours: {keep: [plans/changes/archive/2026-12-07-availability-scrub-import/spec.md, plans/changes/model-registry-admission/spec.md]}
context: |
  Topic: research items H-32, H-33, H-35, H-39, H-70, H-71, H-72 of run 2f033cde; asked by the watch session on 2026-12-11 in its window from the sorting file vg9-sortierung-72-punkte.md of night run 2026-12-10-a (state folder), relayed to the night session.
  Intention: the research-handoff gate sees every item answered before the draft.
  Today: the watch session's recommendation, which the answer confirms: The spec's neighbours header is corrected to the paths the gate names (availability-scrub-import, runner-preflight-gates and slow-test-fixes in the archive; model-registry-admission and stage2-session are added). Both reported neighbours stay (H-71, H-72: keep). The inner contradiction of slow-test-fixes stays with its own collecting bead and is not solved in vg9 (H-33, H-35, H-39); vg9 uses its measuring method only in stage 2. H-70: model-registry-admission is merged (PR #537); model-registry-routes parks.
  Repository change: as the recommendation says; nothing beyond it.
  Architecture change: none beyond Q-8 and Q-13.

In the context of the open research items H-32, H-33, H-35, H-39, H-70, H-71, H-72, facing the gate that holds the draft, we decided on the recommendation above (maintainer, relayed by the watch session), to let the draft start, accepting that the wording of each answer is the watch session's recommendation the maintainer confirmed. — 2026-12-11

## Q-27 · Fourth spec-review round

asked: 2026-12-11
answer: 'authorized — "ja" (maintainer, relayed verbatim by the watch session after he had seen its module map)'
answered_by: maintainer
status: answered
context: |
  Topic: three spec-review rounds have run for runner-modules; the fourth runs only with the maintainer's grant (spec-review job 014dcb was refused on 2026-12-11 for that reason).
  Intention: review the final draft 347cbba4b once more instead of re-slicing the change.
  Today: the maintainer first wanted to see the module map ("Erst Modulkarte ansehen"); after seeing it he quoted the question "ja" zur vierten Spec-Review-Runde and answered "ja".
  Repository change: none; this entry only grants the round.
  Architecture change: none. The module boundaries themselves are NOT confirmed by this answer (criterion 8 stays open): the watch session's map follows the section headings and is wrong at the section headed "Triage" in scripts/stage2.py; it is re-measured function by function before he confirms the boundaries.

In the context of a change whose three spec-review rounds have run, facing the rule that a fourth round needs the maintainer's grant, we decided to authorize round 4 (maintainer, relayed by the watch session), to review the draft once more, accepting that the module boundaries stay unconfirmed until the map is re-measured. — 2026-12-11

## Q-28 · S-37: the test patch sites in stage 1

asked: 2026-12-11
answer: '"Mechanisch nachziehen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-37 (MAJOR): 496 test patch sites name scripts/stage2.py as the place a function is replaced; criteria 14 and 15 forbid test changes in stage 1.
  Answer as relayed by the watch session: in stage 1 exactly one kind of test change is allowed — the module name at the patch site. A script makes it, and a check proves nothing else in the tests changed. Criteria 14 and 15 change accordingly.
  Architecture change: none beyond the allowed mechanical rename.

In the context of 496 test patch sites that name the old module, facing criteria that forbid test changes during the move, we decided to allow exactly one mechanical change, the module name at the patch site, made by a script and guarded by a check, to keep the tests as evidence of unchanged behaviour, accepting a generated diff across many test files. — 2026-12-11

## Q-29 · S-38: the script inventory for new modules

asked: 2026-12-11
answer: '"Eigener kleiner Test je Modul (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-38 (MAJOR): the guard test_every_script_has_a_caller_or_a_declared_reason refuses new scripts that nothing calls.
  Answer as relayed: every new module gets a test file that imports it; a module counts as called when another script imports it, and the check is widened for that. No new exception.
  Architecture change: the caller check accepts an import by another script as a caller.

In the context of new modules that no command calls directly, facing a guard that wants a caller or a declared reason, we decided that a module counts as called when another script imports it and that each gets its own small test, to keep the guard without a new exception, accepting a widened check. — 2026-12-11

## Q-30 · S-39 and S-40: no import back into stage2, stage 2 after stage 1

asked: 2026-12-11
answer: '"Kein Rückgriff, Stufe 2 nach Stufe 1 (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 rows S-39 and S-40 ([AMBIGUITY]): whether a new module may import from stage2, and whether stage 2 may start before stage 1 ends.
  Answer as relayed: reading A for both — no new module imports stage2; the moves follow dependency order; stage 2 starts only after the last stage-1 move.
  Architecture change: the dependency direction is one-way, from stage2 to the new modules.

In the context of moving code out of scripts/stage2.py, facing two readings of the import direction and the stage order, we decided that no new module imports stage2, that moves follow dependency order and that stage 2 starts after the last stage-1 move, to avoid cycles, accepting a strict move order. — 2026-12-11

## Q-31 · S-49: the 2,000-line limit

asked: 2026-12-11
answer: '"Nur Bericht" (typed: "2, und prüfen, was die alternative wäre")'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-49 ([AMBIGUITY]): what happens when a module exceeds 2,000 lines.
  Answer as relayed: option 2, report only — the check names the module and lets the pull request through. With it his request to examine the alternative; the watch session reads it as: the draft states what a block would mean (which sections would have to be split first).
  Open: the alternative (a block) is to be examined in the draft; it is not decided and not a block.
  Architecture change: none.

In the context of a size limit for the new modules, facing a choice between blocking and reporting, we decided that the check reports only, to keep the move going, accepting that the draft still examines what a block would require. — 2026-12-11

## Q-32 · S-53: what this change delivers

asked: 2026-12-11
answer: '"ADR, Prüfung, erstes Modul (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-53 (MAJOR): the Definition of Done and the term "Slice" left open how much of the refactor this change ships.
  Answer as relayed by the watch session: this change delivers the decision PR with the ADR, the architecture check, the corrected module map and the move of the first module (repair); every further module becomes a child bead with its own pull request.
  Architecture change: the refactor ships module by module, one pull request each.

In the context of a refactor of a very large module, facing an unclear scope for one change, we decided that this change ships the ADR, the check, the corrected map and the first module, with every further module as a child bead, to keep each pull request reviewable, accepting many follow-up beads. — 2026-12-11

Superseded in part by Q-40 (2026-12-11): the first module is `stage2_findings`, not repair; the maintainer confirmed the map and its first cuts ("Bestätigt, aber base aufteilen").

## Q-33 · S-56: which open work counts against a module boundary

asked: 2026-12-11
answer: '"Offene PRs und aktive Worktrees (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-56 ([AMBIGUITY], criterion 8): which work in flight blocks a move.
  Answer as relayed: open is what has an open pull request, or a worktree with commits ahead of main, and changes functions of the module. His confirmation of the module boundaries stands as its own Q entry in this file (not yet given; Q-27 did not confirm them).
  Architecture change: none.

In the context of moving functions that other lanes may be changing, facing an unclear notion of open work, we decided that open pull requests and active worktrees with commits ahead of main count, and that the boundaries need their own confirmation entry, to avoid moving code from under running work, accepting a check over all worktrees before each move. — 2026-12-11

## Q-34 · S-41: what the move comparison covers

asked: 2026-12-11
answer: '"Alles Verschobene vergleichen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-41 (MAJOR, criterion 15): which moved code the behaviour-preserving comparison checks.
  Answer as relayed by the watch session: every moved module-level definition is compared as a syntax tree — functions, constants, classes, decorators and default values included; what stays in the old module may contain only re-exports.
  Architecture change: none beyond the comparison rule.

In the context of moving definitions between modules, facing a comparison that covered functions only, we decided to compare every moved module-level definition as a syntax tree and to allow only re-exports in the old module, to prove the move changes nothing, accepting a stricter check. — 2026-12-11

## Q-35 · S-48 (and S-42): the module map as a machine-readable file

asked: 2026-12-11
answer: '"Liste in der Modulkarte (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-48 (MAJOR, criteria 4, 10–13, 19): where the list of new modules and their layers lives.
  Answer as relayed: the module map becomes a machine-readable file (each new module with its layer and purpose); the architecture check reads it; a module missing from it fails.
  S-42 (MAJOR, criteria 14 and 17): the watch session's reading, not asked separately — the same file answers it in substance: every definition is assigned to exactly one module, each move in a named commit.
  Architecture change: the module map is a checked artefact.

In the context of a refactor into many modules, facing module lists spread over prose, we decided that one machine-readable module map lists every module with layer and purpose and that the check fails a module missing from it, to keep the boundaries checkable, accepting a file that must be kept with each move. — 2026-12-11

## Q-36 · S-46 and S-47: where the end-to-end tests live

asked: 2026-12-11
answer: '"hier weiß ich nicht" (typed)'
answered_by: maintainer
status: open
context: |
  Topic: spec-review round 4 rows S-46 (MAJOR) and S-47 ([AMBIGUITY], criteria 5 and 12): which tests move with a module and which stay.
  Answer as relayed: the maintainer does not know yet; no decision. The watch session's recommendation stands (end-to-end cases stay in tests/test_stage2.py, only the patch site follows the move) and is explained to him again.
  Open: the decision; the draft must not assume it.

Answered by Q-38 (2026-12-11).

## Q-37 · S-51 and S-52: the data contract between modules

asked: 2026-12-11
answer: '"Praktisch streng (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 rows S-51 and S-52 ([AMBIGUITY], criterion 3): which types and state the side-effect-free cores may use.
  Answer as relayed: allowed are composite types built from JSON types (list[...], dict[str, ...], "| None", TypedDict); tuple and Any are forbidden; module-level tables are immutable; caches, lru_cache included, are forbidden.
  Architecture change: the data contract of the cores is fixed as above.

In the context of side-effect-free cores behind a facade, facing an open data contract, we decided on JSON-shaped types without tuple or Any, immutable module tables and no caches, to keep the cores pure and their data portable, accepting that some current code must be reshaped when it moves. — 2026-12-11

## Q-38 · S-46 and S-47 (Q-36): tests that drive the whole runner and swap one function

asked: 2026-12-11
answer: '"Umschreiben auf die einzelne Funktion"; "Ja, einer je Arbeitsschritt"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 rows S-46 (MAJOR) and S-47 ([AMBIGUITY], criteria 5 and 12), left open in Q-36 ("hier weiß ich nicht"): what happens to a test that runs the runner end to end and replaces one function, once that function has moved into a module. Asked again by session claude-mp in the interview of 2026-12-11 (questions 6 and 17 of 18); the offered option lists were not read by the night session.
  Intention: no check is lost by the split, and the tests are built on the modules ("die Tests darauf basierend", bead note 2026-12-07).
  Today: such tests patch a name on `stage2` and run a whole verb; Q-36 recorded no decision, and the watch session's earlier recommendation was the opposite (the case stays, only the patch site follows).
  Repository change: in stage 2 a test that drives the whole runner and swaps one function is rewritten to test that one function in the test file of the function's module. Beside it, one end-to-end test per verb stays in `tests/test_stage2.py` as a wiring check. Stage 1 is not affected: there only the module name at a patch site changes (Q-28). This answers Q-36 and reading A of S-47; for S-46 it means that a case on a function moved to a shell, the effect module or the exception module goes to that module's own test file and may use git or processes there, while a core's test file imports only cores.
  Architecture change: none; the test layout follows the module layout.

In the context of tests that run a whole verb to check one swapped function, facing a choice between keeping them with a renamed patch site and rewriting them, we decided to rewrite each to test its one function in the module's own test file and to keep one end-to-end test per verb as a wiring check, to build the tests on the modules without losing the check that the verbs are wired, accepting that the end-to-end path of each rewritten case is covered only by that one wiring test. — 2026-12-11

## Q-39 · The relaxed check comes before stage 1, as its own decision pull request

asked: 2026-12-11
answer: '"Früher, als eigener Entscheidungs-PR"'
answered_by: maintainer
status: answered
context: |
  Topic: when the rule "no full run when only a new module with its own test file changed" may apply (rows S-40 and S-55 of spec-review round 4 touch it; question 7 of the interview of 2026-12-11 in the window of claude-mp; the offered options, as recorded in the bead's open question of 2026-12-11: a) together with the first data module in the same decision pull request (recommended), b) earlier, as its own decision pull request).
  Intention: fewer full runs without losing safety.
  Today: every change to `scripts/stage2.py` falls back to the full run; Q-24 put the relaxation, the ADR 0025 amendment and the `docs/WORKFLOW.md` change into stage 2, and criterion 16 of the spec keeps the full check during stage 1.
  Repository change: the rule comes before stage 1 as a decision pull request of its own (amendment to `docs/adr/0025-targeted-check-after-repair.md`, `docs/WORKFLOW.md`, the selection rule and its test). From then on a change that touches only a module this change created, and that module's own test file `tests/test_<module stem>.py`, takes the targeted check; a change to `scripts/stage2.py`, to `tests/test_stage2.py`, to the shared effect module or to the shared exception module keeps the full check. A stage-1 cut itself always changes `scripts/stage2.py` and therefore still takes the full check. Criterion 16 and the Definition of Done change accordingly. This supersedes Q-24 in that part and settles S-55 (the relaxation's pull request comes first and names the rule, not the modules) and S-40 for the relaxation (it is live while moves continue; stage 2's cores still start only after the last stage-1 move, Q-30).
  Architecture change: none; a rule of the local check.

In the context of a split whose every later change would otherwise force the full run, facing a choice between relaxing the check with the first data module and relaxing it earlier, we decided to bring the rule before stage 1 as its own decision pull request, to let changes to an already-moved module take the targeted check from the first cut on, accepting that the rule is in force while the behaviour tests of a moved module may still sit in `tests/test_stage2.py`. — 2026-12-11

## Q-40 · The module boundaries are confirmed, with the base module split in two

asked: 2026-12-11
answer: '"Bestätigt, aber base aufteilen"'
answered_by: maintainer
status: answered
context: |
  Topic: the maintainer's confirmation of the module boundaries that criterion 8, Q-12, Q-19 and Q-33 require as an entry of its own (questions 8 and 13 of the interview of 2026-12-11; the map was presented in the window of claude-mp; the other offered options were not read by the night session).
  Intention: code may move only on boundaries he has read; the earlier map followed the section headings and was wrong at "Triage" (Q-27).
  Today: the map was re-measured function by function at commit `ba4612556` (`scripts/stage2.py`, 19,489 lines) by static analysis of the syntax tree; nothing was run. It proposes 31 modules in five layers plus the facade, an acyclic module graph, no module of 2,000 lines or more. Files: `~/.local/state/coding-harness/night/2026-12-11-a/modulemap/map.md` and `inventory.json`.
  Repository change: the map is confirmed with one change: `stage2_base` becomes `stage2_errors` (the exception classes and constants) and `stage2_git` (the git calls); the clock stays in `scripts/stage2.py` for now. The first cuts are `stage2_findings`, then `stage2_errors` and `stage2_git`, then `stage2_recovery`; this supersedes Q-32 where it named repair as the first module. A function that turns out to belong elsewhere is named in the pull request of its cut. `design.md` carries the map, and the machine-readable module map of Q-35 is built from it.
  Architecture change: the module boundaries of the runner are those of the confirmed map.

In the context of a module map measured function by function, facing the rule that no code moves before he has confirmed the boundaries, we decided to confirm the 31 modules in five layers plus the facade with the base module split into an exception module and a git module and the clock left in the facade, to let stage 1 start with findings, errors, git and recovery, accepting that the map is a static measurement and single functions may still be reassigned in the pull request of their cut. — 2026-12-11

## Q-41 · Who enqueues: the two decision pull requests and the stage-1 cuts

asked: 2026-12-11
answer: '"Ausnahme: die Session darf diese zwei einreihen"; "Session reiht reine Verschiebungen ein"; "Kommentar am PR genügt"'
answered_by: maintainer
status: answered
context: |
  Topic: who puts the pull requests of this change into the merge queue (questions 9 and 10 of the interview of 2026-12-11 in the window of claude-mp, and answer (a) of about 23:00 UTC the same day; the other offered options were not read by the night session).
  Intention: the split does not wait for him where a machine-checkable rule can stand in, and decision texts are not merged unread.
  Today: decision pull requests are enqueued by the maintainer only (Q-18); Q-9 let the watch session enqueue demonstrably pure moves.
  Repository change: (1) The two decision pull requests of this change — the ADR with the architecture test, and the relaxed check rule of Q-39 — may be enqueued by the session with `--maintainer` once he has seen their text and CI is green; this holds for these two only. Each carries a summary of at most ten lines at the top of its text, and his "ok" comment on the pull request is the sight of the text; until then the cuts stack on the pull request's branch. (2) A stage-1 cut is enqueued without him when all four hold: the existing tests are unchanged apart from the mechanical rename of Q-28, the comparison of Q-34 shows no difference, phase 6 reports no finding, CI is green. If one is missing, the pull request waits for him and the next cut stacks on it.
  Architecture change: none.

In the context of a split delivered as two decision pull requests and many pure moves, facing the rule that only he enqueues decisions, we decided that the session may enqueue these two after his "ok" comment and green CI and may enqueue a cut when the four conditions hold, to keep the split moving while he is away, accepting that cuts stack on an unmerged decision branch until he has commented. — 2026-12-11

## Q-42 · Further spec-review round 5

asked: 2026-12-11
answer: 'authorized — "Runde 5 freigeben"'
answered_by: maintainer
status: answered
context: |
  Topic: four spec-review rounds have run for runner-modules (round 4: job 97da74, 23 rows S-37 to S-59); the spec then changes by the answers Q-28 to Q-41. A further round runs only with the maintainer's grant (question 11 of the interview of 2026-12-11 in the window of claude-mp).
  Intention: review the spec once more after the changes from Q-38 (tests rewritten per function, one wiring test per verb) and Q-39 (relaxed check before stage 1), instead of re-slicing the change.
  Today: the maintainer granted the round; the orchestrator answers `MINOR` and `[AMBIGUITY]` rows of round 5, `MAJOR` rows go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a change whose four spec-review rounds have run and whose spec changes by later answers, facing the rule that a further round needs the maintainer's grant, we decided to authorize round 5 (maintainer, interview in the window of claude-mp), to review the changed spec once more, accepting that its `MAJOR` rows wait for him. — 2026-12-11

## Q-43 · Order against other work: the split first

asked: 2026-12-11
answer: '"Runner aufteilen"; "Erst leeren, dann nur Umbau"; "Die Nacht-Antwort gilt: Umbau zuerst"'
answered_by: maintainer
status: answered
context: |
  Topic: the order of the split against the other lanes that change `scripts/stage2.py` (questions 1, 2 and 5b of the interview of 2026-12-11 in the window of claude-mp; the other offered options were not read by the night session).
  Intention: no lane edits the runner file while it is being cut.
  Today: #547 (runner-call-time-limits) merged on 2026-12-11; the Pi pin is pull request #552; the model registry's second slice (bead coding-harness-psfl, model-registry-routes) is parked. An older bead note said "implement waits on psfl".
  Repository change: after #547 and the Pi pin, no new lane that changes `scripts/stage2.py` is opened until stage 1 has merged; lanes that do not touch the file run on. The registry's second slice stays parked until stage 1 has merged and is then set up on the new structure; the note "implement waits on psfl" is superseded. This also settles criterion 8's "untouched by open lanes" for the first cut together with Q-33.
  Architecture change: none.

In the context of several lanes that change the runner file, facing a choice between finishing them first and cutting first, we decided to empty the queue of #547 and the Pi pin and then to run only the split on that file, with the registry's second slice after stage 1, to cut the file without collisions, accepting that the kit proof of 2026-12-21 then depends on the split and the registry slice after it. — 2026-12-11

## Q-44 · Open for the maintainer: provisional spec text for S-43, S-50 and the guard on the relaxed rule

asked: 2026-12-11
answer: 'answered in parts: point (c) in Q-45, point (a) in Q-50, point (b) in Q-52'
answered_by: maintainer
status: answered
context: |
  Topic: three points of the spec before round 5 that the maintainer has not answered. (a) Row S-43 (MAJOR, criterion 1): what the compatibility test covers. (b) Row S-50 (MAJOR, criterion 3): what the architecture test rejects in a core. (c) The relaxed check rule of Q-39 and a module whose behaviour tests still sit in `tests/test_stage2.py` (row S-40, reading B).
  Intention: round 5 reviews one complete text; no MAJOR row is decided by the orchestrator alone (Q-42), and no behaviour test is skipped by the relaxed rule.
  Today: round-1 details S-2 and S-4 (settled by the orchestrator on 2026-12-08) had answered (a) and (b), but the spec did not carry them. For (c), under the rule as he chose it a later edit to a stage-1 module would take the targeted check and skip that module's real tests.
  Repository change (provisional, undoable by a spec edit): (a) criterion 1's test scans every non-test file under `scripts/` and fails on a name the facade does not resolve. (b) criterion 3 lists the rejected imports and calls of round-1 S-4 and round-3 S-35 plus the names row S-50 lists. (c) criterion 12 applies the relaxed rule to a module only once the module map marks its tests as moved. This narrows his answer "Früher, als eigener Entscheidungs-PR": during stage 1 the tests stay in `tests/test_stage2.py`, so the rule would hardly apply before stage 2. The watch session's alternative: the targeted check also runs every test in `tests/test_stage2.py` that names a function of the touched module, instead of waiting for the tests to move. The decision pull request of the rule states the narrowing in its summary; he decides there.
  Architecture change: none.
  Later: point (c) is answered in Q-45, point (a) in Q-50 and point (b) in Q-52.
  Conditions agreed with the watch session (2026-12-11, between 23:39 and 23:44 UTC by `date -u`; an earlier version of this record said "about 23:50 UTC", which was an estimate): no stage-1 cut starts on criteria 1 or 3 before he has answered (a) and (b); the rule's decision pull request is not enqueued before his "ok" comment (Q-41).

In the context of three points the maintainer had not answered, facing a further review round that needed one text, we decided to carry provisional wording marked as open and to take each point to him, to decide none of them for him, accepting that no cut could start on criteria 1 or 3 until he had answered (all three answered: Q-45, Q-50, Q-52). — 2026-12-12

## Q-45 · The eleven MAJOR rows of spec-review round 5

asked: 2026-12-12
answer: '"Alle 11 annehmen, Runde 6 frei (Empfohlen)"; before it, on S-60 alone: "A, Ziel ist es, die Restzeit zu verkürzen" (option A: import-module style)'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 5 (job efe3ec, Opus, on commit 031ebdaf3, 2026-12-12): 23 rows S-60 to S-82, of which 11 MAJOR, 5 [AMBIGUITY], 7 MINOR. MAJOR rows go to the maintainer (Q-42). The spec is not edited after this round until he has answered and granted a further round: an edit to a criterion makes the review stale.
  Intention: stage 1 must be mechanically possible on the confirmed map before the first cut; several rows show it is not yet.
  Today: measured by the night session from the static inventory of 2026-12-11 (nothing run): the base module splits into errors (10 definitions, 65 lines), git (10, 114, reads `Refused`), the clock (6, 52) and a rest of 14 definitions (81 lines: `write_atomic`, `append`, the Pi constants, `REPO_ROOT`, `FINDINGS_STATE_FORM`); the clock is read by 20 other modules of the map, `stage2_recovery` among them.
  Recommendations, one per row (each is a proposal, none is applied):
  S-60 (which module a renamed patch site names; one name read in several modules): import-module style — after a cut every read of a moved name, in the facade and in modules, is written `<module>.<name>`; the rename script points the patch at that one place; the comparison of criterion 15 treats the added qualifier as equal. This is the "import-module style" already in the title of child bead coding-harness-vg9.1. Alternative: the script patches every module that holds a binding.
  S-61 (tests that read the text of `scripts/stage2.py`): a second allowed mechanical test change — a test that pins a definition in the file's text follows the definition to its module, listed per cut in the pull request; the guards that scan only `scripts/stage2.py` (clock guard, git-launch check) are widened to every module of the map in the first decision pull request.
  S-62 (the clock, `write_atomic`, `append`, path and Pi constants have no home): a leaf module for the clock, moved as the fourth cut before `stage2_recovery`, and one for the atomic write and append after it; this changes "the clock stays in `stage2.py` for now" (Q-40) and needs his confirmation. Alternative: stage 1 ends after findings, errors and git until stage 2 is designed.
  S-63 (seven definitions pass `sys.modules[__name__]` as the runner): these seven stay in the facade through stage 1; the module map assigns them to the facade and their modules move without them.
  S-64 (the kit probe's caller check goes red for a copied module whose importer stays home): a new module takes the same kit role as `scripts/stage2.py`, so both travel or both stay; criterion 11 changes from "listed as `mechanismus`" to "listed with the facade's role". This touches his answer M5 ("the modules travel").
  S-65 (the comparison misses an edit to a definition that stays, and a definition that is new in the module): the comparison covers both files whole — every top-level definition of the base `scripts/stage2.py` is found unchanged either in the head file or in the new module, and neither holds a definition the base did not have, apart from the import and re-export lines.
  S-66 (who marks a module's tests as moved): drop the mark and take the watch session's alternative of Q-44(c) — the targeted check of a change to a moved module also runs every test in `tests/test_stage2.py` that names one of the module's functions; no mark, no owner needed.
  S-67 (which criteria this change's phase 6 checks): the spec gets a scope table — this change: criteria 1, 2, 4, 8, 11 to 17 and 19; criteria 3, 5 to 7, 9, 10 and 20 pass to the child beads that build the first core and cut `stage2_errors`; the Rust assessment (18) becomes a child bead of its own, because no cut waits for it.
  S-68 (the map lives in a change folder that is archived): the map moves to `scripts/stage2_module_map.yaml`, beside the code it describes; every cut edits it in its own pull request.
  S-71 (errors and git on one level, but git imports errors): levels are derived from the imports, not declared — the test requires an acyclic graph and reports each module's level; `stage2_git` is then level 1. A re-layering that follows from the confirmed split needs no new confirmation; any other change to the map does.
  S-75 (the list of rejected imports is closed): turn it round — a core may import only a named list of standard-library modules without effects and other cores; everything else fails.
  The 12 MINOR and [AMBIGUITY] rows (S-69, S-70, S-72 to S-74, S-76 to S-82) are the orchestrator's to answer (Q-42); they are answered in the criteria together with his answers above, before the next round, not as detail lines now.
  Repository change: none until he answers; then criteria 1, 3, 4, 5, 8, 11, 12, 14, 15, the Terms and the Definition of Done change, and a further spec-review round needs his grant.
  Architecture change: possibly the home of the clock and of the file helpers (S-62), and the kit role of the modules (S-64).

Answered on 2026-12-12 at about 11:20 UTC in the window of the watch session claude-mp, after the watch session had sorted the eleven rows by their effect on test time. The night session did not hear the answer itself: the watch session relayed it verbatim, and the night session could not read the other session's transcript (denied by its permission profile). All eleven recommendations above are accepted as written. S-62 replaces "the clock stays in `stage2.py` for now" (Q-40). S-64 gives the new modules the facade's kit role. S-66 also answers point (c) of Q-44: the guard on the relaxed rule is the targeted check running every test in `tests/test_stage2.py` that names a function of the touched module; no "tests moved" mark. His stated aim for the choices: a shorter remaining time and faster tests. Points (a) and (b) of Q-44 stay open until he answers them by name.

In the context of eleven MAJOR rows that show stage 1 is not yet mechanically possible on the confirmed map, facing the rule that only he decides them, we decided to accept the eleven recommendations (maintainer, relayed by the watch session), to make the cuts possible and the tests faster, accepting that the clock and the file helpers each get a module of their own. — 2026-12-12

## Q-46 · Further spec-review round 6

asked: 2026-12-12
answer: 'authorized — "Alle 11 annehmen, Runde 6 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: five spec-review rounds have run for runner-modules (round 5: job efe3ec, Opus, 23 rows S-60 to S-82); the spec changes by the answer to Q-45. A further round runs only with the maintainer's grant.
  Intention: review the spec once more after the eleven accepted rows and the orchestrator's answers to the 12 MINOR and [AMBIGUITY] rows are written into the criteria.
  Today: the grant was given in the window of the watch session claude-mp on 2026-12-12 at about 11:20 UTC and relayed verbatim; the night session did not hear it itself. MAJOR rows of round 6 go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a spec that changes by the accepted rows of round 5, facing the rule that a further round needs the maintainer's grant, we decided to authorize round 6 (maintainer, relayed by the watch session), to review the changed spec once more, accepting that its `MAJOR` rows wait for him. — 2026-12-12

## Q-47 · The answers to the MINOR and [AMBIGUITY] rows of round 5

asked: 2026-12-12
answer: '"Ja, alle 12 bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the 12 rows S-69, S-70, S-72 to S-74 and S-76 to S-82 of round 5.
  Intention: round 6 reviews one complete text; each answer keeps the stricter or the already confirmed reading.
  Today: S-69: "the split" includes the child beads; a `scripts/stage2_*.py` file outside the map and outside the list of criterion 4 fails the architecture test, which reads the tree, not the history. S-70: there is no single effect module; `stage2_git` and the two leaf modules of S-62 are effect modules, and a change to one of them takes the full check. S-72: only cases that call or patch a moved function leave; the others stay until their function moves. S-73: every verb the runner accepts counts, `session` and `prepare-explore` included. S-74: the pass list is closed and names functions, classes, `bytes`, `None` and compiled patterns; a mutable value inside a tuple or proxy fails. S-76: the facade stop applies to each touched module; other paths follow today's rules. S-77: a read that is not a facade read is exempt only by a named entry in the test; a name read from the facade's syntax tree stays in the facade through stage 1. S-78: the evidence is the duration history of two one-slot runs, because the verify lock keeps no record after release. S-79: a name is compared with its last definition; a shadowed earlier one may be removed and is named; unnamed statements are compared by count. S-80: the guard is the pytest architecture test and reports by a pytest warning. S-81: criterion 8 carries the Q-44 condition. S-82: the four classes are those of `scripts/stage2.py` ending in `Refused`.
  Repository change: criteria 1, 3, 5, 7, 8, 12, 15, 19, 20 and the Terms of `spec.md`.
  Architecture change: none beyond Q-45.
  Two readings of the night session inside an accepted row, not named in his answer: (1) the path and Pi constants that S-62 leaves without a home go with the module of the atomic write and append; (2) both leaf modules are cut before `stage2_recovery`. One gap found while writing: a module outside the map that reads a moved name through the runner object is not reached by a patch of the name's home module (S-60 covers the facade and the modules only); the findings names that `scripts/stage2_runs.py` reads are the first case. It is not decided here.

In the context of twelve rows that do not need the maintainer, facing a further round that needs one complete text, we decided to answer each by its stricter or already confirmed reading, to leave round 6 only what is still open, accepting that two readings and one gap inside the accepted rows are stated openly and not decided. — 2026-12-12

## Q-48 · The five MAJOR rows of spec-review round 6

asked: 2026-12-12
answer: '"Alle 5 annehmen, Runde 7 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 6 (job da259b, on commit 8d4eea232, 2026-12-12): 12 rows S-83 to S-94, of which 5 MAJOR, 3 [AMBIGUITY], 4 MINOR. MAJOR rows go to the maintainer (Q-42). The spec is not edited after this round until he has answered and granted a further round: an edit to a criterion makes the review stale.
  Intention: the first cut must be mechanically possible and its evidence must not pass while a test is dead.
  Today: checked by the night session on 2026-12-12: the caller check in `tests/test_ci.py` accepts only `ci.yml`, `verify_all.sh` or `OHNE_AUFRUFER`, so criterion 14's "counts a module as called when another script imports it" is not true at this head; `scripts/pr_sync.py` reads `RUNNER_HELD` from the syntax tree of `scripts/stage2.py`, and `_held_prefixes` is called at four places of three mapped modules. The other claims of the rows were not re-checked.
  Recommendations, one per row (each is a proposal, none is applied):
  S-83 (readers outside the map read a moved name through the facade): the facade does not copy moved names; it resolves them through a module `__getattr__` at each access, so `stage2.X` and `runner.X` always show the home module's current value. Criterion 15 counts that function among the allowed additions. Alternative: change the outside readers too.
  S-84 (`RUNNER_HELD` must stay, but its reader moves): the tuple moves with `_held_prefixes`, and the one place in `scripts/pr_sync.py` that names the file is changed in the same cut, listed as a third allowed change. Alternative: the three calling groups stay in the facade through stage 1.
  S-85 (patch sites that take the name from a loop, and missed sites that stay green): the facade refuses a patch of a moved name (its module class raises on assignment), so every missed site is red; a loop site that becomes red is rewritten to name the home module and listed in the pull request.
  S-86 (the comparison is red for every cut because a new module needs imports): the comparison leaves out the new module's docstring and import statements, and separately requires that each import statement there also stands in the base file or imports a module of the map, and binds no name the moved code defines.
  S-87 (the rename script, the comparison and the caller check have no delivery): all three land in the first decision pull request; the two tools get `OHNE_AUFRUFER` entries with a reason (the ban on new entries covers modules only), and the caller check learns to count a script that another script imports.
  The 7 MINOR and [AMBIGUITY] rows are the orchestrator's (Q-42); intended answers, written into the criteria with his: S-88 both points of Q-44 block until answered; S-89 every definition of the module counts, also through helpers and fixtures; S-90 each module has its own manifest entry; S-91 the map entry carries an `effects` field; S-92 a patch that replaces an import names the module that makes the call under test; S-93 the pull request records the open pull requests and branches at the base commit; S-94 the reader inventory is corrected.
  Repository change: none until he answers; then criteria 1, 8, 11, 12, 13, 14, 15 and the reader inventory change, and a further spec-review round needs his grant.
  Architecture change: possibly how the facade provides moved names (S-83, S-85) and where `RUNNER_HELD` lives (S-84).

Answered on 2026-12-12 after about 12:35 UTC in the window of the watch session claude-mp (the time is the watch session's statement). The night session did not hear the answer itself: the watch session relayed it verbatim. All five recommendations above are accepted as written.

In the context of five MAJOR rows that show the first cut would leave tests dead or could not be made, facing the rule that only he decides them, we decided to accept the five recommendations (maintainer, relayed by the watch session), so that every missed patch site turns red, accepting that the facade gets a forwarding function and refuses a patch of a moved name. — 2026-12-12

## Q-49 · Further spec-review round 7

asked: 2026-12-12
answer: 'authorized — "Alle 5 annehmen, Runde 7 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: six spec-review rounds have run for runner-modules (round 6: job da259b, Opus, 12 rows S-83 to S-94); the spec changes by the answers to Q-48, Q-50 and Q-51. A further round runs only with the maintainer's grant.
  Intention: review the spec once more after the five accepted rows, the point of Q-44 and the orchestrator's answers to the 7 MINOR and [AMBIGUITY] rows are written into the criteria.
  Today: the grant was given in the window of the watch session claude-mp on 2026-12-12 and relayed verbatim; the night session did not hear it itself. MAJOR rows of round 7 go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a spec that changes by the accepted rows of round 6, facing the rule that a further round needs the maintainer's grant, we decided to authorize round 7 (maintainer, relayed by the watch session), to review the changed spec once more, accepting that its `MAJOR` rows wait for him. — 2026-12-12

## Q-50 · What the compatibility test of criterion 1 covers (point (a) of Q-44)

asked: 2026-12-11
answer: '"So annehmen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: point (a) of Q-44, row S-43 (MAJOR): what the compatibility test of criterion 1 covers.
  Intention: an outside reader of a name of the runner cannot lose it unnoticed.
  Today: the spec carried the night session's provisional text and no cut was to start on it.
  Repository change: criterion 1 loses the mark "provisional": the test scans every non-test file under `scripts/` for reads through `stage2.`, `runner.` or `self.runner.` and fails on a name the facade does not resolve; a read that is not a facade read needs a named exemption.
  Architecture change: none.

Answered on 2026-12-12 after about 12:35 UTC in the window of the watch session claude-mp (the time is the watch session's statement). The night session did not hear the answer itself: the watch session relayed it verbatim.

In the context of a compatibility test that could miss a reader, facing a choice between the inventory and a scan of every script, we decided to scan every non-test script (maintainer, relayed by the watch session), so that a forgotten inventory entry cannot hide a reader, accepting a named exemption for each read that is not a facade read. — 2026-12-12

## Q-51 · The two readings and the gap the orchestrator left open in Q-47

asked: 2026-12-12
answer: '"1 und 2 ja, 3 per Test schließen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: Q-47 states two readings inside accepted rows and one gap: (1) the path and Pi constants go with the module of the atomic write and append; (2) both leaf modules are cut before `stage2_recovery`; (3) a module outside the map that reads a moved name through the runner object is not reached by a patch of the name's home module.
  Intention: no reading stays the session's own, and the gap is closed by something that can fail.
  Today: the spec carried readings (1) and (2); (3) was undecided.
  Repository change: (1) and (2) are confirmed; (3) is closed by the forwarding function of Q-48 (S-83) with a test that a patch on a moved name's home module is visible through `runner.<name>`, as `scripts/stage2_runs.py` reads it.
  Architecture change: none beyond Q-48.

Answered on 2026-12-12 after about 12:35 UTC in the window of the watch session claude-mp (the time is the watch session's statement). The night session did not hear the answer itself: the watch session relayed it verbatim.

In the context of two unconfirmed readings and one gap, facing a first cut that depends on them, we decided to confirm both readings and to close the gap with a test (maintainer, relayed by the watch session), so that the forwarding is proven and not assumed, accepting one more test in the first cut. — 2026-12-12

## Q-52 · What the architecture test rejects in a core (point (b) of Q-44)

asked: 2026-12-11
answer: '"So annehmen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: point (b) of Q-44, row S-50 (MAJOR): what the architecture test rejects in a `*_core.py` module.
  Intention: a core has no effects and no mutable state the test can see.
  Today: criterion 3 carries an allow-list of effect-free standard-library modules and other cores, the rejected calls and the rules on module-level objects.
  Repository change: criterion 3 stands as written; only its sentence that point (b) is open goes at the next edit of the spec.
  Architecture change: none.

Answered on 2026-12-12 between 12:48 and 12:52 UTC in the window of the watch session claude-mp (times as the watch session gave them) and relayed by it; the night session did not hear the answer itself.

In the context of a core rule that no cut may start without, facing the written criterion or a different list, we decided to accept criterion 3 as written (maintainer, relayed by the watch session), so that no point of Q-44 blocks a cut, accepting that the test sees only the listed forms of state. — 2026-12-12

## Q-53 · The three MAJOR rows of spec-review round 7

asked: 2026-12-12
answer: '"Alle 3 annehmen, Runde 8 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 7 (job a9a490, Opus, 2026-12-12): 10 rows S-95 to S-104, of which 3 MAJOR, 2 [AMBIGUITY], 5 MINOR. The MAJOR rows of the rounds before were 11 (round 5), 5 (round 6) and 3 now. The spec is not edited until he has answered and granted a further round.
  Intention: every cut must be possible as described, and a session may enqueue a cut only on evidence that sees every change.
  Today: not re-checked by the night session; the claims are the reviewer's with file and line.
  Recommendations, one per row (each is a proposal, none is applied):
  S-95 (tests that search the runner's source for a bare name): the first decision pull request makes those tests accept `name` and `<module>.name` and read every module of the map, before any move, each shown to fail on a planted fault; a cut then needs no further kind of test change. Alternative: a fourth allowed kind of change, listed per cut.
  S-96 (`scripts/pr_sync.py` reads `RUNNER_HELD` from two commits): in the first decision pull request the helper learns to look for the tuple in the facade and in every module of the map, so the cut needs no change to it; a worktree older than that pull request must merge main once. Alternative: the tuple and its reader stay in the facade through stage 1.
  S-97 (the pure-move evidence does not see other production files): a cut may change only the facade, the new module, the module map, the kit manifest, test files in the allowed ways, the new test file and the change's documents; any other file means it is not a pure move and it waits for him.
  The 7 MINOR and [AMBIGUITY] rows are the orchestrator's, settled together (maintainer, 2026-12-12, lever one of bead coding-harness-4fvl): each takes the stricter reading (imports stay whole, `effects` follows its definition, the module-class statement counts as forwarding, the architecture test compares the map with the tree, a selection over the targeted budget takes the full check, criterion 3 stays as he accepted it, document links follow a moved constant).
  Repository change: none until he answers; then criteria 3, 12, 13, 14, 15 and the Terms change, and a further spec-review round needs his grant.
  Architecture change: possibly where `RUNNER_HELD` is read from (S-96).

Answered on 2026-12-12 about 16:45 UTC in the window of the watch session claude-mp (the time is the watch session's statement), in a file the watch session wrote for the night session; the night session did not hear the answer itself.

In the context of three cuts that could not be made or proven as written, facing a proposal per row and its alternative, we decided to take the three proposals (maintainer, relayed by the watch session), so that the first decision pull request prepares the source-reading tests and the held-path reader before any move and a pure move changes a named set of files, accepting a larger first decision pull request. — 2026-12-12

## Q-54 · Further spec-review round 8

asked: 2026-12-12
answer: 'authorized — "Alle 3 annehmen, Runde 8 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: seven spec-review rounds have run for runner-modules (round 7: job a9a490, Opus, 10 rows S-95 to S-104); the spec changes by the answer to Q-53. A further round runs only with the maintainer's grant.
  Intention: review the spec once more after the three accepted rows and the orchestrator's answers to the 7 MINOR and [AMBIGUITY] rows are written into the criteria.
  Today: the grant was given in the window of the watch session claude-mp on 2026-12-12 and handed over in the watch session's file; the night session did not hear it itself. MAJOR rows of round 8 go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a spec that changes by the accepted rows of round 7, facing the rule that a further round needs the maintainer's grant, we decided to authorize round 8 (maintainer, relayed by the watch session), to review the changed spec once more, accepting that its `MAJOR` rows wait for him. — 2026-12-12

## Opus round 7 — the seven small rows as written into the spec (orchestrator, 2026-12-12)

S-98: import statements are carried whole and the facade keeps the base file's imports. S-99: `effects` follows its definition, not the list of three modules. S-100: the statement that installs the facade's module class counts as forwarding. S-101: the architecture test compares the map with the tree. S-102: a selection that does not fit the targeted budget takes the full check. S-103: criterion 3 stays as the maintainer accepted it; the three forms of state it does not see are a limit of the test. S-104: a document link follows a moved constant, and such a slice changes further files, so it is no pure move and waits for the maintainer. One reading of the orchestrator's own under S-97: the generated plans index belongs to the change's documents.

## Q-55 · The rows of spec-review round 8

asked: 2026-12-12
answer: '"Alle annehmen, Runde 9 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 8 (job 4ad448, Opus, 2026-12-12): 6 rows S-105 to S-110, of which 2 MAJOR, 3 [AMBIGUITY], 1 MINOR. MAJOR rows of the rounds before: 11 (round 5), 5 (round 6), 3 (round 7), 2 now. The spec is not edited until he has answered and granted a further round.
  Intention: no behaviour test is skipped by the relaxed check, and a cut is enqueued without him only on evidence that can go red.
  Today: not re-checked by the night session; the claims are the reviewer's with file and line.
  Recommendations (each is a proposal, none is applied):
  S-105 (the relaxed check runs no test outside tests/test_stage2.py that reaches a moved name through the facade): the selection by name covers every test file that imports stage2, not only tests/test_stage2.py. Alternative: such a change takes the full check whenever another test file reads one of the module's names.
  S-106 (nothing shows that the rename script and the comparison script can fail): the first decision pull request proves both on planted faults, for the comparison one per kind of difference criterion 15 names, for the rename script a place it must leave alone.
  S-108 ([AMBIGUITY], how often he is asked about the map): only a boundary change needs his confirmation (a module added, removed or merged); a new, renamed or reassigned definition is named in the pull request.
  The orchestrator's own, settled with the other small rows once he has answered: S-107 a selection of more than half of the tests of tests/test_stage2.py takes the full check; S-109 a string that equals a definition name counts as naming it, a mention inside a longer text does not; S-110 the compatibility test lands with the first decision pull request.
  Repository change: none until he answers; then criteria 4, 8, 12, 13 and 15 change, and a further spec-review round needs his grant.
  Architecture change: none.

Answered on 2026-12-12 about 22:20 UTC in the window of the watch session claude-mp (the time is the watch session's statement) and relayed by it; the night session did not hear the answer itself.

In the context of a relaxed check that could skip tests and evidence scripts that could not fail, facing a proposal per row, we decided to take the three proposals (maintainer, relayed by the watch session), so that the selection covers every test file that loads the runner, both scripts are proven on planted faults and only a boundary change needs his confirmation of the map, accepting a larger first decision pull request. — 2026-12-12

## Q-56 · Further spec-review round 9

asked: 2026-12-12
answer: 'authorized — "Alle annehmen, Runde 9 frei (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: eight spec-review rounds have run for runner-modules (round 8: job 4ad448, Opus, 6 rows S-105 to S-110); the spec changes by the answer to Q-55. A further round runs only with the maintainer's grant.
  Intention: review the spec once more after the three accepted rows and the orchestrator's answers to the 3 small rows are written into the criteria.
  Today: the grant was given in the window of the watch session claude-mp on 2026-12-12 and relayed by it; the night session did not hear it itself. MAJOR rows of round 9 go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a spec that changes by the accepted rows of round 8, facing the rule that a further round needs the maintainer's grant, we decided to authorize round 9 (maintainer, relayed by the watch session), to review the changed spec once more, accepting that its `MAJOR` rows wait for him. — 2026-12-12

## Opus round 9 — settled by the orchestrator (2026-12-12)

No MAJOR row. Five [AMBIGUITY] rows, settled together (lever one of bead coding-harness-4fvl), each in the reading that runs more checks: S-111 to S-115 as the detail lines of the spec say. One consequence the maintainer should know: with S-111, S-113 and S-114 read this way, a change to a low module of the map will often take the full check, so the relaxed rule relaxes less than the word suggests.

## Q-57 · Whether he confirms Q-47

asked: 2026-12-12
answer: '"Ja, alle 12 bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: criteria 1, 3, 5, 12, 15 and 19 of the spec name Q-47 as their basis; Q-47 holds the orchestrator's answers to the small rows of round 5. The gate `research-handoff` admits only maintainer-answered records as a basis and is red (6 findings), so no implementation attempt can be accepted. The night session added the references by hand in round 6 without running that gate.
  Intention: a criterion rests on what the maintainer answered.
  Today: two implementation runs changed no file (job f989e5 and before it d540ed, which failed on the model call); why the models did nothing was not established.
  Recommendation: he confirms Q-47 — he confirmed its three open points in Q-51 — and it is recorded as answered by him; no further spec round is needed. Alternative: change the basis lines and grant round 10.
  Repository change: none until he answers.
  Architecture change: none.

Answered on 2026-12-12 at 23:35 UTC (the watch session's clock reading) in its window and relayed by it; the night session did not hear the answer itself. The watch session states that it put the twelve answers of Q-47 (rows S-69, S-70, S-72 to S-74, S-76 to S-82) before him one by one in short form, that he asked to see them first and then confirmed. The answers of Q-47 were first written by the night session; from this confirmation on they are his. No further spec round.

In the context of criteria that rested on answers only the night session had given, facing his confirmation or a change of the basis lines and a tenth round, we decided to confirm all twelve (maintainer, relayed by the watch session), so that every basis is his answer, accepting that he confirmed them after the spec had been reviewed. — 2026-12-12

## Q-58 · An exception to Q-43 for the bead on the lost model answer

asked: 2026-12-12
answer: '"Ausnahme: jetzt, vor dem ersten Schnitt (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: Q-43 keeps every other lane off `scripts/stage2.py` while the split is open; bead coding-harness-b46l (the runner does not keep the model's answer when an implement attempt leaves no work) needs a change there.
  Intention: the split's own lanes stop losing the answer that says why nothing was built.
  Today: two runner-split attempts changed nothing and their answers are gone.
  Repository change: a small lane for coding-harness-b46l may change `scripts/stage2.py` as long as nothing has been moved; it must not disturb the running implementation job.
  Architecture change: none.

Answered on 2026-12-12 between 23:38 and 23:54 UTC (the watch session's statement) in its window and relayed by it; the night session did not hear the answer itself.

In the context of a lock on the runner file during the split, facing a bug that costs the split itself its evidence, we decided to except bead coding-harness-b46l before the first cut (maintainer, relayed by the watch session), so that the next failed attempt says why, accepting one change to the file the first cut will move definitions out of. — 2026-12-12

Order, set by the orchestrator on 2026-12-13 after a remark of the watch session: pull request 564 (bead coding-harness-b46l) merges first. It adds six top-level definitions to `scripts/stage2.py` — `STOP_CODE`, `StopReported`, `STOP_LABELS`, `STOP_QUOTE_LINES`, `stop_report_start`, `earlier_edits` — and this change then merges `origin/main` and lists them in the module map before its own pull request is ready; the architecture test fails until it does.

## Q-59 · How far the lock of Q-43 reaches: until the first move has merged

asked: 2026-12-13
answer: '"Datum rutscht, Q-43 eng"'
answered_by: maintainer
status: answered
context: |
  Topic: Q-43 keeps the model registry's second slice (bead coding-harness-psfl) parked "until stage 1 has merged"; stage 1 is about 31 cuts, and the kit proof of 2026-12-21 (bead coding-harness-2uk) waits on the registry slice.
  Intention: the lock protects the first cut from collisions without holding the other work for all later cuts.
  Today: the sentence of Q-43 can be read as the first move or as all cuts.
  Recommendation: read it narrowly — stage 1 counts as merged once the first move (`stage2_findings`) of this change has merged — and let the kit proof date slip, a new date being set after that merge.
  Repository change: none in this change; after the first move merges, coding-harness-psfl may be set up on the new structure, then the kit installation (coding-harness-2uk).
  Architecture change: none.

Answered on 2026-12-13 at about 15:15 UTC in the attended session claude-mp (bead note on coding-harness-vg9 and decision 14 of the night start handover); this night session did not hear the answer itself.

In the context of a lock on the runner file during the split, facing a kit proof date that the full reading would hold back for all later cuts, we decided to read "until stage 1 has merged" as until the first move has merged and to let the date of 2026-12-21 slip, so that the registry slice can start after one merge, accepting that later cuts and the registry slice change the file side by side. — 2026-12-13

## Q-60 · Which forms the rename script and the comparison script must handle

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: three final reviews in a row found new gaps in `scripts/split_rename.py` and `scripts/split_compare.py` (3, 2 and 2 rows); nothing said which forms they must handle.
  Intention: one list to repair against and to review against, instead of one more form per review.
  Today: five of the seven rows are repaired; open are `import <module> as <alias>` in the rename script and two definitions in swapped order in the comparison script.
  Recommendation: the list below with its principle (option A). Alternatives: B the list without the principle, C something else.
  Repository change: criteria 14 and 15 name the forms; then one repair.
  Architecture change: none.

The list. The comparison script reports: (1) a changed definition, decorators, default values and docstrings included; (2) a missing, an added or a doubled definition; (3) a changed read where a parameter or a local variable bears the name of the module or of the moved name, nested functions included; (4) a changed order within either file. The rename script: (5) sets the import at module level even when the module is imported only inside a function; (6) does not count `import <module> as <alias>` as the import; (7) reports with file and line a patch site it cannot rewrite. The principle: the scripts must catch what would otherwise pass silently; what the full check turns red for certain is not a finding against the pull request.

Answered on 2026-12-14 at 13:35 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. At 13:10 UTC the maintainer had chosen, the same way, to settle the list first and then repair once. The watch session put the seven points in short form: for point 3 it named the parameter only, not the local variable and the nested functions, and for point 7 it left out the examples. The wording of those details is the night session's.

In the context of two helper scripts whose proof carries the whole split, facing a new gap in every review, we decided to fix the list of forms and the principle first (maintainer, relayed by the watch session), so that one repair and one review have an end, accepting that a form outside the list that fails loudly is found by the full check and not by the scripts. — 2026-12-14

## Q-61 · Further spec-review round 10

asked: 2026-12-14
answer: 'authorized — "A"'
answered_by: maintainer
status: answered
context: |
  Topic: nine spec-review rounds have run for runner-modules; the spec then changed by the answer to Q-60 (criteria 14 and 15). A further round runs only with the maintainer's grant.
  Intention: review the two changed criteria before the two helper scripts are repaired.
  Today: the question read "Gibst du die zehnte Spezifikationsrunde für runner-modules frei?" with A "Ja (empfohlen): Geändert sind nur zwei Kriterien." and B "Nein, ohne neue Runde reparieren. Sonst bleibt die Lane womöglich stehen."; his whole answer was the letter A, read at 14:56 UTC in the window of the watch session and relayed by it; the night session did not hear it itself. MAJOR rows of round 10 go to him.
  Repository change: none; this entry only grants the round, not the re-check after the repair.
  Architecture change: none.

In the context of a spec changed after its last review, facing a repair that would be measured against unreviewed criteria, we decided to grant round 10 (maintainer, relayed by the watch session), so that the list of forms is reviewed before it is built, accepting one more round on a long spec. — 2026-12-14

## Q-62 · The first cut does not work on the map (row S-116)

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 10, row S-116: definitions the map assigns to `stage2_findings` read five names it assigns to later modules, so the moved code would fail with a `NameError`.
  Intention: the first cut works without changing the confirmed order or the boundaries.
  Today: confirmed by the night session's own measurement at `9e2badb81`; 16 of 34 modules of the map lie on an import cycle, the facade left out, 15 after option A.
  Recommendation: A, six definitions change module on the map, and reassigning becomes a duty before every later cut, checked by the architecture test. Alternatives: B, start with another module; C, added by the watch session, free the whole map of cycles first.
  Repository change: `scripts/stage2_module_map.yaml`, criteria 4 and 15, design.md; the test follows with the repair.
  Architecture change: none; no module is added, removed or merged.

To `stage2_findings` go `_QUOTED_SPAN`, `RELEASE_HEADING`, `KEPT_FROM` and `quote_reviewer`; to `stage2_loop_record` go `record_mechanism_history` and `returning_mechanism_notices`. Measured with these six: `stage2_findings` reads nothing outside itself.

Answered on 2026-12-14 at 16:17 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. The watch session told him that four definitions go one way and two the other, without naming the six, and that it had not repeated the measurement.

In the context of a first cut that would break at run time, facing a map whose later modules still read each other in circles, we decided to reassign six definitions now and to close the map for each module before its cut (maintainer, relayed by the watch session), so that the confirmed order stands, accepting that 15 modules keep a cycle on the map until their own cut. — 2026-12-14

The night session answered the small rows of round 10 in the sense of Q-60: S-118, the named duties bind in every case and the exemption covers only forms neither criterion names; S-119, the list is closed, a silent form outside it goes to the maintainer as a bead, and a class body counts as a local binding; S-120, criterion 15 names the doubled definition.

## Q-63 · Unused imports and long lines after the rename (row S-117)

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 10, row S-117: in some later cuts the renamed patch site leaves an import unused or a line too long; the check is then red, and criterion 14 forbids the correction.
  Intention: a green check without a hand edit nobody can repeat.
  Today: the import case was read at one test (`tests/test_stage2_review_lenses.py`, `test_weekly_cleanup_cli_lists_uncollected_rows`), the line case at one line of `tests/test_stage2.py`; the other places the row names were not checked.
  Recommendation: A, a fourth permitted change: two fixed ruff commands on the rewritten test files only, repeatable. Alternative: B, change by hand and list it in the pull request.
  Repository change: criteria 14 and 15.
  Architecture change: none.

Answered on 2026-12-14 at 16:23 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. The watch session had put two questions in one message, this one and the grant of spec-review round 11. His whole message was the one letter; the watch session assigns it to this question, and the night session agrees. It is not recorded as a grant of round 11. He was told that the two commands remove unused imports and format, not their full names.

In the context of a rename script whose output the linter can reject, facing a criterion that forbids the correction, we decided to allow two fixed ruff commands on the rewritten test files (maintainer, relayed by the watch session), so that the result can be repeated from the base commit, accepting a fourth kind of change to existing tests. — 2026-12-14

## Q-64 · Further spec-review round 11

asked: 2026-12-14
answer: 'authorized — "Ja, elfte Spezifikationsrunde freigeben"'
answered_by: maintainer
status: answered
context: |
  Topic: ten spec-review rounds have run for runner-modules (round 10: Opus, 5 rows S-116 to S-120); the spec changed by the answers to Q-62 and Q-63 and by the night session's answers to the small rows. A further round runs only with the maintainer's grant.
  Intention: review the changed criteria 4, 14 and 15 before the repair.
  Today: the question stood alone, "Gibst du die elfte Spezifikationsrunde für runner-modules frei?", with A "Ja (empfohlen): Der Text hat sich durch S-116 und S-117 geändert; ohne neue Runde ist die Prüfung veraltet." and B "Nein: Die Lane bleibt bis nach dem Lauf stehen."; his whole answer is the sentence above, read at 16:24 UTC in the window of the watch session and relayed by it; the night session did not hear it itself. MAJOR rows of round 11 go to him.
  Repository change: none; this entry only grants the round, not the re-check after the repair.
  Architecture change: none.

In the context of a spec changed after round 10, facing a repair that would be measured against unreviewed criteria, we decided to grant round 11 (maintainer, relayed by the watch session), so that the changed criteria are reviewed before they are built, accepting one more round on a long spec. — 2026-12-14

## Q-65 · Sorting the imports after the rename, and the repair without a twelfth round

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: S-121 of spec-review round 11: the rename script places the new import where the lint configuration rejects it, and neither permitted command sorts it.
  Intention: a later cut must not turn red through the permitted commands alone.
  Today: measured on 2026-12-14 at `507ef2d22`, each module of the map on its own: 31 of 34 modules rewrite test files; 7 keep an unsorted import block (I001) after `ruff check --select F401 --fix` and `ruff format`; with `--select F401,I001` all 31 are clean.
  Options: the question in the watch session's window was "Soll das Sortieren der Importe in die erlaubten Ruff-Befehle aufgenommen werden, und mit oder ohne neue Runde?", A "Aufnehmen und gleich reparieren, ohne zwölfte Runde (empfohlen)", B "Aufnehmen, aber erst eine zwölfte Runde". His answer was read at 17:39 UTC and relayed by the watch session; the night session did not hear it itself.
  Repository change: criterion 14 of `spec.md`.
  Architecture change: none.

In the context of a rename that leaves imports unsorted, facing a spec reviewed eleven times, we decided to let the permitted command sort imports too and to repair without a twelfth round (maintainer, relayed by the watch session), so that a cut is not stopped by the order of its imports, accepting that this one sentence of criterion 14 was not reviewed again. It does not grant the re-check after the repair. — 2026-12-14

## Q-66 · Cut order after the six named modules (row S-123)

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: S-123 of spec-review round 11: after `stage2_recovery` the order followed a derived level, but 15 modules lie on a cycle of the map and have no level.
  Intention: one order of the later cuts that can be computed, so that a cut taken out of order is visible.
  Today: the column in `design.md` is a measurement, not a rule, and is not kept in step with the map.
  Recommendation: A, after the six named modules the next cut is the one that needs the fewest reassignments, ties by name. His answer was read at 17:39 UTC in the watch session's window and relayed by it; the night session did not hear it itself.
  Repository change: criterion 8 of `spec.md` (already changed before the repair).
  Architecture change: none.

In the context of later modules that still read each other in circles, facing an order that rested on a level they do not have, we decided to cut next the module that needs the fewest reassignments, ties by name (maintainer, relayed by the watch session), so that the order can be computed from the map, accepting that it can shift when the map changes. It does not grant the re-check after the repair. — 2026-12-14

## Q-67 · Further rounds after the re-check of 21:44 UTC while the maintainer is away

asked: 2026-12-14
answer: '"A, aber mit 3"'
answered_by: maintainer
status: answered
context: |
  Topic: each of the last four re-checks of phase 6 brought two new rows, and every round (repair plus re-check) needed the maintainer's word.
  Intention: small rows are closed overnight, and whatever touches a decision of the maintainer waits for them.
  Today: the one re-check granted at 21:44 UTC is pending; it does not count toward this answer.
  Recommendation: A, up to two further rounds without asking, only if the rows are small and touch no decision of the maintainer. The maintainer took A with three rounds. The answer was read at 21:56 UTC in the watch session's window and relayed by it; the night session did not hear it itself.
  Repository change: none by this answer; the rounds change only what their rows name.
  Architecture change: none.

In the context of re-checks that keep bringing small rows overnight, facing a lane that would stand still until the morning, we decided to allow up to three further rounds of repair plus one re-check (maintainer, relayed by the watch session), so that small rows close without a question, accepting that the sessions judge what is small. The watch session reads the rows against the code before each round, and without its answer no round starts. A row that touches a decision of the maintainer, the module map, a criterion or ADR 0031, or that either session does not call small, stops the whole round. It does not cover enqueueing pull request 555. — 2026-12-14

## Q-68 · Further spec-review round 12

asked: 2026-12-15
answer: 'authorized — "A" (2026-12-15 06:30 UTC) to a closed list of runner forms plus a lock at the source, and "1A" (13:41 UTC) to the wording of criterion 4 shown verbatim'
answered_by: maintainer
status: answered
context: |
  Topic: the re-check under Q-67 round 1 found F-1 (MAJOR): the facade can bind `sys.modules[__name__]` to a name such as `self_module` and pass that, and the architecture test sees neither the argument nor the parameter as the runner. Each re-check had found another route.
  Intention: settle in criterion 4 which forms of passing the runner the architecture test must recognize, as criteria 14 and 15 settle theirs, so that a further route becomes a bead and not a finding.
  Today: at 06:27 UTC the watch session asked "Wo endet die Pflicht des Architekturtests?" with A "Geschlossene Liste plus eine Sperre an der Quelle (empfohlen von der Nacht-Session und von der Wach-Session)", B "Nur diesen Fall beheben und weiter nachprüfen", C "Als bekannte Grenze annehmen, ohne Code"; his answer "A" was read at 06:30 UTC. At about 13:35 UTC the watch session showed him the night session's English sentence for criterion 4 verbatim, with A "ja, so einsetzen" and B "nein, ich will etwas ändern"; his answer "1A" was read at 13:41 UTC. Both relayed by the watch session; the night session did not hear them itself. Reading of the first "A" as the sequence wording change, one spec round, one repair, one re-check: the watch session's.
  Repository change: criterion 4 of `spec.md` (one sentence added to its "Refuted by").
  Architecture change: none.

In the context of re-checks that kept finding new routes for the runner object, facing a duty of the architecture test without an end, we decided to recognize the runner in a closed list of forms and to forbid binding `sys.modules[__name__]` to a name (maintainer, relayed by the watch session), so that a further route becomes a bead and not a finding, accepting that a route outside the list is not caught by this change. It grants spec-review round 12, one repair and one re-check, in that order; it does not cover enqueueing pull request 555. — 2026-12-15
