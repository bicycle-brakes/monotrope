---
title: "Research — supersedes-guard"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-ets4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# supersedes guard — Research

## Topic (bead coding-harness-ets4)

> scripts/plans_registry.py check(): (REPO / supersedes).exists() raises TypeError for supersedes: [x], {} or 5, so the whole run ends with a traceback and no verdict. The superseded_by pointer got a type guard in change drift-superseded; supersedes did not (outside its scope). Found by review-loop rows L2-2 and L2-4 of that change on 2026-12-13; not run.

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1655 files, 7963 commits, 12 rules.

## Runner exploration — 2026-12-13

## Research: supersedes-guard (bead coding-harness-ets4)

I read only; I ran no command and edited no file. The runner writes `research.md` from this answer.

**What exists today**

- `plans/changes/supersedes-guard/` holds only `research.md`, a skeleton with the bead topic. No `spec.md`, `decisions.md` or `plan.md` exists yet.
- The topic reads: `scripts/plans_registry.py` `check()` runs `(REPO / supersedes).exists()` and raises `TypeError` for non-string values such as `[x]`, `{}` or `5`. The `superseded_by` pointer got a type guard in change `drift-superseded`; `supersedes` did not.
- In `scripts/plans_registry.py`, `check()`, the `superseded_by` pointer is guarded by `_listed_successor(target, by_name)` (defined at module level, `_listed_successor`). It requires a non-empty `str` that is a key of `by_name`. Non-matching values produce a BLOCK (`superseded_by points to ... which does not exist`), and the mutuality check reads `_frontmatter(by_name[target])` only after that guard.
- In `check()`, the `supersedes` pointer is read as `supersedes = meta.get("supersedes")` and tested with `if supersedes and not (REPO / supersedes).exists():`. There is no `isinstance(..., str)` check. The comment above it says it resolves against the repository root, not `by_name`, and that the one living pointer points into `docs/journal/`.
- `_settled_folder(folder, by_name, bead_statuses)` in `scripts/plans_registry.py` also uses `_listed_successor` for `superseded_by`. It does not read `supersedes`.
- `parse_frontmatter(text)` in `scripts/plans_registry.py` parses with `yaml.safe_load` and returns the result only if it is a `dict`. So `supersedes` can arrive as any YAML type (string, list, dict, number, bool, null).
- The test helper `record(...)` in `tests/test_plans_registry_branches.py` (around line 357) types `supersedes` as `str | None` and writes it with `json.dumps`. I did not check whether any test in that file passes a non-string `supersedes`. Other test files that mention `supersed` were listed by grep but not opened.

**What is unclear**

- The topic says `{}` raises. By reading the code, `{}` is falsy, so `if supersedes and ...` skips the check and nothing raises. Falsy values (`{}`, `[]`, `0`, `false`, `""`) pass silently; only truthy non-string values (`[x]`, `5`, non-empty dict) reach `REPO / supersedes` and raise. I did not run the code, so this is a reading, not a reproduction. Whether `{}` ever raises should be settled by running `check()` on a fixture.
- Whether `supersedes: false` or `supersedes: 0` should be a BLOCK, a silent pass, or a DRIFT is not stated anywhere I read. The `superseded_by` analogue returns BLOCK for a present non-matching value.
- The mutuality check at `check()` (`back != rel`) compares an unvalidated `supersedes` value from the successor's frontmatter with a string. It does not raise, but a non-string there is never reported. I did not check whether this is intended.
- I did not confirm the current state (active or archived) of `drift-superseded`. `git log` shows `91f62d3c6` merging PR #566 and `11e49c80d chore(drift-superseded): ready for merge`.

**Missing headers in `research.md` (for the runner and the maintainer)**

- `research.md` has no `neighbours:` header. The swarm refuses a run without it, and `[]` must be written explicitly if there are none. Candidate: `plans/changes/drift-superseded/spec.md`, which added the `superseded_by` guard this topic extends.
- `research.md` has no `class:` declaration. The explore-only runner refuses a missing or disagreeing class before any model call (ADR 0020).
- The frontmatter still says `provenance: human-written`, and the skeleton note asks that a model-filled file become `ai-drafted-reviewed` with `produced_by:` and `review:`. That is for whoever fills the file, not for this read-only pass.

**Files a change would have to touch (as the topic describes it)**

- `scripts/plans_registry.py`: `check()`, the `supersedes` block around the `REPO / supersedes` line. Likely a type guard analogous to `_listed_successor`.
- `tests/test_plans_registry_branches.py`: the `record(...)` helper already takes `supersedes`; a test would pass non-string values through it.
- Possibly `plans/changes/drift-superseded/` cross-references, only if the change records the closed gap.
