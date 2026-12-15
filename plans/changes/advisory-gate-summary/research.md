---
title: "Research — advisory-gate-summary"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-rj7b
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# advisory gate summary — Research

## Topic (bead coding-harness-rj7b)

> Class: bounded (proposed 2026-10-31). Gate output inside existing behaviour, no ADR.
>
> Seen 2026-10-31: every full make verify log (e.g. the l7sc measurements, scratch logs meas-4.log and meas-8.log) carries thousands of 'MD013/line-length' and 'MD060' lines from the advisory markdownlint gate before 'VERIFY GREEN'; the runner's failure diagnostics then quote them as the run's last lines ('Standard error of the whole run, last lines'), which buries the gate that actually failed (seen in go-access-point findings.md, 2026-10-31).
>
> Needed: an advisory gate on a green or red run prints a count and the first few lines, the full list goes to a file; the runner's diagnostics quote the blocking gates first. A test runs the gate list with a noisy advisory gate and checks the summary.

Stage-2 call, 2026-12-15: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1715 files, 8213 commits, 12 rules.

## Runner exploration — 2026-12-15

## Research: advisory-gate-summary (bead coding-harness-rj7b)

I'm the phase-1 explorer, so this is the research text for `plans/changes/advisory-gate-summary/research.md`. I did not run `scripts/stage2.py` or edit any file. The steps in the appended instructions (`prepare-explore`, the receipt, `explore --availability-reported`) belong to the orchestrator. I have not run them.

### What exists today

- **Gate enforcement vocabulary.** `scripts/ci_gates.py` `ENFORCEMENT = ("advisory", "report", "block")`. `_enforcement_tail` adds `continue-on-error: true` for advisory and report steps (CI side only).
- **Local gate runner.** `scripts/verify_run.py` `run_gate` runs one gate and records it. It writes the gate's whole stdout to the destination (`destination.write(done.stdout)`) and its whole stderr to `complaints`. A non-zero exit on an advisory or report gate prints the verdict `VERDICT_NONBLOCK` ("rot, aber nur {enforcement} — er meldet, er blockiert nicht."). Only `block` gets `VERDICT_RED` and sets `failed`.
- **Run ending.** `verify_run.py` `finish()` prints the not-run summary, the verify-duration record and the banner (`BANNER_RED` / `BANNER_GREEN`). `RunResult` carries `executed`, `not_run`, `stop_gate` and `red`.
- **Failure diagnostics.** `scripts/stage2.py` `verify_evidence()` does this:
  1. Calls `red_sections()` on stdout. That function keeps only sections framed `RED (block)` (matched by `GATE_START` / `GATE_END`), within `RED_TOTAL_LINES` and `RED_SECTION_LINES`.
  2. If no red section is found, it returns the last `TAIL_LINES` of the combined output.
  3. If red sections exist, it appends "Standard error of the whole run, last lines:" with the last `STDERR_LINES` of stderr, unframed.
  
  The same tail fallback appears again in the function near `stage2.py:10568` ("Standard error, last lines:").
- **Markdownlint gate.** `docs/governance/gate-catalog.md`, the `markdownlint` row, runs `npx --yes markdownlint-cli2 "**/*.md" …`. Its enforcement column reads `report`, and its note says "Prose hygiene is reported, not blocked". The file wraps MD013 and MD060 in `markdownlint-disable` / `markdownlint-enable` comments.
- **Existing tests.**
  - `tests/test_ci.py`, the test near line 2490–2540: a gate list with `alpha` (block, passes), `beta` (advisory, exits 1), `gamma` (block, exits 1) and `delta` (not run). It asserts the verdict line `── [beta] rot, aber nur advisory`, the seconds lines, the run order and the "not run" line. It also checks the history rows.
  - `tests/test_verify_cheap_first.py`, `test_nonblocking_failures_continue_without_red_verdict` (parametrised over advisory and report): the verdict line, that the run continues and exits green.

### What the code does not do (searched)

- No test found that asserts a count of an advisory gate's output lines, a first-few-lines excerpt, or a file that holds the full advisory output. The advisory tests above assert verdict lines only.
- No code path found that writes an advisory gate's full output to a file. I searched `scripts/` for "advisory" and read the `verify_run.py` lines above; I did not search for a generic "output file" mechanism.
- No code path found that puts the blocking gates first in the runner's failure diagnostics, other than `red_sections()` already keeping only `RED (block)` sections. That part is already true; what is missing is the advisory output leaking through the stderr tail.

### What is unclear

1. **Stderr versus stdout origin.** The bead says the advisory lines reach the failure diagnostics as "the run's last lines". The code path (`verify_evidence` → stderr tail) explains that only if the advisory gate's output lands on stderr. I did not verify that markdownlint-cli2 writes its findings to stderr, nor read the caller that builds the `done.stderr` for the repair path. Open.
2. **Logs.** I did not open the scratch logs the bead cites (`meas-4.log`, `meas-8.log`) nor `go-access-point` `findings.md`. The 2026-10-31 observation is the bead's, not re-checked.
3. **`scripts/verify_all.sh`** exists (Glob), and `stage2.py` says it frames gates on stdout. I did not read it, so how it frames gates was not checked.
4. **`relay` helper** at `verify_run.py` (around lines 528–550) streams a gate's output as it runs. I did not read its function name or whether it is used on the local path.
5. **Class declaration.** The class `bounded` appears only inside the quoted topic in the body ("Class: bounded (proposed 2026-10-31)"). It is not a header line. Whether `explore` will read it as a declaration is open.
6. **`neighbours:` header.** The current `research.md` has no `neighbours:` header. The runner refuses the swarm without one.

### Neighbours already known (candidates, not verified for relevance)

- `plans/changes/archive/2026-11-16-verify-cheap-first/spec.md`: its criterion 6 is the source of the nonblocking test (`test_verify_cheap_first.py`, which cites "Criterion 6"). I confirmed the phrase and the file, but did not read the criterion itself.
- `plans/changes/ci-bead-summary/research.md`: an active change, its research covers the same `enforcement` vocabulary (advisory / report / block) and a CI job summary.
- `plans/changes/archive/2026-11-26-verify-cheap-before-admission/spec.md`: matches "advisory"; not read.
- `plans/specs/implementation-verification/spec.md`: the only living spec under `plans/specs/`; not checked for relevance.

### Files a change would have to touch (by symbol)

- `scripts/verify_run.py` — `run_gate` (the advisory output write) and `finish` (the summary).
- `scripts/stage2.py` — `verify_evidence`, `red_sections` and the tail fallback in the function around line 10568.
- `tests/test_ci.py` — the gate-list test with the noisy advisory gate (near line 2490).
- `tests/test_verify_cheap_first.py` — `test_nonblocking_failures_continue_without_red_verdict`.
- `docs/governance/gate-catalog.md` — the `markdownlint` row, if its output changes.
- Not touched by a summary-only change, as far as read: `scripts/ci_gates.py`, `scripts/verify_duration.py` (it takes `enforcement` and records it, not output).
