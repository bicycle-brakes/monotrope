---
title: "Findings — runner-caller-profile"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — runner-caller-profile

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6691 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6692 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:5b68bc6a32018e3d01b70859e317ae388b887973e01b83dad01d6c4e37f85d0f

Spec review commit: 50c5fcc6d4394c88f3ef327be0dcfdb20e8aa1ea

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | MAJOR | SPEC | base | spec.md "Protected areas" and Definition of Done bullet 3; tests/test_stage2.py:335, :358, :794–814 | The protected area says tests do not read a real profile, but the only stated proof is the pull request's file list. A file list cannot show what a test reads at run time. Today the test world sets a synthetic `HOME` but leaves the shell's `CLAUDE_CONFIG_DIR` untouched (tests/test_stage2.py:794–814), and the fake `claude` lists the `$CLAUDE_CONFIG_DIR` directory (tests/test_stage2.py:358). Once the variable passes through, every spec-review test that `make verify` runs from a session that sets it lists the real profile, and the maintainer's session sets it. When the runner starts the check itself, its verification child does not get the variable (criterion 6), so the same suite reads or skips the real profile depending on who starts it. The spec does not say whether every test world must set or clear the variable. No check fails when a test reads the real profile. Refuting case: run `make verify` with `CLAUDE_CONFIG_DIR` set to a real profile, and the recorded `config_listing` holds that profile's entries. | Opus | in spec | — |
| S-2 | MINOR | SPEC | base | spec.md criterion 1, "Refuted by"; scripts/stage2.py:12230, :13738, :13742, :14993, :14996 | The criterion claims each subscription Claude work call, but the refutation names only spec-review and the "Stage-1 fallback". The explicit `--stage2-off` routes (Haiku explore at :12230; Sonnet implement and repair at :13742 and :14996) are declared Stage-1 routes, not fallbacks. Reading A: "Stage-1 fallback" means every route without a key, so the explicit routes are refutation cases. Reading B: it means only the automatic Sonnet route after two failed checks (:13738, :14993). Under reading B, a suite meets the stated refutation without ever running an explicit `--stage2-off` call while the caller sets the variable. | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md criteria 1–3, "that exact value"; scripts/stage2.py:7722; scripts/stage2_research_run.py:1068; scripts/stage2_availability.py:621–625 | The spec does not cover a relative or empty `CLAUDE_CONFIG_DIR`. Passing the string unchanged meets criteria 1–3, but each child resolves a relative path against its own working directory. That is the worktree for `run_work_model`, the scratch directory for tool-less swarm seats, and a fresh temporary directory for the probe. The probe and the calls would then use three different profiles, and a work call could create a profile directory inside the worktree. Whoever builds this must choose between passing the string unchanged, resolving it against the runner's directory, or refusing. The spec does not say which. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md "Open decisions" [DETAIL] and criterion 3; scripts/stage2_availability.py:1317–1334 | The spec says the probe and the calls stay on the same account. But the probe runs in `prepare-explore`, and the swarm's Claude seats run in a later `explore` invocation. The receipt that links the two is bound only to change, class and neighbours (`research_binding`, :1331), not to the profile. It stays valid for up to `max_age_seconds`, which can be as long as 3600 seconds. The spec does not say whether an `explore` may use a receipt made under a different `CLAUDE_CONFIG_DIR` or under none. Criterion 3 checks only the probe's own environment. So a probe that measured profile A, followed by Opus seats running on profile B, passes every criterion. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6693 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6694 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:c2d4129fabfc5e752bdf884ad9f12832194d2c30a0b3a60302ec222a7ba85d73

Spec review commit: f0fb4458ec9a66643869c1c735b755bc478fd51e

Opus reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
