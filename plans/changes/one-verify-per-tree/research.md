---
title: "Research — one-verify-per-tree"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-8etv
neighbours: [plans/changes/review-scoped-recheck/spec.md]
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: stage2-research-swarm, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# one verify per tree — Research

## Topic (bead coding-harness-8etv)

> Maintainer interview 2026-12-09, question 8 (the maintainer asked whether make verify can run only after the re-checks, then asked for the orchestrator's recommendation; this bead records that recommendation, not a decision). Proposal: (1) the first phase-6 review keeps the fresh full make verify before the reviewer is called; (2) a re-check runs after the repair's own check, without a full verify before it; one full make verify runs after the last clean re-check on exactly the commit that re-check read, and gates the queue; (3) after the third re-check of a lane the orchestrator stops and puts the open rows before the maintainer (merge, continue, re-slice). Evidence: of 136 phase-6 review jobs with a log between 2026-11-26 and 2026-12-09, 14 stopped on a red full verify before the reviewer call (counted by the text 'RED (block)' in the job log, an approximation; not split into first reviews and re-checks). night-allow-list needed ten re-checks, each with a full verify of about 45 minutes. Changes the rule of ADR 0017 / ADR 0021 and criterion 5 of review-scoped-recheck (bead coding-harness-har2), so it is an ADR change and waits for har2 to merge. Related: coding-harness-s3kf (affected tests only).

> **Scope as widened by the maintainer (bead notes of 2026-12-09, his words: "so wenig make verify wie möglich und nötig"; "Ich möchte keine unnötigen make verify Läufe").** (1) A proof per tree: a green full `make verify` counts for exactly that tree, keyed by tree content (with `decisions/gates.yaml` and `requirements-ci.txt`), whoever ran it — repair's full fallback, an earlier verb, or CI on the pushed commit; review starts no local full run when such a proof exists and names in its call line which proof it took. (2) CI as proof needs the pull request open (draft) before phase 6; the queue already requires only the CI check on the head (`scripts/enqueue_pr.py`, condition `checks`). (3) At most three re-checks, then the maintainer decides. (4) Text fix in `docs/WORKFLOW.md`, "Hand repairs by the orchestrator": the sentence "One full make verify under the lock runs on the final head before phase 6" is the run review makes itself, not an order to the orchestrator; keep the needle `tests/test_stage2.py` holds or move the test with it. Carried over from coding-harness-bxxt.2: 129 of 151 full runs between 2026-11-04 and 2026-11-09 checked a tree with uncommitted changes, so a key by commit misses most runs; median seven full runs per worktree that week. Open: how long a result lives; how many full runs a lane needs today from implement to queue. N3 (maintainer, 2026-12-10): the progress condition for a fourth phase-6 re-check (strictly fewer open findings than the round before and no new fix-r finding from the lane's own repair) becomes a code check here or in a follow-up note. Separate from this change: dropping the CI push run on main after a queue merge (orchestrator's recommendation of 2026-12-10, not decided). Night run 2026-12-10-a, rank 3. Class: feature (amends ADR 0017 and ADR 0021).

<!-- research-swarm/v2 run 18860666e395ea1f42595986002b929f -->

## Research swarm — 2026-12-10

run 18860666e395ea1f42595986002b929f · class feature · baseline HEAD 0af21178b8f8 · input digest a5df2b153852e254

evidence: research-evidence/18860666e395ea1f42595986002b929f.md · sha256 eb0d4fdaef7d59e21b678bb58b940f7b68d50c32cb97d45fa2a36890ee6f6605

public topic: Reusing one full verification result per code tree to avoid needless reruns during review and re-checks.

run 18860666e395ea1f42595986002b929f status: incomplete - required topic slots did not finish with a valid report: topic 5 opencode-go:glm-5.3-flash (invalid-report); no judge starts. · failed slots: topics-5-2 failed · not completed: 2 required slots. · evidence: research-evidence/18860666e395ea1f42595986002b929f.md · sha256 eb0d4fdaef7d59e21b678bb58b940f7b68d50c32cb97d45fa2a36890ee6f6605

<!-- /research-swarm/v2 -->

<!-- research-swarm/v2 run 97612de16336c7b4c006cf2f47e85f6e -->

## Research swarm — 2026-12-10

run 97612de16336c7b4c006cf2f47e85f6e · class feature · baseline HEAD 054115577761 · input digest 132336a9fca2ecd5

evidence: research-evidence/97612de16336c7b4c006cf2f47e85f6e.md · sha256 65a46036225bd03f42ecb60fc558bdb743dcdc59253e3d2f20e31407ece49e70

run 97612de16336c7b4c006cf2f47e85f6e status: incomplete - the map merge failed: merge (failed); no later stage starts. · failed slots: merge failed · not completed: 36 required slots. · evidence: research-evidence/97612de16336c7b4c006cf2f47e85f6e.md · sha256 65a46036225bd03f42ecb60fc558bdb743dcdc59253e3d2f20e31407ece49e70

<!-- /research-swarm/v2 -->
