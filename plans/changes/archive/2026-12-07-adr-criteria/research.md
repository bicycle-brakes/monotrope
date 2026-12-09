---
title: "Research — adr-criteria"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-iabh
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: spike
---

# adr criteria — Research

## Topic (bead coding-harness-iabh)

> Class: spike. Maintainer, 2026-12-04 (chat): a bead with research on when a decision needs an ADR. Split out of coding-harness-il3o, which keeps the glossary.
>
> Question: which criteria decide whether a decision gets its own ADR and a decision pull request, or stays in the change's decisions.md or a bead note?
>
> Today (origin/main 85c55bbbc, 2026-12-04): 26 ADRs, all created between 2026-09-22 and 2026-11-24. docs/WORKFLOW.md asks the ADR question only for a feature and names no criteria.
>
> Proposal under discussion (Matt Pocock, skill domain-modeling): an ADR only when a decision is hard to reverse, surprising without context, and the result of a real trade-off. Alternatives: one of the three is enough; or no fixed criteria.
>
> First web research, 2026-12-04, from search summaries; the pages themselves were not read:
> - Microsoft Well-Architected: only choices that affect structure or key quality attributes, or are hard to reverse. https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
> - Nygard (2011): structure, non-functional characteristics, dependencies, interfaces, construction techniques. https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
> - InfoQ: recording every significant decision turns the ADR into an "Any Decision Record"; a separate record type for the rest. https://www.infoq.com/articles/architectural-decision-record-purpose
> - Spotify, the opposite view: write one "almost always". https://engineering.atspotify.com/when-should-i-write-an-architecture-decision-record
> - Creately: skip it when the choice is local, cheap to reverse and clear from the code. https://creately.com/creately-system-design/architecture-decision-records-adrs-templates-review/
>
> To do:
> 1. Read the five pages and correct the summary above.
> 2. Apply each set of criteria to the 26 existing ADRs: how many would still be ADRs, and would anything important have been lost?
> 3. Say where the other decisions stay findable (one index, searchable).
> 4. Propose criteria that also fit repositories that receive the kit.
> 5. Put the result to the maintainer as one question with a recommendation and two alternatives. No rule changes before the answer.

Stage-2 call, 2026-12-05: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1410 files, 6730 commits, 12 rules.

## Runner exploration — 2026-12-05

The research is complete. Here is the phase-1 report for `adr-criteria`, ready to append to `plans/changes/adr-criteria/research.md`.

---

## Research (explorer run, 2026-12-05)

### What exists today

**The ADR stock.** `docs/adr/` holds exactly 26 files, numbered 0001 through 0026 (Glob over `docs/adr/`). Their `created:` frontmatter lines range from 2026-09-19 (`docs/adr/0001-early-parallelism.md`, `0002-exclusive-coordinator-writer.md`, `0003-public-scan-naming-boundary.md`) to 2026-11-24 (`docs/adr/0026-detached-job-launcher.md`). This corrects one detail of the topic block's "Today" summary ("all created between 2026-09-22 and 2026-11-24"): the three earliest carry `created: 2026-09-19`; the acceptance of that stock in this repository is recorded separately, in `docs/journal/handover/2026-09-22-agents-md-only-and-adrs-accepted.md`. Created-date and accepted-date are two different measures; both readings exist in the tree and the topic block names only one of them.

**The form.** An ADR follows MADR 4.0.0 with house section names (Context, Decision Drivers, Considered Options, Decision, Consequences, Validation), copied from `templates/adr.md` to `docs/adr/<NNNN>-<slug>.md` (`templates/adr.md`, comment block points 1–2). Its frontmatter is `provenance: human-decided`, `review:` stays empty until merge, and the Status line states that the merge of the carrying pull request is the acceptance (`templates/adr.md` body, Status and Review lines; the rule itself is ADR 0008, `docs/adr/0008-merge-confirms-a-decision.md`).

**The admission test today.** The tree names exactly one test, and it is a question, not criteria: `docs/WORKFLOW.md`, section "Change classes, the ADR question and decision pull requests", states "Only a `feature` owes an answer to the ADR question: is this change an architecture decision that needs an ADR?" No document read for this report states what makes something an "architecture decision". Stated separately, because they are different statements: not found — my greps for criteria language ("architecture decision" as a definition, "criteria", "hard to reverse", "two-way/one-way door" near ADR) over `docs/WORKFLOW.md`, `docs/research/2026-09-30-decision-pull-requests.md`, `prompts/02-spec.md` and `scripts/check_adr_answers.py` produced no definitional match anywhere; and not there — the WORKFLOW.md section that asks the question (read in full, lines 424–519) names no criteria, and `scripts/check_adr_answers.py` states in its docstring that the gate holds "existence and format, nothing more".

**How the question flows.** The spec author proposes `adr_question: {proposed: "yes"|"no", reason: "<one sentence>"}` in the spec header (`prompts/02-spec.md`, frontmatter section). The maintainer answers through `python3 scripts/harness.py decide adr` — typed in a terminal, or recorded exactly as stated with `--change/--answer/--reason/--stated-in` (`scripts/harness.py`, module docstring and `decide_adr`/`record_adr`). The answer is written to `decisions/answers/<change>/adr.yaml` in the LakeSwitch pilot's format (`schema_version: 1`), so LakeSwitch reads it unchanged (`docs/WORKFLOW.md`, same section; `scripts/check_adr_answers.py`, ANSWER_KEYS; example `decisions/answers/harness-decide-adr/adr.yaml`). The gate `adr-answers` (entry in `decisions/gates.yaml`; `scripts/check_adr_answers.py`) holds every feature, active or archived, to an answer file that exists, has the format and names its own change; its `reason` records that the LakeSwitch pilot measured the unanswered-question failure three times. `ADR_ANSWERS_TOLERATE_CHANGE` exempts the one change being drafted (`scripts/check_adr_answers.py` docstring; `scripts/stage2.py draft` sets it). By class: `architectural` "carries its ADR already, so it is not asked"; `spike` and `bounded` are not asked (`docs/WORKFLOW.md`, the class list in the same section).

**The claims bookkeeping.** Every change, whatever its class, lists under `adr_files:` in its spec header each file under `docs/adr/` it creates, changes or removes (ADR 0014, `docs/adr/0014-a-change-claims-its-adr-files.md`; `docs/WORKFLOW.md`, "An ADR edit belongs to the change that claims the file"; `prompts/02-spec.md`). Claiming an ADR raises the interview minimum to five in any class (`docs/WORKFLOW.md`, phase-1a paragraph; gate `interview-minimums` in `decisions/gates.yaml`). A feature's answer must agree with its claim: "yes" with at least one claimed file, "no" with none.

**The decision pull request.** A pull request that adds, changes or removes a file `provenance.yaml` reserves for `human-decided` — the reserved prefixes include `docs/adr/`, `decisions/answers/`, `decisions/adoption.yaml`, `decisions/gates.yaml`, `docs/governance/regelwerk.md`, `docs/governance/quality-gates.md` and `.claude/rules/` (`provenance.yaml`, `paths:` entries, class `human-decided`) — is a decision pull request: title `decide(<scope>): …`, label `decision`, body from `.github/PULL_REQUEST_TEMPLATE/decision.md` (`docs/WORKFLOW.md`, same section; AGENTS.md house rule 8; `templates/adr.md` comment point 3). The template's body asks for "What your merge confirms" with an explicit **Undo** line (`.github/PULL_REQUEST_TEMPLATE/decision.md`).

**Where the draft comes from.** `prompts/02b-design.md`, section "The ADR draft": an `architectural` change, and a `feature` proposing or answered "yes", drafts the ADR inside `design.md` in the form of `templates/adr.md`; it becomes `docs/adr/<NNNN>-<slug>.md` in the change's own pull request.

**Amendment bookkeeping.** An ADR that amends a decided D- or O-number also adds an "Amend" row to the "Decision continuity" table of `docs/architecture/2026-09-17-omnigent-first-target.md` and an entry in `AMENDMENT_ADRS` of `scripts/check_decision_continuity.py` (`templates/adr.md` comment point 4; `scripts/check_decision_continuity.py`, EXPECTED_D D-1..D-17, EXPECTED_O O-1..O-4, AMENDMENT_ADRS mapping).

**The on-close rule.** "Lift lasting architecture decisions into an ADR under `docs/adr/`, archive the rest" (`plans/_README.md`, "Three states, three places"; the same lifecycle in `docs/WORKFLOW.md`, "Artefact lifecycle", where `docs/adr/` is marked PERMANENT, append-only).

**The empirical record of answers.** 22 answer files exist under `decisions/answers/`: 13 with `answer: 'yes'` (adr-owning-change, codex-drafts, codex-repairs, criterion-test-ledger, go-access-point, guard-test, harness-decide-adr, interview-context, loop-until-clean, pi-pin, stage2-mimo, stage2-repair, terms-expiry) and 9 with `answer: 'no'` (frontmatter-current, interview-minimums, omnigent-deny-layers, project-lock, rb-g7-merge-freshness, rb-m6-one-account, research-free-paid, template-bundle, touch-map) (grep of `^(change|answer):` over `decisions/answers/`). The earliest answer carries `answered_at: 2026-09-30` (`decisions/answers/harness-decide-adr/adr.yaml`), so ADRs 0001–0008 predate the question mechanism; the per-ADR attribution of the "yes" answers to ADR files is not recorded in one place (see "What is unclear").

**Where decisions without an ADR live today.** Five places, all read for this report: (1) `plans/changes/<name>/decisions.md`, the phase-1a interview records (`prompts/01a-interview.md`, result line and "one entry per decision"); 126 archived changes carry one under `plans/changes/archive/` (Glob). (2) The answer files themselves — the nine "no" answers are recorded decisions no ADR carries. (3) Bead notes, via `tools/bd update <id> --append-notes` then `tools/bd dolt push` (AGENTS.md, "Communication and session continuity"). (4) The living capability spec `plans/specs/<capability>/spec.md` (`plans/_README.md` table; exactly one exists today: `plans/specs/implementation-verification/spec.md`). (5) Inline rule texts: `docs/governance/regelwerk.md` (human-decided per `provenance.yaml`), the house rules in `AGENTS.md`, and the D-/O-number table in `docs/architecture/2026-09-17-omnigent-first-target.md`.

**The proposal's provenance inside the repository.** The three-part criteria proposal was recorded twice in `docs/research/`: first in `docs/research/2026-10-06-mattpocock-skills.md` (§4.2 comparison table, row "ADR": "offered when hard to reverse, surprising, a real trade-off"; closing line: "Its three-part ADR test fits phase 2's ADR question (§6.5)"), then in `docs/research/2026-11-02-mattpocock-skills-and-sandcastle.md` (skill table row `domain-modeling`: "an ADR only when a decision is (1) hard to reverse, (2) surprising without context and (3) the result of a real trade-off", verdict "Take both", with the observation "ADRs have no admission test; 23 are on main (0001-0023, 2026-11-02)"; recommendation point 4 names the criteria as proposals). The same note, section "Beads (2026-11-02)", records the bead's creation: "Glossary and three ADR criteria — new bead coding-harness-il3o, linked to the epic coding-harness-3ar and to the paraphrase step coding-harness-m1ba". The split into this spike is stated in the topic block (`plans/changes/adr-criteria/research.md`, maintainer 2026-12-04 in chat; il3o keeps the glossary).

**Reversibility language already in the tree.** Two existing passages use the same vocabulary the proposal uses, without governing ADRs: the question protocol `[DECISION] → person: irreversible · an external contract · a risk · or two plausible readings` (`docs/WORKFLOW.md`, "The question protocol"), and the gate-sorting paragraph "What is reversible is decided and written into the artefact … What is irreversible is asked … Bezos's two-way against one-way door" (`docs/WORKFLOW.md`, the section on gate checks and open decisions). The decision PR template's Undo line works with the same distinction (`.github/PULL_REQUEST_TEMPLATE/decision.md`).

### Where it lives

Everything the question touches sits in nine places: the rule text (`docs/WORKFLOW.md`, "Change classes, the ADR question and decision pull requests"), the spec instruction (`prompts/02-spec.md`), the tooling (`scripts/harness.py`, `scripts/check_adr_answers.py`), the gate list (`decisions/gates.yaml`, entry `adr-answers`), the answers (`decisions/answers/<change>/adr.yaml`), the form (`templates/adr.md`), the draft path (`prompts/02b-design.md`, "The ADR draft"), the PR body (`.github/PULL_REQUEST_TEMPLATE/decision.md`), and the amendment map (`scripts/check_decision_continuity.py`, AMENDMENT_ADRS; `docs/architecture/2026-09-17-omnigent-first-target.md`, "Decision continuity" table).

### What is unclear

- No criteria text exists in the tree — the reasons the maintainer gives live in the answer files' `reason:` fields, and no rule reads them; the gate reads existence and format only (`scripts/check_adr_answers.py`). "Not found" (no grep match) and "not there" (the WORKFLOW section, read in full, names none) are both established.
- The five external summaries in the topic block come from search summaries; the pages themselves were not read (stated in the topic block itself). Reading them is an outside-the-repository step this explorer cannot take.
- Whether the skeleton's date range (2026-09-22) and the header dates (2026-09-19 for 0001–0003) measure the same thing — created versus accepted — is unresolved; both sources are named above.
- `docs/governance/regelwerk.md` (§1) links `../adr/027-evidenz-und-provenienz.md` and `../adr/028-gate-und-guard-design.md`; no `docs/adr/0027-…` or `0028-…` exists in this tree (Glob `docs/adr/002[78]*` → No files found). Whether these references point at the origin repository's numbering is not stated anywhere read. The gate that would report such links, `docs-links`, runs at enforcement `report` (`decisions/gates.yaml`), so it does not block.
- The practical denominator for the topic's second to-do (apply criteria to the 26 ADRs): the mapping "which change produced which ADR" is not held in one index — `AMENDMENT_ADRS` maps only amendments of D-/O-numbers (`scripts/check_decision_continuity.py`), and the `adr_files:` claims sit in 126 archived spec headers. Reconstructing it means reading the archive change by change.
- `provenance.yaml` maps two trees that hold no files today: `docs/decisions/` (allowed human-decided/ai-drafted-reviewed) and `docs/glossar/` (Glob over both → No files found). Whether an ADR-criteria outcome would use the mapped-but-empty `docs/decisions/` tree is unread — no document mentions it beyond the map.

### Which files a change would have to touch

Candidate set, derived from where the question lives today — this names the carriers, not a design: `docs/WORKFLOW.md` (the ADR-question section; possibly "The question protocol", whose reversibility vocabulary overlaps); `prompts/02-spec.md` (where the proposal is written); `scripts/harness.py` (`decide_adr` shows the maintainer the question); `scripts/check_adr_answers.py` (the one reader of the answer format); `decisions/gates.yaml` (the `adr-answers` entry — a human-decided file per `provenance.yaml`); `templates/adr.md` (the form a drafted ADR follows); `prompts/02b-design.md` ("The ADR draft" section); `.github/PULL_REQUEST_TEMPLATE/decision.md` (the decision PR body, if the criteria change what a decision PR is for). A reading of the five external pages belongs under `docs/research/` (AGENTS.md: research about outside tools lives there; `provenance.yaml` maps the prefix `docs/research/`, frontmatter required).

---

**Explorer's note:** the to-do list in the topic block (read the five pages, apply the criteria sets to the 26 ADRs, index for the rest, kit fit, one question to the maintainer) stays as written — items 1–4 need either the online seats or the maintainer's answer, and item 5 is explicitly reserved for after this research.

## The five pages, read (orchestrator, 2026-12-05)

The topic's summaries came from search results. On 2026-12-05 the orchestrator read the five pages themselves through a fetch agent (all five answered HTTP 200), and corrects the summaries here.

| Source | When a decision gets an ADR | Quote |
|---|---|---|
| Microsoft Well-Architected, "Maintain an architecture decision record (ADR)", dated 2026-04-10 | only choices that affect structure, key quality attributes, or are hard to reverse; start at workload onset, append-only, supersede instead of edit | "Only include choices that affect the system's structure, key quality attributes, or are difficult to reverse." |
| Nygard, "Documenting Architecture Decisions", Cognitect, 2011-11-15 | "architecturally significant" decisions: structure, non-functional characteristics, dependencies, interfaces, construction techniques | "One ADR describes one significant decision for a specific project." |
| Pureur and Bittner, "Has Your Architectural Decision Record Lost Its Purpose?", InfoQ, 2023-10-25 | architectural means costly to reverse and shaping the solution; significant is not the same as architectural; a separate Significant Decision Record for the rest, not an "Any Decision Record" | "Just because something is time-consuming to change does not make it architectural." |
| Blake, "When Should I Write an Architecture Decision Record", Spotify Engineering, 2020-04-14 | whenever a decision of significant impact is made, each team defining significance; the diagram caption answers "Almost always!" | "An ADR should be written whenever a decision of significant impact is made." |
| Athuraliya, "Architecture Decision Records: Templates & Review Workflow", Creately, updated 2026-07-24 | a meaningful effect that is hard to revisit casually; skip it when local, cheap to reverse and clear from the code; a six-months test | "If the person changing this decision in six months would need to know the original constraints and rejected options, write an ADR." |

Correction of the topic: the summaries match the pages. The Spotify page's "almost always" is its diagram caption, and its rule names significant impact, defined per team. The Creately URL loads with a trailing slash.

What the sources share: hard or costly to reverse appears in four of five (Microsoft, InfoQ, Creately; Nygard through "construction techniques" and interfaces). Only Spotify leans toward writing one almost always. None names Matt Pocock's third test ("surprising without context") in those words, but Creately's six-months test asks the same thing.

## The criteria applied to the 26 ADRs (orchestrator's reading, 2026-12-05)

This is a reading of each ADR's title and decision, not a measurement. The test "all three" is Matt Pocock's: hard to reverse, surprising without context, and the result of a real trade-off.

- **All three hold (17):** 0001, 0002, 0003, 0004, 0005, 0006, 0008, 0009, 0010, 0012, 0013, 0014, 0018, 0019, 0020, 0024, 0026. They fix structure, roles, the decision path, the record forms or the boundaries of what runs unattended.
- **Not all three (9):** 0007, 0011, 0015, 0016, 0017, 0021 (which model drafts, reviews or repairs, or in which order), 0022 (terms expiry dates), 0023 (guard proof for test-only repairs) and 0025 (targeted check before full verify). These are real trade-offs, but a later change reverses each of them by editing one route or one rule. Several were amended within weeks (0011 amends 0007; 0015, 0016 and 0017 re-route the same phases).
- **One of the three is enough:** all 26 stay ADRs.
- **What would be lost under "all three":** nothing of substance, if the nine stay findable as answered Q-records in their changes' `decisions.md`. Today that needs a search (the explorer found no index of decisions across changes; `plans/INDEX.md` lists changes, not their decisions).

Where the other decisions stay findable (topic to-do 3): one generated list of answered Q-records across all changes, beside `plans/INDEX.md`, built by the same script. For the kit (to-do 4): the criteria are words in WORKFLOW, not code, so a receiving repository takes them unchanged; the generated list works wherever `decisions.md` files exist.

## Outcome (2026-12-06)

The maintainer answered the one question with A (chat, 2026-12-06): a decision
gets its own ADR and decision pull request only when all three tests hold —
hard to reverse, surprising without context, and the result of a real
trade-off. Other decisions stay answered Q-records in their change's
`decisions.md`, findable through a generated list. No rule changed in this
spike; the follow-up beads carry the work:

- `coding-harness-0t0l` — WORKFLOW and the interview prompt state the three tests (decision pull request).
- `coding-harness-tkd6` — a generated list of answered Q-records beside `plans/INDEX.md`.
- `coding-harness-x8q6` — how the nine routing and process ADRs move to Q-records (depends on `coding-harness-tkd6`).

The spike `coding-harness-iabh` is closed.
