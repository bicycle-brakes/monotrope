---
title: "Research — findings-no-abs-paths"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vu2h
class: bounded
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-01", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# findings no abs paths — Research

## Topic (bead coding-harness-vu2h)

> Class: bounded (proposed 2026-10-31). A runner output fix inside existing behaviour, no ADR.
>
> Found by review row L3-3 of architecture-reconcile (2026-10-31, model hy3): the stage-2 runner's attempt diagnostics in plans/changes/<name>/findings.md carry absolute local paths such as /Users/<user>/coding-harness/.git/worktrees/<name>/stage2/attempts/... and machine-specific logs. The repository is public since 2026-10-20; on origin/main 33 files under plans/ and docs/ contained the home path on 2026-10-31 (git grep, counted then). Neighbour of coding-harness-xul8 (Pi sends local paths to models), which covers model requests, not committed files.
>
> Needed: the runner writes repository-relative or neutral paths (e.g. <git-dir>/stage2/attempts/...) into committed artefacts; a test plants a home path and expects it absent from findings.md; whether the 33 existing files are rewritten is a separate decision (history keeps them anyway).

Stage-2 call, 2026-12-01: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1378 files, 6440 commits, 12 rules.

## Runner exploration — 2026-12-01

Research complete. Here is the prose, ready to append to `plans/changes/findings-no-abs-paths/research.md` after its Stage-2 call line.

---

## What exists today

**The leak, measured (cut-off: this worktree, branch `fix/findings-no-abs-paths` at commit `9ada3f92`, searched 2026-12-01).** 869 occurrences of `/Users/<user>` stand in 110 tracked files. Of these, `plans/` holds 852 occurrences in 97 files (nearly all `findings.md` of archived and active changes), `docs/` holds 17 in 13 files (handover prose and one research note). `scripts/` and `tests/` hold none — searched with the same pattern, not there. The bead text says "33 files under plans/ and docs/ contained the home path on 2026-10-31"; recounted today the same two trees hold 110 files, so the set has grown since the bead was written. Shape census (disjoint patterns, same cut-off): 364 occurrences in 71 files under `/Users/<user>/coding-harness/.git/worktrees/…` (the repair locator form), 471 in 87 files under `/Users/<user>/coding-harness/.claude/worktrees/…` (quoted gate/pytest output), 8 in 6 files under `/Users/<user>/.local/state/…` (the loop-record locator form), 7 in 4 files under `$HOME/.venv`/`.local/share`/`.local/config` (handover and research prose); the ~19 remaining are other absolute shapes such as bare checkout paths.

**Form 1 — the repair answer locator (runner-written, unquoted-cut, the largest single shape).** `save_answer_evidence` saves a rejected answer under the worktree's git dir and returns `str(destination)` — an absolute path like `/Users/<user>/coding-harness/.git/worktrees/<name>/stage2/attempts/<change>/attempt-N-<token>.md` (`scripts/stage2.py`, `save_answer_evidence`, return at the function end; its own docstring at "The directory is git's resolved per-worktree…" states that "the diagnostics name [it] as an absolute path"). Repair passes `retain_answer=True` (the `run_attempts` call in `repair`, `scripts/stage2.py`; `implement` does not pass it — default `False`), and the returned string is embedded in three places: the moved-HEAD listing ("the attempt's protected answer is saved at …", moved-HEAD branch of `run_attempts`), the post-run-check-failed `problems` list (same function, "The locator stands last…" branch) — both of which are written into `findings.md` through `attempt_block` → `quote_block` — and the terminal `CallFailed` message ("ended" string, failed-call branch), which reaches only stderr via `main`'s `except CallFailed` handler, never the committed file. Both findings-bound sites pass the locator line in `quote_block`'s `whole=` argument, so the line-length cut (`QUOTE_LINE_CHARS`, 500) never truncates it: the absolute path always stands in full. Committed examples: `plans/changes/agent-policy-list/findings.md` (four locator lines), `plans/changes/archive/2026-11-06-beads-close-themselves/findings.md` (16).

**Form 2 — the loop-record locator in the orchestrator hand-step block (runner-written, unquoted prose).** `repair`'s `write_hand_listing` calls `hand_step_listing(fresh, today(), str(record_dir(change, root) / "loop.md"))` (`scripts/stage2.py`), and `hand_step_listing` writes "… in the loop record \`<record_path>\`" into `findings.md`. `record_dir` builds on `record_base()` (XDG state home read at call time) and `record_key` (change plus a digest of the resolved root), so the written path is absolute and machine-local. Committed examples: `plans/changes/agent-policy-list/findings.md` ("L2-1 in the loop record \`/Users/…/.local/state/coding-harness/stage2/agent-policy-list@91ab0d17/loop.md\`"), `plans/changes/enqueue-pr/findings.md`, `plans/changes/hooks-registered/findings.md`, `plans/changes/worktree-setup-hook/findings.md` — 6 occurrences in 4 files.

**Form 3 — quoted gate output (machine-specific output the runner passes through).** A failed post-run check's listing embeds the captured `make verify` output: red gate sections via `red_sections` and tails via `TAIL_LINES` (`scripts/stage2.py`, `red_sections`, `_shrink`, and the `verify_attempt` problem assembly). That output carries absolute paths: the pytest-xdist worker header `> [gw4] darwin -- Python 3.12.15 /Users/<user>/coding-harness/.claude/worktrees/<name>/.venv/bin/python3` (committed in `plans/changes/agents-write-allowlist/findings.md`, ten occurrences), DeprecationWarning lines with absolute test-file paths (e.g. `…/tests/test_stage2.py:16865`, `plans/changes/archive/2026-11-06-architecture-reconcile/findings.md`), and the failed-run area path `verify_all.sh` deliberately prints ("the runner prints its absolute path", `scripts/verify_all.sh` header comment, temporary-areas paragraph). Every diagnostics text passes `protect_diagnostics` exactly once ("One safe listing and one safe file list feed both destinations", `run_attempts` docstring, bead coding-harness-8hr note) — but that function redacts secrets from the external denylist only (`scripts/stage2.py`, `protect_diagnostics`/`_protect_diagnostics`; `scripts/leakcheck.py`, `default_denylist`, which lives outside the repository); no path rule exists in the tree, so absolute paths pass unchanged. Relative shapes are already the norm elsewhere in the same blocks: `attempt_files` names files as `git diff-tree --numstat` gives them (repository-relative), `save_attempt` returns the ref form `refs/stage2/attempts/…` ("the attempt is saved at {ref} …"), and `credential_message` joins `changed_paths` (relative).

**Existing neutral-form precedent in the same file.** The supersession accounting lines already write a state-relative form: `ARCHIVE_PATH_FORM = "${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2-superseded"` (`scripts/stage2.py`), used in four message builders there; its comment states the rule this change generalizes: "the accounting line names it in this state-relative form, so no machine's absolute path lands in findings.md." The module docstring uses the same form for the loop record. The unit test for the hand listing passes a neutral path (`"/state/loop.md"`, `tests/test_stage2.py`, `test_repair_hand_step_listing_names_the_file_of_each_row`) while the production caller passes the absolute `str(record_dir(...))` — the seam is visible in the test itself. Four tests pin the `ARCHIVE_PATH_FORM` sentences (`tests/test_stage2.py`, the assertions naming `stage2.ARCHIVE_PATH_FORM`).

**Reader-side normalization that already exists.** `_where_token_path` resolves an absolute path inside the checkout to a root-relative repository path when classifying `Where` cells (`scripts/stage2.py`) — a reader-side courtesy only; nothing normalizes at write time.

**What keeps absolute paths out today: nothing.** The leak check (`scripts/leakcheck.py`) scans prompts and git history before each model call against an external denylist; it never reads committed `findings.md` for home paths. No `scripts/check_*.py` gate scans for home paths (searched for `Path.home`, `expanduser`, `getpwuid` across `scripts/check_*.py`: no matches, i.e. not there). The pytest suite pins behaviors of the locator lines but asserts no path form: the repair tests parse "the attempt's protected answer is saved at " and resolve the remainder as a `Path`, asserting `is_file()` and reading the content back (`tests/test_stage2.py`, `test_repair_conflict_diagnostics_quote_claims_and_answer_location`, `test_repair_contested_claims_survive_the_quote_cut`, `test_repair_retains_each_attempt_answer` — this one also pins the evidence directory as `world.root/.git/stage2/attempts/demo`). No test asserts the absence of absolute paths in findings — not found in the test files searched.

**Other writers of findings.md, for completeness.** The initial header (`findings_header`), the audit lines (`begin_work_call`, `call_line` in `scripts/stage2.py`; `audit_line` in `scripts/stage2_session.py`; the session/dispatch audit line in `scripts/stage2_availability.py`) are all path-free. The released loop record carries reviewer words verbatim ("The reviewer's words are carried exactly as they came", module docstring, "The loop record" paragraph) — so a reviewer-quoted absolute path can land in findings.md through `release-loop` without any runner-written path form. `findings.md` consumers that must keep working: `scripts/findings_reader.py` (the row parser), `scripts/findings_per_model.py`, `scripts/stage2_runs.py` `measure`, `scripts/check_finding_duplicates.py`, `scripts/enqueue_pr.py` (requires the phase-6 heading block at the head), and the in-runner readers (`findings_rows`, `KEPT_FROM`, `RELEASE_LINE`, `RESTART_LINE`, all anchored at line starts, `scripts/stage2.py`). The template `templates/findings.md` contains no absolute path (searched: not there).

**Origin and stakes.** Review row L3-3 of architecture-reconcile found the committed username and deferred the runner fix to this bead (`plans/changes/archive/2026-11-06-architecture-reconcile/findings.md`, row L3-3: "rejected — an accepted limit … the runner fix is bead coding-harness-vu2h"). The repository is public ("The repository is public", `docs/research/2026-11-09-make-verify-long-term.md`, capacity section); the "public since 2026-10-20" date is stated by the bead text quoted in this file's Topic section and is not corroborated by any repository file read here.

## Where it lives

- Locator source: `save_answer_evidence`, `scripts/stage2.py` (absolute `str(destination)` return; `--absolute-git-dir` resolution; alias/symlink guard).
- Locator embeddings: `run_attempts` — moved-HEAD listing ("the attempt's protected answer is saved at {evidence}", CODEX branch), post-run-check-failed `problems` append (retain_answer branch), terminal `ended` message (failed-call branch, stderr only); all `scripts/stage2.py`.
- Loop-record locator: `hand_step_listing` and its `record_path` parameter, `repair`'s `write_hand_listing` call passing `record_dir(change, root) / "loop.md"`, `record_base`/`record_key`/`record_dir`, all `scripts/stage2.py`.
- Gate-output capture: `verify_attempt`, `red_sections`, `_shrink`, `TAIL_LINES`/`RED_SECTION_LINES`, `attempt_block`, `quote_block`, `QUOTE_LINE_CHARS`, `protect_diagnostics`, `protect_files`, `attempt_files` — all `scripts/stage2.py`; gate frame producer `scripts/verify_all.sh` (absolute failed-run-area path by design).
- Neutral precedent: `ARCHIVE_PATH_FORM` and its comment, `save_attempt`'s ref return, module docstring "The loop record" paragraph — `scripts/stage2.py`.
- Reader normalization: `_where_token_path`, `where_named_paths`, `repair_hand_rows` — `scripts/stage2.py`.
- Tests that pin today's forms: `tests/test_stage2.py` — locator-parsing tests (criterion 7 and 6 repair tests), the evidence-directory test, the hand-step listing test, the four `ARCHIVE_PATH_FORM` assertions.
- Consumers to keep green: `scripts/findings_reader.py`, `scripts/findings_per_model.py`, `scripts/stage2_runs.py`, `scripts/check_finding_duplicates.py`, `scripts/enqueue_pr.py`.
- Neighbour measurement: `docs/research/2026-11-16-pi-1-5-0-prompt-paths.md` (bead coding-harness-xul8 — absolute paths in model requests, not committed files).

## What is unclear about it

- **The bead itself: not read.** `.beads/` in this worktree holds no database file; the tracker travels on `refs/dolt/data` (house rule 2), so coding-harness-vu2h's exact wording, class and any maintainer notes are known only through the Topic section quoted above. The same "not read" precedent is recorded in `plans/changes/archive/2026-11-26-loop-record-other-worktree/research.md`.
- **How a neutral locator stays resolvable is undecided.** The repair tests resolve the locator to a real file and read it back (`tests/test_stage2.py`), and the locator's purpose is retrieval after a run (spec of that behavior: "the locator points at no retrievable answer"). A relative or `${...}`-form locator needs a defined resolution rule (against the current worktree's git dir, for instance); no artifact states one. This is a [DETAIL]-shaped question, with the constraint that the existing tests are part of the contract they pin.
- **Where gate-output neutralization belongs is undecided.** `protect_diagnostics` is the declared single choke point for diagnostics ("One safe listing and one safe file list feed both destinations", and its comment names findings.md and the retry prompt as the two destinations); `quote_block` is the findings-only writer with the line cut; the capture points (`red_sections`, `TAIL_LINES` tails) are per-caller. No artifact states which layer owns a path rule, and whether the `whole=`/uncut exception interacts with a rewritten locator line is unstated.
- **Scope boundary, three sides, all unread from any artifact:** (a) terminal stderr messages carry absolute paths too (the `ended` CallFailed, `save_answer_evidence`'s refusal messages naming `{directory}`/`{destination}`) — the bead names committed artefacts, so they read as out of scope, but no artifact says so; (b) reviewer words carried verbatim by `release-loop` can hold absolute paths with no runner writer involved — in or out is unstated; (c) `$TMPDIR`/`/var/folders/…` paths (verify-tmp areas, Codex error tails) are machine-specific without carrying the username — whether "neutral" extends to them is unstated.
- **Whether the ~110 existing files are rewritten is the maintainer's separate decision** (the bead says so; "history keeps them anyway"). Unread: whether `scripts/enqueue_pr.py`'s head-read of findings.md and the archive mover tolerate a history rewrite of committed findings files.
- **The denylist's twelve rules are not readable here** (it lives outside the repository, `scripts/leakcheck.py`), so whether a home-path rule already exists on the request side is not known from the tree.

## Which files a change would have to touch

- `scripts/stage2.py` — `save_answer_evidence` (the return form), the two findings-bound locator embeddings in `run_attempts` and their `whole=` arguments, the hand-step listing's `record_path` production (`write_hand_listing` call or `hand_step_listing`'s default), and, if gate output is covered, the one choke point (`protect_diagnostics` or `quote_block`); the `ARCHIVE_PATH_FORM` constant shows the established spelling.
- `tests/test_stage2.py` — the locator tests that resolve and read back the evidence file, the hand-step listing test, the evidence-directory test, and the new guard test the bead asks for (a planted home path must be absent from findings.md); the `ARCHIVE_PATH_FORM` tests are the pinned precedent for a form assertion.
- No gate file is forced: no `scripts/check_*` or `Makefile` target reads findings.md for paths today (searched: not there), and no `docs/WORKFLOW.md` sentence prescribes a path form for attempt diagnostics — the only doctrine sentence in the tree is the `ARCHIVE_PATH_FORM` comment.

## Neighbours already known (for the `neighbours:` header)

- `plans/specs/implementation-verification/spec.md` — the living spec of the verification/diagnostics contract (criterion references used throughout the runner's findings writes).
- `plans/changes/restore-keeps-runner-entries/spec.md` — active bounded change on the same writes: which runner-authored findings lines survive restores (its criteria enumerate the exact write sites this change would retouch).
- `plans/changes/archive/2026-11-26-loop-record-other-worktree/research.md` — the loop record's location, per-worktree key, and the coding-harness-xul8 (`pi-neutral-paths`) incident that produced the Pi-paths measurement.
- `plans/changes/archive/2026-09-30-stage-2-codex-glm/spec.md` — the loop record's original "outside the worktree and the git directory" contract.
- `docs/research/2026-11-16-pi-1-5-0-prompt-paths.md` — bead coding-harness-xul8, the neighbour the bead names: absolute local paths in model requests, explicitly not committed files.
- `plans/changes/archive/2026-11-06-architecture-reconcile/findings.md` — row L3-3, the finding this change answers.
