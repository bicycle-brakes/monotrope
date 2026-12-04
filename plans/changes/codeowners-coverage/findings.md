---
title: "Findings — codeowners-coverage"
category: findings
status: draft
implementation_status: none
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-12-04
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
