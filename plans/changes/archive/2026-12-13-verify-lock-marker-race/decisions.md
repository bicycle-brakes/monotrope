---
title: "Decisions — verify-lock-marker-race"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — verify-lock-marker-race

## SKIP · interview

status: skipped
reason: bounded test bug with a measured cause the exploration did not see — on 2026-12-12 the CI job of pull request 557 (run 48963253362, a documents-only change) failed in this test with `ValueError` at `tests/test_verify_lock.py:432`, `int(started.read_text())` reading an empty file, after a wait that only asks whether the file exists (bead notes, 2026-12-12 11:07 UTC; 1 failed, 9318 passed). The probe that writes the marker is shared by the tests of the file, so the fix is in how it publishes; the failure seen on 2026-10-31 recorded no assertion, and whether it had the same cause is not known. The maintainer said on 2026-12-12 to fix it now ("Ja, jetzt reparieren", relayed by the watch session), lifting the 2026-11-07 hold for this fix; no choice is left for an interview. The twenty runs under load that the bead asks for are not made in this change, and the pull request says so.

## Flash spec round — settled by the orchestrator (2026-12-12)

19 rows, all taken; nothing here was run. The rows name three choices.

- **FS-1 · where the repair is (the ambiguity and minor rows together):** only the shared probe `RECORD_BODY` in `tests/test_verify_lock.py` changes its `PROBE_STARTED` publication: it writes exactly the decimal process ID, nothing else, to a staging file beside the destination whose name is unique to that probe, and moves it onto the destination in one step. Inline bodies that publish a flag stay as they are; no wait or timeout changes anywhere, the test helpers' included; the pull request says that the twenty load runs were not made and that the cause of the 2026-10-31 failure is not established, and the orchestrator checks that text.
- **FS-2 · the test that can fail (F1-5, F2-2, F3-2, F4-3, F5-1, MAJOR):** the change adds a regression test in the same file that runs the real probe body and makes the publication observable between its steps, by code the test itself puts in front of the body, without any switch in production code. It asserts that the destination is absent or complete at every such step and holds the probe's process ID at the end, and it fails against the present direct write.
- **FS-3 · what "retain" means (F2-3, MAJOR):** no existing test function, wait or assertion in the file is edited; criterion 2 is refuted by a diff that does.

## Red run of the regression (orchestrator, 2026-12-12, at commit 2341cbae1)

Measured by a script that imports `tests/test_verify_lock.py` and calls `test_start_marker_is_published_complete` twice, changing no file. With the committed probe it passed. With the old direct write put back into `RECORD_BODY` in memory only, it failed: `the marker was incomplete around open: None then ''`, the empty destination of the failure seen in CI.

## Opus round 1 — settled by the orchestrator (2026-12-12)

Three MINOR rows, all taken; nothing here was run.

- **FS-4 (S-1 to S-3 together):** the orchestrator reads the diff and checks that no existing test function, wait or assertion changed, because the file list cannot show it; the regression fails when it did not observe the step that creates the destination; the twenty load runs and the unexplained failure of 2026-10-31 move to bead coding-harness-0n19, which the pull request names.

