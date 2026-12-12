---
title: "Decisions — verify-lock-marker-race"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — verify-lock-marker-race

## SKIP · interview

status: skipped
reason: bounded test bug with a measured cause the exploration did not see — on 2026-12-12 the CI job of pull request 557 (run 48963253362, a documents-only change) failed in this test with `ValueError` at `tests/test_verify_lock.py:432`, `int(started.read_text())` reading an empty file, after a wait that only asks whether the file exists (bead notes, 2026-12-12 11:07 UTC; 1 failed, 9318 passed). The probe that writes the marker is shared by the tests of the file, so the fix is in how it publishes; the failure seen on 2026-10-31 recorded no assertion, and whether it had the same cause is not known. The maintainer said on 2026-12-12 to fix it now ("Ja, jetzt reparieren", relayed by the watch session), lifting the 2026-11-07 hold for this fix; no choice is left for an interview. The twenty runs under load that the bead asks for are not made in this change, and the pull request says so.
