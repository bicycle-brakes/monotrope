---
title: "Decisions — advisory-gate-summary"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — advisory-gate-summary

## SKIP · interview

status: skipped
reason: A bounded change of one gate runner's output; the bead coding-harness-rj7b names the fault and the wanted output. On 2026-12-14 at 22:00 UTC the maintainer answered "A" (relayed by the watch session): only part 1 now — an advisory gate prints a count and the first lines, the full list goes to a file — without waiting for coding-harness-1ga5; part 2 (the runner's diagnostics) waits for the runner split (coding-harness-vg9); if part 1 needs scripts/stage2.py, stop and ask.

## Decided by the agent

[DETAIL] Read on 2026-12-15 at origin/main 9d970024a: `scripts/verify_run.py` `run_gate` (lines 733-768) writes every gate's standard output and standard error unchanged (lines 742-743), then the verdict frame `── [<id>] <verdict>`. The change is in that function and nowhere in `scripts/stage2.py`.

[DETAIL] "Advisory gate" means a gate whose enforcement is not `block` (today `report`, as `markdownlint` and `docs-links` in docs/governance/gate-catalog.md). A blocking gate's output stays exactly as today, green or red.

[DETAIL] For an advisory gate on a local run, green or red, the run writes the gate's whole standard output and standard error to one file per gate under the git directory of the checkout, prints the number of output lines, the first 20 lines and the file's path, and then the verdict frame as today. A gate with no output prints nothing extra.

[DETAIL] Under `--ci` the advisory gate's output stays in full, because the CI log is the only record a later reader has there.

[DETAIL] No printed summary line starts with `── [`: the frame lines and `VERIFY GREEN` keep their exact form, because `scripts/stage2.py` reads them.

[DETAIL] Decided without the maintainer, waiting for his word before implement (agreed with the watch session on 2026-12-15 about 01:55 UTC): the answer to spec row F4-7 lets the summary hold also for the runner's in-process verification (`scripts/stage2.py` `_scheduled_verify`, lines 10343-10419), without changing that file. A red post-run check then quotes fewer advisory lines in its diagnostics (`verify_evidence`, lines 10284-10308), which touches the effect of part 2. The alternative is to summarize only the command-line run.

[DETAIL] Superseded by the maintainer on 2026-12-15 at 13:48 UTC, verbatim "B" (relayed by the watch session; the question was whether "the runner's failure diagnostics" in the non-goals means their code, A, or what they show, B): only the command-line run is summarized; the runner's in-process check keeps today's full output. Recorded in spec.md as `[DETAIL] S3-1`, which replaces the F4-7 answer where they differ; the F4-7 line stays because a spec body after its review may only gain `[DETAIL]` lines.

[DETAIL] What blocks does not change: the exit code of the run and of every gate, and which gates run, stay as today.
