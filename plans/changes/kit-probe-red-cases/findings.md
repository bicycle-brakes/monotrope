---
title: "Findings — kit-probe-red-cases"
category: findings
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-f921
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — kit-probe-red-cases

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1464 files, 6935 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1467 files, 6938 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:8b486963d12c337b72ec59c75c49b983cf0ae2089e81562b851bc25b0690dc5e

Spec review commit: ca4a75e57e2661ca5a6f5c786861efcbde73b488

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("is collected"; Refuted-by "either case is absent"); Open decisions; DoD ("records both named cases") | The spec does not say whether a skip is allowed as a third way out, besides portable tests and an exemption. Reading A: "collected" means collected by pytest. Then a `skipif` that fires in the throwaway repository is allowed, following the file-existence precedent `MAKE_SKIP` at `tests/test_workflow_entry.py:176`. The case would leave the red list with no `REIST_NICHT` entry and no cap change. Reading B: "collected" means present in the probe's case map. `_faelle` drops every skipped case (`scripts/kit/probe.py:521-523`), so a skipped case counts as absent and refutes AC1. The Open decisions section names only two routes and does not say whether a skip counts as an exemption, as a portable test, or as neither. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("When the kit probe measures its throwaway repository"); DoD ("a fresh kit probe") | The criterion does not fix how the probe is run, and the two plausible ways can give different results on the same commit. Reading A: the `leerprobe` gate inside `make verify` (`decisions/gates.yaml:110-118`). There the outer runner exports an absolute `PYTHON`, and the tests' inner `bash scripts/verify_all.sh --list` inherits it. Reading B: the bare `python3 scripts/kit/probe.py` that the bead measured with. There `PYTHON` is unset, and `verify_all.sh:55-66` falls back to the first `python3` on PATH that imports PyYAML, because the throwaway repository has no `.venv`. `pruefe` blocks both a red case without a reason (`probe.py:590`) and an exempted case that went green (`probe.py:620`). So an outcome that fits one invocation blocks under the other. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("the probe's existing reason rules and cap remain enforced"); Non-goals ("the probe's policy for other cases") | `research.md` measures `REIST_NICHT` at 52 entries, which equals `DECKEL = 52`. Reading A: the cap check keeps running, and `DECKEL` may be raised from 52 to 54 in plain view with a dated comment, as the comment above `DECKEL` prescribes. Reading B: the "existing cap" means the value 52 stays. Then two entries can only be added by removing two others, which the Non-goals exclude. That closes the exemption route and leaves only portable tests. The spec never says whether raising the cap is in scope. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, Open decisions; Non-goals ("the runner's behavior", "the reason vocabulary"); Protected areas; AC3 ("reflects the measured cause") | The spec has no branch for a measured cause that neither offered route covers honestly. (a) The cause lies in a mechanism file that travels with the kit, for example `verify_all.sh --list` or `ci_gates.py` failing in a foreign repository. The fix then belongs in the runner or the gate derivation, which the Non-goals and Protected areas exclude. Both a portable rewrite and an exemption would hide a real defect in what the kit hands over, which contradicts the spec's opening sentence. (b) The cause fits none of the three `GRUENDE` terms. `research.md` says the closed set has no term for "the runner cannot be listed in an empty repository", and the comment above `REIST_NICHT` records that a missing term forces a false reason. Yet the vocabulary is frozen. The implementer would have to decide alone whether to widen the scope, pick the nearest reason, or stop. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, Problem; DoD | The spec does not say what to deliver if a fresh probe shows both cases already green. The only measurement (2026-10-27) predates bead coding-harness-4x2c (archive `2026-11-06-verify-absolute-python`). That change made `PYTHON` absolute specifically for "the leerprobe gate's foreign repository" (`verify_all.sh:34-36`). If the red cases no longer reproduce, AC1–AC3 hold without any code change. The spec does not say whether the PR then closes the bead with this change's artifacts only, adds a regression guard, or must pin down the earlier cause. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC3 ("its reason reflects the measured cause"; Refuted-by "an unsupported reason"); DoD ("records both named cases and their outcomes") | The spec never requires the failure message or the cause to be written down anywhere: not in research.md, findings, a commit, or the comment above `REIST_NICHT`/`DECKEL`. The probe itself writes nothing and runs pytest with `--tb=no`. Without a recorded cause, no second reader can build the refuting case "an unsupported reason is accepted", so the first clause of AC3 cannot go red. The DoD's "records" has the same gap: it names no place and no form for the record. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, DoD ("at the measured commit") | The only commit the spec ties to a measurement is `6342532b` (Problem). Reading A: re-run the probe at `6342532b`. That reproduces the original red cases and helps establish the cause, but says nothing about the fix. Reading B: run it at the PR's head commit after the change. That checks the fix, but the commit does not exist yet when the spec is written. The two readings produce different evidence for the same DoD line. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC2 (Refuted-by "a list concealing such a gate passes the relevant coverage"); Non-goals; Protected areas | AC2's refuting input cannot be produced in this repository within scope. A list that hides a gate requires changing `verify_all.sh`/`ci_gates.py` (excluded by the Non-goals) or `decisions/gates.yaml` (a Protected area). The spec does not say how AC2 is to be shown. Options include a fixture tree that the tests build themselves (as the runner tests at `tests/test_ci.py:1315-1319` do), a recorded mutation, or a one-off manual check. It also does not say whether the non-empty guards `assert nicht_lokal` and `assert gar_nicht` must stay. A rewrite that passes over an empty set of non-local gates does not refute AC2 as written. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, DoD ("`make verify` green"); Non-goals ("Repairing unrelated probe failures") | The DoD and the Non-goals can conflict. `make verify` runs `leerprobe` as a blocking floor gate with `--strict` (`decisions/gates.yaml:110-118`), so any other unexplained red case, orphaned or expired entry, or DRIFT in the probe makes it red. The Non-goals forbid repairing such failures. `research.md` says the probe has not been measured again since the 2026-12-07 cap change. The spec does not say what happens if the fresh probe fails for unrelated reasons: whether the DoD is waived, the scope widens, or the change stops. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1467 files, 6945 commits, 12 rules.
