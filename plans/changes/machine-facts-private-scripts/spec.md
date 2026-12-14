---
title: "Spec — machine-facts-private-scripts"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wblp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, machine-facts]
class: bounded
appetite: 1
adr_files: []
---

# Spec — machine-facts-private-scripts

The snapshot's read-only test measures its own bytecode writes without interference from other workers (bead coding-harness-wblp). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-14, CI run 49267767103 failed the snapshot's bytecode assertion; the test compares the shared `scripts/` tree, which other parallel test workers can change during its measurement. The author attributed the observed bytecode to another worker, but the writer and the full cause were not verified (`research.md`).

## Acceptance criteria

1. When another worker writes bytecode under the shared `scripts/` tree during the snapshot check, that write alone does not fail the check.
   *Refuted by:* An otherwise successful snapshot check fails after such a shared-tree write.
2. When the snapshot creates bytecode beside its own scripts, the check fails.
   *Refuted by:* A planted bytecode write beside the invoked scripts passes the check.
3. When the snapshot check runs, it retains its checks for the command's output, allowed read-only commands, temporary repository state, and bytecode suppression before importing `run_report`.
   *Refuted by:* A missing check permits a corresponding fault to pass.

## Non-goals

- Change the snapshot command or its read-only contract.
- Identify the writer of the bytecode observed in CI or change parallel test execution.

## Protected areas

`scripts/machine_facts.py` and other production scripts remain unchanged: the fault addressed is in the test's measurement.

## Definition of Done

- `make verify` green.
- Documents moved with the test: this spec and `plan.md`; no ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-wblp` and its last commit carries `Closes-Bead: coding-harness-wblp`.
- Special runs: none.

## Open decisions

[DETAIL] Use a private, initially bytecode-free scripts copy containing the command's relative dependencies: it isolates the measurement while exercising the same command (`decisions.md`).

[DETAIL] Set the phase 4 appetite to one hour, repairs included: this is a bounded test change and the limit is reversible.
