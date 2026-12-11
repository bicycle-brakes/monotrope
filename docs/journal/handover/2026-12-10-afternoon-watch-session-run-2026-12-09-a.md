---
title: "Session handover — 2026-12-10 afternoon: watch session of night run 2026-12-09-a, run end"
category: handover
created: 2026-12-10
updated: 2026-12-10
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "2026-12-10"
tags: [handover, night-run, watch-session, merge-gate, review-loop, radar]
target_ref: 306a9b09a
status: pending
session: "claude-code/4b31a42d-9188-4926-a1e9-6a02ef7b1684"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

**Delivery header (measured 2026-12-10 15:01 Europe/Berlin, `origin/main` at `306a9b09a`):**
(1) merged pull requests during night run 2026-12-09-a: three — #533 (flash spec round, 2026-12-09 23:00Z), #534 (a handover, 2026-12-10 10:52Z), #535 (phase-6 mark meaning, 2026-12-10 12:16Z).
(2) green pull requests ready to merge: one — #536 (`review-scoped-recheck`).
(3) cycle time per finished lane: not measured; no reader for it exists yet (bead `coding-harness-zaqf`, runner event log and small report).

Job counts, as diagnosis only: 112 detached jobs between 2026-12-09 17:00Z and 2026-12-10 11:00Z, 23 of them with a non-zero exit (measured 2026-12-10 around 11:00Z).

**Which one rule or check can go?** none found.

This file is the handover of the *watch session* — a second Claude Code session that observed the night session, checked what it was asked to check and passed notices on. The night session writes its own handover; this one does not repeat lane-by-lane state beyond what the watch session measured itself.

## Where we are

Night run 2026-12-09-a ended at 15:00 Europe/Berlin on 2026-12-10. At 15:01 no detached job was running and the night session was still active in its own window. The run merged one feature change early (#533) and then stalled for most of the night at the review and the merge gate, not at implementation: lanes finished implementing and then waited on repeated phase-6 re-checks and on `disagree` marks of the old meaning. Pull request #535 changed what the mark means for future reviews, but a fresh phase-6 review does not re-mark released loop rows, so the old marks still block the gate on five lanes. Four of those lanes now have open pull requests (#536 to #539); only #536 is green.

## Next step

Read the three red CI runs of #537, #538 and #539 (causes below) and decide per pull request whether the lane repairs it; #536 is green and waits only for the maintainer's `python3 scripts/enqueue_pr.py 536 --maintainer` from the main checkout.

## Needed from the maintainer

1. **#536 (`review-scoped-recheck`): enqueue with `--maintainer`?** Recommendation: yes. Its six old `disagree` marks were read on 2026-12-10: three support a rejection, two are harmless, and one (loop row L2-7) is a small real deviation — the audit line of a scoped re-check lists at most ten files, while spec detail S-24 says it gives the file list. A fresh whole-change phase-6 review on `71b951751` reported no finding.
2. **Free review rounds and the settled record.** The follow-up bead `coding-harness-hf4f` (created by the night session from this session's text) asks that every loop reviewer gets a bounded extract of acceptance criteria, `[DETAIL]` lines, non-goals and slice cuts. ADR 0021 confines a free round to the diff. Question: may a free round carry that extract? No recommendation; it is a data-flow decision.
3. **`review-fewer-rounds` (bead `coding-harness-3rtn`).** Four MAJOR rows of the seventh phase-6 verdict (P6-1 to P6-4) are open. The maintainer's stated direction on 2026-12-10 was to leave without an eighth round as a decision pull request and file the four as small follow-up beads, P6-1 and P6-2 before the shadow evaluation. The confirming block was never pasted into the night window as far as this session read. Note: P6-1 (a MINOR row falls back to the maintainability category) also affects shadow operation, not only the evaluation.
4. **`gemini-4-argon` in the OpenCode Go terms.** The documentation page read on 2026-12-10 says 55 days of retention; `model-endpoints.yaml` on main says 0. Correct it or remove the model? Asked in the night window; answer not read.

## Decisions and preferences

Decided by the maintainer on 2026-12-10 after reading Thoughtworks Technology Radar volume 35 (November 2026). **Nothing here goes to P1 before the kit proof of 2026-12-21 (bead `coding-harness-04fj.1`).**

**Two new P2 bead candidates, to be created after the run (not created yet):**

1. `scripts/enqueue_pr.py`: named exceptions instead of `--maintainer` (`Class: bounded`, P2, after bead `coding-harness-4eag`). Replace the blanket flag by a repeatable `--skip <condition>` — only from the six existing conditions plus the two from `4eag`: `change`, `trailer`, `phase-6`, `reviewed-commit`, `post-review`, `decision`, `human-written`, `late-spec` — with a mandatory `--reason "<text>"` that the output records. Add a strictly path-checked `--handover` that is admitted only when the diff holds nothing but `docs/journal/handover/*.md` (otherwise exit 2). The four base checks (`script`, `pr`, `head`, `checks`) can never be skipped.
2. Path-based code zones for review depth (`low` / `standard` / `core`, P2, only after the ten shadow changes of bead `coding-harness-3rtn`). One central declarative list, no model as risk classifier; with several touched files the highest zone wins mechanically. `low`: documentation and text only. `standard`: ordinary scripts and tests outside the core zone. `core`: `scripts/stage2*.py`, `scripts/enqueue_pr.py`, `scripts/agent_policy*.py`, the model registry, `.github/workflows/**`, `decisions/**`, `tools/supervisor/**`. It waits for the shadow phase so the calibration data stays clean. Review depth is already partly tiered by class (`text-only`, `bounded`, `spike`) according to the maintainer; this session did not verify that.

**Three habits, effective now, no code:**

1. Delivery header at the top of every morning handover: merged pull requests, green pull requests ready to merge, cycle time per finished lane. Job counts come below as diagnosis.
2. One mandatory line in every handover: "Which one rule or check can go?" (otherwise `none found`). No fixed line limit on `AGENTS.md`.
3. Targeted second opinion instead of relaying between three windows: routine confirmations go straight into the night window; a second window only for an architecture `/grill-me`, new risk cuts and large stops.

These three belong in `AGENTS.md`, which is `human-written` (`provenance.yaml`). Proposed text for the maintainer to insert under "Communication and session continuity":

> A morning handover opens with a delivery header — merged pull requests, green pull requests ready to merge, cycle time per finished lane — and puts job counts below it as diagnosis. Every handover carries one line answering "Which one rule or check can go?", or `none found`. Routine confirmations are given in the working session's own window; a second session is for an architecture interview, a new risk cut or a large stop.

**Existing beads that already cover a Radar point (no duplicates):** mutation testing — `coding-harness-bvy`; harness evaluation and Promptfoo — `coding-harness-phcy`; cycle time and metrics — `coding-harness-zaqf`; agent sandboxing — `coding-harness-a6ns.9`.

**Deliberately not now, or declined:** `zizmor` (GitHub Actions scanner; look again no earlier than 2026-12-21), Git AI (commit trailers suffice), small decision models (mechanical rules are more reliable), toxic flow analysis and Safe Chain (pinned lock and no foreign install scripts at the Pi pin), and Kubernetes, inference platforms, storage, data contracts, Figma.

**Other decisions of this session's window:**

- The maintainer merged #535 by hand past the merge queue at 2026-12-10 12:16Z: he opened the ruleset "main" (id 24528176) for the admin role, dequeued, merged with `--admin`, and closed the ruleset again. Verified afterwards: `bypass_actors` empty, `current_user_can_bypass: never`; CI on `main` at `306a9b09a` green at 12:45Z.
- `.venv/bin/python` may be used for runner calls; the durable fix is the night session's (bead `coding-harness-nysb`, python3 dependency).
- For the five old lanes the maintainer chose option A in the night window (inferred from the four pull requests that followed; the answer itself was not read): the night session merges `main` and opens pull requests without new reviews, and the maintainer enqueues each with `--maintainer` after reading the marks.
- Beads and Jira: read on 2026-12-10 at Beads 1.3.4 and `v1.4.0-rc.4`. The Jira integration carries title, description, type, priority, labels and status only; dependencies, parent and epic membership, notes and comments are not transferred in either version. No change was decided.

## Open work and blockers

Task status stays in Beads; this section only points.

**Open pull requests (measured 2026-12-10 15:01 Europe/Berlin):**

| PR | Lane | Head | `verify` | Cause of red, as read from the CI log |
| --- | --- | --- | --- | --- |
| #536 | `review-scoped-recheck` | `5e201a611` | green | — |
| #537 | `model-registry-admission` | `caf6074b6` | red | `test_flash_dispatch_rechecks_expired_admission`: the test's local `admission()` takes three arguments, `scripts/stage2.py:2206` passes four — looks like a consequence of merging `main` (not verified) |
| #538 | `identity-window-from-anchor-date` | `0e2dbaf59` | red | `test_a_signal_during_process_creation_leaves_no_child[True-SIGINT]`: "a child survived cancellation during Popen" — a bead for this flaky test is in progress (`coding-harness-oag7`) |
| #539 | `advance-verb` | `4a80aaa3b` | red | `test_recent_commits_carry_a_real_identity_and_trailers`: commit `5a717d08dbfb` carries no assistant trailer |

According to the night session (message of 14:04Z, not re-read here) the three red runs are noted on beads `coding-harness-wq1m` (#537), `coding-harness-vxe6` (#538) and `coding-harness-z40g` (#539), and it opened decision pull request #540 for `review-fewer-rounds` (ADR 0030), not enqueued. `model-registry-routes` has no pull request. Old `disagree` marks per lane (counted 2026-12-10 around 12:47 Europe/Berlin): `identity-window-from-anchor-date` 29, `advance-verb` 18, `model-registry-routes` 9, `review-scoped-recheck` 6, `model-registry-admission` 5. The five marks of `model-registry-admission` were read: three support a rejection, one is a harmless comment, one (L6-3) set the header of ADR 0027 to `accepted` while its body says "proposed until merge" — consistent once the maintainer merges.

**Why loop rows get rejected (measured 2026-12-10 in `findings.md` of eight lanes; cause assigned by keyword in the rejection text, not row by row):** 297 loop rows — 197 fixed, 59 rejected, 38 rejected as duplicate, 3 other. Of the 59 rejections: 32 say the spec, a decision or an ADR already settles the point; 8 that the code was not introduced by the change or belongs to a later slice; 4 that the record or field belongs to the runner; 2 measured false; 1 truncated diff; 12 unassigned. A free round reads only the implementation diff and a paid round a diff cut at 4000 lines (`prompts/04b-review-loop.md`, `REVIEW_DIFF_MAX_LINES` on `306a9b09a`), so reviewers do not see what is settled. Already covered: beads `coding-harness-cseo`, `-apnn`, `-hchx`, `-kcs8`, `-vi3a`. Not covered: the settled record in the reviewer prompt, and rejections counted by cause — the night session created bead `coding-harness-hf4f` for it at 14:04Z (P2, `Class: bounded`), carrying this measurement as the watch session's, not re-measured.

**Lanes this session touched or measured:**

- `pi-pin-1-8-0` (bead `coding-harness-r2cn`): on the maintainer's order this session set the pin in `tools/pi/package.json` from 1.5.0 to 1.8.0, regenerated the lock and ran `tools/pi/install.sh` (uncommitted at the time, handed to the night session). A later implement attempt failed again; the spec was redrafted and passed a third spec review; the last implement job started 12:58Z and its outcome was not read.
- `implement-stop-report` (bead `coding-harness-b46l`): a third phase-6 verdict with one MAJOR row (F6-1) is committed (`20eba0bb8`); the following repair's outcome was not read.
- `runner-call-time-limits` (bead `coding-harness-yv9i.7`): a new draft finished 13:21Z after two maintainer answers.
- `go-terms-renewal` (bead `coding-harness-zl2l`): the watch session read the OpenCode Go documentation on 2026-12-10 because web access is denied to the night session. Six of the thirteen expiring entries are unchanged and renewable, `gemini-4-argon` differs (see above), six are not on the pages. New `valid_until` would be 2027-01-09 under ADR 0022.

**Adjustments proposed after this night (proposals, none implemented):**

1. A fresh phase-6 review should re-mark released loop rows, or the gate should read the mark of the newest verdict only; otherwise every lane with an old `disagree` needs `--maintainer`.
2. The queue ran two `merge_group` runs for one entry and a re-enqueue restarted them; one CI run takes 28 to 47 minutes. Worth a look before the next run.
3. Hand edits of the night session in lane code (for example the test path fix `71b951751`) should be visible in the delivery header.
4. `spec.md` changed after the first `feat` commit in seven of eight lanes (thirteen commits); the park rule N4 (bead `coding-harness-4eag`) should count the lane's own commits only, not merges of `main`.

## Working state and parallel-session boundary

- This handover: branch `docs/handover-2026-12-10-watch-session`, worktree `.claude/worktrees/handover-2026-12-10-watch`, from `origin/main` at `306a9b09a`.
- The main checkout `/Users/mikypiky/coding-harness` stands on a stale local `main` (`028a1700c` of 2026-12-02); always measure against `origin/main`. Its tree is clean; two leftovers of the Pi pin lane were removed there on the maintainer's word.
- The night session (peer `coding-harness-99`, process `night.py` pid 59662) is the only tracker writer. This session wrote nothing to Beads and committed nothing in any lane.
- This session changed two files in the lane worktree `pi-pin-1-8-0` (see above) and nothing else outside its scratchpad.
- No GitHub rule was changed by this session; the ruleset change and its reversal were the maintainer's own commands.

## Validation

- Ran: `python3 -m pytest tests/test_feedback_channel.py -q` in this worktree before the commit (result in the pull request text).
- Read, not run: `scripts/enqueue_pr.py` on `306a9b09a` (conditions and `released_problems`), `prompts/04b-review-loop.md`, the Jira sources of Beads 1.3.4 and `v1.4.0-rc.4`.
- Measured with `gh` on 2026-12-10: pull request states, CI conclusions, the ruleset after the manual merge.
- Not run: `make verify`; no test of any lane except three Pi test files on 2026-12-10 around 12:50 Europe/Berlin (122 passed, 3 failed, 6 errors, before the lane's redraft).
- Not read: the night session's own handover, the answers given in the night window, the Radar entries known by title only.
