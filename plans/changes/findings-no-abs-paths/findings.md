---
title: "Findings — findings-no-abs-paths"
category: findings
status: draft
implementation_status: none
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-vu2h
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — findings-no-abs-paths

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1379 files, 6444 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6446 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:82c7e1fe2022ccbca5d522462aa630c0597bc55cabffafeac9672618d5642a4f

Spec review commit: fb9ceff294bd41c857403024eb3a8845714ddb49

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, Non-goals ("Terminal-only messages … paths sent to models … are outside this change"); Open decisions [DETAIL] → decisions.md, choke point `protect_diagnostics`; AC1 | "Outside this change" can be read two ways. Reading A: these destinations must keep today's absolute paths. Then neither `protect_diagnostics` nor the return value of `save_answer_evidence` can carry the rewrite. The same protected listing feeds the retry prompt (`scripts/stage2.py:12911`, read by the prompt builders at 11840, 12322, 13235, 13750). The same `evidence` string feeds the stdout and stderr locators (`scripts/stage2.py:13089`, 12632). So only the copy bound for findings is rewritten. Reading B: these destinations only need no work of their own, and the decisions.md choke point may change them as a side effect. The next repair model then gets `<git-dir>/stage2/attempts/…` and `<repo>/…` under "Earlier attempts' diagnostics". That is the line `tests/test_stage2.py:18512` reads from the prompt today. The terminal also names a locator the operator has to resolve by hand. A test that checks the retry prompt or stderr still carries the absolute path passes under A and fails under B. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("its contents remain retrievable … existing protection"); decisions.md, third [DETAIL] | The saved answer body goes through `protect_diagnostics` (`scripts/stage2.py:7453`), which is the point decisions.md extends with the path rule. Reading A: "contents remain" means the evidence still holds the model's answer as it does today, with only secrets redacted. A model answer naming `/Users/<u>/…/worktrees/<n>/src/app.py` is then saved with that path, and the path rule must not reach the evidence file. Reading B: "existing protection" now includes the path rule. The local evidence, which is never committed, is then saved with `<repo>/src/app.py`. That is no longer "what the model actually returned", which is the purpose the `save_answer_evidence` docstring states. AC5's refutations (missing, unprotected, overwritten, aliased) name neither outcome, so a test that plants a root in the answer cannot tell which reading holds. | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md, AC3 ("the resolved git directory, worktree root, XDG state root, or home directory") | [AMBIGUITY] "Resolved" can be read two ways. (a) Symlinks resolved (`realpath`), which is how `--absolute-git-dir` already reports the git directory. (b) The root as the runner determines it: `$HOME`, and `$XDG_STATE_HOME` or its `~/.local/state` default, with symlinks left in. Suppose `HOME` or `XDG_STATE_HOME` points through a symlink. Under (a), a diagnostic that uses the configured spelling survives unchanged. Under (b), a diagnostic that uses the physical spelling survives, for example tool output built from `getcwd`. AC2's locator is built from the unresolved spelling of `record_base()`. Whether both spellings of each root must be replaced decides which planted root refutes AC3. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md, AC3; decisions.md, third [DETAIL] | The builder has to invent the behavior for two cases of the root set. (1) A root cannot be determined when diagnostics are protected, for example `git rev-parse` fails for the git directory. `protect_diagnostics` takes only `text` and `key` today (`scripts/stage2.py:908`). One option is to refuse, as it does for an unreadable denylist, which adds a new stop on every route. The other is to neutralize the remaining roots and let that one path through unchanged. (2) Two roots are the same path: a worktree root equal to `$HOME`, or `XDG_STATE_HOME` set to the worktree root or to `$HOME`. "Preferring the longest matching root" picks no winner, and AC3 names no marker for this case. | Opus | in spec | — |

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6450 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6452 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:047b4237603cc34128695bbe9a0db04a3ac689a9fdf75e9acf97d8343b50e414

Spec review commit: fbb3bc252d7451690626d4ea65f8177bcdaf8fb4

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("runner-authored findings"); Non-goals ("reviewer text carried verbatim by `release-loop`") | The runner also writes reviewer text into findings.md itself, without going through `release-loop`. `spec-review` does this through `write_review_block` → `answer_block` (`scripts/stage2.py:4597`). Phase-6 `review` does it through `answer_block(rows, answer, "Codex")` (5150) and `rejected_review_block` (5130). The non-goal excludes only the `release-loop` copy. Reading A: these blocks count as runner-authored because the runner writes them, so AC3 applies. A phase-6 Where cell `/Users/<u>/…/worktrees/<n>/.github/x.yml` then becomes `<repo>/.github/x.yml`. `_where_token_path` turns only tokens starting with `/` into repository paths (11301-11305), so `repair_hand_rows` → `where_named_paths` no longer sees a held path, and a row that would have been handed to the orchestrator goes to the model instead. Malformed answers that `answer_parts` says are "kept as they came" (1756) would be rewritten as well. Reading B: reviewer words are the reviewer's, not the runner's, so these cells stay verbatim, as the `release-loop` copy does. Test: put `$HOME/x` in a phase-6 or spec-review answer cell. Reading A expects `~/x` in findings.md; reading B expects `$HOME/x` unchanged. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC3 and Open decisions ("at the findings-writing boundary, as recorded in `decisions.md`"); decisions.md, "Single choke point" [DETAIL] (`attempt_block`, findings-bound locator lines, `hand_step_listing`) | The runner writes findings text outside the three sites decisions.md names. The draft verb's failed-call block `Attempt N (route) failed its call: {call_error}` is built and appended through `quote_block` alone (`scripts/stage2.py:13588-13591`), not `attempt_block`. It quotes the model CLI's error verbatim, and research.md, scope boundary (c), places machine-local paths in those error tails. Reading A: AC3 covers every block the runner writes, and the three sites are only examples, so this block is neutralized too. Reading B: the boundary is exactly the three sites listed, so this block keeps its absolute paths. Test: a draft call fails with an error that names `$HOME/.codex/x`. Reading A expects `~/.codex/x` in findings.md, so leaving it refutes AC3. Reading B expects the path unchanged. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, AC3 ("as a path"); AC4 ("longest matching path prefix with a path-separator boundary") | AC4 only says where a match ends. Neither criterion says where a path starts inside free text, so the builder has to invent the start boundary. Take HOME=`/Users/u`. Gate output and CLI error tails put a root directly after a non-space character: `--basetemp=/Users/u/x`, `PYTHONPATH=/a:/Users/u/x`, `file:///Users/u/x`. The home spelling can also sit inside another path, as in `/Volumes/Backup/Users/u/f`. One builder matches the root anywhere and writes `/Volumes/Backup~/f`, which AC4 refutes ("an unrelated longer path being altered"). Another builder requires whitespace or a quote before the root and leaves `=/Users/u/x`, which AC3 refutes ("remaining in findings"). A test that puts `=$HOME/x` or `/mnt$HOME/x` in diagnostics has no stated expected output. | Opus | in spec | — |

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6453 commits, 12 rules.
