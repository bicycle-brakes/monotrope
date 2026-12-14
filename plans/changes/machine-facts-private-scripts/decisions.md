---
title: "Decisions — machine-facts-private-scripts"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — machine-facts-private-scripts

## SKIP · interview

status: skipped
reason: A bounded fix of one test. The bead names the fault and the wanted state: only the snapshot's own writes count, so another test worker that writes bytecode into the shared `scripts/` can no longer turn the check red (bead coding-harness-wblp, CI run 49267767103 of 2026-12-14). On 2026-12-14 the maintainer let the night session fill the free lane places with P1 and P2 bugs that leave `scripts/stage2.py` unchanged (answer 'A', relayed by the watch session, 08:53 UTC), and extended the run with all three lanes filled (13:12 UTC, relayed).

## Decided by the agent

[DETAIL] The test runs the snapshot command on a private copy of `scripts/` in its temporary folder and compares the bytecode in that copy before and after the call. Reason: the command must not write bytecode beside its own scripts, and in a copy that no other worker knows every new file is its own.

[DETAIL] `scripts/machine_facts.py` does not change. What the test guards stays the same: a snapshot that writes bytecode beside its scripts still turns the test red, and the test shows this with a planted fault.

[DETAIL] The copy holds what the command needs to run as it does today, that is the whole `scripts/` folder and the pin file `scripts/stage2.py` reads on import; the rule stands in the terms of `spec.md`, and criterion 3 goes red when the copy lacks a file needed on import. It is taken without existing bytecode, so the folder starts clean.

[DETAIL] The cause is named as likely, not proven: the CI log shows foreign bytecode, not who wrote it.
