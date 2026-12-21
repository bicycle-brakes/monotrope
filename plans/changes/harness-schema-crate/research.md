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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-21", model: "claude-opus-5-6"}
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
> Rust work starts now, before the LakeSwitch proof (bead coding-harness-04fj.1). He was shown the
> downside: the proof comes later. This replaces the order in which Rust waits for that proof.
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
