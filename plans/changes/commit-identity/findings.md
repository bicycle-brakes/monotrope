---
title: "Findings — commit-identity"
category: findings
status: draft
implementation_status: none
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — commit-identity

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6260 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-identity/plan.md` +51 -0
> - `plans/changes/commit-identity/spec.md` +75 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-11-30: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1328 files, 6260 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6262 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:89ed021582f95be2a19db3340988942da1af13f53fe86ddde5880b61274e3239

Spec review commit: 2cc0a47f029f80cd3598a472857be6abd6ee7144

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | BLOCKER | SPEC | base | spec.md, Open decisions; Definition of Done, first bullet; decisions.md, SKIP · interview | The spec still carries an open `[DECISION]`, but the phase-2 gate in docs/WORKFLOW.md:84 is "no open `[DECISION]`". Even the "ok" branch leaves the time window and the measurable identity and attribution rules unnamed ("müssen noch konkret benannt werden, bevor implementiert wird"). The DoD puts `make verify` green only "after … the criteria made measurable". decisions.md says the interview was skipped because "No product or architectural choice is open" and records no answer. So the implementer would have to invent every element that decides which commits CI rejects: the window, the path set, what makes an identity disallowed, what triggers the attribution duty, which trailer keys and values are accepted (`Co-Authored-By:` vs `Assisted-by:`/`Assisted-By:`, whether `Claude-Session:` alone counts, the value form `Claude Opus 5.5 (1M context) <noreply@anthropic.com>`), and whether author, committer or both are checked. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("requires assistant attribution"); RB-P4 ("wo ein Assistent beigetragen hat") | Reading A: under ADR 0008 git metadata cannot tell an assistant from the maintainer, so every in-scope commit must carry `Co-Authored-By:` or `Assisted-by:`. Then the maintainer's own hand-made commits and merge commits on a decision path are rejected. Reading B: only commits recognisable as assistant work must carry it (committer `stage2-runner`, a `Claude-Session:` trailer, the runner's body line "Runner format before …"). Then an assistant commit with no marker passes, and the check only polices commits that already announce themselves. History has the case that splits them: the runner commit 034a2d62 "fix(interview-context): repair taken findings L2-1, L2-2" has no attribution trailer (ledger in plans/changes/ontology-relation-layer/research.md). | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("disallowed identity"); scripts/stage2.py:9962-9964 | The stage-2 runner commits as `stage2-runner <stage2-runner@invalid>`. Reading A: a declared tool identity is "real" because it names its author truthfully, so runner commits pass the identity check. Reading B: the reserved `.invalid` domain, plus an identity other than the maintainer account that ADR 0008 names, is a placeholder and therefore disallowed. Then every runner commit in scope is red, and under the second option (all paths) every runner commit is. Under either reading the runner writes no attribution trailer: no `Co-Authored-By` or `Assisted-by` string exists anywhere in scripts/. The spec does not say whether this change must alter the runner's commit call, and research.md's file list does not include scripts/stage2.py. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, Open decisions, option 1 ("Entscheidungspfade"); provenance.yaml:129-171; research.md, "Decision paths" | Reading A: a decision path is every provenance.yaml prefix whose `allowed` list contains `human-decided`. That includes the broad `docs/governance/` (also human-written and ai-drafted-reviewed) and `docs/decisions/` (also ai-drafted-reviewed), so a commit touching any AI-drafted governance doc is in scope. Reading B: only prefixes where `human-decided` is the sole class are decision paths (`docs/adr/`, regelwerk.md, quality-gates.md, `decisions/answers/`, `decisions/adoption.yaml`, `decisions/gates.yaml`, `.claude/rules/`). research.md mixes the two: it lists `docs/governance/fehler-katalog.md`, which provenance.yaml maps to `[ai-drafted-reviewed]` only. The spec also does not say whether the set is read live from provenance.yaml (so the scope moves with every map edit) or fixed in the test. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC1–AC3 ("a commit in scope"); .github/workflows/ci.yml:7-11 | CI runs on push to main, pull_request and merge_group. Main's history holds merge commits with no assistant trailer whose diff touches whatever the PR touched: 0516dcb2 "Merge pull request #396 …" and 062706f6 "Merge remote-tracking branch 'origin/main' into fix/explore-provenance" (ledger). The spec does not say whether merge commits are in scope, or how a commit "touches" a path. A first-parent diff counts the merge. `git log -- <path>` with default history simplification drops most merges. A combined diff counts almost none. Each choice changes whether AC1 is green on the next push to main. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, Open decisions ("ein festgelegter neuer Zeitraum"); test name "recent" | The window has no bound, and the plausible bounds behave differently. A fixed anchor commit fails or gets skipped wherever the anchor is missing, e.g. a shallow or partial local clone, while CI uses `fetch-depth: 0`. An author date can be set freely, and the committer date changes on rebase. Last-N commits slides, so commits drop out of the check. `origin/main..HEAD` is empty on the push-to-main run, a vacuous pass. On pull_request, HEAD is GitHub's synthetic merge commit. The spec does not say which bound applies, or what the test does (pass, skip or fail) when the bound cannot be resolved. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md, Definition of Done ("make verify green"); scripts/kit/manifest.yaml:309-311; scripts/kit/probe.py:438-445; decisions/gates.yaml:110-118 | tests/test_repo_settings.py has kit role `mechanismus`. So the blocking floor gate `leerprobe` copies it into a fresh repository and runs pytest there with `HARNESS_KIT_PROBE=1`. That repository's only commit is `probe <probe@invalid>` "Leerprobe", with no trailers. The spec is silent on what the new test does there: skip under the probe, pass vacuously because no decision path is copied, or apply the rule and fail on `probe@invalid`. The manifest reason ("the live part runs only in the gate `ruleset` … so it holds in the probe copy") stops being true for a history-reading test unless one of these is chosen, and DoD's `make verify` green depends on the choice. | Opus | in spec | — |
| S-8 | BLOCKER | SPEC | base | spec.md, AC1 | AC1 cannot go red. Its refutation is "fails on compliant history in the agreed scope". No scope is agreed, and "compliant" is defined by the enforcer itself. So a red run can always be read as non-compliant history and a green run as compliance. The input that would refute it, the test red on today's main inside the chosen window, is ruled out by the word "compliant". Rewriting history is a non-goal, yet the spec does not require the scope to be chosen so that today's history passes. Nor does it say what happens when no such scope exists. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, AC2, AC3 | "Disallowed identity" and "accepted trailer" are undefined, so the implementer picks both the rule and the planted fault that tests it. Any fault the checker happens to reject satisfies AC2 and AC3. No criterion requires an out-of-scope violation (outside the window, or off the decision paths under option 1) to pass. An enforcer that over-reaches, checking all paths or the whole history, therefore passes AC2 and AC3. Only AC1 could catch that, and AC1 cannot go red (S-8). | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md, AC2, AC3 ("a planted … passes") | The named test reads real history, so a fault can only be planted in a fixture. The spec does not say whether the planted commit must go through git, i.e. a temp repository read with the real `git log` format and `git interpret-trailers` as in scripts/close_merged_beads.py::raw_trailers, or only through a pure function on invented records (the file's existing style). Under the second, the git-reading path is never exercised: author vs committer field, folded trailers, key case. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md, AC4; Open decisions ("die Regel wird entsprechend angehoben"); tests/test_regelwerk.py:158-187 | Closing the ramp only requires level 3 or higher with an existing enforcer, so both Stufe 3 (CI reports, DRIFT) and Stufe 4 (CI blocks) satisfy AC4. Reading A: Stufe 4, as RB-P4's own wording ("lehnt die CI Verstöße ab") and the RB-M6 and RB-A1 precedents suggest, with a MAJOR rule-set version under §4 SYNC IMPACT. Reading B: Stufe 3, a smaller step. But the enforcer runs in the blocking floor gate `pytest`, so the rule set would then say "reports" while CI actually blocks. | Opus | in spec | — |
| S-12 | MINOR | SPEC | base | spec.md (silent); research.md:23 (bead topic); scripts/ramp_valves.py:171-174 | The bead topic and the ramp_valves comment name `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` as the check that demands the raise. That test does not exist. The spec does not say whether this change recreates it, which touches a file research.md lists as not to touch, or relies on the gate `ramp-valves` alone. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6609 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6610 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:ab0c64d11e11e5057a7c2d40ab25768c31d56bbac75de0a88b6a9217212b0c18

Spec review commit: e73ef8c6c2488d1928bd893e1b8a311bb133dcb9

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-13 | BLOCKER | SPEC | base | spec.md criterion 3, Non-goals; `scripts/stage2.py:14149` | The spec notes that the runner's checkpoint writes no assistant trailer, but no criterion, non-goal or protected area says whether this change adds one. The runner's draft checkpoint may commit a draft's own new ADR under `docs/adr/`, a `human-decided` prefix. Once the check blocks, criterion 3 rejects every such commit, and the non-goals rule out rewriting history. The implementer must decide whether the runner changes, which key it writes and which assistant it names. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md criteria 2 and 4; `provenance.yaml` `roles:` | "Roster identity" is undefined for a commit, which has a name and an email. The roster is one flat list mixing names (including the bare `Michael`) with two noreply addresses. Reading A: either the name or the email matching is enough, so any address under the name `Michael` passes. Reading B: both must be listed, so a commit under a listed name with any other address is blocked. The open decision asks only author versus committer, not this. | Opus | open | — |
| S-15 | [AMBIGUITY] | SPEC | base | spec.md criteria 3 and 5 | "Assistant trailer" admits two readings. Reading A: any trailer with the key `Co-Authored-By` or `Assisted-by` counts, so a runner commit co-authored by a human passes. Reading B: the value must name an assistant, so that commit is rejected, and the check needs a list or pattern of assistants that the spec does not give. | Opus | open | — |
| S-16 | [AMBIGUITY] | SPEC | base | spec.md criteria 3 and 4; Open decisions, option 1 | If author and committer are both checked, a runner commit that a person rebases, amends or cherry-picks has the runner as author and a roster identity as committer. Reading A: either field naming the runner makes it a runner commit, so a missing trailer is rejected. Reading B: only a commit with the runner in both fields is one, so the same commit passes without a trailer. Neither the criteria nor the option text settles it. | Opus | open | — |
| S-17 | MAJOR | SPEC | base | spec.md criterion 9; `scripts/kit/manifest.yaml:315`; `docs/governance/regelwerk.md:160` | The test file has kit role `mechanismus`, so it travels, and RB-P4 applies in three repositories (P L I). A receiving repository has complete history, is not the kit probe and cannot contain this repository's anchor commit. Criterion 9 then makes its blocking test fail from the first run. The spec does not say whether such a repository sets its own anchor, skips or fails. | Opus | in spec | — |
| S-18 | MAJOR | SPEC | base | spec.md criteria 8 and 9; `tests/test_workflow_entry.py:535` | Criteria 8 and 9 need opposite results for a missing anchor, depending on whether the test runs in the kit probe. The probe is a complete one-commit repository, so its history does not mark it as a probe. Its explicit marker, `HARNESS_KIT_PROBE`, may be named only by `scripts/kit/probe.py` and `tests/test_workflow_entry.py`; an existing test fails if another file names it. The spec names no other signal, so the implementer must invent one or loosen that guard. | Opus | in spec | — |
| S-19 | [AMBIGUITY] | SPEC | base | spec.md Terms, criterion 6 | Criterion 6 excludes a commit "before or at the anchor", while Terms includes every commit reachable from HEAD but not from the anchor. They differ for a commit made earlier on a branch still unmerged when the anchor is set. Reading A (by date): it is excluded. Reading B (by reachability): it is in scope and can block the branch once that branch takes in the check. | Opus | open | — |
| S-20 | MAJOR | SPEC | base | spec.md Terms, criterion 2, Non-goals | The window only grows, and the paths and roster are read from the current `provenance.yaml`. Removing a roster identity, or making another prefix `human-decided`, can therefore turn already merged commits into violations. A violation that reaches `main` any other way also stays in the window. Each case keeps the blocking check red on every later run, and rewriting history is a non-goal. The spec names no remedy, such as moving the anchor or a recorded exception, nor who may apply it. | Opus | in spec | — |
| S-21 | MINOR | SPEC | base | spec.md criterion 10; `docs/governance/regelwerk.md:160` | RB-P4's first sentence covers all commits and requires a trailer wherever an assistant took part. The check covers only decision paths and requires a trailer only from the runner. Raising the row to level 4 unchanged would claim blocking enforcement that does not exist. The spec does not say whether the row is reworded, split or left as it stands. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6611 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6613 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:35e2fb9a397779c5bae60e3b437829c4c10c56ced84b6f474207f7f274356a51

Spec review commit: 1033842b99b3286c683e8d63b68d37ccd604f640

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-22 | MAJOR | SPEC | base | spec.md criteria 10 and 11 | Criterion 10 keeps the unchecked part of RB-P4 at its existing level 2, and criterion 11 removes its only valve. `tests/test_regelwerk.py::test_rules_without_an_enforcer_are_at_most_level_two_and_carry_a_dated_ramp` fails any level-2 row without a dated valve. A literal implementation therefore turns `make verify` red. The implementer would have to invent a new valve with a name, an enforcer and a deadline, and the spec names none of them. It also does not say whether the rest gets its own row and rule ID, or stays in the RB-P4 row as RB-A4 does with `Ramp:agent-report-contract`. | Opus | answered — [DETAIL] (decisions.md, round 3) | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md criterion 13 | A failed draft attempt leaves its tree for the next attempt (`scripts/stage2.py:14103`), and the third attempt switches from Codex to GLM (`scripts/stage2.py:14009`). One checkpoint can therefore hold text from two models. Reading A: the trailer names only the model of the accepted attempt, so Codex text is attributed to GLM alone. Reading B: the commit carries one trailer for each model whose edits it contains. The refutation "misidentifies that trailer" fits either reading. | Opus | answered — maintainer, decisions.md#Q-1 | — |
| S-24 | [AMBIGUITY] | SPEC | base | spec.md criteria 8 and 14; Terms | "Absent from the history" and "cannot be resolved" have two readings when the anchor commit exists in the repository but is not an ancestor of HEAD, as on an older branch. Reading A: the anchor is not in HEAD's history, so the check skips. The branch's violations then pass local `make verify` and turn red only once `main` is merged in. Reading B: only a missing commit object skips, so those commits are checked at once. Answering S-19 by reachability does not settle this, because the skip in criterion 8 would still exempt the branch. | Opus | answered — maintainer, decisions.md#Q-2 | — |
| S-25 | [AMBIGUITY] | SPEC | base | spec.md criteria 15 and 16; Terms | The spec does not say where the anchor is stored. Reading A: it is a constant in `tests/test_repo_settings.py`, as `decisions.md` suggests. The kit ships that file to run unchanged elsewhere (`scripts/kit/manifest.yaml`, role `mechanismus`), so a receiving repository must edit a shipped file. Moving the anchor then touches no decision path. Reading B: it is in a per-repository record such as `decisions/adoption.yaml`, which does not travel and is `human-decided`. Moving the anchor is then a change to a decision path. | Opus | answered — maintainer, decisions.md#Q-3 | — |
| S-26 | MAJOR | SPEC | base | spec.md criterion 14 | The spec does not say how the separate check recognises "this repository", or which file holds it. Running in CI cannot be the signal, because the kit probe (gate `leerprobe`) runs inside this repository's `verify` job, where the anchor is absent. If the check sits in `tests/test_repo_settings.py`, it travels with the kit. It would then fail in a receiving repository without an anchor, where criterion 8 demands a skip. | Opus | answered — [DETAIL] (decisions.md, round 3) | — |
| S-27 | MAJOR | SPEC | base | spec.md criterion 16 | This criterion cannot go red. Its refuting case is a future anchor move whose pull request body omits the excluded commits. The change builds nothing that detects an anchor move or reads a pull request body, and no such move happens within the change. As written, it is a statement of intent. | Opus | answered — [DETAIL] (decisions.md, round 3) | — |
| S-28 | MINOR | SPEC | base | spec.md criterion 1; Terms | The spec does not say what the check does when no commit is in scope. That happens right after an anchor move and in a receiving repository that has just set its anchor. RB-G7 says an empty set is not a result. An implementer who follows it makes those repositories red, and one who does not ships a check that passes without examining any commit. | Opus | answered — [DETAIL] (decisions.md, round 3) | — |
| S-29 | MINOR | SPEC | base | spec.md Terms, "touch a path" | The spec does not say whether moving a file out of a decision path counts as touching it. With git's default rename detection, `git log --name-only` lists only the new path. A commit with an unrelated identity that moves an ADR from `docs/adr/` to `docs/archive/` would then be out of scope and pass. | Opus | answered — [DETAIL] (decisions.md, round 3) | — |

Stage-2 call, 2026-12-05: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6688 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/adoption.py` +61 -0
> - `scripts/ramp_valves.py` +8 -2
> - `scripts/stage2.py` +15 -1
> - `tests/test_repo_settings.py` +871 -0
> - `tests/test_stage2_attempts.py` +109 -0
> - `tests/test_this_repository_adoption.py` +24 -4
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_repo_settings.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..s.......sF....s....                                                    [100%]
> =================================== FAILURES ===================================
> ____________________ test_missing_anchor_skips_with_reason _____________________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5176/popen-gw3/test_missing_anchor_skips_with0')
>
>     def test_missing_anchor_skips_with_reason(tmp_path: Path) -> None:
>         """Criterion 8, refuted by: a probe or receiving repository fails or passes silently.
>     
>         Four named skips: no record at all, a record without the key, an anchor outside
>         the history (an older branch, decisions.md#Q-2), and an empty window (S-28).
>         """
>         root, _ = _history_repo(tmp_path)
>         # no record at all: the kit probe's state (S-7)
>         bare = tmp_path / "bare"
>         bare.mkdir()
>         _git(bare, "init", "--quiet", "--initial-branch=main")
>         (bare / "note.md").write_text("probe\n", encoding="utf-8")
>         _git(bare, "add", "-A")
>         _git(bare, "commit", "--quiet", "-m", "seed: a probe copy has no decisions record")
>         reason, findings = history_findings(bare)
>         assert findings == [], findings
>         assert reason is not None and "does not exist" in reason, reason
>         # a record without the key: a receiving repository before its maintainer records one
>         reason, findings = history_findings(_adoption_tree(tmp_path / "keyless", anchor=None))
>         assert findings == [], findings
>         assert reason is not None and "no anchor is configured" in reason, reason
>         # an anchor outside the history: an older branch waits for main (S-19, reading B)
>         _git(root, "checkout", "--quiet", "--orphan", "fresh")
>         _git(root, "rm", "--quiet", "-rf", "--ignore-unmatch", ".")
>         _plant(
>             root,
>             "decisions/orphan.md",
>             "decide: an orphan start the anchor does not reach",
>             author=OTHER_IDENTITY,
>             committer=OTHER_IDENTITY,
>         )
>         reason, findings = history_findings(root)
>         assert findings == [], findings
> >       assert reason is not None and "not an ancestor" in reason, reason
> E       AssertionError: no anchor is configured: decisions/adoption.yaml does not exist
> E       assert ('no anchor is configured: decisions/adoption.yaml does not exist' is not None and 'not an ancestor' in 'no anchor is configured: decisions/adoption.yaml does not exist')
>
> tests/test_repo_settings.py:1978: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_repo_settings.py::test_missing_anchor_skips_with_reason - A...
> 1 failed, 17 passed, 3 skipped in 0.95s
> ```

Stage-2 call, 2026-12-05: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1415 files, 6694 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-identity/plan.md` +14 -14
> - `scripts/adoption.py` +68 -20
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..s.......s.F...s....                                                    [100%]
> =================================== FAILURES ===================================
> ____________________ test_missing_anchor_skips_with_reason _____________________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5177/popen-gw3/test_missing_anchor_skips_with0')
>
>     def test_missing_anchor_skips_with_reason(tmp_path: Path) -> None:
>         """Criterion 8, refuted by: a probe or receiving repository fails or passes silently.
>     
>         Four named skips: no record at all, a record without the key, an anchor outside
>         the history (an older branch, decisions.md#Q-2), and an empty window (S-28).
>         """
>         root, _ = _history_repo(tmp_path)
>         # no record at all: the kit probe's state (S-7)
>         bare = tmp_path / "bare"
>         bare.mkdir()
>         _git(bare, "init", "--quiet", "--initial-branch=main")
>         (bare / "note.md").write_text("probe\n", encoding="utf-8")
>         _git(bare, "add", "-A")
>         _git(bare, "commit", "--quiet", "-m", "seed: a probe copy has no decisions record")
>         reason, findings = history_findings(bare)
>         assert findings == [], findings
>         assert reason is not None and "does not exist" in reason, reason
>         # a record without the key: a receiving repository before its maintainer records one
>         reason, findings = history_findings(_adoption_tree(tmp_path / "keyless", anchor=None))
>         assert findings == [], findings
>         assert reason is not None and "no anchor is configured" in reason, reason
>         # an anchor outside the history: an older branch waits for main (S-19, reading B)
>         _git(root, "checkout", "--quiet", "--orphan", "fresh")
>         _git(root, "rm", "--quiet", "-rf", "--ignore-unmatch", ".")
>         _plant(
>             root,
>             "decisions/orphan.md",
>             "decide: an orphan start the anchor does not reach",
>             author=OTHER_IDENTITY,
>             committer=OTHER_IDENTITY,
>         )
>         reason, findings = history_findings(root)
>         assert findings == [], findings
>         assert reason is not None and "not an ancestor" in reason, reason
>         # an empty window: the seed prefix no path uses, so no commit touches a decision path
> >       empty_root, _ = _history_repo(tmp_path / "empty", decided_prefix="nowhere")
>
> tests/test_repo_settings.py:1980: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> tests/test_repo_settings.py:1718: in _history_repo
>     root.mkdir()
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5177/popen-gw3/test_missing_anchor_skips_with0/empty/history')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileNotFoundError: [Errno 2] No such file or directory: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5177/popen-gw3/test_missing_anchor_skips_with0/empty/history'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileNotFoundError
> =========================== short test summary info ============================
> FAILED tests/test_repo_settings.py::test_missing_anchor_skips_with_reason - F...
> 1 failed, 17 passed, 3 skipped in 0.97s
> ```

Stage-2 call, 2026-12-05: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1415 files, 6695 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1415 files, 6697 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1415 files, 6698 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1415 files, 6698 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-05

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-2 — `docs/governance/regelwerk.md`, `decisions/adoption.yaml` — runner-held path
- L1-18 — `docs/governance/regelwerk.md` — runner-held path
- L1-21 — `docs/governance/regelwerk.md`, `decisions/adoption.yaml` — runner-held path
- L1-25 — `docs/governance/regelwerk.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-2, L1-18, L1-21, L1-25 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/commit-identity@c6782e3b/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1415 files, 6745 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-identity/plan.md, plans/changes/commit-identity/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/commit-identity/attempt-1-20261205T161127354193Z-f367bf44.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1415 files, 6745 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-identity/plan.md, plans/changes/commit-identity/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/commit-identity/attempt-2-20261205T161127354193Z-f367bf44.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1415 files, 6745 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-identity/plan.md` +1 -1
> - `plans/changes/commit-identity/research.md` +4 -8
> - `plans/changes/commit-identity/spec.md` +7 -23
> - `scripts/adoption.py` +55 -18
> - `scripts/ramp_valves.py` +7 -6
> - `scripts/stage2.py` +41 -11
> - `tests/test_adoption.py` +84 -0
> - `tests/test_commit_identity_record.py` +99 -0
> - `tests/test_repo_settings.py` +216 -77
> - `tests/test_stage2_attempts.py` +59 -0
> - `tests/test_this_repository_adoption.py` +3 -8
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-identity/plan.md, plans/changes/commit-identity/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L1-20: tests/test_repo_settings.py::test_web_merge_committer_is_judged_by_its_author: the call of `tests/test_repo_settings.py::test_web_merge_committer_is_judged_by_its_author` failed with CommitIdentityFault, which is neither Python's AssertionError nor pytest's own failed outcome (pytest.fail.Exception)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/commit-identity/attempt-3-20261205T161127354193Z-f367bf44.md
> ```

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1416 files, 6748 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-05

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L2-6 — `decisions/adoption.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L2-6 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/commit-identity@c6782e3b/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1416 files, 6749 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/adoption.py` +2 -2
> - `tests/test_repo_settings.py` +8 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-identity/plan.md, plans/changes/commit-identity/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_archive_closed_changes.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_commit_identity_record.py`, `tests/test_explore_provenance.py`, `tests/test_repo_settings.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_this_repository_adoption.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L2-1: no fixed line
> - L2-2: no fixed line
> - L2-4: no fixed line
> - L2-7: no fixed line
> - L2-8: no fixed line
> - L2-10: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/commit-identity/attempt-1-20261205T170653117489Z-447247b3.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1416 files, 6749 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-identity/plan.md, plans/changes/commit-identity/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_archive_closed_changes.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_commit_identity_record.py`, `tests/test_explore_provenance.py`, `tests/test_repo_settings.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_this_repository_adoption.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/commit-identity/attempt-2-20261205T170653117489Z-447247b3.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1416 files, 6749 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-identity/decisions.md` +1 -1
> - `plans/changes/commit-identity/plan.md` +1 -0
> - `scripts/adoption.py` +28 -9
> - `scripts/kit/manifest.yaml` +1 -1
> - `scripts/stage2.py` +110 -8
> - `tests/test_commit_identity_record.py` +20 -0
> - `tests/test_repo_settings.py` +142 -37
> - `tests/test_stage2_attempts.py` +85 -0
> - `tests/test_this_repository_adoption.py` +30 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-identity/plan.md, plans/changes/commit-identity/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ....................F.                                                   [100%]
> =================================== FAILURES ===================================
> ____________ test_checkpoint_names_only_models_whose_edits_survive _____________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5297/popen-gw5/test_checkpoint_names_only_mod0')
> _hermetic_git = None
>
>     def test_checkpoint_names_only_models_whose_edits_survive(tmp_path: Path, _hermetic_git: None) -> None:
>         """Review row L2-2, refuted by: a model whose edits are gone still gets an `Assisted-by`.
>     
>         Real trees of real attempts: the first model's edit is rewritten whole by the second, then
>         one survives beside the second's, then one is rolled back. Only a model whose own edit
>         stands in the tree about to be committed is named; the accepted model always is.
>         """
>         root, baseline = _repo(tmp_path)
>         (root / "plans").mkdir()
>         start = stage2.worktree_tree(root)
>         (root / "plans" / "shared.md").write_text("the first model's sentence\n", encoding="utf-8")
>         first = stage2.worktree_tree(root)
>         (root / "plans" / "shared.md").write_text("the second model rewrote it whole\n", encoding="utf-8")
>         rewritten = _contributors(root, baseline, [("glm-5.3-flash", start, first)], "claude-sonnet-5-5")
>         assert rewritten == ["claude-sonnet-5-5"], rewritten
>         # A first edit that stays beside the second model's is named, in attempt order.
>         (root / "plans" / "kept.md").write_text("the first model's file stays\n", encoding="utf-8")
>         kept_tree = stage2.worktree_tree(root)
>         (root / "plans" / "other.md").write_text("the second model's file\n", encoding="utf-8")
>         survived = _contributors(root, baseline, [("glm-5.3-flash", first, kept_tree)], "claude-sonnet-5-5")
>         assert survived == ["glm-5.3-flash", "claude-sonnet-5-5"], survived
>         # A rolled-back edit names no model: the file the first model wrote is gone again.
>         (root / "plans" / "kept.md").unlink()
>         rolled_back = _contributors(root, baseline, [("glm-5.3-flash", first, kept_tree)], "claude-sonnet-5-5")
> >       assert rolled_back == ["claude-sonnet-5-5"], rolled_back
> E       AssertionError: ['glm-5.3-flash', 'claude-sonnet-5-5']
> E       assert ['glm-5.3-fla...e-sonnet-5-5'] == ['claude-sonnet-5-5']
> E         
> E         At index 0 diff: 'glm-5.3-flash' != 'claude-sonnet-5-5'
> E         Left contains one more item: 'claude-sonnet-5-5'
> E         Use -v to get more diff
>
> tests/test_stage2_attempts.py:206: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2_attempts.py::test_checkpoint_names_only_models_whose_edits_survive
> 1 failed, 21 passed in 1.15s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/commit-identity/attempt-3-20261205T170653117489Z-447247b3.md
> ```

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1416 files, 6750 commits, 12 rules.
