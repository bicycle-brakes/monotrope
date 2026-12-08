---
title: "Decisions — kit-into-instance"
category: decisions
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-2uk
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions, interview, kit, lakeswitch]
---

# Decisions — kit-into-instance

The records below are the maintainer's answers of 2026-12-07 (chat; each also in the notes of bead coding-harness-2uk). The research swarm's remaining questions are grouped as K1 to K10 in the bead's notes and are asked one at a time; the interview is not complete before they are answered.

## Q-1 · What the kit is for first, and what counts as the proof

asked: 2026-12-07
answer: "Ich möchte in 2 Wochen das Kit für lakeswitch nutzen, dass soll dann die Probe sein wie gut es funktioniert, danach möchte ich es aber auch an andere frei geben und ein Produkt daraus machen. Ich möchte auch learnings aus dem Prozess hier aus dem swe dann nach lakeswitch ins data Engineering übertragen. — and 'Ja' to the proof's definition: one real change of lakeswitch-ai goes from phase 1 to its pull request through the installed kit by 2026-12-21, without anyone copying files by hand; a friction log records what did not carry."
answered_by: maintainer
status: answered
context: |
  Topic: who the harness is built for first (A LakeSwitch, B the maintainer's own tool, C strangers).
  Intention: three scans of 2026-12-07 showed about 90 % of 378 merged pull requests since 2026-10-12 in the harness's own process and five on the kit; no criterion said when the harness is finished enough.
  Today: lakeswitch-ai holds 5 of the kit's 129 travelling files and has no runner.
  Repository change: the kit beads lead (epic coding-harness-04fj); harness-internal lanes that do not block the proof are parked.
  Architecture change: none by this answer.

In the context of a harness whose work went into its own process, facing no stated first user, we decided that the kit is proven in lakeswitch-ai by 2026-12-21 through one real change, then released as a product, with the learnings carried into data engineering, to give the work a first outside proof and a stop criterion, accepting that harness-internal changes wait — 2026-12-07

## Q-2 · Whether the runner travels, and with which tests

asked: 2026-12-07
answer: "der runner sollte mitreisen — and 'ja' to: the runner travels as code, its large test file stays here."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-37
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-46
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-66
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-8
context: |
  Topic: the stage-2 runner (scripts/stage2*.py), which starts Codex, Sonnet and the review loop.
  Intention: the kit manifest leaves scripts/ home by its catch-all rule, so an installed kit carries the phases as prompts without the automation.
  Today: 21 files, 27,216 lines on origin/main 122dfd932; tests/test_stage2.py has 38,540 lines and is the main reason make verify takes over 30 minutes.
  Repository change: the runner's files become travelling entries of the kit manifest; tests/test_stage2.py stays home; the target tests only that the runner starts there and finds its own models.
  Architecture change: what travels changes — the runner moves to the kit side of the harness/instance split.

In the context of a kit that carries prompts and gates but not the runner, facing a proof that would otherwise test only instructions, we decided that the runner travels as code pinned by commit and its large test file stays home, to prove the real automation without making the target's verification slow, accepting that a fault that shows only in the target is seen in use — 2026-12-07

## Q-3 · Which providers the runner may use in lakeswitch-ai for the proof

asked: 2026-12-07
answer: "C — and: es ist doch die essenz des ansatzes, dass sich verschiedene modell familien gegenseitig prüfen."
answered_by: maintainer
status: answered
context: |
  Topic: what the runner may send from lakeswitch-ai to models of other vendors (A Claude only, B Claude and Codex, C all including OpenCode Go).
  Intention: lakeswitch-ai's own rule (docs/workflow.md, stage 2) calls sending specification prose, a plan or a diff over src/ to a third-party endpoint a disclosure that cannot be taken back, and asks for a recorded decision first.
  Today: lakeswitch-ai is private, has no model-endpoints.yaml and no such decision.
  Repository change: lakeswitch-ai gets its own model-endpoints.yaml and its recorded disclosure decision, signed there by the maintainer.
  Architecture change: none here; lakeswitch-ai admits its providers.

In the context of a private target whose own rule treats third-party calls as disclosure, facing a choice between Claude only, Claude and Codex, and every provider, we decided on every provider the workflow uses here, to keep reviews across model families, which are the core of the approach, accepting that specification prose, plans and diffs of lakeswitch-ai reach those providers once its own decision is recorded — 2026-12-07

## Q-4 · Who decides which models a repository uses

asked: 2026-12-07
answer: "die mechanik muss mitreisen, welche modelle genau genutzt werden muss dann in der jeweiligen repo entschieden werden"
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-22
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-55
context: |
  Topic: models in a repository that receives the kit.
  Intention: stated by the maintainer unasked, after the runner question.
  Today: model-endpoints.yaml stays home by the manifest; the runner names its models in code (CODEX, SONNET, OPUS, HAIKU, GLM in scripts/stage2.py).
  Repository change: the target declares its own endpoints, data classes and terms; the parked change one-model-registry (coding-harness-wq1m) removes the names from code.
  Architecture change: none beyond the standing rule that central declarations travel as skeletons (coding-harness-coaa).

In the context of a runner that travels, facing model names fixed in its code, we decided that the mechanics travel and each repository decides its models, to keep one kit for repositories with different providers, accepting that the names in code stay until the model registry lands — 2026-12-07

## Q-5 · Whether a folder layout travels

asked: 2026-12-07
answer: "es soll auch eine grundlegend optimale ordner struktur mitreisen"
answered_by: maintainer
status: answered
context: |
  Topic: the layout of a repository that receives the kit.
  Intention: stated by the maintainer unasked, while the night's work was planned.
  Today: the kit manifest lists files; no document names a reference layout.
  Repository change: the kit names one reference layout; install creates it in a fresh repository and reports differences in an existing one without moving files (orchestrator's reading, to confirm at the plan card).
  Architecture change: none.

In the context of a kit that lists files without a stated layout, facing repositories that differ, we decided that a basic, well-founded folder layout travels with the kit, to give every receiving repository the same places for the same things, accepting that an existing repository only gets a report of its differences — 2026-12-07

## Q-6 · K1: who owns gates and responsibilities in a target

asked: 2026-12-07
answer: "Ja — decisions/ with decisions/gates.yaml, the responsibilities in provenance.yaml and .github/CODEOWNERS belong to the target repository; install never overwrites them, and the kit's own probe gate does not run in a target."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-7
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-19
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-38
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-40
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-49
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-52
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-75
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-76
context: |
  Topic: the folder decisions/ with the gate list decisions/gates.yaml, the responsibilities in provenance.yaml and .github/CODEOWNERS.
  Intention: the research found a contradiction — the architecture documents place these files on the target's side, while the kit manifest copies decisions/ as travelling and the probe's ownership code overwrites responsibilities and CODEOWNERS.
  Today: an install would overwrite lakeswitch-ai's own gate list.
  Repository change: the kit manifest moves decisions/ from travelling to target-owned; install never writes these files; the kit's self-test gate does not run in a target.
  Architecture change: the border between kit and target is drawn in the manifest as the documents describe it — a decision pull request the maintainer merges.

In the context of a kit manifest that copies decisions/ against the documents that place it with the target, facing an install that would overwrite a target's own gates, we decided that gates and responsibilities belong to the target and install never overwrites them, to let lakeswitch-ai keep its own gates and verification, accepting that a fresh repository gets only an empty skeleton and fills its gate list itself — 2026-12-07

## Q-7 · K2: which list decides what is installed

asked: 2026-12-07
answer: "B: Jetzt vereinen. Eine Liste, das Export-Manifest entfällt. Das ist sauberer, aber mehr Umbau vor dem 21.12. — against the orchestrator's recommendation A (install reads the kit manifest, the export manifest stays until after the proof)."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-6
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-16
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-23
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-28
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-45
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-53
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-71
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-80
context: |
  Topic: two lists that both say what travels — the kit manifest (scripts/kit/manifest.yaml: a role for every file, 129 travelling files) and the export manifest (scripts/export/manifest.yaml: the narrow core that produced lakeswitch-ai in September).
  Intention: the install command needs exactly one list; the two contradict each other on purpose (maintainer, 2026-09-20), a test holds that neither is derivable from the other, and the roadmap plans to unify them.
  Today: no install command; the export uses the narrow list, the kit's self-test the wide one.
  Repository change: one list; scripts/export/manifest.yaml and the test that keeps the two apart are removed, and what the export decided per prefix moves into the one manifest.
  Architecture change: one declared source for what travels instead of two.

In the context of two lists for what travels with the kit, facing an install command that needs one, we decided to unify them now into one list and drop the export manifest, to have one source before the proof, accepting more rebuilding before 2026-12-21 — 2026-12-07

## Q-8 · K3: where the install command lives

asked: 2026-12-07
answer: "A — `python3 scripts/harness.py kit install <target>`; the logic lives in a module under scripts/kit/."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-4
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-17
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-18
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-21
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-44
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-88
context: |
  Topic: the call that brings the kit into a repository.
  Intention: house rule 9 names one entry point for commands, scripts/harness.py (today: decide and log); scripts/kit/ already holds the probe and the manifest.
  Today: no install command exists.
  Repository change: scripts/harness.py gains the verb kit install <target> (later kit update); the logic is a module under scripts/kit/.
  Architecture change: none — one entry point stays.

In the context of one entry point for commands, facing a new install command, we decided that it is a verb of scripts/harness.py with its logic under scripts/kit/, to keep one command to learn and house rule 9 intact, accepting that harness.py grows — 2026-12-07

## Q-9 · K4: how the kit version is held in a target and how updates arrive

asked: 2026-12-07
answer: "B — build the update mechanics now, with a three-way merge; against the orchestrator's recommendation A (a simple pin now, update after the proof)."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-3
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-9
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-10
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-11
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-14
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-35
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-36
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-41
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-61
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-64
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-82
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-84
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-85
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-87
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-93
context: |
  Topic: how a repository knows which kit version it has, and how later improvements reach it.
  Intention: on 2026-09-28 the maintainer decided that LakeSwitch takes the workflow over by a version pin (harness.lock.yaml); the release builder planned for it (coding-harness-dj9) does not exist, the superseded architecture document says copy and measure, and the research asks whether a three-way merge or a look at Copier, cruft and Spec Kit is needed.
  Today: no pin and no update path; lakeswitch-ai came from one copy.
  Repository change: kit install writes harness.lock.yaml (the commit and the copied files with checksums); a kit update with a three-way merge is built in this change instead of after the proof (coding-harness-66q).
  Architecture change: the pin is a commit reference; update merges the kit's old version, its new version and the target's file.

In the context of a target that must keep receiving improvements, facing a choice between a simple pin with update later, update with a three-way merge now, and no pin, we decided to build the update mechanics with a three-way merge now, to have install and update before the proof, accepting that the date of 2026-12-21 is harder to hold — 2026-12-07

Consequence for earlier records: Q-6 of the change kit-install (2026-10-13, install and update split, update in coding-harness-66q) no longer holds for the order; coding-harness-66q's update rulings move into this change.

## Q-10 · K5: how the runner verifies in a target — one contract for every project

asked: 2026-12-07
answer: "Ja — the same contract everywhere: the runner verifies through the gate list in the kit's format, and each project enters its own verification commands there; no second way. Said before it, as the principle: 'Ziel ist es, das Framework und den Runner für verschiedene Projekte nutzen zu können, ich möchte nicht, dass für lakeswitch sonderlocken gebaut werden.'"
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-5
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-20
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-24
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-30
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-39
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-42
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-67
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-70
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-73
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-77
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-79
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-86
context: |
  Topic: the verification step the runner runs after every implementation and repair, in a repository that is not this one.
  Intention: lakeswitch-ai has no make verify; its own decisions/gates.yaml is schema_version 1 (gates by kind, no command entries, read by its product command lakeswitch verify), while the runner executes the command entries of this repository's schema_version 3 list. The orchestrator first recommended the target's own list (not checked, wrong), then a verify_command entry (a second way only lakeswitch-ai needed); the maintainer's principle ruled both out.
  Today: the runner runs the gate list at the root it is given, in process; its messages say make verify.
  Repository change: none in the mechanism — a project with one verification command enters one gate (npm test, cargo test, lakeswitch verify); the runner's messages say verify. No reader for another gate schema, no extra parameter.
  Architecture change: none; the gate list in the kit's format is the one interface. Open consequence: the kit's gate list and a project's own file can collide at the same path (lakeswitch-ai holds decisions/gates.yaml for its product) — where kit-owned files live in a target is asked next.

In the context of a runner that must verify in different projects, facing a target whose own gate file has another format at the same path, we decided that the gate list in the kit's format is the one contract and each project enters its commands there, to build nothing specially for one project, accepting that a project whose own file occupies the path needs the kit's files somewhere they cannot collide — 2026-12-07

## Q-11 · K11: where the kit's files live in a target

asked: 2026-12-07
answer: "A — one folder of its own for everything the kit owns; only what must technically sit at the root stays there (AGENTS.md, .claude/, the CI file under .github/)."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-12
context: |
  Topic: the place of everything the kit owns in a target — runner, prompts, gate list, kit tests, change folders.
  Intention: follows from Q-10 and from Q-5 (a reference folder layout travels). Today the kit puts its files into general root folders (scripts/, tests/, prompts/, decisions/); lakeswitch-ai already holds its product's decisions/gates.yaml in another format and its own tests/, into which the kit's 30 travelling tests would mix; any other project would collide the same way.
  Today: in this repository everything lies at the root, because the repository is the kit.
  Repository change: in a target everything kit-owned lies under one folder; install and update write only there and at the few root paths named above.
  Architecture change: a border in the file system — what lies in the kit folder belongs to the kit and is replaced on update, everything else belongs to the project. The scripts must know two places, the kit folder and the project root; how much rebuilding that is was not measured when the answer was given.

In the context of a kit that writes into general root folders, facing collisions with any project's own files, we decided that the kit lives in one folder of its own in a target, to collide with nothing and to let update know exactly what it may touch, accepting that the scripts must tell the kit folder from the project root — 2026-12-07

## Q-12 · K12: the name of the kit folder

asked: 2026-12-07
answer: "B — `monotrope/`, visible; against the orchestrator's recommendation A (`.monotrope/`, hidden)."
answered_by: maintainer
status: answered
context: |
  Topic: the name of the folder in which the kit lies in every project.
  Intention: the name appears in every project, guide and path and is costly to change later; the product is called Monotrope in the README while the tracker and many files still say coding-harness (rename bead coding-harness-fjr, open).
  Today: no such folder exists.
  Repository change: the name is set in one place, the kit manifest.
  Architecture change: none beyond Q-11.

In the context of a kit folder that every project will carry, facing a choice between a hidden folder, a visible one with the product name and a neutral name, we decided on the visible folder `monotrope/`, to keep the working documents easy for people to find, accepting that the folder stands among the project's code — 2026-12-07

## Q-13 · K6: whether the runner travels before the model registry

asked: 2026-12-07
answer: "B — first the model registry, then the runner travels; against the orchestrator's recommendation A (travel now with the names in code, registry afterwards)."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-2
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-48
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-50
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-54
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-63
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-65
context: |
  Topic: the model names fixed in the runner's code (Codex gpt-6.1-terra, Sonnet, Opus, Haiku, the GLM access).
  Intention: the maintainer decided that each repository chooses its models (Q-4); the model registry (coding-harness-wq1m) makes that possible and is parked with ten open spec rows; the research asked whether the runner may travel before it.
  Today: the runner runs everywhere with the same built-in models; only the review-loop reviewers and the research seats are chosen per repository through model-endpoints.yaml.
  Repository change: the model registry (part 1: reader, shared admission, routes from the registry) lands before the runner's files become travelling entries.
  Architecture change: the registry becomes part of the path to the proof.

In the context of a runner with model names in its code, facing a parked model registry, we decided that the registry lands first and the runner travels after it, to keep the rule that each repository chooses its models from the first installed kit on, accepting that the registry's ten open points and its build come before the proof of 2026-12-21 — 2026-12-07

## Q-14 · K7: which tests travel with the runner

asked: 2026-12-07
answer: "a — a small start test travels with the runner; where a travelling test cannot run in a foreign project, the cap may be raised visibly with its reason."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-62
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-68
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-69
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-72
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-81
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-92
context: |
  Topic: the tests a project receives together with the runner.
  Intention: the large test file (tests/test_stage2.py, 38,540 lines) stays home (Q-2); the research asked what travels instead and noted that the exemption list of the kit's self-test stands exactly at its cap (DECKEL).
  Today: 30 kit tests travel, none of them tests the runner.
  Repository change: one small new start test — in the target the runner starts, finds its registry and resolves the project's models, without calling a model.
  Architecture change: none.

In the context of a runner whose large test file stays home, facing a target that needs some proof the runner works there, we decided that a small start test travels and the cap may be raised visibly where a travelling test cannot run, to keep the target's verification fast, accepting that runner faults which show only in the target appear in use — 2026-12-07

## Q-15 · K9: the class of this change

asked: 2026-12-07
answer: "A — architectural, with an ADR of its own; the ADR takes the next free number when it merges."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-25
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-26
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-27
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-29
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-31
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-32
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-33
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-89
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-91
context: |
  Topic: the class of the change that brings the kit into a repository.
  Intention: the class decides the procedure; the answers of 2026-12-07 changed the extent — the kit folder monotrope/, one list, update with a three-way merge, the runner travels.
  Today: entered as feature for the time being.
  Repository change: a new ADR; the header of research.md states class architectural.
  Architecture change: the border between kit and project is drawn anew.

In the context of a change that redraws the border between kit and project, facing a provisional class feature, we decided on class architectural with an ADR of its own, to keep the decision about what travels and where it lies on record for a product others will use, accepting the heavier procedure — 2026-12-07

## Q-16 · K10: which of the earlier kit-install decisions of 2026-10-13 still stand

asked: 2026-12-08
answer: "Ja — Q-2 (a pinned version in harness.lock.yaml, extended by Q-9's three-way merge), Q-3 (files both hold travel once as templates and then belong to the target; now exactly the files outside monotrope/, e.g. AGENTS.md), Q-4 (install writes files and lock, runs the target's verification — its gate list, Q-10 — and never commits) and Q-5 (an ADR) stand; Q-1 (fresh repositories first, an existing one gets only a report) is superseded, because the kit folder monotrope/ collides with nothing; Q-6 (update later) is superseded by Q-9. The earlier draft on feat/kit-install is source material, not a base."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-56
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-59
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-60
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-83
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-90
context: |
  Topic: the six answers of the earlier change kit-install (2026-10-13) against today's answers.
  Intention: the research asked whether the earlier draft, its answers and its 'Not now' list still bind.
  Today: the draft lives only on feat/kit-install (main merged into that branch at 5c48054ee; the draft is not on main).
  Repository change: none beyond the answers named.
  Architecture change: none beyond Q-9 and Q-11.

In the context of an earlier draft whose answers partly contradict today's, facing a research run that asked which bind, we decided that four stand and two are superseded, to keep one consistent set of decisions for the kit, accepting that the earlier draft is source material only — 2026-12-08

## Q-17 · K8: a missing kit file, and state shared on one machine

asked: 2026-12-08
answer: "Ja — (a) when a mechanism file the manifest names is missing from the kit, install and update refuse with exit 2 and write nothing; (b) the verify admission stays one limit per machine, run records stay separate per repository; an install or update is a writing session like any other and follows the same rules for a second session."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-74
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-78
context: |
  Topic: install behaviour when the kit itself is incomplete, and shared state when two projects run on one machine.
  Intention: the probe's copy routine skips a missing file and continues; the state under ~/.local/state/coding-harness/ is shared by every checkout of a machine.
  Today: no install exists; the verify admission is machine-wide on purpose, run records are keyed per repository (scripts/verify_lock.py, scripts/jobs.py, stage2.record_dir).
  Repository change: install refuses on an incomplete kit; no change to the state layout.
  Architecture change: none.

In the context of an install that must not leave a half-installed kit, facing a machine shared by several projects, we decided that an incomplete kit makes install refuse and the verify limit stays per machine, to keep targets whole and the machine from overload, accepting that one missing file stops the whole install — 2026-12-08

## Q-18 · K13: the nine research items no earlier answer covered

asked: 2026-12-08
answer: "Ja — to all nine recommendations: H-1 the pinned Pi (tools/pi) travels with the runner; H-43 .claude/, .agents/ and .codex/ belong to the project and are written once as templates, like AGENTS.md; H-34 no rule of its own in the rule set in this change, only if the proof shows one is missing; H-15 install never writes outside the target (no path traversal, the 'Zip Slip' class) and downloads nothing — it copies only from a pinned commit; H-51 the runner travels with its pinned state, later improvements come by update; H-57 the call ceiling the code enforces (39 + 3N) holds until the code changes; H-58 Z.ai ends on 2026-12-08 and drops out, DeepSeek's terms run to 2026-12-31 and need no re-read, lakeswitch-ai reads its own terms; H-47 the pilot date of lakeswitch-ai is checked at its bead before the proof starts — a planning question, not a design one; H-13 no rerun of the web research."
answered_by: maintainer
status: answered
research_items:
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-1
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-13
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-15
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-34
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-43
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-47
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-51
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-57
  - c3e6a14dacfa79ad98a290b1c0ec571d/H-58
context: |
  Topic: nine research items of run c3e6a14d that no earlier answer of this change covered.
  Intention: the research-handoff gate closes an item only by the maintainer's answer; the draft failed three times on open items.
  Today: no install exists; the runner reads tools/pi; the call ceiling 39 + 3N is enforced in code while ADR 0020's amended figure is 72 + 6N.
  Repository change: as named in the answer — tools/pi travels, install refuses paths outside the target and downloads nothing, templates for the agent folders.
  Architecture change: none beyond Q-2 and Q-11.

In the context of nine research items left open after the interview, facing a draft that cannot start while any is open, we decided on the orchestrator's nine recommendations, to close the research with one consistent set, accepting that the rule-set question and the pilot date wait for the proof — 2026-12-08

## Spec review round 1 — settled as details by the orchestrator (2026-12-08); S-1, S-2, S-14/S-15 and S-17 go to the maintainer

- **[DETAIL] S-3:** an empty or missing kit-format gate list is not a pass: install and update print "no gate declared in the target's list — verification not run", write files and lock, and exit 1. The fixture runs of the Definition of Done declare at least one gate.
- **[DETAIL] S-4:** the skeleton gate list install writes holds no `leerprobe` entry; a test reads the skeleton and fails when it names the probe (Q-6).
- **[DETAIL] S-5:** the root integrations are `AGENTS.md`, `.claude/`, `.agents/`, `.codex/` and the CI workflow file under `.github/workflows/`; the manifest declares them with a role of their own, `vorlage` (write-once template), as kit-install's Q-3 already named it.
- **[DETAIL] S-6:** per file: inside an existing `.claude/`, `.agents/` or `.codex/` install creates the kit files that are missing and never touches a file that exists.
- **[DETAIL] S-7:** the lock is `monotrope/harness.lock.yaml`, kit-owned and rewritten by update.
- **[DETAIL] S-8:** "succeeds" means the copy finished: the lock is written even when the target's verification then fails, and the command exits 1 in that case.
- **[DETAIL] S-9:** on a conflict the files without conflict are written, the conflicting file gets conflict markers, the command exits 3 and names every conflicting file; the lock moves to the new commit and records the old base for each conflicting file, so the next update merges it again.
- **[DETAIL] S-10:** install pins the source checkout's HEAD unless `--ref <commit>` names another; content is read from that commit's git objects, never from the source working tree; update takes `--ref <newer commit>` and reads the old kit from the lock's commit in the source repository, refusing with exit 2 when that commit is missing.
- **[DETAIL] S-11:** a file the new kit deletes but the target has edited is kept and reported; a path the new kit adds that already exists under `monotrope/` without a lock entry is a conflict; a rename is a deletion plus an addition; a non-text file changed on both sides is a conflict without markers (the target's version stays, both are named).
- **[DETAIL] S-12:** install on a target that already holds `monotrope/` or a lock refuses with exit 2 and names `kit update`.
- **[DETAIL] S-13:** a target must be a git repository (otherwise exit 2); "fresh" means a repository without `monotrope/` whose tracked tree has none of the reference layout's directories.
- **[DETAIL] S-16:** paths are mirrored under `monotrope/`; every travelling script resolves kit-owned paths from one kit root and project paths from the project root; a new criterion: a planted reference to a project path inside the kit folder (or the reverse) fails a test.
- **[DETAIL] S-18:** install never downloads (Q-18): it does not run `tools/pi/install.sh`; it reports that one command as the next step, and the start test fails with a message that names it while Pi is not installed.
- **[DETAIL] S-19:** a target declares its models in a project-owned root file written once as a skeleton (the model registry's file once coding-harness-wq1m lands); the start test fails with a clear message while no model is declared and is not in the skeleton gate list until the project adds it.
- **[DETAIL] S-20:** install and update are writing sessions: they take the repository's session rule like any session and refuse a target with uncommitted changes (exit 2).
- **[DETAIL] S-21:** one classification (Q-7): each prefix carries one role; the export's output is the kit's travelling set; `AGENTS.md` takes the role `vorlage`.
- **[DETAIL] S-22:** exit status 0 success, 1 the target's verification failed or did not run, 2 refusal (bad input, an escaping path, an existing kit, an incomplete kit, uncommitted changes, missing commit) with nothing written, 3 a merge conflict.
- **[DETAIL] S-23:** the lock records the checksum of the kit content at the pinned commit (the merge base); write-once templates outside `monotrope/` are recorded with the flag `vorlage` and never updated.

## Q-19 · K14: what update does with files inside the kit folder

asked: 2026-12-08
answer: "A — merge: update three-way merges every file under monotrope/ (old kit version, new kit version, the project's state); a project's change to a kit file survives, and a collision shows as a conflict. 'Belongs to the kit' (Q-11) means the kit may write there, not that the folder is overwritten."
answered_by: maintainer
status: answered
context: |
  Topic: the files under monotrope/ in a project when a new kit version is brought in (spec-review row S-1).
  Intention: two answers read two ways — Q-9 says update works by a three-way merge, Q-11 says what lies in the kit folder belongs to the kit and is replaced on update; if it is simply replaced, the merge has nothing to act on.
  Today: no update exists.
  Repository change: update merges each file under monotrope/ from three states.
  Architecture change: none beyond Q-9 and Q-11; it settles what "belongs to the kit" means.

In the context of a kit folder the kit owns, facing an update that could either merge or replace its files, we decided that update three-way merges every file under monotrope/, to let a project adapt the kit without the next update undoing it, accepting that someone resolves a conflict when both sides changed a file — 2026-12-08

## Q-20 · K15 and K16: one folder with three areas — where the project's declarations and its work live

asked: 2026-12-08
answer: "Yes to option C: one folder monotrope/ with kit/ (mechanics, owned by the kit, update merges here), config/ (the project's declarations, one file per topic: gates, models, limits, roles; owned by the project, written once as a skeleton, never touched by update) and work/ (what the workflow produces: changes, decisions, ADRs, handovers; owned by the project), plus the kit lock file. What LakeSwitch has today can still be reworked; what matters is the basis for further projects, modular and central."
answered_by: maintainer
status: answered
context: |
  Topic: where the kit-format gate list lives (spec-review row S-2) and what the reference folder layout is (row S-4).
  Intention: Q-6 says gates belong to the project and install never overwrites them; Q-11 says everything the kit owns lies under monotrope/. A gate list inside the kit folder would belong to the kit while holding the project's commands. The gate list is also not the only declaration a project makes: models, limits and roles follow.
  Today: this repository keeps the list at decisions/gates.yaml; in LakeSwitch that path holds the product's own gate file. Everything lies in the repository root.
  Repository change: the runner and the gates read the project's declarations from monotrope/config/; install writes each file once as a skeleton; update writes only under monotrope/kit/; change folders, decisions, ADRs and handovers lie under monotrope/work/.
  Architecture change: the folder is split by owner. monotrope/config/ is the interface between kit and project: the project owns the content, the kit fixes the format. The repository root keeps only what must lie there for technical reasons (AGENTS.md, the host folders such as .claude/, the CI file).

In the context of a kit that must be the same in every project, facing declarations and work products that belong to the project but had no place apart from the kit's own files, we decided for one folder monotrope/ with the areas kit/, config/ and work/ divided by owner, and against a gate file in the repository root or inside the kit's own files, to give every project one place for its settings and update one clear boundary, accepting paths one level deeper and a later move of this repository to the same layout — 2026-12-08

- **[DETAIL] S-24:** this corrects Q-11's reading that the change folders are kit files: specifications, decisions and handovers are the project's work and lie under `monotrope/work/`.
- **[DETAIL] S-25:** the three-way merge of Q-19 applies to `monotrope/kit/` only; `config/` and `work/` are never merged or replaced by update.
- **[DETAIL] S-26:** whether and when this repository itself moves to the layout is a question of its own for the maintainer; this change builds the layout for a receiving repository and reads the paths from one place, so that the home repository's root layout keeps working until then.

## Q-21 · K17: the runner travels in this change

asked: 2026-12-08
answer: "B — everything in one change: the runner travels in this change, not in a follow-up. LakeSwitch receives the kit only when it is complete."
answered_by: maintainer
status: answered
context: |
  Topic: the slicing of this change (spec-review row S-3).
  Intention: Q-2 says the runner travels as code and Q-13 says the model registry comes first; the registry (bead coding-harness-wq1m) is not implemented yet, so a runner inside this change makes the kit installation wait for it.
  Today: the runner reads its models from its own code.
  Repository change: this change delivers install, update, the folder layout, the gate contract and the runner under monotrope/kit/.
  Architecture change: none; the order of delivery.

In the context of a kit whose runner needs the model registry first, facing the choice between a kit without a runner now and a complete kit later, we decided that the runner travels in this change, to hand a receiving repository a complete kit in one step, accepting that implementing this change waits until the model registry is merged and that the change is large — 2026-12-08

- **[DETAIL] S-27:** specification, design and plan of this change proceed now; only the implement step waits for the merge of the model registry (bead `coding-harness-wq1m`, tracker dependency recorded). The orchestrator recommended a follow-up change and named the risk for 2026-12-21; the maintainer decided otherwise.

## Q-22 · the home repository moves to the same layout, in this change

asked: 2026-12-08
answer: "B — yes, at once, in the kit change: this repository moves to the layout monotrope/ with kit/, config/ and work/ in this change, so that it looks the same everywhere from the start."
answered_by: maintainer
status: answered
context: |
  Topic: coding-harness itself, the repository the kit comes from (Q-20, detail S-26).
  Intention: with Q-20 everything lies under monotrope/ in every project, while here everything lies in the repository root; if that stays, two layouts exist, one at home and one everywhere else.
  Today (measured 2026-12-07, run state file kit-folder-measurement.md): 145 files and 3,011 path references are affected, 2,107 of them in code across 76 code files; 25 scripts derive the repository root from their own location.
  Repository change: the files of the kit move under monotrope/kit/, the declarations under monotrope/config/, change folders, decisions, ADRs and handovers under monotrope/work/; every path reference follows.
  Architecture change: the paths are read from one central place instead of being spread over the code; the home repository has no layout of its own.

In the context of a kit that must look the same in every project, facing a home repository with everything in its root, we decided that this repository moves to the kit layout within this change and neither later nor never, to have one layout from the start and no special role for the home repository, accepting a still larger change and conflicts on every open branch — 2026-12-08

- **[DETAIL] S-28:** this replaces detail S-26. The orchestrator recommended the move after the LakeSwitch proof; the maintainer decided for the move now.
- **[DETAIL] S-29:** the move is done by one tracked, repeatable script (file moves plus the rewrite of path references), not by hand. The same script carries an open branch over: it is run on the branch before the branch is merged with the moved main. No worktree or branch with begun work is deleted or abandoned for the move (maintainer, 2026-12-08: no relevant work may be lost); a refuting case is an open branch whose changes cannot be brought onto the new layout by the script and a merge.
- **[DETAIL] S-30:** the move is the last step of this change and its own pull request: first the central path lookup, install, update and the runner under the layout for a receiving repository, then the move of the home repository. The 800-line rule counts written lines; moved files and mechanically rewritten references are reported separately.

## Q-23 · Scope before date: what holds when 2026-12-21 gets tight

asked: 2026-12-08
answer: "A — the scope goes first, the date may slip: LakeSwitch receives the complete kit with the runner. The proof starts as soon as install and runner are merged, even while the move of this repository still runs. Every handover names the estimated date anew."
answered_by: maintainer
status: answered
context: |
  Topic: the proof of the kit in lakeswitch-ai, planned by 2026-12-21 (Q-1).
  Intention: on 2026-12-08 the maintainer chose the complete solution twice — the runner travels in this change (Q-21) and the home repository moves in this change (Q-22) — and implementing this change waits for the merge of the model registry. Nine working days remain until 2026-12-21. The orchestrator's estimate, not a measurement: model registry to its merge 2 to 3 days, kit with runner including reviews 5 to 7 days, together 7 to 10 days, so the date is just reachable and has no buffer. Offered: A scope before date (recommended), B date before scope (what is finished goes to LakeSwitch on 2026-12-21, probably without the runner, against Q-21).
  Today: Q-1 names 2026-12-21 as the date of the proof.
  Repository change: none; the rule by which the orchestrator decides in doubt, and a date estimate in every handover.
  Architecture change: none.

In the context of a kit change that grew by two decisions for the complete solution, facing nine working days and an estimate of seven to ten, we decided that the scope goes before the date, to let the proof test the whole kit including the automatic phases, accepting that the proof may begin some days after 2026-12-21 — 2026-12-08

- **[DETAIL] S-48:** the proof in lakeswitch-ai does not wait for the move of the home repository (Q-22, detail S-30): it starts once the pull request with install, update, layout, gate contract and runner is merged.

## Spec review round 2 — details settled by the orchestrator (2026-12-08)

Seventeen rows (S-31..S-47), all settled here from the maintainer's answers Q-6, Q-7, Q-17, Q-19..Q-23 and the direction "no special case for one project, central solutions". The next draft is the last one: after the third review only detail lines are added to the spec.

- **[DETAIL] S-31:** a write-once template is rendered for the target, never a copy of this repository's file: the CI file is generated from the target's gate list; the hook registrations come from the agent-policy renderer with paths under `monotrope/kit/`; `.claude/agents/` receives the workflow's generic agents only (explorer, reviewer), not this repository's product agents; `AGENTS.md` is a skeleton that describes the workflow and has a marked section for the project.
- **[DETAIL] S-32:** there is no export command, and none is built. The criterion that export "remains available" and the export clauses of the list-unity criterion go; `scripts/export/manifest.yaml` goes with the unified list (Q-7). `kit install` is the one way out of the repository.
- **[DETAIL] S-33:** reading A: the gate skeleton is empty, with commented examples (Q-6). An empty gate list is not a failed install: install exits 0, prints that nothing was verified because no gate is declared, and records the target as unverified in the lock. The fixtures that prove gate behaviour declare a gate first.
- **[DETAIL] S-34:** reading B: a target is fresh when it has no `monotrope/` and none of the root work paths `plans/changes/`, `decisions/`, `docs/adr/`, `docs/journal/handover/`. An existing repository such as lakeswitch-ai still receives `monotrope/config/` and `monotrope/work/`; its root paths are never touched or moved. The difference report lists every existing root path that the reference layout places under `monotrope/work/`; a listed path missing from the report refutes the criterion.
- **[DETAIL] S-35:** the criterion on another session's ownership rules cannot go red and goes: a target has no machine-readable record of writing sessions. What stays is the refusal on uncommitted changes; the documentation says that parallel sessions are the target's own rule.
- **[DETAIL] S-36:** after an update that leaves a file undecided — a text or binary conflict, a locally kept file the new kit deletes, a kit addition over a file the lock does not record — the lock keeps that file's old base and marks it pending with the incoming version's digest; the file stays in the lock; the incoming version is written beside it as `<name>.kit-incoming`, which the lock ignores and the next clean update removes; the command exits 1 with one report line per pending file; the target's gates do not run while a file is pending.
- **[DETAIL] S-37:** reading A: the addition case means a file the lock does not record, whether or not git tracks it; "uncommitted changes" counts modified tracked files; ignored files such as `__pycache__/` count under neither.
- **[DETAIL] S-38:** content and classification come from one commit: the manifest in the selected commit's git objects. A `--ref` to a commit before this change is refused with exit 2, naming the first installable commit. Only an exact-path rule that matches no file is "missing"; a prefix rule may match nothing.
- **[DETAIL] S-39:** update writes under `monotrope/kit/` only (Q-20) and creates nothing outside it. When the newer kit needs a declaration skeleton or template the target lacks, update reports each missing path and exits 1; `kit install --missing` then writes exactly the absent files the lock has never recorded. A template the project deleted is recorded and never returns.
- **[DETAIL] S-40:** the project's declarations under `monotrope/config/`, one topic per file, each written once as a skeleton: gates — `gates.yaml` (empty, commented examples); models — `model-registry.yaml` and `model-endpoints.yaml` (the routes and the provider admission stay two authorities, as the model registry decides; no model entered); limits — `harness-limits.yaml` and `research-swarm-limits.yaml` (the kit's defaults as values the project owns); roles — `provenance.yaml` (classes without this repository's paths). `provenance.yaml` and `research-swarm-limits.yaml` leave the role `mechanismus`. The earlier "project-owned root file" for models is replaced by these paths.
- **[DETAIL] S-41:** the kit probe builds its throwaway repository through `kit install`, into `monotrope/kit/`: the home gate certifies the layout a target receives.
- **[DETAIL] S-42:** the lock and the manifest key a file by its kit-relative path (`scripts/harness.py`); the manifest names the kit root — the repository root before the home move, `monotrope/kit/` after it. Install maps a kit-relative path to `monotrope/kit/` plus that path. An update across the home move therefore sees no renamed file.
- **[DETAIL] S-43:** in the home move, files classified `mechanismus` or `vorlage` go under `monotrope/kit/`, the declarations under `monotrope/config/`, and `plans/changes/`, `decisions/`, `docs/adr/` and `docs/journal/handover/` under `monotrope/work/`. Everything else stays at the root: the home repository is a project that uses the kit, and its `bestand` scripts, `tests/test_stage2.py`, `tools/`, the other `docs/` folders, `Makefile` and `examples/` are its own files. A kit file left at the root, or a root file that still reads a moved path at its old place, refutes the criterion.
- **[DETAIL] S-44:** install and update run the target's blocking, locally placed gates through the kit's scheduler, as `make verify` does at home; hosted and drift gates are skipped by design and named as skipped; a red `report` or `advisory` gate is printed and does not change the exit status; a red blocking gate gives exit 1.
- **[DETAIL] S-45:** `--ref` is optional for update and defaults to the source's HEAD, as for install. The lock's own commit: exit 0, nothing to update. An ancestor of it, or a commit on another line of history: refused with exit 2; this change builds no downgrade.
- **[DETAIL] S-46:** the move script's fixture branch carries four cases — an edit to a moved file, a new file under a moved directory, a path reference added on the branch, a deleted moved file. "Without deleting or abandoning" is refuted when the script runs a git subcommand that removes or resets a worktree or branch; its subcommand list holds none.
- **[DETAIL] S-47:** two pull requests. The first carries install, update, the layout, the gate contract, the runner and the ADR at its path before the move; the second is the home move and carries `Closes-Bead` in its last commit. Each names the paths valid at its own head. The ADR takes number 0028: 0027 is claimed by the model registry, which merges first (0029: night launcher).

## Spec review round 3 (the last) — rows settled by the orchestrator (2026-12-08)

Fourteen rows (S-49..S-62). The eleven detail-eligible rows stand as detail lines in the spec; no draft follows. The three MAJOR rows are answered here and in the plan; the spec body stays as reviewed.

- **[DETAIL] S-49:** Reading B: the home repository's own root integrations (`AGENTS.md`, `.claude/`, `.agents/`, `.codex/`, the CI workflow) stay at the root as its project files; the role `vorlage` belongs to the template sources the kit renders from, which lie in one template directory inside the kit, and the lock's checksum of a template is taken over the rendered file written to the target.
- **[DETAIL] S-51:** Reading B: the CI template is a fixed workflow that runs the kit's scheduler over `monotrope/config/gates.yaml` when CI runs, so a gate the project declares later runs without a new rendering; it carries one job for the interpreter the gate list names and no hosted or drift jobs, and the home repository keeps its derived workflow and its drift check as its own.
- **[DETAIL] S-52:** Reading B: while any file is pending the lock keeps the old kit commit and records the selected commit beside it, each clean file carries its own new base, and a re-run at the same `--ref` looks at the pending files only; the lock's kit commit moves when no file is pending.
- **[DETAIL] S-55:** Reading A: exit 2 for a refusal comes first, then exit 1 for any open item (a pending file, an absent skeleton, template or key, a red blocking gate), and the exit 0 of an empty or missing gate list holds only when nothing else is open.
- **[DETAIL] S-56:** Reading B: "absent" means a path the lock has never recorded; a template or skeleton the project deleted is recorded, is not reported and does not change the exit status.
- **[DETAIL] S-57:** the lock records every file install writes — copied kit files, rendered templates and configuration skeletons — and each work area through a recorded README stub, so `kit install --missing` never recreates a configuration file the project deleted.
- **[DETAIL] S-58:** Reading B: a text conflict is a pending file and gives exit 1; the exit 3 of the earlier details S-9 and S-22 is replaced by this.
- **[DETAIL] S-59:** the CI template is written as `.github/workflows/monotrope.yml`, a name of its own, so a target's `ci.yml` is not in its way; an existing file of that name is kept and reported as present.
- **[DETAIL] S-60:** a travelling reader that misses a key in a project's limits file fails closed with exit 2 and names file, key and the kit's default; update reports each missing key with its default like an absent skeleton, with exit 1; no default lives in code.
- **[DETAIL] S-61:** a commit is installable when its own manifest carries the kit format version; no commit hash and no ancestry decide it, so the two source commits of the fixtures on this branch are installable.
- **[DETAIL] S-62:** this change creates `docs/adr/0028-kit-instance-boundary.md` and no other ADR file; 0027 belongs to the model registry.
- **S-50 (MAJOR) — how the probe gets the change under test into install:** the probe writes the working tree into an unreferenced commit object (a temporary index, `git write-tree`, `git commit-tree`; no branch, no ref, the user's index and stash untouched) and passes that commit as `--ref`. Install still reads git objects only, and the gate certifies the state under test, not HEAD — the fault of 2026-09-08 that `probe.py` records is not repeated. The commit is installable by detail S-61.
- **S-53 (MAJOR) — when a pending file is resolved:** the project resolves a pending file by removing its `<name>.kit-incoming` companion. At the next update a pending file without companion and without conflict markers is resolved: its base becomes the incoming version the lock's incoming digest names, and its content is the project's edit on that base. That is what the incoming digest is for. A resolved file whose kit version changes again later is merged from the new base like any other. A pending file whose companion still exists stays pending and is merged again from the old base.
- **S-54 (MAJOR) — a locally edited file the new kit deletes:** its companion `<name>.kit-incoming` is written empty and the lock marks the incoming version as deleted. The project resolves it like any pending file: deleting the file accepts the deletion; removing only the companion keeps the file, which the lock then records as local-only — outside the kit's management, never pending again, and the target's gates run. If a later kit adds a file at that path, the addition-over-unrecorded-file case applies.
