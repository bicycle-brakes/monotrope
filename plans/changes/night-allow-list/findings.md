---
title: "Findings — night-allow-list"
category: findings
status: draft
implementation_status: none
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-oswk
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — night-allow-list

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1404 files, 6596 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6597 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:81e37f72a3b4850e79204e71ba5486713856d25f534ed5b1a845fceb4aff8632

Spec review commit: 5cef9e73ac7e7954f2f12f97db86c5895304ee28

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("a running Claude Code session"), AC8, AC9 | Reading A: `/night` works in any session on the machine. The kit installs into `~/.claude` and "works in every repository" (`tools/claude-code/README.md`), and AC3 expects launches outside Git. Reading B: `/night` works only in a coding-harness checkout, because the terminal dispatch AC9 requires is in `scripts/stage2_session.py`, which the installer does not copy. Under A, a session in another repository must still find that dispatch. That needs an installed copy, which AC9 may count as a second implementation, or a recorded checkout path. Under B, the same call opens no window, which refutes AC6 as written. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("a Git worktree"); Non-goals, first bullet; decisions.md, "No new permission" | Reading A: every Git worktree the launcher starts in gets Edit and Write on its root, whatever the repository. Reading B: only worktrees of the recorded repository (`<repo>`, the maintainer's coding-harness checkout) get them. Launching `night.py` in an unrelated clone separates the two. Under A, the unattended session may edit that clone, a permission the recorded list never held and the first non-goal excludes. Under B, the overlay has no Edit or Write rule there, which refutes AC2 as written. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("running the installed night launcher with the supplied start message") | Reading A: the message is the first prompt of an interactive session (`night.py "<message>"`), and the window stays open for further turns. Reading B: the message goes to a headless run (`night.py -p "<message>"`), the only form the README documents, and the process ends after its answer. Both deliver the same message to the launcher in the right directory, so AC6 is green either way, but only A leaves a session that can continue through the night. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("When `/night` is invoked"); research.md, "What is unclear", last bullet | Reading A: only the person can invoke `/night`. Reading B: the model can invoke it too, which Claude Code allows for skills and commands unless `disable-model-invocation` is set. Under B, an agent can start an unattended session with the allow list on its own initiative, possibly from inside a night session, whose list already allows `python3 scripts/*`. The spec fixes neither the form (skill or command file) nor who may invoke it, and no criterion separates the two readings. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC2, AC5 and Definition of Done ("Special runs") | No criterion goes red if Claude Code still denies repository edits, which is the failure the Problem section reports. AC1 to AC3 check only the overlay's text. AC5's refuting case, "an overlapping allow overrides it", depends on Claude Code's own matcher, so the suite's fake `claude` cannot produce it. Only the live probe can show either, but the Definition of Done asks only that its results be recorded. It names no operations to try and no expected outcomes, so a probe in which an Edit is denied or a sourced deny is bypassed still satisfies it. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC9 ("the existing shared terminal dispatch"); Protected areas, second bullet | The dispatch is not shared today. `scripts/stage2_session.py` says it runs only through `stage2.py`, and `scripts/ci_gates.py` declares it "never an entry point of its own". Its one caller, `stage2.py session`, starts only Codex or Pi and requires a change worktree, a handover and a leak check, so it cannot start the night launcher. The implementer must choose between a new `stage2.py` verb, a direct import that breaks the declared rule, and moving the dispatch into a shared module. The spec does not say which is allowed, although the choice touches the boundary it protects. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, AC6 ("the supplied start message") | The spec does not say what `/night` does without a message. Opening a window starts an unattended session with nothing to do, while refusing matches AC6's refutation "no window is dispatched". It also does not cover a message that begins with `-`: `night.py` passes its arguments straight to `claude`, which would read such a message as an option, and `night.py` itself refuses one that begins with `--settings=`. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6598 commits, 12 rules.
