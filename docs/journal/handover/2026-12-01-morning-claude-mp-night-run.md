---
title: "Session handover — 2026-12-01 morning: night run of claude-mp, eight lanes moved, one PR open, three lanes wait on an Origin cell"
category: handover
created: 2026-12-01
updated: 2026-12-01
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5, 2026-12-01"
tags: [handover, night-run, lanes, maintainer-decisions]
target_ref: d86c947a
status: pending
session: "claude-code/abf3424a-498b-4fc7-a796-69fb68c0ee1c"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run of the session in tmux `claude-mp` (session `abf3424a`), from 2026-11-30 ~19:00 CET under the goal "work through until 2026-12-01 14:00, use a heartbeat". From ~23:05 CET the maintainer asked for no question dialogs until the goal ends, so the orchestrator settled every later open row by its own recommendation; those decisions are listed below for review.

Merged during the session: #478, #479, #480, #481, #482, #483, #484, #485. Open: **#486** (`hooks-registered`, RB-H4, rule set 9.0.0, decision PR, CI green), waiting for the maintainer's merge.

The Claude usage limit stopped the Sonnet fallback twice (around 00:00 and 04:00 CET); every lane hit by it was rerun from its kept runner records. The machine ran four to seven runner jobs at once; one repair attempt took up to 82 minutes.

## Lanes, state at 2026-12-01 ~06:00 CET

| Lane | Bead | State | Next step |
|---|---|---|---|
| `hooks-registered` | `coding-harness-5ane.24` | PR #486 open, CI green | maintainer merges |
| `bd-trust-check` | `coding-harness-5ane.2` | loop clean after round 3; phase 6 F-1, F-2 fixed by hand; the re-check found a wrapper-less `bd` inside the repository can run repository code, the hand fix (`5a490ca4`) then broke AC 3 and a symlink still passes — **parked for the maintainer**, branch pushed | maintainer decision (item 6), then PR |
| `stage2-off-reason` | `coding-harness-73gi.6` | loop round 3 fixed by hand (`5fe10498`) | **Origin cells** (below), then phase 6 |
| `commit-hook-stamp` | `coding-harness-yv9i.2` | implemented; the hook wiring finished by hand (`00f4bb03`); four loop rows wait for repair | **Origin cells** (below), then repair |
| `stamp-day-source` | `coding-harness-5v6t` | loop round 2, repair rerunning | loop round 3, phase 6 |
| `restore-keeps-runner-entries` | `coding-harness-7awf` | **PR #488 open**: loop clean in round 2, phase 6 F-1 repaired, re-check clean, `make verify` green | maintainer merges |
| `runner-preflight-gates` | `coding-harness-yv9i.3` | loop round 2, repair rerunning | loop round 3, phase 6 |
| `repair-scope-guard` | `coding-harness-t83` | **closed**: done in PR #451 (merged 2026-11-25); the 2026-11-30 confirmation matched what main holds | — |

## Needed from the maintainer

1. **Merge PR #488** (`restore-keeps-runner-entries`, runner code, no decision files) and **PR #486** (`hooks-registered`). It raises the rule set to 9.0.0 (RB-A4 took 8.0.0 in #485) and `DECKEL` to 46; `tests/test_agents.py`'s exact pin to 8.0.0 became "8.0.0 or later".
2. **Three Origin-cell corrections.** The auto-mode classifier refuses them for the orchestrator; the runner refuses phase 6 or repair until they are set. Each command rewrites only the named rows' `Origin` cell in the lane's loop record:

   ```sh
   # stage2-off-reason: L3-1 -> base, L3-2 -> fix-r2
   python3 - ~/.local/state/coding-harness/stage2/stage2-off-reason@336db02d/loop.md <<'PY'
   import re,sys
   p=sys.argv[1]; s=open(p).read().split('\n'); m={'L3-1':'base','L3-2':'fix-r2'}
   for i,l in enumerate(s):
       for k,v in m.items():
           if l.startswith('| '+k+' |'):
               c=re.split(r'(?<!\\)\|',l); c[4]=' '+v+' '; s[i]='|'.join(c)
   open(p,'w').write('\n'.join(s)); print('ok')
   PY
   # commit-hook-stamp: L1-10, L1-11, L1-12 -> base
   python3 - ~/.local/state/coding-harness/stage2/commit-hook-stamp@6696d408/loop.md <<'PY'
   import re,sys
   p=sys.argv[1]; s=open(p).read().split('\n')
   for i,l in enumerate(s):
       if re.match(r'\| L1-(10|11|12) \|',l):
           c=re.split(r'(?<!\\)\|',l); c[4]=' base '; s[i]='|'.join(c)
   open(p,'w').write('\n'.join(s)); print('ok')
   PY
   ```

   A permission rule for this cell would end the hand step for good; it came up in four lanes tonight.
3. **`make venv` in the main checkout.** `scripts/new_change.py` fails there (`No module named 'yaml'`), so the lanes `review-mechanism` (bead `coding-harness-har2.1`) and the `wq1m` explore could not be opened.
4. **After merging `bd-trust-check`**, add this repository's origin to the trust list once, or the status line shows `bd: Vertrauensprüfung nicht verfügbar` on every machine (loop row L2-4; the repair wrote the step into the spec, plan and `tools/claude-code/README.md`).
5. **Review the orchestrator's decisions of the night** (made without a dialog at the maintainer's request):
   - `commit-hook-stamp` round 4: S-26 (merge commits stamp only blobs that differ from both parents; amend named as a limit), S-28 (cannot measure lets through, a failure after measuring refuses), S-30 (installer `scripts/hooks/install_stamp_hook.py`; the check is a test in `make verify`), S-32, S-33 — `decisions.md`, "Orchestrator [DETAIL] decisions on spec review round 4".
   - `runner-preflight-gates` round 4: U-1..U-7 — `decisions.md`, same heading; loop L1-5 rejected (AC 7 covers tracked files only, per R-4), L1-6/L1-7 folded into L1-2 and L1-8 into L1-12 as one mechanism each.
   - `stamp-day-source` loop L2-1 (BLOCKER): a held document the runner created in the same attempt is restamped to the commit day even under a human-decided prefix; documents that existed before keep the Non-goals rule.
   - `bd-trust-check` loop L2-2, L2-3 rejected as limits (absolute `XDG_CONFIG_HOME` per Q-5; `origin` comes from `.git/config`); name them in its PR.

6. **`bd-trust-check`: a wrapper-less repository and repository code** (bead `coding-harness-5ane.2` notes). Second phase-6 finding of one mechanism plus a spec conflict with AC 3, so the maintainer's. Option (a, recommended): revert `5a490ca4` and name a Boundary in the spec — a wrapper-less repository whose `PATH` reaches into it runs that `bd`, as before this change; the change is about the pinned `tools/bd` wrapper. Option (b): amend AC 3 — the wrapper-less `bd` must resolve (real path of the executable) outside the repository, else the status line reports unavailable.

## Decisions recorded tonight (beads)

- `wq1m` (one model registry) goes first; `pi-work-route` (`363r.3`) is folded into it. Answers: Z.ai retired for implement and repair; a model's `valid_until` also blocks its fallback; only the maintainer changes a step's model, by pull request (a GUI later); an entry declares model, fallbacks, effort, route, time limit and attempts; `wq1m` no longer waits for `twvx`.
- `har2` part (c) split off as `har2.1` (bounded, P1): one finding row per mechanism, every place in `Where`, a `Mechanism:` line, repair proof covers every place.
- New beads: `coding-harness-ccjn` (apply the `--stage2-off <REASON>` wording in AGENTS.md after the `stage2-off-reason` merge), `coding-harness-x2r3` (the runner writes absolute home paths into `findings.md`; measured in 15 files).

## Findings per reviewer model (loop records of tonight's nine lanes, all rounds, measured 2026-12-01 ~05:50 CET)

| Model | Rows | Taken or fixed | Rejected |
|---|---|---|---|
| qwen3.8-flash | 31 | 27 | 4 |
| deepseek-v4.1-flash | 25 | 24 | 1 |
| glm-5.3-flash | 21 | 16 | 5 |
| mimo-v2.6-flash | 21 | 9 | 12 |
| qwen3.7-plus | 2 | 2 | 0 |

Rejections count duplicates of another member's row, so a low share is not low quality alone. Phase 6 (Codex) found real faults in every lane it reached (`hooks-registered` P6-1..P6-5, `bd-trust-check` F-1, F-2).

## Learned tonight

- A loop row about a test file only must be triaged `taken — guard test`. Plain `taken` made two repair runs (three attempts each) fail on "red first" or "no fixed line" (`hooks-registered`, `bd-trust-check`).
- A repair cannot fix a row whose remedy is a runner record in `findings.md` (absolute paths, L2-9 of `stage2-off-reason`); such rows are the orchestrator's hand step.
- The runner sandbox cannot write `.beads/hooks/`, `scripts/kit/manifest.yaml` or the tracked hook; an implement that needs them ends with a hand finish (`commit-hook-stamp`).
- Two tests pinned the rule-set version exactly (`hooks-registered` P6-4, `tests/test_agents.py`); a raise check must accept later releases.

## Next step

1. Merge #486; run the two Origin commands; `make venv` in the main checkout.
2. The session (or the next one) carries `bd-trust-check` to its PR, `stage2-off-reason` and `commit-hook-stamp` past their Origin gate, and the three running loops to phase 6.

## Addendum — 2026-12-01 ~08:45 CET

- The maintainer ran the two Origin commands, chose option (a) for `bd-trust-check` and asked the session to merge #486 and #488 (queued).
- **PR #489** `stage2-off-reason`: phase 6 clean, `make verify` green. Carries the proposed AGENTS.md wording (bead `coding-harness-ccjn`).
- **PR #490** `bd-trust-check`: Boundary Q-6 written, hand fix reverted, final re-check clean. **After the merge, add this repository's origin to the trust list once** (`tools/claude-code/README.md`).
- `stamp-day-source`: loop round 3 — L3-1 fixed by hand (`the L2-7 guard plants only its own fault`), L3-2, L3-3 rejected; phase 6 waits for one Origin cell (L3-1 → `fix-r2`).
- `commit-hook-stamp`: repair round 1 done; loop round 2 — L2-1, L2-5 fixed by hand (S-30 amended: lane setup installs no hooks), six rows in repair.
- `runner-preflight-gates`: loop clean after round 3 (three MINOR rows rejected); phase 6 running.
- `review-mechanism` (har2.1): `new_change.py` still fails — `/usr/bin/python3` is 3.9.6 and `venv_guard` cannot re-exec below 3.10 (bead `coding-harness-6elz`); run it with `.venv/bin/python`.

## Addendum — 2026-12-01 ~10:35 CET

- #488 merged. #486 requeued after an unrelated flaky signal test (`test_an_interrupt_on_the_main_thread_kills_the_launched_group`); it is in the merge queue.
- **#490** CI was red on Linux only: `statusline.sh` read the lock age with `stat -f %m` first, which is file-system status on Linux and aborted the script; GNU `stat -c` now comes first (`ff8f6d15`, a latent fault on main too). CI green.
- `runner-preflight-gates`: phase 6 found the unmeasured-gate mechanism twice more; one rule now — an unmeasured gate never becomes prompt work, but a named file outside the writable scope refuses — and archived changes' `decisions.md`/`research.md` stay outside scope. A last re-check waits for one Origin cell (the last F-1 → `base`).
- `stamp-day-source`: waits for its Origin cell (L3-1 → `fix-r2`), then phase 6.
- **`commit-hook-stamp` parked** for the maintainer (bead `coding-harness-yv9i.2` notes): P6-1 and P6-3 are the third findings of two mechanisms, P6-2 is a real index-loss case for `commit --only`; three recommendations in the notes.

## Addendum — 2026-12-01 ~11:20 CET

- **#486 merged** (`hooks-registered`); beads `coding-harness-7awf`, `-5ane.24`, `-5ane.20` closed through `make close-merged ARGS=--write`.
- #489 had a conflict with main (both sides extended `checkpoint`'s signature); resolved keeping both, full `make verify` green, pushed.
- **PR #491** `commit-hook-stamp`: the last phase-6 findings P6-1..P6-3 fixed by hand under one rule per mechanism (criterion 14 proven by a real commit through the tracked hook; a held link to a non-staged target refuses; `commit --only` keeps a separately staged edit), listed in `decisions.md`. **No Codex re-check of that last repair** (Origin `impl`). Full `make verify` green.
- Ready for the merge queue on the maintainer's word: #489, #490, #491. Still waiting on Origin cells: `runner-preflight-gates` (last F-1 → `base`), `stamp-day-source` (L3-1 → `fix-r2`).

## Closing addendum — 2026-12-01 13:45 CET (end of the goal "work through until 14:00")

**Merged during the run:** #478..#486, #488. **Open, CI green, conflict-free, waiting for the maintainer's merge:**

| PR | Lane | Bead | Note |
|---|---|---|---|
| #489 | `stage2-off-reason` | `coding-harness-73gi.6` | phase 6 clean; carries the AGENTS.md wording (bead `coding-harness-ccjn`) |
| #490 | `bd-trust-check` | `coding-harness-5ane.2` | Boundary Q-6; Linux `stat` fix; **after merge add this repository's origin to the trust list** |
| #491 | `commit-hook-stamp` | `coding-harness-yv9i.2` | last hand repair (P6-1..P6-3) **not re-checked by Codex** (Origin `impl`) |

**Waiting on one Origin cell each (the classifier refuses the edit for the orchestrator):**

- `runner-preflight-gates` (bead `coding-harness-yv9i.3`): the last phase-6 F-1 in `plans/changes/runner-preflight-gates/findings.md` → `base`, then the last re-check and PR. Loop clean after round 3; F-1 fixed by hand (`5ce8b671`).
- `stamp-day-source` (bead `coding-harness-5v6t`): loop row L3-1 → `fix-r2`, then phase 6. Loop round 3 handled (`L3-1` fixed by hand, L3-2/L3-3 rejected).

**Not opened:** `review-mechanism` (bead `coding-harness-har2.1`) and the `wq1m` explore — `scripts/new_change.py` needs `.venv/bin/python` here (bead `coding-harness-6elz`).

**Lessons recorded as tracker memories:** `duplicate-row-canonical-form`, `check-the-gate-before-a-reviewer`; `test-file-rows-are-guard-rows` already existed and was missed twice tonight.

## Addendum — 2026-12-01 afternoon (after the goal window; maintainer said "finish it, merge 490, start nothing new")

- **Merged:** #489 (`stage2-off-reason`), #490 (`bd-trust-check`), #491 (`commit-hook-stamp`). Beads closed through `make close-merged ARGS=--write`: `coding-harness-73gi.6` (reason on `--stage2-off`), `coding-harness-5ane.2` (trust check before the repository's `tools/bd`), `coding-harness-yv9i.2` (commit hook stamps held documents).
- **#490 dropped once from the queue:** #486's rule RB-H4 found `tools/claude-code/hooks/tracker-trust.sh` unregistered; it is now a declared helper, tracked 100755 (`5f4d09da`). **Maintainer action still due:** add this repository's origin to the tracker trust list once (`tools/claude-code/README.md`, "Tracker trust").
- **PR #492** `stamp-day-source` (bead `coding-harness-5v6t`): Origin cells set by the maintainer; phase-6 re-checks found P6-1 (spec silent on the L2-1 carve-out), P6-2 (clock guard planted no real fault) and then a new P6-1 (`HARNESS_STAMP_DAY` excused every uncommitted document) — all fixed by hand; the last re-check reported no finding. Merged with main (conflict in `checkpoint`/`_commit_checkpoint` with #489, both sides kept); `make verify` green, 7712 passed.
- **PR #493** `runner-preflight-gates` (bead `coding-harness-yv9i.3`): phase-6 F-1 (a non-executable interpreter or a shell exit 126/127 counted as a fixable gate finding) fixed by hand at the gate executor; the last re-check reported no finding. `make verify` green on the merged tree, 7744 passed.
- **Waiting for the maintainer's merge:** #492, #493, and this handover #487.
- **Not opened, as agreed:** `review-mechanism` (bead `coding-harness-har2.1`) and the `wq1m` explore.
- **Lesson:** a behaviour change in a shared runner function needs the full suite before a review run, not only the files that name it — the F-1 fix broke `tests/test_stage2_fail_fast.py`, found only by the review's own `make verify`.
