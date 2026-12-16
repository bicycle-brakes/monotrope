---
title: "Research — lens-evidence-filter"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# lens evidence filter — Research

## Topic (bead coding-harness-5lpq)

> The lens diff is the whole diff against the merge base, raw research records included. Measured 2026-12-13: runner-modules 102369 lines, 96304 of them in plans/changes/runner-modules/research/*.md (28 parts; job d9d481 ran 67 minutes and was stopped, two members had failed on malformed output); research-blocking-items 32699 lines, 29768 of them one record (10 parts; job 94e5c0 failed on the 45 minute round limit). So no architectural or feature change with a swarm record gets through phase 4b. Change lives in scripts/stage2.py (diff assembly for review-loop); that file is locked for other lanes while the runner split is open (runner-modules Q-43).

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1666 files, 8029 commits, 12 rules.

## Runner exploration — 2026-12-13

I could not run the phase's commands from here: this session has only Read, Grep and Glob, and the explorer role runs no command. So `prepare-explore`, the maintainer's report, and `explore --availability-reported` are still open. The facts below come from reading the worktree. Nothing was written to any file.

## Research facts: lens-evidence-filter (bead coding-harness-5lpq)

**Not yet present in `research.md`:** the `neighbours:` header. The file's frontmatter has no `neighbours:` key, so the runner will refuse the swarm until it is added.

### What exists today

- **The unfiltered lens input.** `scripts/stage2.py`, `change_diff(root)` (≈ line 8316), builds the diff against `_merge_base(root)` with untracked files added. Nothing in it removes evidence paths.
- **The focused lens round reads that unfiltered diff.** In the round-assembly code (≈ line 18454), `lenses_run["focused_input"] = change_diff(root)` is set once, then chunked by `review_diff_chunks`. The focused round therefore receives every file in the change diff, research records included.
- **The free round uses a different builder.** `free_diff(root)` (≈ line 3342) passes each file through `_free_candidate` (≈ line 3190), which admits only source and test code under `scripts/`, `tests/` and `tools/`. Plans and docs are excluded there, so research records do not reach the free round through this path. The free round is also bounded per file (`FREE_DIFF_MAX_LINES = 400`) and in total (`FREE_DIFF_MAX_TOTAL = 2000`, ≈ lines 592–593).
- **A filter already exists on the paid path only.** `drop_evidence_files(diff)` (≈ line 8344) removes whole `diff --git` sections whose a/ or b/ path satisfies `research_records.is_evidence_path`. Its docstring cites "criterion 19". `paid_review_diff(root)` (≈ line 8362) applies it and then `bounded_review_diff`. The paid path is line 18471 of the same round-assembly code.
- **What the sidecar pattern matches.** `scripts/research_records.py`: `EVIDENCE_ACTIVE` (≈ line 40) matches `plans/changes/<change>/research-evidence/<32 hex>.md`, not under `archive/`. `EVIDENCE_ARCHIVE` (≈ line 41) matches the same under `plans/changes/archive/<date>-<change>/`. `is_evidence_path` (≈ line 87) is the OR of the two. `EVIDENCE_DIR = "research-evidence"` (≈ line 46).
- **Docs.** `docs/WORKFLOW.md` (≈ lines 1321–1337) describes the sidecar: the run's complete evidence goes into `research-evidence/<run>.md`, and the runner refuses it when it is malformed, duplicated, or outside that directory.
- **Other callers of `change_diff`.** Besides the focused round, `change_diff` feeds a fingerprint at ≈ lines 17120 and 17130 and a digest in `scripts/stage2_availability.py` (≈ line 1410). `scripts/check_interview_minimums.py` (≈ line 40) describes its diff as "the `stage2.change_diff()` states".
- **Free-round caller.** `scripts/stage2.py` ≈ line 3455 calls `free_diff` for the free-round prompt, and ≈ line 19118 calls it once more.
- **Correction (2026-12-14, review-loop row L1-3).** The two facts on `free_diff` hold for runs started before the focused loop. In a focused run the free round is built from `change_diff`, so it did receive the records; `decisions.md` rests on this.

### What the topic says and what I could not confirm

- **The measurements.** The bead text gives two measurements from 2026-12-13: runner-modules 102369 lines, 96304 of them in `plans/changes/runner-modules/research/*.md` (28 parts); research-blocking-items 32699 lines, 29768 in one record (10 parts). I have not verified these numbers.
- **The runner-modules change is not in this worktree.** `Glob plans/changes/runner-modules/**` returns no files. Its "Q-43" (runner split) is therefore not checkable here. The only `Q-43` hits under `plans/` are in archived model-registry decisions.
- **Path mismatch (open).** The raw records the topic names sit under `plans/changes/<change>/research/`. `is_evidence_path` matches only `research-evidence/<32 hex>.md`. So the existing `drop_evidence_files` would not drop a file at the path the topic names. Whether such files are tracked under `plans/` in git was not checked.
- **Store location (open).** `scripts/stage2_research_store.py` (docstring, line 4) puts a research store at `record_dir(change)/research/`. `scripts/stage2.py` ≈ line 7781 says the change's record directory holds a research state store. I did not establish whether `record_dir` lies inside `plans/`.
- **Neighbouring documents not read.** `docs/research/2026-11-08-lens-seat-measurement.md` and `docs/adr/0030-focused-review-with-a-shadow-period.md` mention lenses. I did not open them, so I cannot say whether they constrain the focused input.
- **Criterion 19 spec.** The docstring cites "criterion 19". I did not locate the spec that defines it (no `plans/specs/` file matched), so its wording is not established.
- **Existing change `research.md`.** It is a skeleton. Its frontmatter says `provenance: human-written`, and its body contains only the topic and one line recording a Stage-2 call (`explore · attempt 1 · haiku · claude-haiku-5-5 · leak check clean over 1666 files`). I have not verified that line.

### Which files a change would have to touch (as the topic and code show)

- `scripts/stage2.py`: `change_diff` and/or the focused round's `focused_input` (≈ line 18454), `drop_evidence_files` and its regex source, and possibly the digests at ≈ lines 17120/17130 and `stage2_availability.py` ≈ line 1410, since they read `change_diff`.
- `scripts/research_records.py`: `EVIDENCE_ACTIVE`/`EVIDENCE_ARCHIVE`, if the record path is not covered by them.
- Tests for the focused input and the evidence filter (not located by this read).
- The topic names `scripts/stage2.py` as locked for other lanes while runner-modules Q-43 is open; that lock was not checked.

**Next step for the orchestrator:** add the `neighbours:` header, then run `python3 scripts/stage2.py prepare-explore lens-evidence-filter` and the explore steps from a shell. The unverified points above are the ones the swarm should check.
