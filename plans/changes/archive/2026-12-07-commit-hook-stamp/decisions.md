---
title: "Decisions — commit-hook-stamp"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-23
created: 2026-11-23
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.2
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, commit-hook]
---

# commit-hook-stamp — Decisions

Class: bounded (bead coding-harness-yv9i.2).

## Q-1 · Build this layer now, as its own bounded change

asked: 2026-11-23
answer: 'A — two small bounded P1 beads beside coding-harness-7ftj (maintainer, 2026-11-23, dialog in session c820a13d); this one: the commit hook runs check_frontmatter_current.py --stamp on the staged held documents and re-stages them, for every harness and every human commit.'
answered_by: maintainer
status: answered
context: |
  Topic: preventing the failure of 2026-11-23, when an orchestrator hand edit of plans/changes/isolated-attempts/decisions.md left updated: stale and a draft spent three model attempts on a starting tree no draft may change.
  Intention: the fault should not depend on the orchestrator's care.
  Today: the pre-commit hook in .beads/hooks/ does not check frontmatter; the gate frontmatter-current only reports after the fact.
  Repository change: the pre-commit hook stamps staged held documents; a test with a temporary repository.
  Architecture change: none.

In the context of a stale document date that cost three model attempts, facing a choice between two bounded layers, one note in bead coding-harness-7ftj, or the hook layer alone, we decided on two bounded P1 changes, of which this is one, to achieve a fix that holds for every harness and saves model calls, accepting two small changes instead of one larger feature — 2026-11-23

## Provisional agent decisions on the spec review (2026-11-23, night run 2026-11-23-a)

Decided by the orchestrator by its recommendation, marked provisional; the plan card lists them for the maintainer.

- [DETAIL] **S-1 (provisional agent decision):** 'stampable' means the gate's existing STAMPABLE set (MISSING, UNREADABLE, STALE, FUTURE) — one definition, imported, not copied.
- [DETAIL] **S-2 (provisional agent decision):** a staged held document with no frontmatter or two updated: lines is not stamped; the hook refuses the commit and names the file and the gate's fix.
- [DETAIL] **S-3 (provisional agent decision):** the hook stamps every commit, the runner's checkpoint commits included; the runner already stamps derived fields, so a stamp there is a no-op, and a test shows a checkpoint commit stays unchanged when it is current.
- [DETAIL] **S-4 (provisional agent decision):** the local date is the one check_frontmatter_current.py uses today (date.today() on the host); no second source.
- [DETAIL] **S-5 (provisional agent decision):** when the measurement itself refuses (shallow clone, empty held set), the hook lets the commit through unchanged and prints the reason on stderr; it never blocks a commit for its own inability to measure.
- [DETAIL] **S-6 (provisional agent decision):** a refused commit leaves the index exactly as the user staged it: the hook stamps into a temporary copy and re-stages only when every stamp succeeded.
- [DETAIL] **S-7 (provisional agent decision):** the stamping step lives in a tracked script (scripts/hooks/stamp_staged.py) that the tracked pre-commit entry calls; the bd-generated hook gets one call line through the repository's hook installer, so a regenerated bd hook keeps it (tested).
- [DETAIL] **S-8 (provisional agent decision):** 'future' uses the gate's own FUTURE threshold (later than tomorrow UTC); one definition.
- [DETAIL] **S-9 (provisional agent decision):** the hook script travels into kit copies through scripts/kit/manifest.yaml beside check_frontmatter_current.py; the Definition of Done names the manifest entry.

## Provisional agent decisions on spec review round 2 (2026-11-23, night run 2026-11-23-a)

- [DETAIL] **S-10 (provisional agent decision):** an unreadable `updated:` refuses the commit (criterion 4); the spec drops the second reading.
- [DETAIL] **S-11 (provisional agent decision):** criterion 12 measures the staged blobs (`git show :<path>`) with the gate's own functions, never the working tree.
- [DETAIL] **S-12 (provisional agent decision):** after stamping the index, the hook writes the same stamp to the working copy only when the working copy equals the staged blob before stamping; otherwise it leaves the working copy and prints a one-line notice. Criterion 3 is amended to allow exactly that write.
- [DETAIL] **S-13 (provisional agent decision):** a missing `python3` or PyYAML means the measurement cannot run: criterion 7 governs (commit goes through, reason on standard error).
- [DETAIL] **S-14 (provisional agent decision):** a commit aborted after stamping for another reason keeps the stamped index; the stamp is idempotent and correct; criterion 8 covers stamping failures only.
- [DETAIL] **S-15 (provisional agent decision):** the change does not rely on `bd hooks install` preserving foreign content: the repository's hook installer re-adds the call line, a test runs it after a regenerated bd hook, and the gate reports a hook without the line.

## Q-2 · Provisional decisions S-1..S-15 confirmed, round-3 ambiguities settled by them

asked: 2026-11-30
answer: "Confirmed — the maintainer confirmed the provisional agent decisions S-1..S-15 above on 2026-11-30 in the Claude Code session (\"ja, bestätigt, vierte Runde frei\"). They become spec criteria, not an appendix. The round-3 rows read through them: S-10 and S-16 by S-10 (an unreadable updated: refuses the commit; the hook stamps the gate's STAMPABLE set without UNREADABLE, derived from the imported set, so S-10 refines S-1); S-11 and S-17 by S-11 (the post-stamp check measures the staged blobs of the staged held paths only); S-13 and S-21 by S-13 (a missing python3 or PyYAML lets the commit through, reason on standard error, exit 0); S-15 and S-23 by S-15 (the repository's hook installer re-adds the call line; a test runs it after a simulated regenerated bd hook; the gate reports a hook without the line); S-18 by S-4 (the host's date.today(), the gate's own clock; a host whose zone differs from the committer offset is named as a limit); S-19 by S-3 (the hook acts on staged held documents only, so a stamp-only path the runner restored before its checkpoint commit is not staged and stays untouched); S-20 by S-2 (no frontmatter or two updated: lines refuses the commit and names the file and the gate's fix); S-22 by S-6 and S-12 (working-copy writes happen only after every stamp succeeded, so a refused commit changes no working file); S-24 by S-2 and S-13 (every notice of the hook goes to standard error and names the path)."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 of commit-hook-stamp re-raised the ambiguities the provisional decisions of rounds 1 and 2 had settled.
  Intention: one confirmed reading per question, written into the spec criteria.
  Today: the spec keeps both readings; implement refuses while a review row is an open ambiguity.
  Repository change: plans/changes/commit-hook-stamp/spec.md criteria in the final draft.
  Architecture change: none.

In the context of a spec whose third review re-raised settled questions, facing provisional decisions not yet confirmed by the maintainer, we decided that the maintainer's confirmation of S-1..S-15 settles the round-3 rows as mapped above, to achieve one reading per criterion, accepting that S-10 narrows the stampable set of S-1 by UNREADABLE — 2026-11-30

## Q-3 · Fourth spec-review round

asked: 2026-11-30
answer: "authorized — the maintainer answered on 2026-11-30 in the Claude Code session (\"ja, bestätigt, vierte Runde frei\"): one fourth spec-review round of the final draft that writes Q-2 into the criteria."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left ambiguities that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-30

## Q-4 · Ambiguity S-25 (a moved or copied held document)

asked: 2026-11-30
answer: "Like the gate: the hook reads the staged diff without rename detection (--no-renames), so a moved or copied held document is an addition and gets today's date; a type change counts as a modification. The maintainer chose the orchestrator's recommendation on 2026-11-30 in the Claude Code session."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-25 of commit-hook-stamp.
  Intention: a committed document is never stale to the gate the moment it lands.
  Today: git diff --cached detects renames by default; the gate reads history with --no-renames and dates a moved path by the move commit.
  Repository change: plans/changes/commit-hook-stamp/spec.md criteria 1 and 6 in the final draft; scripts/hooks/stamp_staged.py.
  Architecture change: none.

In the context of a hook that stamps staged held documents, facing moves that Git reports as renames while the gate sees additions, we decided that the hook sees what the gate sees, to achieve a moved document that is current on arrival, accepting a new date on every moved held document — 2026-11-30

## Q-5 · Ambiguity S-29 (which file is the pre-commit hook)

asked: 2026-11-30
answer: "The tracked .beads/hooks/pre-commit, which Git runs through core.hooksPath. The call line is committed; when bd hooks install rewrites the file, the repository's hook installer restores the line; a check in make verify reports the tracked file without it. The maintainer chose the orchestrator's recommendation on 2026-11-30 in the Claude Code session."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-29 of commit-hook-stamp.
  Intention: the call line lives where every checkout and CI can see it.
  Today: .beads/hooks/pre-commit is tracked and runs through core.hooksPath (LANE SETUP in .beads/hooks/post-checkout).
  Repository change: .beads/hooks/pre-commit; the hook installer; a check in make verify.
  Architecture change: none.

In the context of two files that can be called the pre-commit hook, facing a local-only hook that CI cannot inspect, we decided on the tracked file, to achieve a call line that is reviewed and checked, accepting a working-tree diff after a bd regeneration until the installer runs — 2026-11-30

## Q-6 · Ambiguity S-31 (stamping before or after the Beads section)

asked: 2026-11-30
answer: "Stamping first: the hook stamps before bd hooks run pre-commit; a stamp refusal exits before the tracker step, so a refused commit causes no tracker side effect. Criterion 5 reads: the tracker step runs for every commit the stamping step admits. The maintainer chose the orchestrator's recommendation on 2026-11-30 in the Claude Code session."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-31 of commit-hook-stamp.
  Intention: the cheap local check fails fast and the tracker sees only commits that will happen.
  Today: .beads/hooks/pre-commit runs only the Beads section.
  Repository change: .beads/hooks/pre-commit; spec.md criterion 5 in the final draft.
  Architecture change: none.

In the context of a hook with two steps, facing a tracker step that could run for a commit the stamp then refuses, we decided to stamp first, to achieve no tracker side effect on a refused commit, accepting that a stamp refusal also skips the tracker step — 2026-11-30

## Q-7 · Finding S-27 (commit -a, -i and --only use another index)

asked: 2026-11-30
answer: "Stamp, and keep both indexes in step: the hook stamps the index Git is committing (GIT_INDEX_FILE) and then brings the working copy (under the S-12 rule) and the real index (.git/index) to the same stamped blob, so git status stays clean after commit -a, -i and --only. The maintainer chose the orchestrator's recommendation on 2026-11-30 in the Claude Code session."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-27 of commit-hook-stamp.
  Intention: commit -a and path commits work as usual and leave no staged change that undoes the stamp.
  Today: Git runs pre-commit with GIT_INDEX_FILE on a lock file or temporary index in these modes.
  Repository change: scripts/hooks/stamp_staged.py; spec.md criteria 2, 3, 8 and 13 in the final draft.
  Architecture change: none.

In the context of commit modes that use a temporary index, facing a stamp that would be undone in the real index, we decided that the hook stamps the committed index and aligns the real index and the working copy, to achieve a clean status after every commit mode, accepting more hook code and a test per mode — 2026-11-30

## Orchestrator [DETAIL] decisions on spec review round 4 (2026-11-30, night run)

Decided by the orchestrator by its recommendation; the pull request lists them for the maintainer.

- [DETAIL] **S-26:** during a merge commit (MERGE_HEAD present) the hook stamps only held documents whose staged blob differs from both HEAD and MERGE_HEAD, so a merge carries no stamp-only edits to documents the other side changed; an amend is not detected by a pre-commit hook and is named as a limit (the gate reports it).
- [DETAIL] **S-28:** inability to measure lets the commit through with the reason on standard error (S-5, S-13): unreadable or malformed provenance.yaml, no HEAD yet, a checkout without scripts/hooks/stamp_staged.py. A failure after measuring refuses the commit and leaves index and working copy as staged (S-6): failed git hash-object or update-index, an existing index lock.
- [DETAIL] **S-30:** the installer is one tracked entry, scripts/hooks/install_stamp_hook.py, idempotent; the LANE SETUP block of .beads/hooks/post-checkout and tools/bd bootstrap's documented fresh-clone path call it; the criterion-14 check is a test in make verify (blocking) that names the tracked hook without the call line.
- [DETAIL] **S-32:** a kit copy carries scripts/hooks/stamp_staged.py and the installer through scripts/kit/manifest.yaml; .beads/ and tools/ stay bestand, so wiring the hook in a kit instance is that instance's own setup, named in the manifest entry.
- [DETAIL] **S-33:** the hook decides held paths from the staged provenance.yaml (git show :decisions/provenance.yaml), in line with S-11's staged-blob rule; the gate's working-file reading is unchanged.

- [DETAIL] **S-30, amended 2026-12-01 (review-loop L2-1, L2-5):** LANE SETUP installs no Beads hooks, so criterion 9's lane-setup condition never fires: the call line is tracked in `.beads/hooks/pre-commit`, which a new worktree checks out. The installer runs from `tools/bd` after `bootstrap` and `hooks install`; the criterion-14 check is `tests/test_commit_hook_stamp.py::test_tracked_hook_calls_the_stamp` in `make verify`, so no `Makefile` change is due.

## Orchestrator decisions on the last phase-6 re-check (2026-12-01, under the maintainer's night instruction)

The maintainer asked on 2026-11-30 for no question dialogs until the night run ends (2026-12-01 14:00); P6-1 and P6-3 are the third findings of two mechanisms, so the orchestrator took one rule per mechanism. The pull request lists them for the maintainer.

- [DETAIL] **P6-1 (hook check reads shell text):** criterion 14 is proven by behaviour — `test_tracked_hook_calls_the_stamp` commits through the real tracked hook and asserts the stamp; `has_invocation` stays the installer's own byte-for-byte check of its canonical block, no longer the proof.
- [DETAIL] **P6-3 (held symlinks):** a held link whose target is not a staged regular file refuses the commit (fix: replace the link by the file, or stage its target); a staged target is judged by its content as the gate does (R-1).
- [DETAIL] **P6-2 (`commit --only` with a separately staged edit):** the hook writes the real index only where it still holds HEAD's blob or the committed blob; another staged edit is left as staged, with one notice on standard error. Q-7 (both indexes stamped for `-a`, `-i`, `--only`) holds for every real index without such an edit.
