---
title: "Findings — codeowners-coverage"
category: findings
status: draft
implementation_status: none
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — codeowners-coverage

Stage-2 call, 2026-11-29: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6238 commits, 12 rules.

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6239 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:b4354d579f090882b7c7be8f0f193ecd9e081650726103655a063431726985f9

Spec review commit: cc26ab79991315158fc286e2d74e9f0780bb812b

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criteria 1 and 2 ("its own exact CODEOWNERS entry", "while a catch-all entry remains") | In CODEOWNERS the last matching pattern wins, so "has its own entry" can be read two ways. (a) A line whose pattern is the prefix exists somewhere in the file. Then `docs/adr/ @MPAdesso` followed later by `* @other` or `docs/ @other` passes, even though GitHub gives the path to the later line. (b) The own line must be the last line that matches the prefix, so it is the one GitHub applies. Then the same file fails. The spec also does not say whether this repository's file has a catch-all, or whether it comes before or after the specific lines. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criterion 1 ("exact CODEOWNERS entry") | "Exact" can be read two ways. (a) The pattern text must equal the `provenance.yaml` prefix character for character. Then `/docs/adr/`, `docs/adr/**` and `/decisions/gates.yaml` all fail. (b) The pattern must cover the same root-anchored paths in GitHub's sense. Then those forms pass. A file written in GitHub's leading-slash form is green under (b) and red under (a). The spec also does not say whether a line still counts when it has a trailing comment or several owners. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criterion 1 ("with a named owner"); Open decisions [DETAIL] ("the current roster handle") | "Named owner" can be read two ways. (a) Any owner token on the line counts (`@anyone`, `@org/team`, an e-mail). A planted `docs/adr/ @nobody` passes. (b) The owner must be a non-null handle from `provenance.yaml` `roles:`. The same line fails, and in an instance the check then depends on that instance's roster (criterion 6). The [DETAIL] says what the file should contain, not what the check verifies. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criterion 6; research.md "What is unclear" point 5 | The spec does not decide whether the owners file travels with the kit, and criterion 6 allows two different builds. (a) `.github/CODEOWNERS` gets a `mechanismus` exception under the `.github/` `bestand` catch-all in `scripts/kit/manifest.yaml`, like the three existing exceptions, and is copied as-is. The probe is green, and every instance gets entries naming this repository's owner `@MPAdesso`. (b) Following the refutation's "refer only to the source repository", the copied owners file must not carry this repository's owner. The instance then needs a template or a generated file, and the check must read the instance's own owners. That means different files (`templates/`, kit inputs) and a different check. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, Acceptance criterion 6, refutation "refer only to the source repository" | The probe copies `provenance.yaml` unchanged as `mechanismus` (`scripts/kit/probe.py` `_baue`; manifest entry `provenance.yaml`). In the probe, "the instance's own decision paths" are therefore exactly this repository's paths. No probe state can be built in which the owner entries "refer only to the source repository" while still matching the paths. That half of the refutation cannot be constructed, and an unchanged copy of this repository's file always satisfies it. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, Acceptance criterion 6, refutation "the probe fails" | The refutation only covers a failing probe. The probe stays green in two states where the coverage check is not green. First, the test is skipped under `HARNESS_KIT_PROBE`: `probe._faelle` drops skipped cases, so they count as neither red nor green. Second, the test gets a `REIST_NICHT` entry and `DECKEL` is raised. Both states pass the stated refutation but contradict "runnable and green", so the criterion cannot go red for them. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md, Definition of Done ("The rule set, kit inputs and coverage check move together"); research.md "What is unclear" point 7 | The spec leaves out two decisions the rule-set change needs. (1) Does `templates/repo-settings.md` (`mechanismus`, "the hosting settings the rules rely on") get an owners-file section for instances? RB-M7 keeps `Gilt in: P L I`. (2) What do the required §7 history lines `Agents/Hooks/Templates:` and `lakeswitch-ai:` say (regelwerk §4)? lakeswitch-ai has its own CODEOWNERS boundary (`docs/architecture/target-architecture.md`). "Kit inputs" settles neither, so the implementer has to make them up. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md, Acceptance criterion 4 ("the CODEOWNERS file is absent"); Open decisions [DETAIL] (`.github/CODEOWNERS`) | The spec does not say where the check looks for the file. (a) Only `.github/CODEOWNERS`: an owners file at the root or in `docs/` counts as absent, and the check fails. (b) GitHub's lookup over `.github/`, the root and `docs/`: the same state passes. If two files exist, the check must pick the one GitHub uses. The [DETAIL] says where this repository's file goes, not which locations the check reads. | Opus | in spec | — |
| S-9 | MINOR | SPEC | base | spec.md, [DECISION] Rule enforcement level and Acceptance criteria 2–4 | No criterion checks the consequence the decision chooses. "The coverage check fails" is equally true at level 4, where it blocks `make verify`, and at level 3, where it reports a DRIFT line and the run continues. The consequence under "If you say ok", "a missing entry fails verification", has no input and state that would refute it. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md, Definition of Done | The change edits `docs/governance/regelwerk.md`, which is a decision path. `scripts/enqueue_pr.py` fails such a pull request on its `decision` check ("it is the maintainer's"), and `scripts/pr_sync.py` treats its branch as protected. The Definition of Done says the pull request closes the bead. It does not say that it is a decision pull request (label, template, title) or who merges it, so whoever commits has to choose. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6583 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6584 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:a7dcce874094eccfac1acb614246ccc715b5c4f1aa437c9d34f27eeba4f70e9f

Spec review commit: 1417cd8c703447c43f13015107e0058a4108d433

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-11 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 2 | A later entry that takes over only part of a decision path has two readings. Case: `/docs/adr/ @MPAdesso` followed by `*.md @other` or `/docs/adr/0001-x.md @other`. Reading A: "later matching entry" means any pattern that matches a file below the decision path, so the check fails, because GitHub gives those ADRs to `@other`. Reading B: it means only a pattern that covers the whole prefix, as the refutation's "catch-all or broader pattern" suggests, so the check passes although every ADR has lost its roster owner. The two readings need different matching (files below the prefix, or the prefix itself), and the refutation tests neither case. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | base | `spec.md`, Definition of Done (items 1, 2 and 4) and criterion 8; `decisions.md` S-10 | It is open whether the pull request's tree contains the edited `docs/governance/regelwerk.md`. Reading A: the edit is committed on the branch before the merge ("move together in the pull request"), and `make verify` can be green. Reading B: the branch carries only a patch that the maintainer applies later (S-10, "carries it as a tested patch"; the spec never mentions a patch). Then `make verify` cannot be green: with the enforcer present and the valve kept, `scripts/ramp_valves.py` exits 1; with the valve removed and the rule row unchanged, `tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned` fails. The builder would have to invent where the patch lives, who commits it and when, and which state counts as done before that. | Opus | in spec | — |
| S-13 | MINOR | SPEC | base | `spec.md`, criteria 1 and 4 | The spec does not say what the check does when the provenance map yields no decision path, for example in an instance that reserves none, or after `paths:` or `allowed:` is renamed or reshaped. "Every decision path has its own entry" is then true of an empty set, so the blocking check passes having measured nothing, and no criterion goes red. RB-G7 requires every gate to assert that its key set is not empty; the builder would have to decide between failing and passing here. | Opus | in spec | — |

Stage-2 call, 2026-12-05: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6682 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-12-05

Spec fingerprint: sha256:7954243687712b23e9b49eef17815ade91da16a05aaeb99c0ef846db91b164d0

Spec review commit: d5c7cd12948b4070fe8a5918f141ff72c7796a1d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-14 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 9 together with Terms ("Roster owner: a non-null handle in the local `provenance.yaml` roles"); `scripts/kit/manifest.yaml` entry `provenance.yaml`; `scripts/kit/probe.py::_baue` | The probe copies `provenance.yaml` unchanged (`mechanismus`), so in the probe copy the roster holds `@MPAdesso`, this repository's handle — and the terms define the roster as exactly that file. Criterion 9 demands "a probe-written owners file and roster with a handle different from this repository's" and refutes a pass "using only this repository's owner identity", so two readings exist and they build differently. (a) The check always reads `provenance.yaml`, so the probe must overwrite the copied file's `roles:` handles before pytest runs: the file then does not travel unchanged, and every other travelling case that reads `roles:` (`scripts/ramp_valves.py`'s roster valve, `scripts/harness.py`'s `owner_role` check) runs against probe handles in the same run. (b) The check takes its roster from an input the probe supplies (environment variable or a second file), which leaves `provenance.yaml` meaningless as the check's roster and lets an instance point the check away from its own file. The two need a different check signature, different probe code, and a probe/manifest file list that the Definition of Done does not name. | deepseek-v4.1-flash | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 10 and its refutation "instructs the instance to use this repository's owner"; `provenance.yaml` `roles:` (both architect roles `@MPAdesso`) | An instance receives `provenance.yaml` unchanged, so its "own roster" is `@MPAdesso` until someone edits `roles:`, and criterion 10 admits two readings. (a) "its own roster" means the handles the copied `provenance.yaml` declares: the guidance only has to explain creating an owners file naming those handles, an instance file naming `@MPAdesso` for a decision path is exactly what the check wants, and every instance's decision paths end up owned through this repository's account while the refutation ("instructs the instance to use this repository's owner") is still met. (b) "its own roster" means the instance's own people: the guidance must also send the instance to replace the handles in `provenance.yaml`, a second travelling file and an editing step that neither the spec nor any travelling text documents today. Under (a) the section can be written without touching the roster; under (b) the deliverable is two files plus a warning. Nothing in the criterion tells a builder or a reviewer which one it asks for. | deepseek-v4.1-flash | in spec | — |
| S-16 | MAJOR | SPEC | base | `spec.md`, criterion 9, refutation "is skipped"; `scripts/kit/probe.py::fahre` (junit reading, lines ~469-476) and the `verwaist` / `unerklaert` checks (~534-562) | The refutation cannot be built with today's probe. `fahre()` drops every testcase reported as `skipped` before filling the case map, so a skipped coverage test is absent from `faelle`: it is never in `rot`, so `unerklaert` cannot see it, and `verwaist` only reports `REIST_NICHT` entries without a case. A skip under `HARNESS_KIT_PROBE` therefore leaves the probe green and no gate red, exactly the state criterion 9 asks to be a failure. The spec does not say what turns a skip into a red state (the probe counting required-but-absent cases, or the test failing when it sees the probe switch), and the Definition of Done's file list (coverage check, owners file, rule set, kit guidance) does not include `scripts/kit/probe.py`, so the builder invents the mechanism and its home. | deepseek-v4.1-flash | in spec | — |
| S-17 | MAJOR | SPEC | base | `spec.md`, acceptance criteria 1-10; `decisions.md` round-2 resolution "[DETAIL] S-13" | The recorded resolution "[DETAIL] S-13: an empty set of decision paths fails the check" appears in no criterion. On a provenance map with no path whose `allowed` is exactly `[human-decided]` — an instance reserving none, or `allowed:` renamed or reshaped — criteria 1-10 are all vacuous or unreachable: criterion 1 quantifies over an empty set, criteria 2-4 have no path to plant, 5 and 6 are satisfied by any file, and 7-10 cannot go red. The level-4 blocking check then passes having measured nothing. The spec never states this case, so the builder chooses red or green, while RB-G7 in `docs/governance/regelwerk.md` ("Eine leere Menge ist kein Ergebnis") demands the opposite of the criteria as written; and because no criterion carries it, the plan's criterion ledger cannot hold it. | deepseek-v4.1-flash | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 2 ("the check fails unless that later entry is itself an own entry with a roster owner"); `decisions.md` round-2 resolution "[DETAIL] S-11" | Criterion 2 is stricter than the recorded S-11 answer ("any later pattern that matches a file below a decision path and names another owner fails"), and for a later line that shadows a decision path but names the same roster handle the two readings disagree: state `/docs/adr/ @MPAdesso` followed by `/docs/adr/0099-x.md @MPAdesso`, where GitHub gives the file to the same person the own entry names. (a) Structural reading, as worded: the later line is not an own entry, so the check fails and a file whose effective ownership is correct goes red. (b) Ownership reading, as in the recorded answer: the effective owner is still a roster owner, so the check passes. The two need different matching — "is the last matching pattern the own entry" versus "is the last matching pattern's owner set a roster owner" — and the criterion's refutation only exercises the state where ownership is taken away, so it holds under both. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1443 files, 6848 commits, 12 rules.

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1443 files, 6851 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/codeowners-coverage/plan.md` +9 -9
> - `scripts/kit/probe.py` +40 -0
> - `scripts/ramp_valves.py` +3 -7
> - `tests/test_kit.py` +48 -0
> - `tests/test_regelwerk.py` +5 -4
> - `tests/test_repo_settings.py` +277 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/kit/probe.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..........F...                                                           [100%]
> =================================== FAILURES ===================================
> _______________ test_codeowners_covers_every_human_decided_path ________________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_codeowners_covers_every_human_decided_path() -> None:
>         """RB-M7 on this repository: every decision path has an own, effective entry with a roster owner."""
>         findings = codeowners_findings(REPO_ROOT)
> >       assert not findings, "\n".join(findings)
> E       AssertionError: no CODEOWNERS file in .github/CODEOWNERS, CODEOWNERS, docs/CODEOWNERS
> E       assert not ['no CODEOWNERS file in .github/CODEOWNERS, CODEOWNERS, docs/CODEOWNERS']
>
> tests/test_repo_settings.py:1492: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path
> 1 failed, 13 passed in 0.48s
> ```

Stage-2 call, 2026-12-07: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1443 files, 6851 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..........F...                                                           [100%]
> =================================== FAILURES ===================================
> _______________ test_codeowners_covers_every_human_decided_path ________________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_codeowners_covers_every_human_decided_path() -> None:
>         """RB-M7 on this repository: every decision path has an own, effective entry with a roster owner."""
>         findings = codeowners_findings(REPO_ROOT)
> >       assert not findings, "\n".join(findings)
> E       AssertionError: no CODEOWNERS file in .github/CODEOWNERS, CODEOWNERS, docs/CODEOWNERS
> E       assert not ['no CODEOWNERS file in .github/CODEOWNERS, CODEOWNERS, docs/CODEOWNERS']
>
> tests/test_repo_settings.py:1492: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path
> 1 failed, 13 passed in 0.51s
> ```

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1444 files, 6855 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1444 files, 6856 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1444 files, 6860 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1444 files, 6860 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1444 files, 6860 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1444 files, 6861 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-07

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-12 — `templates/repo-settings.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-12 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/codeowners-coverage@f08b2069/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1444 files, 6865 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/kit/probe.py` +14 -3
> - `tests/test_kit.py` +35 -10
> - `tests/test_repo_settings.py` +7 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/codeowners-coverage/plan.md, plans/changes/codeowners-coverage/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_repo_settings.py`, `tests/test_research_currency.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `leerprobe` (block) exited 2
> BLOCK (1):
>   - 1 red case(s) without a declared reason
>       tests.test_kit::test_codeowners_coverage_in_empty_instance
>       
>       Add them with: python3 scripts/kit/probe.py --messen
>
> INFO  (1):
>   - 1705 of 1754 cases carry into a foreign repository (97 %)
>       mechanismus 129 · bestand 1315 file(s)
>
> BLOCK (1), repeated last:
>   - 1 red case(s) without a declared reason
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/codeowners-coverage/attempt-1-20261207T081318355096Z-1087b411.md
> ```

Stage-2 call, 2026-12-07: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1444 files, 6866 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_kit.py` +6 -5
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/codeowners-coverage/plan.md, plans/changes/codeowners-coverage/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_repo_settings.py`, `tests/test_research_currency.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-10: tests/test_kit.py::test_probe_rewrites_handle_quote_forms: the call of `tests/test_kit.py::test_probe_rewrites_handle_quote_forms` failed with ScannerError, which is neither Python's AssertionError nor pytest's own failed outcome (pytest.fail.Exception)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/codeowners-coverage/attempt-2-20261207T081318355096Z-1087b411.md
> ```

Stage-2 call, 2026-12-07: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1444 files, 6866 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/codeowners-coverage/plan.md, plans/changes/codeowners-coverage/spec.md — unchanged

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6874 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6874 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-07

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L2-3 — `provenance.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L2-3 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/codeowners-coverage@f08b2069/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1444 files, 6876 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/codeowners-coverage/plan.md` +1 -0
> - `tests/test_repo_settings.py` +24 -5
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/codeowners-coverage/plan.md, plans/changes/codeowners-coverage/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_repo_settings.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1; a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `criterion-ledger` (block) exited 1
> plans/changes/codeowners-coverage/plan.md:63: the line is in none of the three entry forms — write one of "- <n>: tests/<file>::<function>" or "- <n>: not yet written tests/<file>::<function>" or "- <n>: not a test — <what holds it>"
>
> Standard error, last lines:
> criterion-ledger: 1 findings in 1 plan
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/codeowners-coverage/attempt-1-20261207T091717504753Z-0417d35d.md
> ```

Stage-2 call, 2026-12-07: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1444 files, 6876 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/codeowners-coverage/plan.md, plans/changes/codeowners-coverage/spec.md — unchanged

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1444 files, 6879 commits, 12 rules.

Loop attempt: 2026-12-07 — no round was written; the review-loop calls above consumed no stage; audit calls: 1

Notice: the data terms of glm-5.3-flash expire on 2026-12-14 (7 days left).

Notice: the data terms of qwen3.8-flash expire on 2026-12-14 (7 days left).

Notice: the data terms of gpt-6-luna expire on 2026-12-14 (7 days left).

Notice: the data terms of claude-haiku-5-5 expire on 2026-12-14 (7 days left).

Notice: the data terms of minimax-m3 expire on 2026-12-14 (7 days left).

Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (7 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (7 days left).

Notice: the data terms of glm-5.3 expire on 2026-12-14 (7 days left).

Notice: the data terms of hy3 expire on 2026-12-14 (7 days left).

Notice: the data terms of hy4-preview expire on 2026-12-14 (7 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (7 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (7 days left).

Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (7 days left).

Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (7 days left).

Notice: the data terms of qwen3.8-max expire on 2026-12-14 (7 days left).

Notice: the data terms of kimi-k3 expire on 2026-12-14 (7 days left).

Notice: the data terms of kimi-k2.7-code expire on 2026-12-14 (7 days left).

Notice: the data terms of grok-4.7 expire on 2026-12-14 (7 days left).

Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (7 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (7 days left).

Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (7 days left).

Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (7 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (7 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (7 days left).

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1444 files, 6881 commits, 12 rules.
