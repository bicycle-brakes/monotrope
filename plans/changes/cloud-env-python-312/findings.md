---
title: "Findings — cloud-env-python-312"
category: findings
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-uxx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — cloud-env-python-312

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1464 files, 6935 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1467 files, 6938 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:ed7b60b1beb002abe51aab006a0d379a11f864072a439b90601a55865dc6ae75

Spec review commit: 05b2e909049137415cd95f4c9cbf0611520ec74f

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC4 ("the setup documentation"); Definition of Done, second bullet; tools/cloud-env/setup.sh:13 | "The setup documentation" can mean two things. Reading A: only `tools/cloud-env/README.md`, which is the file the Definition of Done pairs with `setup.sh`. Reading B: the README and also the step comment at `setup.sh:13`, which itself states "lakeswitch-ai requires >=3.11,<3.12". Under A, that comment can stay stale while all four criteria pass, because AC1 checks only the install command and AC4 checks only the README. Under B, the comment must name 3.12 and both measured requirements, and AC4 fails while it does not. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, Problem ("local lakeswitch-ai checkout at `e19df17`"); AC2; AC4 ("the measured requirements of both repositories") | "Measured requirement" of lakeswitch-ai can mean two things. Reading A: the value in the local checkout at `e19df17`, which research.md says was not fetched (2026-11-26). That gives `>=3.12,<3.13` and a 3.12 venv no matter what is upstream. Reading B: the requirement of the lakeswitch-ai revision a cloud session actually clones, which has to be fetched and measured before building. The spec does not say whether `e19df17` is on that branch, that is, whether lakeswitch-ai-6sj merged there, which is the precondition the bead waits for. Under B, if that branch still declares `>=3.11,<3.12`, the 3.12 venv makes `uv pip install -e "$R"` fail on the requires-python check, and the README's stated requirement is wrong. | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md, AC1; Open decisions, first bullet ("Install only Python 3.12") | The decision says to install only 3.12, but AC1 only forbids 3.11. An install line such as `uv python install 3.12 3.13` passes AC1 and its Refuted-by while it breaks the decision. No criterion can go red for an extra version that is not 3.11. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md, AC2 (When clause against Refuted-by); Protected areas | AC2 only applies "when cloud setup creates the lakeswitch-ai virtual environment", and its Refuted-by only names a wrong version. A script whose lakeswitch-ai block no longer has a `uv venv` line therefore passes AC2. Protected areas lists dependency installation but not venv creation, so nothing in the spec rules that state out. | Opus | in spec | — |
| S-5 | MINOR | SPEC | base | spec.md, AC2; Non-goals, third bullet; tools/cloud-env/setup.sh:41; tools/cloud-env/README.md:33 and 46–47 | The spec does not say what happens to a lakeswitch-ai `.venv` that already exists on 3.11 when the script runs again. The README records the script being run again inside a running session and says every step is idempotent. Changing only the version keeps `--allow-existing`. uv's documentation says this flag writes into the existing directory without clearing it and warns that this can go wrong when the old and new venvs use different interpreters. The builder would have to choose on their own between keeping the flag as it is and clearing or recreating a venv whose interpreter does not match. The first leaves the 3.11 environment's files in place; the second changes behaviour the spec does not cover. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1467 files, 6942 commits, 12 rules.
