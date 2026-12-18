---
title: "Workflow and model routing — phases and stages"
category: governance
status: current
created: 2026-09-05
last_reviewed: 2026-09-29
updated: 2026-12-18
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "2026-09-29"
review:
  status: pending
  approved_by: null
  approved_at: null
tags: [workflow, model-routing, agentic-coding, phases, artefacts]
---

# Workflow and model routing

> **Starting a session:** `make change NAME=<name> BEAD=<id>` creates
> `plans/changes/<name>/`, links it to a bead that **already exists**, and
> points to phase 1. In Claude Code: `/workflow-start`.
> Then: "Read `docs/WORKFLOW.md` and work at phase N."
> **Standing:** stage 1 is binding; stage 2 is active for framework content,
> by change class, since ADR 0007 (§4); stage 3 is not.
> **Language:** this file was German until 2026-09-29 and is English since, like
> every other artefact of this repository (`AGENTS.md`, house rule 1).
>
> **Not all of it is here yet.** This file came over from
> `portfolio-agentic-engineering`, and the mechanism follows it in steps
> (`AGENTS.md`, "Status: bootstrapping"). Checked on 2026-11-01 against the
> tree at `8ae99e50` with the delivery of `explorer-reviewer-agents` (bead
> coding-harness-9ll), these pieces it names are **not** in this repository:
> `scripts/validate_change_artefacts.py` and the stop hook
> `.claude/hooks/session-stop/check-tests-green.sh`.
> Supplied since the last check: the sub-agents
> `.claude/agents/explorer.md` and `reviewer.md`, the gate catalog
> `docs/governance/gate-catalog.md`, the targets `make change` and
> `make index`, and `.claude/commands/` with `/workflow-start`. Where the
> text below says one of the missing pieces does something, it describes
> the target, not this tree. Since 2026-10-05, `tests/test_repo_settings.py`
> exists: it asserts the branch ruleset (rule RB-M6); the container fence §3
> describes is not in it yet.
>
> One thing is missing on purpose and is not on that list: the brakes on the
> irreversible (force push, `rm -rf`, deploys) in `.claude/settings.json`, which
> holds the Omnigent rules, the ask rules of the merge guard (§2) and the ask
> rule on `codex` (§4), and no such brake. This repository deploys nothing, and
> a `Bash` pattern for a force push is passed by the next spelling, so they were
> left out by decision, not deferred; §3, item 3, gives the reason.

## 1 · Why

How work is done with agents in this repository, and which model gets which
phase. The cut is made so that **stage 1 is productive at once** and the later
stages sit on top of it without a rebuild.

Two decisions underlie everything.

**Harness portability.** Everything of value lives in repository files and
standard tooling: `AGENTS.md`, the artefacts under `plans/`, the phase prompts
under `prompts/`, `Makefile`, git hooks, CI. What is harness-specific —
`.claude/agents/`, `.claude/commands/`, `.claude/hooks/` — is a thin comfort
layer you throw away. Moving to another harness keeps the core; what has to be
rebuilt is the sub-agent definitions, the slash-command wrappers and the hooks.

**Deterministic outside, model in the middle.** Discovery and inventory are
mechanical. The model sits in the interpretation and design layer. Generation
and verification are deterministic again and repeatable at will. Between the
layers sit gates, and gates are not negotiated.

## 2 · The phases

Each produces one versioned artefact in the repository. **The artefact is the
handover to the next phase — not the chat history.**

| # | Phase | Artefact | Gate | Prompt |
|---|---|---|---|---|
| 1 | Explore *(by class, ADR 0020)* | `plans/changes/<name>/research.md` — eleven topics from a finder map for a `feature` or `architectural` change, one report otherwise | the `research-handoff` check for a complete swarm run, otherwise — | [`prompts/01-explore.md`](../prompts/01-explore.md) |
| 1a | Interview | `plans/changes/<name>/decisions.md` | the `interview-minimums` check — the class minimums met, or a skip record with a reason; after a research swarm every blocking or raised item answered and linked (`research_items`, `research_neighbours`; recommended items are reviewed, not required; minimums are no ceiling) | [`01a-interview.md`](../prompts/01a-interview.md) |
| 2 | Spec | `plans/changes/<name>/spec.md` | validator green, no open `[DECISION]`; after a research swarm `neighbours:` and every criterion's `*Basis:*` match the research (`research-handoff`) | [`02-spec.md`](../prompts/02-spec.md) |
| 2a | Spec review *(not for a spike)* | rows for `findings.md`, dimension `SPEC`; then the revised `spec.md` | a current review of the spec before the plan card, the final draft after round three excepted; every row worked into the spec or rejected with a reason; no open `[AMBIGUITY]`; every round beyond the third needs its own maintainer record (§4, "The spec review before the plan card") | [`02a-spec-review.md`](../prompts/02a-spec-review.md) |
| 2b | Design *(by class)* | `plans/changes/<name>/design.md` | validator green; for an `architectural` change, an ADR draft in it | [`02b-design.md`](../prompts/02b-design.md) |
| 3 | Plan | `plans/changes/<name>/plan.md` | validator green | [`03-plan.md`](../prompts/03-plan.md) |
| 4 | Implement | code + tests | `make verify` green | [`04-implement.md`](../prompts/04-implement.md) |
| 4b | Review loop *(stage 2)* | the loop rows — outside the repository until the phase-6 verdict, then in `findings.md` (`release-loop`) | a fresh run: one focused round of lens questions, then at most one free round (ADR 0030); a run started before the focused loop: rounds until a clean round or a consumed ladder — the free swarm, the Flash swarm, then the paid ladder (ADR 0021); a consumed ladder names `repair` for an open taken row and `review` once every one is repaired; a targeted check after each runner repair and each orchestrator hand repair, the full `make verify` before phase 6 | [`04b-review-loop.md`](../prompts/04b-review-loop.md) |
| 5 | Verify | test output as evidence | the stop hook blocks on a red tree | [`05-verify.md`](../prompts/05-verify.md) |
| 6 | Review | `plans/changes/<name>/findings.md` | the branch has merged `main` before the review, and the verdict holds only for the commit it saw (§3, "Pull requests stay mergeable"); no open `[AMBIGUITY]`, no open BLOCKER — `[DIVERGENT]` counts as a BLOCKER | [`06-review.md`](../prompts/06-review.md) |
| 7 | Commit | pull request | CI green | [`07-commit.md`](../prompts/07-commit.md) |

Phase 1a is **owed where a minimum stands** (maintainer, 2026-10-08): a
`feature` owes at least three distinct, substantive questions the maintainer
answered; creating or changing an ADR owes five, whatever the class — a
feature that also carries an ADR owes five in total, never the sum; a `spike`
owes the three topics or a reasoned skip; a `bounded` change owes one answered
question or a reasoned skip;
an `architectural` change owes five from its own adoption day, with or without
an ADR of its own — `decisions/adoption.yaml` records that day under
`interview-minimums-architectural`, the later of it and the gate's day below
decides, and the effective day itself stays exempt.
Until a repository records it, architectural changes keep the old rule and
the gate reports the not-adopted minimum on every run that measures one
dated after the gate's day, while an entry that is present but cannot be
read stops the measurement (exit 3). The gate `interview-minimums`
(`scripts/check_interview_minimums.py`) counts the records at the spec gate
and in `make verify`: only distinct, maintainer-answered records count, an
agent's answer, an open question and a repeated confirmation count for
nothing, and the check sees ADR paths in every diff state — committed,
staged, unstaged, untracked. The duty is prospective: a change is subject
when its spec `date` is later than the applicable adoption day. For the
architectural class minimum that is the later of the two days above; for other
class duties it is the gate day, here **2026-10-08**. The applicable day itself
and earlier stock stay exempt wherever they lie, and a subject change owes its
interview also once archived. `decisions/adoption.yaml` records the days and
`scripts/adoption.py` reads them. The record stays in its
repository; without it the gate is not measured (exit 3), and moving a day is
a decision pull request (ADR 0014).

An ADR edit belongs to the change that **claims** the file: the list
`adr_files` in the header of its `spec.md`, in every class, names each file
under `docs/adr/` the change creates, changes or removes. The gate attributes
an edit to the claimant among the changes of the diff and to nobody else,
whichever other change folders the diff touches and whatever the ADR says; the
claimant owes its five records whatever its class and date; the applicable
adoption day exempts a change dated on or before it from its class minimum.
The gate day also exempts it from the agreement of answer and claim, never an ADR edit. An edit no change of the diff claims is a
finding that names the remedy — list the file under `adr_files` in the spec
header of the change it belongs to — and so is an edit two changes claim, or
a claim that cannot be read. A subject `feature`'s answer to the ADR question
agrees with its claim: "yes" with at least one claimed file, "no" with none.
An amendment costs one header line: the amending change lists the file in its
own spec, and nothing else moves. A correct claim — one whose edit the change made — is never removed to settle
a clash; an erroneous claim, one the change's own "no" answer contradicts, is
corrected by removing it. Two claimants of one file in one diff are a finding,
and its only remedy is to split the pull request: the amendment in one, the
edit to the earlier change's folder in another.

Across all of them runs the **session handover** — it belongs to no phase but to
the end of a session; see below.

### Who decides what

The person is the **owner of the intent**, not the technical reviewer. Whether
something is built right is answered by verify, review and CI — not by them.

| Level | Example | Decides |
|---|---|---|
| **Intent** | May the import overwrite old data? · Is downtime acceptable? · external contracts, accepting a risk | **the person** |
| **Mechanics** | library, algorithm, data structure — derivable from `research.md` and `spec.md` | **the model** |
| **Detail** | a variable name, formatting, an order — revisable at will | **the agent**, with the reason in the artefact |

From this follows the separation that shapes the gates: **a phase gate checks
whether the artefact is there and complete — a machine can do that, and since
`validate_change_artefacts.py` one does.** What reaches a person is only what is
actually open. The gate becomes more mechanical, not more bureaucratic.

### The findings process

A review result is a table, not prose — its form and vocabulary, severities
(`BLOCKER`/`MAJOR`/`MINOR`) included, live in
[`templates/findings.md`](../templates/findings.md) and are not kept twice here.
Without a fixed form a review round cannot be resumed, and nobody sees whether a
finding comes from the build or from the repair before it.

Two columns carry more than they seem to. **Dimension** separates `SPEC`
(measured against the spec) from `MAINT` (a stranger's view of error handling,
edge cases and external contracts) — a spec does not see its own gaps.
**Origin** records whether a finding existed before (`base`) or was produced by a
repair round (`fix-r<N>`); two consecutive rounds whose only accepted findings
begin `fix-r` trip the review loop's repair brake and stop it for the
maintainer (ADR 0021). That is the mechanical form of what four repair
rounds showed: every defect of rounds two to four came from a rebuild, none from
a small change.

**Disagreements are recorded, not resolved.** That one reviewer flags something
and another does not *is* the information; netting it into one verdict throws it
away.

**The evidence rule.** A finding of the phase-6 reviewer or of a rung of the review loop is
taken only when a test
demonstrates it or the spec supports it; otherwise it is rejected with its
reason and stays in `findings.md` as a disagreement. This holds in every repair
round, so a finding about something the spec does not cover needs a test, or it
is rejected. A foreign reviewer's confidence is not evidence: an implementer who
takes a finding on the reviewer's word alone repairs what nobody has shown to be
broken (stage 2, §4).

### The question protocol

Every open point is sorted **before** anything is asked:

```
[DECISION] → person   irreversible · an external contract · a risk · or two
                      plausible readings of what was asked for
[GAP]      → explore  answerable from the repository → add it to research.md; do not ask
[DETAIL]   → agent    revisable at will → decide, and write the reason into the artefact
```

Whoever cannot give a recommendation has a gap in knowledge, not a decision, and
reads first. A question about mechanics put to the owner of the intent breaks
the protocol; it is not thoroughness. An earlier session failed exactly there,
asking questions that lay too deep technically to be answerable.

**One decision block a day** (maintainer, 2026-10-27). Questions and merge
requests for the maintainer are collected and put in one block at 15:00
local time, each in the protocol's form and in the order the frontier rule
below sets; work that does not depend on the answer goes on meanwhile. A
night run records a question and goes on with other work; the appetite is no
reason to park (see the last rule below).

**Which question comes next: the frontier** (bead `coding-harness-e4zd`,
maintainer, 2026-12-04 and 2026-12-06). Only a question whose prerequisites are
settled is on the frontier. Among those, the next one asked is the one that
brings the most open questions onto the frontier if its recommended answer is
taken; a tie goes to the question blocking more lanes (changes), then to the
one first dated in a bead note, an `asked:` line or a handover. A question no
one has dated yet ranks after the dated ones.

- **Yes accepts.** Every question except the ADR question is worded so that
  "yes" or "Ja", equally with "ok", accepts the recommendation and its shown
  downside. The ADR question keeps its literal meaning: yes and no answer
  whether an ADR is needed, and the answer is recorded exactly as stated.
- **Recommendation and real alternatives.** A question names its
  recommendation and up to two real alternatives; it says so when only one
  exists and invents none. Where more than two exist, it names the two
  strongest and the number omitted. A decision with no defensible alternative
  is not asked: it is recorded with its reason and shown for information.
- **The 15:00 block** is one list in that ranking, each question answerable on
  its own, with at most the first frontier question per change; one question
  at a time holds per change. A question that belongs to no change stands
  under its bead, or as its own entry if it has none. A merge request is
  listed apart from the questions and counts toward neither their ranking nor
  their cap.
- **Urgent first.** A security question, a leak-check block or a stop blocking
  every lane is still asked at once; if it has an open prerequisite, that
  prerequisite is asked first, and the two count as one question of their
  change for the one-question rule.
- **Who frames it.** A reviewer reports an ambiguity without choosing; the
  orchestrator frames the question. A bead note or a handover parks a question
  at once; it reaches the next 15:00 block once its prerequisites are settled.
- **The plan card** is a notice the maintainer may veto, not a question, unless
  it widens the scope; then it keeps its six fixed lines and its last line is
  worded so that yes accepts the wider scope.
- **The appetite never parks a lane.** When phase 4 reaches its original
  appetite, the lane goes on with a doubled appetite and the appetite question
  enters the 15:00 block for information: one line with the change, the time
  used against the appetite and what holds, needing no answer. At twice the original appetite the
  change is cut to a draft pull request that lists the open findings, and the
  maintainer decides at the merge.

The form of a question to a person is set out in
[`prompts/02-spec.md`](../prompts/02-spec.md): the goal in one sentence, the
options as **consequences** rather than mechanisms, a recommendation with its
reason, and what happens if the answer is yes (Ja, ok). That is the decision record
(MADR) in the form of a question.

**Every question carries its context** (ADR 0018). Before any options, the
question shows five short parts in this order — Topic; Intention, including
why it comes up now; Today; Repository change; Architecture change — and the
question stands last on its own line. The form is written for a reader with
ADHD, and that is the reason the rule holds for everyone, without a profile:
every question an agent puts to a person, in every harness — interviews,
spec decisions, review ambiguities, the plan card's presentation and
ordinary conversation. Plain language; an identifier or technical term is
explained at first use; an unchanged area says why it stays as it is. In
conversation the five labels are translated; in a recorded answer the shown
context is preserved faithfully in English, in the record's own `context`
field. The gate `question-context`
(`scripts/check_question_context.py`) holds every `status: answered` record
recorded on or after the repository's adoption day
(`decisions/adoption.yaml`, read through `scripts/adoption.py`) to one
non-blank `context` text value — presence only, never a grade of wording —
in live and archived changes, with or without a spec. The cut-off is each
answer's own recording day, the one em-dash date (`— YYYY-MM-DD`) that ends
its decision statement (a closing parenthetical remark may follow it); the adoption day itself is included, older answers
stay exempt and unchanged, and evidence the gate cannot read is not measured
(exit 3) instead of passing.

The interview asks the downside the maintainer accepts with every question and
records the complete decision statement at once, with the answer and its
recording day, never an invented downside. `draft` reads the selected change's
`decisions.md` through the same statement reader before its first model call
and refuses (no attempt consumed, no fallback, the file untouched) when the
file cannot be read or an answered record lacks a readable statement. Other
changes' records stay with the repository-wide gate, and the document job and
the missing-ADR-answer tolerance are unchanged.

**An ambiguity is not mechanics.** "The plan is the contract" governs departures
from an *unambiguous* contract. Where the plan allows two readings, nothing is
chosen: the note is `[DECISION]`, the rest is finished, then stop.

### The eighth movement: the session handover

The seven phases are the cycle of **one change**. The session handover runs
across it: it closes **one session**, and a session seldom ends where a change
ends. Context full in phase 4, the end of the day between spec and plan, a review
waiting overnight — each time the next reader is a session without memory.

| When | Artefact | Gate |
|---|---|---|
| end of a session, whatever the phase | `docs/journal/handover/<date>-<name>.md` after [`templates/handover.md`](../templates/handover.md) | frontmatter against `scripts/handover_schema.py`; direction, provenance and the goal's standing are required |

The same two rules hold as for the phase artefacts, for the same reason:

**The handover is the file, not the chat.** What stands only in the history has
not happened for the next session. The reason is the same as for `/clear`
between phases 3 and 4 — except that here nobody has the choice.

**Every number carries its cut-off.** A handover ages by design; it is appended
to, never overwritten. A number without a commit or a date reads, next time, as a
current measurement and is a historical one — the most common way a history
document turns into a false statement.

### Recurring jobs

A **job prompt** is a file in `prompts/` that is not a phase. It runs outside
the seven phases, for no change: a schedule or a person starts it, and it does
one bounded piece of work again and again. It names no model (its `**Model:**`
line says "none fixed"; the runner's configuration names one that
`model-endpoints.yaml` declares) and no runner, so the same text runs by hand
in any session. It writes no tracker and takes no git action of its own; what
it leaves behind goes into a pull request that a person reviews and merges. The
first one is [`prompts/research-recheck.md`](../prompts/research-recheck.md):
it re-checks one research note on the web and appends a dated addendum to it.

### The outcome test: a fresh session against the current rules

The gates check artefacts; the outcome test checks what a freshly started
session can still answer about the harness itself. An administrator runs
[`scripts/outcome_test.py`](../scripts/outcome_test.py) `questions`, hands the
printed questionnaire to one separately started, memory-free session, and
records its answers with `record`. Every run carries four attested labels —
harness, model, startup context and permitted repository access;
`--fresh-session` is the administrator's attestation, not proof of a context
reset. The baseline measures the normal working start: a new Claude Code
session with its usual start context and read access to the repository
(maintainer, 2026-11-08). The scope a run measured is carried in those labels,
and comparisons hold only between runs that recorded the same scope.

Before both `questions` and `record`, commit the tool, the question file and
every measured source, and keep those files clean; uncommitted edits to the
result history alone are allowed. Run the pre-change measurement before
starting the instruction or handover-convention edit.

Export the questionnaire to a temporary file, then save the fresh session's
submission to another temporary file. The submission must be a JSON object
keyed by question ID: each value is its answer, strings for string/directory
questions and a JSON number for the numeric question. Do not submit prose,
a list or the questionnaire itself; missing answers count as incorrect.

```sh
python3 scripts/outcome_test.py questions > /tmp/outcome-questions.json
# Hand the questionnaire to the fresh session; save its JSON answer object
# as /tmp/outcome-answers.json, then record the actual model and session labels:
python3 scripts/outcome_test.py record \
  --questionnaire /tmp/outcome-questions.json --answers /tmp/outcome-answers.json \
  --harness 'Claude Code' --model 'ACTUAL_MODEL_IDENTIFIER' \
  --context 'Usual Claude Code startup context' --access 'Repository read access' \
  --fresh-session --purpose baseline
```

For a pre-change run, replace `--purpose baseline` with
`--purpose pre-change --target AGENTS.md` or
`--purpose pre-change --target handover-convention` before editing that source.

The tool runs on demand, never on a schedule: once as the baseline at an
accepted commit, and before every change to `AGENTS.md` or the handover
convention (`--purpose pre-change --target AGENTS.md|handover-convention`).
Expected answers are derived anew from the same commit's sources at recording
time — never stored, in the questionnaire or in the history. Answers are
graded exactly: case-sensitive strings, directories up to an optional trailing
slash, the memory floor as a finite number; no synonyms, no partial credit, no
model judging another model. The primary repair identifier accepts paired
outer Markdown emphasis on both the source cell and the submitted answer;
internal identifier characters still match exactly. The fallback reader requires
exactly one versioned model identifier in the repair row's explanatory cells:
a single family word followed by a dotted numeric version, or a technical
identifier starting with a letter, containing a digit and a hyphen, underscore
or slash (for example, `Example 1.2` or `vendor/model-1`). The surrounding prose
and position of the identifier do not matter; missing or multiple matches
leave the source unread. The instruction-file answer is the replacement
filename explicitly named by the opening declaration containing "is the only
instruction file" and "would silently replace it"; the source file's own
basename is not the answer. `record` exits 0 at eight of eight, and 1 when
the run was measured with incorrect answers — a low score is evidence, not a
failed implementation. Exit 3 means **not measured**: an unreadable or
conflicting source, a stale snapshot, malformed input or an unwritable history
appends nothing and must never be read as a score. The history,
`docs/research/outcome-test-results.jsonl`, keeps one dated, commit-bound JSON
line per run with the four labels, score and eight correct/incorrect verdicts,
never answer texts. Full submitted answers stay outside the repository in
`$XDG_STATE_HOME/coding-harness/outcome-test/<run-id>.json` (default:
`~/.local/state/coding-harness/outcome-test/<run-id>.json`), with private file
permissions. Both input files (`--questionnaire` and `--answers`) and the
state directory must be outside the measured repository; paths resolving
inside it through symlinks are refused. This keeps earlier answers out of the
next session's repository reading scope. Answers are archived only after a
successful history append, under the same lock; an archive failure rolls that append back. A refused append may leave
an empty history file, but retains no new submission, so the same questionnaire
can be retried with corrected answers. Foreign sessions still start through
[`scripts/stage2.py`](../scripts/stage2.py); this tool starts none.

### The five rules that make the difference

**`/clear` between phases 3 and 4.** The plan is a file. Whoever implements it
does not need the planning context, only `plan.md` and `spec.md`. Fresh context
beats continuity. From about 60 % context use, start a new session anyway.

**Never plan what one sentence describes.** A typo, a rename, an obvious fix: do
it. Otherwise the phase overhead eats the benefit, and the workflow is
experienced as bureaucracy instead of a tool.

**The plan is the contract.** Where the implementation departs from it, the plan
is *revised* — never silently overwritten. The agent stops and reports: expected
/ found / why it matters / what now. A departure that lives only in the code is,
at the next reading, no longer a departure but the plan.

**A gate is sensible, proportionate and more than an end in itself.** Its
checklist stands once, in
[`gate-catalog.md`](governance/gate-catalog.md#before-enabling-a-gate)
— not kept twice here, with a gap that has cost this file once already. Only the
gates of phase 2 and phase 3 are pure presence checklists — *is it there?* —, run
as one line that ends with the next step, by `validate_change_artefacts.py`.
Phase 4 asks `make verify` (red is red), phase 5 the stop hook, phase 6 the
comparison against `spec.md`, phase 7 the CI — four verdicts, not presence
checks: a red run is not "not there" but the gate taking hold. Open decisions
are something else: sort first, then ask. What is reversible is decided and
written into the artefact with its reason; the veto is one word. What is
irreversible is asked — as a question with a decision aid, in the form from
[`02-spec.md`](../prompts/02-spec.md). None of this is invented here: Stage-Gate
(Cooper) gives every gate the option *kill*, PRINCE2 steers by exception within
tolerances set in advance, and the reversible/irreversible distinction is Bezos's
two-way against one-way door.

**Texts for people carry their own meaning.** A question, a finding, a pull
request text, a commit body is read by someone who did not see the session and
does not have the artefacts open beside it. Bead ids, spec items and invariant
numbers are the writer's shorthand — a trailing aside in parentheses, never the
carrier of the sentence. The test: a sentence that makes sense only with
`plan.md` beside it is rewritten. That is Nielsen's second and sixth heuristic —
the user's language, recognition rather than recall — and the form of the
question is that of the decision record (ADR/MADR): context, options with
consequences, a recommendation.

### Artefact lifecycle

```
plans/specs/<capability>/spec.md          LIVING      — what should hold today
plans/changes/<name>/                     ACTIVE      — one change in flight
plans/changes/archive/YYYY-MM-DD-<name>/  HISTORICAL  — closed
docs/adr/NNNN-title.md                    PERMANENT   — append-only
```

Two separate status fields: `status` moves when the project decides;
`implementation_status` when the code moves. One field for both cannot say
whether an accepted spec is still unbuilt or whether built code rests on a
withdrawn spec — and those are exactly the interesting cases.

On close: the delta into the living capability spec, permanent architectural
decisions as an ADR, the rest into the archive. **An implemented feature spec
does not stay as a living document** — the code and the git history are the
truth. Details in [`plans/_README.md`](../plans/_README.md).

The **rule against making a second one** stands verbatim in `AGENTS.md`, because
an agent does not necessarily read `plans/_README.md`: before an artefact is
created, search with `rg` first; where one exists, it is updated. `make
staleness` checks the consequences — missing frontmatter, contradictory status,
done and never archived, one-sided supersession.

### Change classes, the ADR question and decision pull requests

Every change says in its spec header what kind of change it is — `class:`,
one of four:

- `spike` — answers a question; its output is a recommendation.
- `bounded` — changes an existing, readable flow without deciding anything new.
- `feature` — a self-contained deliverable that changes what the system must
  do or how it is checked.
- `architectural` — a new subsystem or a break of an interface; it carries its
  ADR already, so it is not asked.

**The design phase 2b goes by class** (decision D-14,
`prompts/02b-design.md`): an `architectural` change always runs it; a `feature`
runs it or says in one sentence of its `spec.md` why not; a `bounded` change
and a `spike` never run it. Nothing checks this until the change-artefact
validator lands (bead coding-harness-jc3); the review before the merge holds
it.

**The interview goes by class too** (maintainer, 2026-10-08): a `feature`
owes at least three distinct, substantive questions; creating or changing an
ADR (one it claims under `adr_files`) raises the debt to five in whatever class the change carries; a `spike`
owes its three topics or a reasoned skip; a `bounded` change one answered
question or a reasoned skip. An `architectural` change owes five answers after
its effective adoption day, whether or not it edits an ADR; the day itself is
exempt. What the gate counts and what the review judges
stands in §2, the paragraph after the phase table.

**Only a `feature` owes an answer to the ADR question:** is this change an
architecture decision that needs an ADR? The spec author proposes, in the same
header: `change: <folder name>` and `adr_question: {proposed: "yes"|"no",
reason: "<one sentence>"}` (`prompts/02-spec.md`). The proposal only proposes.
The maintainer answers, and the answer lives in
`decisions/answers/<change>/adr.yaml`, in the format of the LakeSwitch pilot
(`schema_version: 1`), so LakeSwitch reads it unchanged.

There are two ways to answer, both through `python3 scripts/harness.py decide
adr`:

1. **Typed in a terminal** by the maintainer: the command shows each open
   question with its title, anchor and proposal, takes `y` or `n` and a
   one-sentence reason, and asks for three explain-back lines at the end.
2. **Stated in the conversation**, and recorded by the agent exactly as stated,
   one change per run: `--change <name> --answer yes|no --reason "<English
   sentence>" --stated-in "<where the maintainer said it>"`. The source goes
   into the commit message, not into the answer file.

Either way the command writes the answer files and a commit message, and
stages, commits and merges nothing. The gate `adr-answers`
(`scripts/check_adr_answers.py`, in `decisions/gates.yaml`) holds every
feature, active or archived, to an answer file that exists, has the format and
names its own change.

**A decision takes effect when the maintainer merges its pull request**, or
asks an agent in the conversation to merge it. There is no commit signing in
Coding Harness (ADR 0008, 2026-09-30). A pull request that adds, changes or
removes a file `provenance.yaml` reserves for `human-decided` — an ADR, an ADR
answer, the rule set — is a **decision pull request**: its title is
`decide(<scope>): <the decision as a statement>`, it carries the label
`decision`, and its body begins with the block from
`.github/PULL_REQUEST_TEMPLATE/decision.md` — what is decided, that the merge
is the confirmation, what it confirms, the options and what follows. Every
other pull request takes `.github/pull_request_template.md`, whose first lines
say that nothing is decided. How an agent merges on request is in
`prompts/07-commit.md`, "The merge".

What this does not do:

- The gate holds existence and format only. It cannot see who wrote an answer
  or who merged it.
- Agents act under the maintainer's GitHub account, so nobody can tell from
  GitHub who pressed merge. The merge rule is a rule, not proof.
- The ask rules in `.claude/settings.json` are a brake against an accidental
  merge, not a lock. Since the night-stall-guard change (2026-11-09) they match
  precisely instead of naming `merge` anywhere in the command: the direct
  `gh pr merge` forms with their repository-flag placements, a REST call with
  an explicit PUT method on the `repos/<owner>/<repo>/pulls/<number>/merge`
  endpoint, the inline `mergePullRequest`, `enablePullRequestAutoMerge` and
  `enqueuePullRequest` GraphQL mutations passed as `-f query=…` or
  `--raw-field query=…`, the GitHub MCP merge tool, `gh alias set`, and a push
  to an unprotected `main`. A status read that only names merge fields
  (`mergedAt`, `mergeable`, `mergeStateStatus`, `isInMergeQueue` — the query
  shape of the 2026-11-08 incident) does not prompt. The list is still matched
  against the command's text, and other spellings pass it: `curl` against the
  API, the web page, `gh` run through `sh -c '…'`, by an absolute path or from
  a script file, a flag of the merge moved before `merge`
  (`gh pr --squash 54 merge`), a GraphQL merge mutation read from a file
  (`gh api graphql --input <file>` or `-F query=@<file>`), a REST merge call
  without the explicit PUT (`gh api` defaults to GET, and to POST once `-f` is
  present), and an alias set by `gh alias import` or by editing gh's own
  config file.
- Nothing checks that the class is right, that a claimed ADR file exists, or
  that a decision pull request carries its label and block. The review
  before the merge holds them.
- The upgrade, if an agent is ever found deciding on the maintainer's behalf:
  agents under a bot identity of their own, and branch protection that asks for
  an approval by someone other than the pusher.

## 3 · Stage 1 — only Claude Code, only Anthropic

### What stands in the repository for it

| Piece | Where | What it does |
|---|---|---|
| Instructions | `AGENTS.md` | the one source and the only file; Claude Code reads it itself since 2.1.277, no `CLAUDE.md` beside it |
| Artefacts | `plans/` | `specs/` · `changes/` · `changes/archive/` |
| Phase prompts | `prompts/` | independent of the harness |
| Entry commands | `Makefile` | `change` · `verify` · `gates` · `test` · `staleness` · `index` |
| The call | `scripts/new_change.py` | creates the change folder; requires an existing bead, creates none |
| Hygiene | `scripts/plans_registry.py` | `--check` reports, `--index` writes `plans/INDEX.md` |
| Sub-agents | `.claude/agents/explorer.md`, `reviewer.md` | read-only, model pinned |
| Stop hook | `.claude/hooks/session-stop/check-tests-green.sh` | blocks the end of a turn on a red tree |
| Enforcement | `decisions/gates.yaml` | **the one gate list** (D-10); `.github/workflows/ci.yml` is generated from it |
| Decisions | `scripts/check_adr_answers.py`, `scripts/harness.py`, `.github/PULL_REQUEST_TEMPLATE/decision.md` | the gate `adr-answers`; `decide adr` records the maintainer's ADR answers; the decision pull request's block |
| Interview | `scripts/check_interview_minimums.py` | the gate `interview-minimums`: counts counted interview records per class at the spec gate and in verify, sees ADR paths in every diff state, compares per context — first parent on the main line (a `main` checkout or the hosted main-line run), else the merge base; a detached HEAD at `origin/main` is not measured and exits 3 — attributes an ADR edit to the change that claims it under `adr_files` (ADR 0014) — subject after the adoption day of `decisions/adoption.yaml`, here 2026-10-08 |
| Question context | `scripts/check_question_context.py` | the gate `question-context`: every `status: answered` record recorded on or after the adoption day keeps the context that was shown with it in its own `context` field — presence only, in live and archived `decisions.md`, with or without a spec; the cut-off is each answer's own recording day, read from the one em-dash date (`— YYYY-MM-DD`) that ends its decision statement (a closing parenthetical remark may follow); the adoption day itself is subject, older answers stay exempt, unreadable evidence exits 3 (ADR 0018) |
| Criterion tests | `scripts/check_criterion_ledger.py` | the gate `criterion-ledger`: every test a plan's `## Criterion ledger` names is defined, every criterion of the spec has an entry, a not-yet-written entry stands only while the change is live; ledgers stay held after archiving, and archived plans without one are exempt only when dated before the adoption day this repository records for the gate — the `criterion-ledger` entry of `decisions/adoption.yaml`, here 2026-10-29 (ADR 0013, ADR 0014); moving that cut-off date is a governance act — a decision pull request, never a drive-by edit of the gate |

### Verification runs through git and CI, not through the harness

```bash
make verify     # local gates, unprotected first; stop protected work on a blocking failure
make gates      # what the CI runs, read from decisions/gates.yaml; a `writer` gate is marked
make staleness  # hygiene of the plans/ artefacts
make index      # regenerate plans/INDEX.md
```

`make` holds **no list of its own**. It calls `scripts/verify_all.sh`, which asks
`scripts/ci_gates.py`, which reads `decisions/gates.yaml` — the same file
`ci.yml` is generated from, and a hand edit of `ci.yml` fails the `ci-drift`
gate. A second list is the reason local runs and CI drift apart — not its
symptom.

Local verification runs unprotected gates first. If one fails blocking-red,
other unprotected gates still run and no protected gate starts. Protected gates
include minute-cost gates and gates explicitly requiring admission. In the protected
phase, the first blocking failure stops the run. The report names selected gates
that did not run; a red run is therefore not a complete check. Hosted CI and
`--ci` continue through all selected gates.
See the [gate catalog](governance/gate-catalog.md) for costs and enforcement.

CI runs on pull requests (a superseded run is cancelled) and on pushes to
`main`, under Python 3.12; a branch without a pull request gets no hosted run,
and the schedule runs only the drift gates.

**One admission per user and machine, two slots by default** (beads
coding-harness-p6mu, coding-harness-u1ha). Only protected work enters it:
before its protected gates, the shared scheduler hands the run to
`scripts.verify_lock` — protected work of one user on one machine shares
`${XDG_STATE_HOME:-~/.local/state}/coding-harness/`
across repositories and worktrees, so independent protected checks reserve
one of two machine-wide admission slots instead of serialising. At most two
protected admissions are live machine-wide; each is independent, with its own
memory and disk waits and its own ownership lifetime. `HARNESS_VERIFY_SLOTS` selects
`1` or `2` per entry (default `2`, exact strings only — any other value
refuses the entry before protected work, naming the setting), is forwarded to
local child processes, and stays outside the foreign-model environment
allow-list. Effective capacity is the minimum of the settings of all live
holders and the head live waiter: a `1` entry admits alone, after every other
holder has drained. The admission does not serialise the rest: the seconds
gates and the runner's full-mode preparation (formatting, its cheap checks)
run in every lane at once. The [seconds-gate audit](../plans/changes/verify-cheap-before-admission/seconds-gate-audit.md)
records why that is safe today and what it did not measure; free disk space
is checked at the admission only, not by these (see the disk floor below).
Before the two-slot change (bead coding-harness-u1ha) the admission
held one exclusive machine-wide lock and serialised protected checks, as the
three-lane trial had shown necessary at the time; that lock remains the
compatibility path — an older checkout still takes it exclusively, updated
holders share it, and an older checkout's live queue entry keeps its place at
the head of the shared queue. Waiters are admitted in registration order; a
dead waiter never blocks the queue. While waiting, an entry logs its wait
immediately and every five minutes, naming each occupied slot and its
holder's process id, command and start time — or explicitly that a holder is
unavailable — without exposing ownership tokens. A nested protected entry — a
check descended from a live admission — carries
`HARNESS_VERIFY_LOCK_HELD=<holder-pid>` and reuses its ancestor's admission
instead of deadlocking on it when the descendant uses updated code (or an updated
descendant uses a legacy admission). An older checkout inside a new admission
cannot validate the new marker and may wait for its own ancestor. A stale or unrelated marker uses ordinary
admission, and one process holds at most one independent admission — a second
request while holding or acquiring one is refused promptly. After the lock,
each admission reads the system's free memory at that instant; a second reading
need not include the first run's eventual peak. Each run retains the unchanged
worker count, so two runs can use twice that count in total. Each admission reads
free memory (macOS
`memory_pressure`'s system-wide free percentage, Linux `MemAvailable` over
`MemTotal`) and waits, rechecking every 30 seconds, while readings sit below
the floor — 25 percent by default, or `HARNESS_VERIFY_MEMORY_FLOOR` as a
finite percentage in `[0, 100]`, equality admitting. Readings below the floor
for 60 minutes from the first low one refuse the entry, naming the floor and
the last reading; a reading that cannot be taken is logged and the entry
proceeds. After the memory gate a second gate, the disk floor, checks the free
space available to the invoking user on the filesystem of the admitting
process's working directory (not of a `--root` on another volume): 5 GiB by
default, or `HARNESS_VERIFY_DISK_FLOOR` as a finite number of GiB of at least 0,
equality admitting, passed on to local child checks. It otherwise behaves like
the memory floor — the same 30-second rechecks, each logging the reading and
the floor, the same 60-minute bound counted from the first low disk reading,
the same exit statuses (3 for a sustained low reading, 2 for an invalid
override), an unreadable reading admitting, a nested entry reading nothing.
The disk is not watched after admission and nothing is freed.
Unusable state — a substituted or unwritable lock, holder or queue
file — refuses the entry before any protected work instead of running
unlocked. Ownership ends only when the protected work and its children stop,
including on failure, cancellation and signals; a holder's configured
capacity stays reserved until its last inherited lock descriptor closes, so a
dead supervisor's children keep the machine's capacity honest. The queue,
memory and disk waits consume no runner step limit and no pytest proof's execution
timeout; the configured limits still bind the executing check. Hosted CI is
untouched: its gate steps never enter the runner's shell path, and nothing
disables admission because CI is set.

Verification durations are appended locally to `verify-duration.jsonl` in
that shared state directory. Each run records gate and execution durations,
outcomes, revision, configuration and machine context; admission wait is
reported separately, with inherited waits marked as reused. Read summaries
with `python3 -m scripts.verify_duration report`, or inspect one run with
`python3 -m scripts.verify_duration report --run <run-id>`. Interrupted runs
remain incomplete, and malformed rows are diagnosed. Unusable measurement
storage warns without changing gate execution or verdicts; raw history stays
outside Git.

The stop hook is the comfort layer, not the enforcement. It runs only when
Python was touched since `HEAD`: a hook that costs a minute when nothing has
happened is switched off within a week — and a switched-off hook is worse than
none, because the registry keeps counting it as protection.

### The run report (`make report`)

`make report` prints one local, read-only snapshot: per active `plans/changes/`
folder (or only `make report CHANGE=<name>`), the measured attempt rows of the
plan's `## Time used` section with the recorded time against the opening plan
card's `Appetite:` line, the calls `findings.md` records as call evidence, and
one live block with runner and verification processes (`scripts/stage2.py`
invocations, `make verify`, `scripts/verify_all.sh`) and memory figures
(macOS `memory_pressure`, `vm_stat`, `hw.memsize`; Linux `MemAvailable`,
`MemTotal`, `Zswap`). The direct form is `python3 scripts/run_report.py
[--change NAME]`; the default root is the checkout the script lives in.

The measured rows have one writer, `scripts/time_records.py` (bead
coding-harness-v6vk): the runner's persistence, the `harness.py time-log`
command and this reader share the one fixed format — `<start>–<end> UTC,
<seconds> s — <verb> · attempt <n> · route <r> · model <m> · accepted|rejected
· measured by the runner`. The retained marker names the shared machine
writer, not an extra model invocation; a span an interactive session logs
itself carries `route orchestrator`. The seconds are the explicitly measured
duration the caller supplies — never a difference computed from the
timestamps — and a span across midnight carries its end date. The reader
counts records only through the shared parser. Blank lines, headings and code
fence markers are skipped; other non-record lines below the heading stay
unread and visible as `unread lines: N`.

It is a snapshot to read before a verify-bearing step, **not a gate** — it
never enters `make verify`. It warns, and only warns: when the recorded time
has reached half the card's appetite (rejected attempts count; the boundary is
inclusive), and when available memory is below 25 percent. It starts, stops
and locks nothing. What it cannot read, it names: an unreadable time record is
counted (`unread lines: N`) and marks the subtotal incomplete instead of
guessing a duration; a missing section or unreadable plan is `time not read`,
never zero; an unreadable card is `appetite not read`, never a fabricated
ratio; a failing source (`ps`, a memory command, `meminfo`) is `not read`
while the rest of the report stands. It writes nothing and runs no model,
tracker or network call.

### Model routing

| Phase | Model | Why |
|---|---|---|
| 1 Explore | **Haiku 5.5** | much input, little output, no deep reasoning; the runner starts the phase (§4) with it for a `bounded` change or a `spike`, and a `feature` or `architectural` change gets the swarm (ADR 0020) |
| 1a Interview | **Opus 5.5** | the questions are the work, and there are few of them |
| 2 Spec | **Opus 5.5** | effort `xhigh`; the highest reasoning demand, little output; where the runner drafts (§4), `gpt-6.1-terra` at effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py) writes it instead |
| 2a Spec review | **Opus 5.5** | a fresh context that does not know the author's reasoning; where the runner starts it (§4), a headless Claude Code call |
| 2b Design | **Opus 5.5** | effort `xhigh`; the same demand as spec and plan; where the runner drafts (§4), `gpt-6.1-terra` at effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py) writes it instead |
| 3 Plan | **Opus 5.5** | effort `xhigh`; an error here is the most expensive in the whole run; where the runner drafts (§4), `gpt-6.1-terra` at effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py) writes it instead |
| 4 Implement | **Sonnet 5.5** | effort `medium`; a solid worker given a clear plan; the runner starts the phase (§4) with it, and one fresh writable Codex session follows a failed post-run check, unless the attempt stopped with a complete stop report (exit 4, §4) |
| 5 Verify | — | deterministic |
| 6 Review | **Opus 5.5** | finds what Sonnet misses, and reads the code a change calls instead of trusting its docstring; for a `bounded`, `feature` or `architectural` change the runner starts it (§4) |
| 7 Commit | **Haiku 5.5** | cheap and sufficient |

**No Fable** (maintainer, 2026-10-06): no phase runs on Fable 5.1; Opus 5.5
takes its places — the interview, the escalation below and the fallback of
stage 2 (§4). **Where stage 2 applies (§4), the spec, design and plan rows leave this table:** where
the runner drafts (§4), Codex writes them instead. The runner starts spec review
on Opus 5.5 as a headless call; explore uses Haiku and implement starts with Sonnet. The rows above stay what runs
wherever the runner does not start a phase — a `spike`'s reviews, and every
phase until the runner starts it.

Switch with `/model sonnet`, `/model opus`, `/model haiku`. The alias
`opusplan` runs Opus while planning and switches to Sonnet for execution.

**Spec and plan on Opus 5.5 at effort `xhigh` by hand** — a spike, or Stage 2
off (maintainer, 2026-09-29, for the whole repository; until then both ran on
Fable 5.1); where the runner drafts (§4), Codex writes them instead — the
default since ADR 0016. In a session: `/model` and `/effort xhigh`; for a
phase run as its own session:
`claude --model claude-opus-5-5 --effort xhigh`. A sub-agent takes its effort
from its definition's frontmatter (`effort: xhigh`), not from the call that
starts it, and a new definition is read only when a session starts.

**Spec review and review on Opus 5.5 for every change** (maintainer,
2026-09-30 and 2026-10-06, for the whole repository; ADR 0016 moved the spec
review off Codex on 2026-10-12, and phase 6 left Codex on 2026-12-15). From
2026-09-29 both ran on Fable 5.1, and before that on Opus 5. An interim routing
put both on Opus 5.5 from 2026-09-30 until stage 2 was live; the merge of ADR
0007 ended it for `bounded`, `feature` and `architectural` changes, whose phase 6
Codex gave until 2026-12-15. Where the runner drafts (§4),
the spec's author is Codex or GLM 5.3 and the review reads another vendor's
error profile; where a person writes the spec by hand — a spike, or Stage 2
off — the author is Opus 5.5 itself, so what stays independent is the fresh
context, not the error profile.

**Implement on Sonnet 5.5 at effort `medium`, wherever the runner does not start
the phase** (maintainer, 2026-09-30; until then Sonnet 5; §4 starts the phase with
Sonnet 5.5, followed by one fresh Codex retry after a failed post-run check). In a session: `/model sonnet` and `/effort
medium`; for a phase run as its own session: `claude --model claude-sonnet-5-5
--effort medium`.

**The spec review improves the spec first.** The spec's author works each 2a
row into `spec.md` (or rejects it with a reason) before phase 3, and a spec
changed that way is reviewed again until a current review settles the rows or
three rounds have run (a further one only by a maintainer record; §4, "The spec review before the plan card"); the revised
spec is the one yardstick for plan, code and review (`prompts/02-spec.md`,
"After the spec review"). **One reviewer for both:** since ADR 0016 this holds
for a `spike` only — a routed change's phase 6 is a fresh Opus 5.5 call that
first checks that each 2a row arrived in the revised `spec.md`. A recorded
Codex 2a session (`Reviewer session: codex <id>` in `findings.md`) is no longer
resumed since 2026-12-15 (§4). The phase-6 call measures the code against the
revised spec. It still never saw the
author's reasoning, and passing the spec in 2a is no argument in phase 6.

**Cost logic.** The expensive models run only in the phases with little output.
The token-heavy part runs on Sonnet — the model the runner starts (§4) for
phase 4 as well.

**Check after setup.** There are reports that the `model:` field in sub-agent
definitions is ignored and sub-agents run on the parent model. Look once with
`/status` — otherwise exploration is billed at Opus prices.

**Escalation.** After two failed review rounds, move up to Opus 5.5. For
rebuilds over ~200k tokens and for code touching security or concurrency, start
on Opus 5.5.
After a passed review, back to the model §3 or §4 names for phase 4.

### What deliberately does not happen in stage 1

No `ANTHROPIC_BASE_URL`, no router, no gateway. No framework overlay —
understand the bare process first. No deep sub-agent nesting. No embedding or
graph index: `rg` plus good naming plus the generated `plans/INDEX.md` carry a
repository up to about 50,000 lines.

**Corrected on 2026-09-06:** this paragraph used to forbid worktrees and
parallel work. Both were wrong. `bd worktree create` is a command of the
tracker, and its own help names *"multiple agents or features"* sharing one bead
database as its purpose; several worktrees hang off this repository's main
checkout — `git worktree list` gives the number, and it does not belong in a
doctrine. A rule that forbids what the tool offers and the practice does daily
is not followed — it is read past, and the rest of the paragraph with it.

### Tracker commands

Use `tools/bd` for every tracker command; house rules 2–4 in `AGENTS.md`
govern tracker ownership and the order of tracker and git pushes.

```bash
tools/bd ready              # open, unblocked work
tools/bd show <id>          # detail view
tools/bd create "title" -d "description" -p 1
tools/bd update <id> --claim
tools/bd close <id> --reason="…"
tools/bd prime              # full tracker context for a session
tools/bd dolt push          # push tracker data to origin (refs/dolt/data)
```

### Worktrees — one per change

Written 2026-09-29 from D-5 (worktrees in the repository, through the tool's own
mechanism), ADR 0006 (parallel work, one worktree per session) and the
measurement of 2026-09-23 (`docs/research/2026-09-23-worktree-tracker-writes.md`).
The same rule holds in `lakeswitch-ai`, with the differences its
`docs/workflow.md` §9 lists.

1. **One change, one bead, one branch, one worktree, one session.** Two sessions
   never share a worktree, and nobody switches the branch of the main checkout
   while another session runs.
2. **In the repository, under `.claude/worktrees/<name>`.** That directory is in
   `.gitignore` already, and it is where Claude Code puts its own worktrees
   (`claude --worktree <name>`, and a sub-agent's `isolation: worktree`). By
   hand: `git fetch origin && git worktree add -b <branch>
   .claude/worktrees/<name> origin/main`. `bd worktree create` works as well but
   writes the worktree's path into the tracked `.gitignore`, which is one more
   change in the diff. Sibling directories beside the repository are retired
   (D-5); worktrees that still sit there are finished and removed, not moved.
3. **Set up on creation.** The versioned hook `.beads/hooks/post-checkout`
   runs `make venv`, `bash tools/pi/install.sh` and two checks (the venv imports
   `yaml`, `tools/pi/pi --version` equals the pin) in the foreground when
   `git worktree add` creates a worktree, bounded by
   `HARNESS_LANE_SETUP_TIMEOUT` (default 600 s). It runs only for a trusted
   state: the checked-out commit is on `origin/main`; otherwise it
   skips and names the deliberate command `bash .beads/hooks/post-checkout
   --lane-setup`, which also reruns a failed setup. `HARNESS_NO_LANE_SETUP=1`
   skips it. Output: `lane setup: start`, one `LANE SETUP FAILED:` line per
   failure, then `lane setup: ok` or `lane setup: failed (N checks)` and the
   log path (`lane-setup.log` in the worktree's Git directory).
   The environment is also a precondition of every commit: in a framework
   worktree where the stamp script exists, the commit hook refuses a commit
   without an executable `.venv/bin/python`, also when lane setup was skipped
   (`HARNESS_NO_LANE_SETUP=1`, or a commit that is not on `origin/main`); run
   `make venv` there first ("The commit hook stamps held documents").
4. **Always from a freshly fetched `origin/main`.** A worktree on a stale base
   produces a pull request that is behind before it opens.
5. **The tracker needs nothing.** `tools/bd` in a worktree finds the main
   checkout's tracker through the shared git directory — no variable, no
   redirect file, no copy. Concurrent writers lose nothing and a contested
   claim has exactly one winner (measured 2026-09-23 with bd 1.3.0). Who may
   write is house rule 4: the first writing session writes the tracker; every
   other session claims its one bead with `tools/bd update <id> --claim
   --actor <session>` and leaves its handover comment on that bead, nothing
   more. After tracker writes: `tools/bd dolt push` first, `git push` second.
6. **Omnigent starts inside the worktree.** Omnigent runs Claude Code as its
   authors intend (`omnigent claude --use-native-config`, ADR 0006); the session
   is started from the worktree's directory, so its hooks, its
   `.claude/settings.json` and `tools/bd` all resolve there. Omnigent's own
   tools reach the session as `mcp__omnigent__<tool>`, and neither Claude
   Code's path rules, the hooks on its file tools nor Omnigent's own Claude Code
   hook see what they do. Each one that writes, runs, spawns or changes state is
   therefore denied by name in `.claude/settings.json`; the read-only ones stay
   usable, except one that may send the task text to a routing judge
   (`sys_advise_models`), which the user is asked about each time
   (`permissions.ask`; decision of 2026-09-29). The one list, with a reason per
   tool, is `scripts/omnigent_policy.py`. Read-only tools stay usable.
   The default policy in `tools/omnigent/` is the second layer, rendered from
   that same list. It refuses the denied ones and asks about the asked one
   server-side for every Omnigent session on the machine. The
   maintainer installs it, and nothing here depends on it alone (ADR 0006); as of
   2026-09-29 it is built but not installed. Omnigent's bridge runs its own
   `sys_os_*` tools without any policy while its relay does not advertise them,
   and there only the rule in `.claude/settings.json` holds. Not yet measured: whether `omnigent claude`
   started inside a worktree keeps that directory as the session's working
   directory in every case.
7. **After the merge, the worktree goes.** `git worktree remove
   .claude/worktrees/<name>` and the branch with it. A worktree nobody works in
   is a place where a later session finds an old state and takes it for the
   current one.

Isolation between sessions is a working agreement, not a wall: worktrees share
git's refs, hooks and configuration (`docs/architecture/2026-09-17-gap-analysis.md`).
What really does not happen is simultaneous writing *to the same change* — that
is not a tool question but a division of work.

**What isolation consists of here** — three things, no fourth:

1. **The worktree.** Separates the files. One `git worktree add` per change;
   what goes wrong there does not touch the main checkout.
2. **The harness's sandbox.** Separates execution. It is a property of the
   environment, not an artefact in this repository — there is nothing to
   install and nothing to configure.
3. **`permissions.deny` in `.claude/settings.json`.** It holds two things:
   Omnigent's writing tools (item 6 above) and
   `Edit(//**/.omnigent/config.yaml)`, so no session rewrites the policy that
   holds them. The template's brakes on the irreversible — production deploy,
   `bundle destroy`, force push, `rm -rf`, writes under `docs/decisions/` — are
   not in it: this repository deploys nothing, has no `docs/decisions/`, and a
   `Bash` pattern for a force push is passed by the next spelling. Deny survives
   every permission mode, `bypassPermissions` included. An `Edit(…)` rule reaches
   Claude Code's file tools, the file commands it recognises in `Bash` (`sed`,
   `tee`) and redirect targets (`>`, `>>`), not a program that opens files itself
   (`python -c …`) and not a tool Claude Code does not own — which is why
   Omnigent's tools are denied by name. That is a brake against accidents, not a
   lock against intent; whoever takes it for a lock relies on something that does
   not exist.

**No container belongs to it.** Neither `container-use` nor Dagger nor a
devcontainer is an operating resource of this repository; the concept document
on Dagger describes a technique, it does not use one.
`tests/test_repo_settings.py` holds the fence: a tracked `Dockerfile`,
`devcontainer.json`, `dagger.json` or `docker-compose*` fails the suite.

### One agent policy for every harness

`scripts/agent_policy.py` is the one place that decides whether an agent may
run a command: it reads the merge asks of `scripts/merge_guard.py`, the
Omnigent rules of `scripts/omnigent_policy.py` and its own rules (`codex`,
the enqueue script's `--maintainer` mode), and splits a shell line as the
shell reads it, checking every part, every `bash/sh/zsh -c` string behind
known wrappers (`env`, `sudo`, `timeout`, `nohup`, `nice`, `xargs`, …) and
every `$( )` or backtick substitution. `python3 scripts/agent_policy.py write`
renders `.claude/settings.json` and `.agents/hooks.json` and re-renders
`tools/omnigent/policy.yaml` through the Omnigent renderer; the gate
`agent-policy-drift` fails when either drifts. An ask becomes a deny when
`HARNESS_UNATTENDED` is set to a nonempty value other than `0` (set by the
unattended launchers).

| Host | State | How |
| --- | --- | --- |
| Claude Code | pending the recorded host check (named gap: when the hook fails, Claude Code's own matcher does not look inside `sh -c`) | generated ask/deny rules plus the PreToolUse adapter; the night overlay turns asks into denies. Host check: not yet recorded. |
| Antigravity | supported (host check recorded on `agy` 1.5.17, macOS, 2026-11-25) | `.agents/hooks.json` PreToolUse adapter (`run_command` and MCP `merge_pull_request` tools). Measured on `agy` 1.5.17: the hook starts in `.agents/` (`cd ..` reaches the repository root), inherits `HARNESS_UNATTENDED=1`, lets `run_command` proceed on empty stdout with exit 0, and blocks `run_command` on exit 2 (`deny`), exit 1 (crash) and hook timeout (`signal: killed`). |
| Codex | not supported | no pre-tool hook found in `.codex/hooks.json`; measured in bead coding-harness-1tn1. |

### Pull requests stay mergeable

On 2026-10-27 five runner pull requests could not merge `main` any more:
they had been open since 2026-10-24/25, all changed the same two large
files, three were stacked, and a generated index conflicted on every merge
(bead coding-harness-s05q; assessment in
`docs/research/2026-10-27-parked-runner-prs.md`). These rules keep a pull
request small enough to merge (maintainer, 2026-10-27); the portable form
for another repository is `templates/agents-mergeable-prs.md`.

- **Synced on request, by the helper.** Each working day the day session or
  the night orchestrator calls `python3 scripts/pr_sync.py sync --root .`
  explicitly — no scheduler runs it (bead coding-harness-eq6y; on request,
  detail 5 of the change's `decisions.md`, 2026-10-28). An eligible branch gets the fetched `origin/main`
  merged in and `plans/INDEX.md` regenerated from the complete merged tree,
  then that is pushed under an exact head lease, so a racing writer's commit
  is left intact and reported. A conflict outside the index is reported with
  its paths and the branch stays put. Reported and never touched: fork pull
  requests, bases other than `main`, decision pull requests (the `decision`
  label or a `decide(` title), branches changing a runner-held or
  human-decided path, and branches a local worktree holds with uncommitted
  or unpushed work. A failed check is an error, never permission to push.
- **Asked about after five working days.** A pull request open longer than
  five working days is put to the maintainer: finish, shrink or close. The
  sync lists them, identity and age, at the end of every report — protected
  ones included.
- **Small enough to review.** A pull request that would change more than
  about 800 lines (code, tests and prose, generated files not counted) is
  cut into slices, one pull request per slice, each with its own phase 6.
  On 2026-10-27 the largest of three runner pull requests took eight
  phase-6 findings over four rounds (bead coding-harness-usp8).
- **Few at once on a hot file.** At most three open pull requests change the
  same hot file — here `scripts/stage2.py` and `tests/test_stage2.py`, one
  per foreign-model lane. The oldest is finished before a new one opens
  (bead coding-harness-6y0t).
- **Reviewed on a current base.** Phase 6 reviews the branch after it has
  merged `main` with the supported merge below; a verdict holds only for the
  commit it saw.
- **Not stacked without a reason.** A pull request built on another names
  the reason in its body; the base merges before the next opens.
- **Generated files are regenerated.** `plans/INDEX.md` is rebuilt
  (`scripts/plans_registry.py --index`) on a conflict, never merged by hand
  (bead coding-harness-hfsz). The supported local merge is
  `python3 scripts/pr_sync.py merge-main --root .` (2026-10-28): it merges
  the fetched `origin/main` into the current branch and regenerates the
  index from the complete merged tree — the same engine the sync uses — for
  hand merges and phase-6 preparation. It refuses a detached HEAD, `main`
  itself, an in-progress merge or rebase and a dirty checkout, and it never
  pushes. GitHub's server-side Update branch and merge buttons cannot run
  the helper; the unchanged `plans-registry` gate stays their backstop.
- **Merging a series, one at a time.** With the merge queue active on
  `main` (rule RB-G7, bead coding-harness-eh42), every pull request enters
  through `scripts/enqueue_pr.py <n>` (bead coding-harness-va1l): the
  orchestrator runs it itself once phase 6 is clean, and a decision PR or
  another request the default refuses only with `--maintainer` on the
  maintainer's request after the restatement (`prompts/07-commit.md`, "The
  merge"). It admits through the enqueue call pinned to the checked head,
  with no branch update first; the queue tests it on the current `main` and
  merges it. Admission is not a merge: it is reported as queued until the
  pull request shows `MERGED`. `--admin` stays banned. The maintainer mode
  stays attended because in Claude Code an ask rule wins over an allow rule
  for the same command (`Bash(*enqueue_pr.py*--maintainer*)` against the
  allow rule for the script), and the night overlay turns that ask into a
  deny; `tests/test_merge_guard.py` pins both. The pull request that adds or
  changes the script itself, and a repository without a merge queue, are
  merged by the maintainer (`prompts/07-commit.md`, "The merge", step 3). Without the queue ("branches must be
  up to date"), every merge puts the other open pull requests behind; each
  next one is brought up to date, its new checks are awaited until every
  check has completed (a pending check has no conclusion yet; an empty or
  pending rollup is not green), and it merges against its new head with
  `--match-head-commit`.
  Merging eight pull requests on 2026-10-30 cost one CI run each that way.
- **Hot files are split.** A file that most changes touch is split by
  responsibility, and each change gets its own test file (bead
  coding-harness-67yk).

## 4 · Stage 2 — Codex and the review loop on OpenCode Go (active for framework content)

Since ADR 0007 (2026-09-30) a reviewer from another vendor reads a change
before it merges — for **framework content only**: this repository's own tree,
the class `framework` of `model-endpoints.yaml`. Codex (OpenAI; `gpt-6.1-terra` since 2026-11-15, `gpt-6.1-sol` before)
drafts the spec, the design and the plan (2, 2b and 3, the `draft` verb). Until
2026-12-15 Codex also reviewed the code (6); since then phase 6 runs on
Opus 5.5 through the `review` verb. **Since ADR 0016 (2026-10-12)** the spec review (2a) runs
on Opus 5.5 through the `spec-review` verb — a fresh context, and a model other
than the Codex or GLM 5.3 that drafted the artefacts it reads: no model reviews
its own draft.
**Since ADR 0011 (2026-10-08)** the
review loop (4b) between implementation and the code review runs on OpenCode
Go (`opencode-go` in `model-endpoints.yaml`) through Pi — **since ADR 0019
(2026-10-15)** the repository's own pinned install under `tools/pi/`, whose
exact version `tools/pi/package.json` pins — calling OpenCode Go's
chat-completions address, and which
model answers a round follows the free swarm, the selected paid Flash swarm,
then the `review_ladder` subgroup ordered by `anfragen_5h` descending (ties by id;
missing values last), the paid ladder — for a run started before the
focused loop; a fresh run reviews focused lenses with two seats each, then at
most one free round (ADR 0030, "The review loop (phase 4b)" below). The maintainer put the ladder to the
loop alone on 2026-10-08 — after
Codex's phase 6 found two real BLOCKERs in a change the loop had passed, as on
every change of the night run — so GLM has left the reviewer roles.
**Since 2026-10-06** (maintainer) GLM 5.3 Flash
(`glm-5.3-flash`, the Z.ai endpoint) also explored (phase 1) and implemented
(phase 4) — the two phases that read the repository broadly and write its
code — until the subscription's expiry moved them: explore to Haiku 5.5 and
implement to Sonnet 5.5 (§4). **Since 2026-10-12** (ADR 0015) GLM 5.3 (`glm-5.3`, the same endpoint)
repaired the findings the orchestrator takes, of the loop (4b) and of phase 6;
**since the merge of ADR 0017** Codex (`gpt-6.1-sol` until 2026-11-15, `gpt-6.1-terra` since) does, with Sonnet 5.5
after two failed post-run checks, through the runner's `repair` verb — since the
first day `taken` on a row means
decided and waiting for the repair, and `fixed` means repaired. Phases 1a, 2a
and 7 stay with Anthropic (2a on Opus 5.5).
**One address record for OpenCode Go** (go-access-point, ADR 0024): every
runner-controlled Go launch — a review-loop member, a probe, a research seat,
an interactive session — reads its admitted address from the `adresse` record
on the `opencode-go` entry of `model-endpoints.yaml` and follows one policy. A
model that names another path on the recorded host runs on with a printed
notice; any other destination (a foreign host or subdomain, plain HTTP, a
non-default port, credentials, query or fragment in the URL) is refused before
any model request — at selection, at activation, and again immediately before
every send. The record holds no credentials and no model permissions, each
base carries its documentation source and its reading date, and its
maintenance route is an agent edit of the held entry through the orchestrator:
no separate approval per documented same-host path move, and no catalog
refresh ever writes the record by itself.
**No Fable:** Fable 5.1 left the routing on 2026-10-06 and Opus
5.5 takes its places, the fallback below included. ADR 0007 also amends
decision D-13 of the 2026-09-16 interview, which had set four criteria before
any foreign call: a green leak check and a declared endpoint stay and are
enforced on every call, lakeswitch-ai's own disclosure decision governs
lakeswitch-ai's content (which is never sent), and three measured runs before
the first call are replaced by the measurement at the end of this section.

**Why review across vendors.** Different training lineages have blind spots
that do not overlap. Separating the context already finds measurably more
errors; vendor diversity adds to it. A model rates its own output too kindly —
a reviewer from another house does not know, by construction, that it is
checking itself. The ladder draws on the training lineages configured in
`model-endpoints.yaml`, so a round can see what the round before it did not.
**Disagreements are recorded, not resolved automatically.**
"Rung 1 flagged it, rung 2 did not" is the information. Kimi was dropped on
2026-09-30 and admitted again on 2026-10-30 (ADR 0007, decision 6): which
models on the declared endpoints run is the declaration's job, in
`model-endpoints.yaml`.

### Which change gets what

| Change | Spec review (2a) | Review loop (4b) | Review (6) |
|---|---|---|---|
| a one-sentence change, a `spike` | no stage 2 | no stage 2 | no stage 2 |
| `bounded` | Opus 5.5, required before the plan card | the ladder | Opus 5.5, a fresh call |
| `feature`, `architectural` | Opus 5.5, required before the plan card | the ladder | Opus 5.5, a fresh call |

This table routes the reviews. A `spike` or a one-sentence change gets no stage-2
review and is reviewed by Opus 5.5 where §3 asks for a review. The draft and
implement are not routed by class; phase 1 now is: a `feature` or
`architectural` change explores through the research swarm (ADR 0020), a
`bounded` change or a `spike` through the single explorer of this section's
routing table. The class is therefore needed before the spec exists: explore
takes the class from the explicit `--class` argument and the headers of
`research.md` and `spec.md`, wherever stated. All available declarations must
agree; missing, invalid or disagreeing declarations refuse before any model
call. For explore, `--stage2-off <REASON>` keeps the Stage-1 route and
skips class derivation and class/neighbour header checks. Passing `--class`
beside `--stage2-off` is refused with exit 2 before any call; the class has
no effect on that route.

**Explore and implement check the class.** `implement` reads the class through
the same reader as explore, from `research.md` and `spec.md`, on every route,
`--stage2-off` included, and refuses a missing, invalid or disagreeing class
before any model starts, telling the operator to add or repair the `class:`
declarations. A `bounded`, `feature` or `architectural` change then needs a
current spec review ("The spec review before the plan card" below); a `spike`
stands outside it. A `feature` stated as a `spike` still skips every stage-2
review; only the review before the merge catches that. Whoever runs the change
runs the verbs its row allows.

### The routing

The rows are in the form of §3's table. For fresh availability-enabled runs,
reachable admitted models form the ladder, ordered by declared cost; the
preparation report and run snapshot name the actual reviewers. Candidate
admission and cost values live in `model-endpoints.yaml`.

| Phase | Model | Why |
|---|---|---|
| 1 Explore | **Haiku 5.5** | much input, little output, no deep reasoning; through Claude Code and the runner, for a `bounded` change or a `spike` (ADR 0020) |
| 1 Explore swarm | **the research swarm** | for a `feature` or `architectural` change (ADR 0020): a finder trio maps the sources, six seats (three repository, three online; the Go seats are open and filled per run with the maintainer's choice on a cost-against-intelligence recommendation, Q-18) research eleven topics on the same brief, selected Go free models add public topics best-effort, and one fresh Opus 5.5 context reconciles; the runner dispatches every call through the declared endpoints, leak-checks each prompt, and an incomplete run exits 1 |
| 2 Spec | **gpt-6.1-terra** | effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py), one call for 2, 2b and 3 through the Codex CLI and `draft`, writing in the CLI's workspace-write sandbox; `glm-5.3` drafts through Claude Code against Z.ai after two failed Codex attempts (ADR 0016) |
| 2b Design | **gpt-6.1-terra** | effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py), drafted in the same call as 2 and 3 |
| 3 Plan | **gpt-6.1-terra** | effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py), drafted in the same call as 2 and 2b |
| 2a Spec review | **Opus 5.5** | effort `xhigh`, through Claude Code and `spec-review`, read-only tools |
| 4 Implement | **Sonnet 5.5** | a worker given a clear plan; through Claude Code and the runner, for every change, with one fresh writable Codex session after a failed post-run check, unless the attempt stopped with a complete stop report (exit 4) |
| 4b Review loop | **focused lenses, then at most one free round** | each reviewer call through Pi at effort `max` (Pi clamps it to `high` for a model that takes no `max`); fresh runs seat two independent reviewers per lens, then, when required, up to three distinct families review the whole diff (in both, without the research evidence sidecars); bounded changes skip the free round. Earlier snapshots retain their frozen stages and two-round cap: every model the `free_stage` rule selects, then up to three cheapest reachable admitted paid members of the `flash` subgroup (the `flash_swarm` list is legacy configuration no code reads), then one eligible `review_ladder` model per round by `anfragen_5h` descending (ties by id, missing values last). |
| 4b Triage | none (a local command) | a local runner command for the orchestrator's already-made decision: it records one row's `Status` in this worktree's loop record and calls no model; a test-only `taken` is refused without `taken — not a test — <reason>`, and `Broke a test` stays the repair's proof mark |
| Repair after 4b and 6 | **gpt-6.1-terra** | a Codex attempt in the configured `workspace-write` sandbox, effort [`CODEX_EFFORTS["repair"]`](../scripts/stage2.py); one fresh Codex attempt after a failed post-run check, and Sonnet 5.5 at effort `medium` after two failed ones; no GLM credential (`repair`, ADR 0017) |
| 6 Review | **Opus 5.5** | effort `high`, through Claude Code and `review`, read-only tools; every call fresh, the diff carried in the prompt |

The effort text in ADR 0016 and ADR 0017 awaits its separately agreed
amendments; the table above carries the live setting.

**The explore and implement rows are live through the runner.** `explore`
starts phase 1 on Haiku 5.5 with read/search tools; `implement` starts phase 4
on Sonnet 5.5 with file read/search/edit/write tools but no shell. The runner,
not the implementation model, runs the post-run check (the targeted check, or
the admitted full `make verify` as its fallback; "The draft (phases 2, 2b and
3)" below), measures each completed attempt itself — a line below
`## Time used`, marked "measured by the runner", written for a rejected
attempt as well as an accepted one — and makes the local checkpoint commit.
The runner's line and every span an interactive session logs itself
(`python3 scripts/harness.py time-log <change> …`, route `orchestrator`)
come from one shared writer, `scripts/time_records.py`, whose seconds are the
explicitly measured duration; an interactive session never writes a runner
attempt's line and never logs an interval the runner is measuring. An explicit `--stage2-off <REASON>` uses
§3's Haiku 5.5 or Sonnet 5.5 route and records why. A leak refusal always stops
the call; it never selects the fallback.
If the model process itself fails, the runner restores the worktree to the
baseline commit (every path except the change's `findings.md`), says what it
undid and exits 1; the next step is `implement <change>` again — the next run
begins at its first route.
An `implement` or `repair` attempt must also have done work: its model call
changed at least one Git-visible thing beyond the runner's own records — the
change's `findings.md` and the body of the plan's `## Time used` section, both
put back by the runner, do not count. The verdict measures surviving model work
after formatting and derived preparation, discounting the generated index and
stamp-only changes in any document, whether or not checkpoint preparation restores
them. The runner's own ledger clearing is discounted with it: when verification
removes a plan's `not yet written` marker because the named test exists, that
exact removal — captured per attempt, in both the full and the targeted check —
is put back in the comparison and cannot qualify the attempt, while every model
edit beside it (plan prose, a changed ledger reference, a marker the model
removed itself) stays visible, and clearing evidence that cannot be measured
reliably rejects the attempt instead of discounting (bead coding-harness-twbl).
Replacing only an existing `updated:` value does not count as work, even
when the replacement is not a date. An edit formatting erases is no work.
Any other addition, edit, deletion, binary or file-mode change counts, code or
document, planned path or not. Each call is compared with its own pre-call state,
so an earlier attempt's retained edits never qualify a later idle one. An
attempt without work is rejected as
`no work done` through the existing retry path, with the reason in its
diagnostics; so is an attempt whose work cannot be measured. If every allowed
attempt is rejected, the run exits 1 without a checkpoint commit
(bead coding-harness-te7q). The one exception is an implement attempt that
answers with a complete stop report, described next.
Every implement answer is saved, protected, in the worktree's git directory
(`stage2/attempts/<change>/`, as for repair), and its absolute path is printed
to standard error at once. A completed attempt that left no work, or whose work
could not be measured, and whose answer is a complete stop report — the labels
`expected:`, `found:`, `relevant:` and `proposal:` at the start of lines, in
that order, each with content — is not retried: the run ends as **stopped**
with exit 4 and `stopped:` on standard error, without a checkpoint
commit. The report's first four lines from `expected:` are quoted into
`findings.md` under an attempt header that says the attempt stopped. A stop whose
work was measured as none drops the generic no-work diagnosis; a stop whose
work could not be measured keeps its own `no work done:` line, which says the
runner could not measure it. Edits an earlier attempt left, and the tree of an
attempt whose work could not be measured, are first saved under
`refs/stage2/attempts/`; the stop message and the findings name that ref and
`git restore --source=<ref> --worktree -- <paths>`. After a successful save the baseline is restored through the existing safe
recovery; if the save fails, the run exits 1 and leaves the tree as it is,
without a restore. A failed call (a call that moved HEAD is one, whatever its answer says), an incomplete report, an attempt that left
work, a credential refusal or a verifier that cannot start keeps its own
outcome (bead coding-harness-b46l).
If an attempt fails its post-run checks, the runner quotes its diagnostics and
the files its model changed (lines added and removed) into `findings.md` below
that attempt's audit line, before the next attempt starts or the run exits 1; a
passing attempt leaves its audit line only.
Before the post-run check, the runner runs the worktree's own `.venv/bin/ruff` —
`check --fix` with safe fixes only, then `format` — on the change's Python
files under `scripts/` and `tests/`; what that changed stands in a failed
attempt's diagnostics (after the findings-restore note, when there is one) and in
the checkpoint commit's message. This format step itself never decides the
verdict: a ruff that cannot run or leaves findings fails the attempt in the cheap
checks below.
After that format step and still before the post-run check, the runner runs an
implement or repair attempt's cheap checks and stops at the first red one
(bead coding-harness-5tyh): read-only `.venv/bin/ruff check --force-exclude --no-cache` and
`.venv/bin/ruff format --check --force-exclude --no-cache` over the same changed Python files, then
`.venv/bin/python3 -m pytest -q -n auto` (parallel, as the `pytest` gate runs)
over exactly the selected tests. Its `-n auto` is bounded by the targeted check's
worker policy, in the targeted and the full-mode preparation alike (bead
coding-harness-bxxt.13): a nonempty `PYTEST_XDIST_AUTO_NUM_WORKERS` in its input
environment stands, otherwise the bound the full check uses is computed from the
machine's readings; the setting reaches this pytest launch only, never the
caller's environment. The cheap checks still run outside the verify admission.
The selected tests are, in each surviving changed `tests/**/test_*.py`
file the top-level test functions that are new or differ from HEAD (a new file
whole), the accepted plan's standing criterion-ledger test references as
function ids, and, on a retry, the test ids pytest reported as failed in the
previous attempt of the same run whose file and test still stand, each by its function without a
parameter part (a test inherited by a class with a base counts as standing); deduplicated and
sorted (a file selected whole covers its own ids, which are then not repeated as
explicit targets), and no importer of a changed `scripts/` module is selected
(`decisions.md` Q-3 of the change). Before pytest is ever started, the ledger
references are classified against the tree (bead coding-harness-bxxt.9): each
reference in either entry form is judged by the same parsed-name check the
selection uses — a top-level `async def` stands, a name defined only inside a
string does not — and a reference whose file or name does not stand is
classified missing and never becomes one of pytest's arguments. The runner
names it in the attempt's own record instead, a standing test runs beside it,
and pytest is skipped altogether when no selected target stands. A missing
test keeps its entry's state — written, or still marked `not yet written`,
written taking precedence when duplicate entries name one id — and the state
decides what the attempt owes: an implement attempt owes every ledger test and
fails when any of them is missing, even when all standing selected tests pass; a
repair owes the written entries and the proof of each finding it addresses, so
a missing written entry fails it too, while a missing unwritten-only entry
alone fails no repair and stands in its record as named but not owed. A failing
selected test fails the attempt whatever the classification found. A ledger
file that does not exist makes its references missing; an existing file that
cannot be read or parsed is a fault that names that input, and the cheap check
fails on it instead of diagnosing a missing test. A ledger line in none of the
recognized entry forms is neither selected nor named — the criterion-ledger
gate reports it. The classification lands in the attempt's record wherever the
verdict puts it: in the measured time line of an accepted attempt, beside the
failure reasons in the diagnostics block of a failed one. The cheap checks run on the attempt's own
bytes, before the runner stamps documents and renders derived files: a selected
test that reads runner-derived state (`plans/INDEX.md`, a stamped `updated:`
line) sees it unprepared, and such a test belongs to `make verify`, not to the
cheap run (review row L9-1). A command with no target is skipped; a red,
unstartable or over-bound command fails the attempt before the post-run
check starts, and its identified command, exit and protected output stand in that
attempt's diagnostics and the next attempt's prompt. Cheap green replaces
nothing: the post-run check that follows (targeted, or the full `make verify`
on fallback) and the existing answer checks still decide every attempt. An implement or repair attempt's edit of the change's `findings.md`
is not a failure: the runner restores its own pre-call snapshot before any
check reads model-written state — through the recovery preflight, never
through a linked parent — and records the restoration in the attempt's
bookkeeping with its real verdict: a note beside the failure for a rejected
attempt, a quoted notice under the audit line of one that passes. The
implement and repair prompts carry the accepted plan's ledger tests as
must-runs before handback, taken from the plan's snapshot so a retry
rereads nothing its predecessor may have edited, and each variant states what
its attempt owes: the implement prompt owes every ledger test, including the
entries still marked `not yet written`; a repair prompt owes the proof of every
finding it addresses and every written ledger entry, standing or missing, while
missing unwritten entries are named but not owed and never stand in the
repair's pytest list — a command-capable Codex runs ruff and the standing
ledger tests itself before handing back, while the file-only Sonnet
route delegates the same checks to the runner, with no extra tool
of its own.

**The swarm row is live through the runner too, and fails closed.** A swarm run
has `39 + 3N` logical slots for `N` selected free models: three finders, one
Opus map merge, one Opus public sentence, `33 + 3N` topic slots (24 on the
repository seats for topics 1-8, 9 on the online seats for topics 9-11, 3 per
free model for the online topics) and one fresh Opus 5.5 judge. A topic answer
that ends process-successful but fails its report format (extraction or
validation) gets at most one correction call from the same frozen seat, in a
second batch after every first topic call has ended; the correction carries
the rejected answer and the rejection reason as data, stays inside the seat's
remaining original topic allowance, the run deadline and the judge reserve,
and a second rejection ends the seat. With those calls and at most one logged substitute per failed required seat
(up to 3 finder and 33 required topic substitutes, each with a fresh role
allowance bounded by the run deadline minus the judge reserve, never corrected
and never applied to best-effort free seats), a run is at most
`108 + 6N` sequential-by-queue invocations (ADR 0020, point 9, amended
2026-11-10 and 2026-12-02, bead `coding-harness-0ysc`); a run without a
rejected report or seat swap stays at `39 + 3N`. The Go models ride the pinned Pi, at most four per provider at a
time, required slots before free ones; the Opus calls ride official Claude
Code without tools. Online contexts expose only public search and page
retrieval, and the topic sentence is mechanically filtered; no repository
content reaches them (the offline capture on the real pinned Pi with synthetic
private canaries, finding F-1, is still open and qualifies that boundary before
the first live free call). Deadlines are monotonic — the judge keeps its
configured allowance reserved (initially 15 minutes) inside the configured
whole-run allowance (initially 160 minutes) — with no other retry, no
extension of a time limit and no debate. The
allowances live in `research-swarm-limits.yaml` at the worktree root:
`run_minutes` and `role_minutes` with the five roles `finders`, `merge`,
`sentence`, `topics` and `judge`, all in minutes. Each invocation reads the
file once at its start. An edit during a run does not change its captured
allowances, but the frozen-input drift check ends that invocation incomplete
with exit 1; the next invocation applies the edited configuration. A missing,
unknown or implausible value
— every role at or below the run, the judge strictly below it — refuses the
invocation with exit 2 before any participant starts
(`scripts/stage2_research_limits.py`). A failed
participant preserves its partial evidence; an incomplete run exits 1, a
declaration or leak refusal records the blocked slot, exits 2 and makes no
further call. Only the runner writes `research.md`: one buffered publication at
the end of the run; no participant edits the repository, and a frozen input
digest is re-checked before publication.

**The publication is split (bead `coding-harness-0yui`).** The run's complete
original envelope (heading, fenced records, audit, status line) goes unchanged
into `research-evidence/<run>.md` in the change folder, a plain-text sidecar
with plans frontmatter (provenance `ai-drafted-reviewed`). Inside its
`research-swarm/v2` envelope, `research.md` keeps only what a reader needs: for
a complete run a synthesis rendered by code, with no further model call
(supported facts with their cited claims and evidence entries, disagreements,
gaps, open handoff items and the three comparisons); for an incomplete run one
line with status, failed slots, count of not-completed slots, evidence path and
digest. A reference line names the sidecar by its path relative to the change
folder and the SHA-256 digest of the envelope bytes without frontmatter, so
stamping and archiving keep it valid. The sidecar is written before the
reference, and the runner regenerates `plans/INDEX.md` with the publication.
Model text rendered into the synthesis has its markers, fences and references
made inert.

One reader (`scripts/research_records.py`) serves the handoff gate, the census
and the runner. It refuses a referenced sidecar that is missing, altered,
malformed, duplicated or outside the change's `research-evidence/` directory,
and an unreferenced sidecar. Inline records of archived changes read as before.
When the runner starts after an interrupted publication left an unreferenced
sidecar, it adds the missing reference, reports it and deletes nothing; a
referenced sidecar that is changed or missing stops the runner before any model
call and names the file. The paid review diff leaves sidecars out before its
size limit, and so does the lens input of a focused run (its lens stages and
free round); the leak check scans them, and `.gitattributes` marks them
generated.

**Preparation before a run (Q-12).** `prepare-explore <change> [--class CLASS]`
forces a fresh Go catalog from the pinned Pi, cross-checks it against
models.dev tool-call and deprecation data, probes the admitted models
with a tool-free call and fills each open Go seat with the cheapest reachable
admitted Go model of its trio (a pinned seat's unreachable model gets a named
substitute). It reads the Artificial Analysis Intelligence Index live
(`ARTIFICIAL_ANALYSIS_API_KEY`; without it the index is "not read" and cost
alone decides) and prints every reachable candidate with its request cost and
index, a recommendation and a single-use receipt id. **Before every research
run the orchestrator asks the maintainer which models to use**, with the
recommendation and its reason (Q-18); a different answer goes back as
`prepare-explore <change> --seats repository=<models> --seats online=<models>`,
and a chosen model that is not reachable stops the preparation instead of being
replaced. Then `explore <change> --availability-reported <id>` consumes the
receipt before the first model call. A Pi refresh failure or a seat with no
reachable model exits 1; a missing, stale, consumed or mismatched receipt
exits 2. Neither verb runs for a `bounded` change, a `spike` or beside
`--stage2-off`.

**Resume after an abort (Q-13).** The runner keeps every finished contribution
in a store outside the repository (`stage2_research_store.py`). A later run of
the same change resumes: a slot is reused only when its resume binding (the
digests of the frozen inputs), stage, topic, seat, endpoint, model and exact
prompt hash match and its result was ok and validates; nothing else is reused,
and the run gets its own run id, deadlines and receipt. The stored run record
also carries the origin baseline: the baseline HEAD and the frozen
`research.md` bytes of the run that started the resume chain. A matching resume
can run on a HEAD moved by an earlier run's committed publication. It replays
that baseline for the finder map, the mapped history and the repository-topic
prompts, so those prompts stay byte-identical. It also passes the baseline
forward to the next run. Reused results validate against the baseline, and
seats the resumed run launches validate against its own freeze or the baseline.
The published manifest keeps its own `head` and `digest` and names the
baseline as `origin_head`.

**The handoff is checked (gate `research-handoff`).** The runner derives an
obligation inventory from the reports (accepted `[DECISION]` questions, class
disagreements, judge disagreements, neighbour items). The check
`scripts/check_research_handoff.py` re-derives it from the stored reports using
`research_handoff.derive_inventory`, the same function the runner uses. It
checks the stored inventory against that result, independently of the judge,
but cannot detect an obligation that the shared derivation itself omits.
Tests and phase-6 review must catch that shared failure. It holds the
maintainer's answers to it: every blocking or raised item (every item, in a run
without ratings) closed by a maintainer-answered record
that links it (`research_items`), `neighbours:` of the spec equal to the given
or confirmed paths, and every criterion's `*Basis:*` naming supported claims or
answered records. It reads no tracker, history or network and runs at both
placements.

**Blocking and recommended items (bead `coding-harness-6swr`).** A run records
`handoff_rule` in its manifest at its start. In such a run the judge folds
equivalent decision questions of that one run into one item and rates it
`blocking` or `recommended` (`decision_items`); class, neighbour, disagreement
and cross-run items always block. A blocking item needs a linked maintainer
answer. A recommended item carries a recommendation, is listed separately in
the synthesis for review, and does not block while unanswered; the spec author
follows the recommendation or records the departure and its reason in the
spec's Open decisions, and the session handover copies the recommended items
into its review list. The maintainer raises one with `research_raise` in an
answered record, after which it needs a linked answer too (that record may
also carry the `research_items` link). A run without the marker, a resumed
old run included, keeps every item's answer requirement and its identifiers;
stored evidence is never restamped. A judge answer with a missing, repeated or
unknown question or an invalid rating ends the run incomplete, as does a
`recommended` entry whose recommendation is empty or equals one of its
questions; on a `blocking` entry such a recommendation counts as none. The gate
does not measure a stored complete record of a refused shape (exit 3).

### The runner is the only way

A foreign model is started only through `python3 scripts/stage2.py <verb>
<change>`, never by typing `codex`, `pi`, or `claude` against another endpoint,
into a shell. Thirteen verbs exist:

- `explore` — Haiku 5.5 for a `bounded` change or a `spike`, the research
  swarm for a `feature` or `architectural` change (ADR 0020), phase 1; the
  class is read wherever stated in `--class` and the headers of `research.md`
  and `spec.md`; missing, invalid or disagreeing declarations refuse before any
  model call; a swarm run needs `--availability-reported <id>` from
  `prepare-explore`; `--stage2-off <REASON>` uses Haiku 5.5 and skips class derivation
  and class/neighbour header checks; combining it with `--class` is refused
  with exit 2 before any call. The runner states
  the explorer's role and read-only tools in the prompt, and an answer that
  names no file of the repository fails instead of being appended (bead
  coding-harness-e7m).
- `prepare-explore` — the swarm's preparation (Q-12): fresh Go catalog, tool-free
  reachability probes, the six seats and their substitutes, a printed report
  and a single-use receipt; refuses for `bounded`, `spike` and `--stage2-off`.
- `draft` — Codex, phases 2, 2b and 3 in one call; GLM 5.3 (`glm-5.3`) after
  two failed Codex attempts ("The draft" below).
- `spec-review` — Opus 5.5, phase 2a, a headless call with read-only tools and
  no session kept; one retry after the configured pause, then the declared
  fallback through Pi; every round beyond the third needs its own maintainer
  record ("The spec review before the plan card").
- `implement` — Sonnet 5.5, phase 4, with one fresh writable Codex session
  after a failed post-run check; an attempt that answers with a complete stop
  report and left no work ends the run as stopped with exit 4, and no Codex
  session follows (exit 0 done, 1 failed, 2 refused, 4 stopped);
  `--stage2-off <REASON>` uses
  Sonnet 5.5 at effort `medium`. On every route it first refuses, before any model
  starts, a refused class or a `bounded`, `feature` or `architectural` change
  without a current spec review free of open `[AMBIGUITY]` rows.
- `repair` — Codex, every taken finding of the loop record, the released
  blocks and the phase-6 tables in one call; `--stage2-off <REASON>` uses
  Sonnet 5.5 at effort `medium` ("Repairing taken findings" below).
- `prepare-loop` — actual tool-free reachability probes for an availability-enabled
  fresh run, a timestamped report and an external input-bound receipt; report
  the selection in the main Claude Code or Codex conversation before using its
  id with `review-loop --availability-reported <id>`. Each probe consumes a
  request, times out after 60 seconds and retries a timed-out probe once with
  a 180-second limit, preserving per-call leak/admission checks. A refusal
  gets no retry. No repository content is supplied and no review round is counted.
- `review-loop` — one round of phase 4b through Pi. Fresh runs review each
  focused lens with two independent seats, then run at most one free round
  over the whole diff when the policy calls for it; neither reads the research
  evidence sidecars. Earlier snapshots retain
  their frozen stages and two-round cap: the free swarm, the three cheapest
  reachable admitted models for an availability-enabled run (without the
  preparation, the first three in cost order), then one eligible ladder rung
  each (ADR 0021). Exit 0 means a round was written, or
  that a consumed ladder named its next step without writing a round; exit 2
  means refusal and exit 3 a clean finish.
- `release-loop` — the loop rows into `findings.md`, after the phase-6 verdict.
  With `--stage-failed <model> --reason <text>` it retires the stage that model
  belongs to instead: the stage is consumed, the reason and a `## Stage failed`
  block land in the loop record, every round row stays, and the next
  `review-loop` continues with the next stage (R-1 of the review-swarm review).
  With `--restart --reason <text>`, and only on the maintainer's request, it
  restarts a completed loop (ADR 0021, restart amendment): one `Loop restarted:`
  line lands in `findings.md`, every earlier round stays, and the next
  `review-loop` is a fresh run — availability preparation, then the focused
  lenses and at most one free round where the central `review_loop` section
  stands, otherwise free swarm, Flash swarm, ladder — whose round numbers continue (bead coding-harness-0xjr).
  While another worktree of this repository holds an active record of the
  change, the plain restart refuses and names those keys: the maintainer
  supersedes them instead with `--restart --supersedes <key> --reason <text>`,
  repeating `--supersedes` for every active other-worktree key the refusal
  names. Supersede before any new record exists in this worktree: a `review-loop` here can
  start a fresh run when no audit call is unaccounted for, and its record must be released
  after a phase-6 verdict before supersession can proceed. Supersession archives each selected record — everything a release
  would delete, `availability.json` included, never the research siblings —
  in one directory under
  `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2-superseded/`, and
  writes one accounting line naming every key, its round-number range, its
  archive subdirectory and the audit calls pending since the last release or
  restart; zero calls are allowed and reported as zero. The keys are discovered
  from `git worktree list` of this repository only — a worktree still listed by git remains
  discoverable even if its directory is gone; one pruned from git metadata and another
  repository's record are excluded. If a removed worktree path is reused, its old
  unarchived record has the same key and can continue; follow-up coding-harness-0aht addresses this
  limit. A plain restart checks records under their locks and reports unreadable or symlinked records;
  readable active records require supersession. Each selected record is
  read only under its lock. The next `review-loop` here is a fresh run whose
  rounds continue after the highest round ever assigned, a later release needs a
  verdict written after the restart line, and releasing before any fresh round
  fails without writing: the archived run is history, not something this
  worktree can release again. The superseded worktree can run `release-loop`: it recognizes
  the accounting line and records `Loop rows: superseded by <key>` (bead coding-harness-e82i).
- `triage` — the orchestrator records one already-made decision on the loop
  record: `python3 scripts/stage2.py triage <change> '<row>=<status>'
  '<reason>'` takes one row and one of `taken`, `rejected`, `taken — not a
  test` or `taken — guard test` with a single-line reason, finds exactly that
  row in this worktree's own record under the record lock, and replaces the
  record atomically. It calls no model, reads no credential and works on a
  dirty tree; only that row's `Status` cell changes — every other byte, the
  reviewers' words and the final newline stay as they are. Invalid input, a
  damaged record, a `fixed` row and a held lock refuse with exit 2; a failed
  write reports exit 1 and leaves the prior record whole. A plain `taken` on
  a row whose `Where` cell names only locations below `tests/` is refused with
  the spelling it must take (`taken — not a test — <reason>`), because an
  ordinary repair of it could not exist; a mixed or prose-only `Where` stays
  the orchestrator's judgment. Triage never fills `Broke a test`: the proof
  mark stays the repair's, so a row marked `taken` is decided but keeps its
  round not clean until the mark is written; ADR 0023's explicit guard
  exception is untouched.
- `review` — Opus 5.5, phase 6, a headless call with read-only tools whose
  prompt carries the diff. A re-check after an earlier `## Phase 6` block
  in `findings.md` since the last loop restart line is a fresh read-only
  Opus 5.5 call. The first phase-6
  review is fresh too: no phase-6 call resumes a session. It then releases the
  loop rows and has one more fresh call mark each one. Until 2026-12-15 Codex
  gave this review. Whether a re-check reads the whole change or the repair only
  is stated under "What a phase-6 re-check reads".
- `probe` — one call per discovered free model and per eligible rung of the
  ladder through Pi, the pinned version checked once first, the declaration
  and the leak check in front of each call; measures the address, writes no
  loop record (its call lines go to `findings.md` like any call).
- `session` — one interactive Pi or Codex session in a new Terminal window; a
  Go model (`opencode-go/<model>`) starts the pinned Pi, never the OpenCode CLI
  ("The interactive session" below).

**Before every call**, the runner checks, in this order: the change is named
and its folder exists; `model-endpoints.yaml` clears the endpoint (declared,
the model listed, `framework` among what it may see, a residency stated); and
**the leak check** (`python3 scripts/leakcheck.py`, by hand `make leakcheck
NAME=<change>`) passes in the same run, immediately before this call. The leak
check scans the change's folder, every file the tree tracks or lists as
untracked, the staged changes, the message and patch of every commit reachable
from a local or a remote-tracking branch, and the call's own prompt, against a
denylist each machine keeps outside the repository. It reports the place, the
rule's name and the length of a match, never the match. If it cannot measure —
the denylist missing, a file unreadable, a listed path that is a link to a
directory or a submodule — that is BLOCK, because unchecked is not clean.

**The secret rules skip `tests/`.** A rule of the denylist whose name starts
with `secret:` is not applied to a file under the repository's top-level
`tests/` folder — the file on disk, and the hunks of a commit's patch or of the
staged changes that name such a file — so that an invented key or password may
stand there as a test fixture. Every other rule, the ones for a customer's
names above all, scans `tests/` like the rest, and a secret rule scans
everything outside it (`tests_extra/`, `docs/tests/` and a change's own folder
are not `tests/`; neither is a link under `tests/`, a commit message or a
prompt text). **The accepted consequence** (maintainer, 2026-10-07): a real key
committed in a test file is not found by this check. Each machine marks its
secret rules in its own denylist; a rule without the prefix scans everything.

**A clean report has limits.** The check does not read the reflog, the stash,
refs outside the branches (tags, `refs/dolt/`) or objects no ref reaches. A
value taken out by rewriting a commit therefore reads clean while `git log -g
-p` still shows it, until git expires the reflog (`git reflog expire
--expire=now --all`, then `git gc --prune=now`); the check cannot tell whether
that was done, and its advice for a match in a commit says so.

**Explore, the draft, implement and repair send more than a review does.** A
reviewer reads one diff and one spec; explore reads the repository broadly,
a draft's prompt carries the three phase prompts, the repository rules and the
change's inputs and its call writes into the worktree, implement
reads the tree and writes code into the worktree, and every repair prompt
carries the change's spec, plan and repository rules plus the taken rows of
the loop record — rows the repository does not hold until the phase-6 verdict
releases them into `findings.md`. Under ADR 0017 those repair prompts send the
rows to Codex (OpenAI) before the verdict; the Sonnet 5.5 fallback or an
explicit Stage-1 repair sends them to Anthropic. The leak check covers what
these four runs send — the same scan, immediately before each call, over the
tree, the staged changes, the commits reachable from the branches and the
call's own prompt — and what stays out
stays out: LakeSwitch and customer content never go, to any endpoint, and the
check is what blocks it (the maintainer asked about it on 2026-10-06 and kept
it). How the runner confines the tools and writes of these runs is stated
below.

What every call then carries: one audit line (in `research.md` for Explore,
otherwise `findings.md`), an empty standard input and an environment built
from an allow-list, not the caller's; the one deliberate pass-through is the
caller's selected Claude profile (`CLAUDE_CONFIG_DIR`) for subscription Claude
calls, described below. The runner starts Codex with its hooks and
memories switched off. A phase-6 call is a read-only Claude Code call that keeps
no session. A draft's Codex call runs in the `workspace-write`
sandbox; the runner puts back its writes outside the change folder before it
verifies ("The draft" below). A repair's first two attempts run as Codex calls
in the `workspace-write` sandbox. What a repair's Codex call writes is checked
and committed by the runner, including changes outside the change folder; a
checkpoint requires all checks to pass. A `draft`, `repair` or `spec-review`
call keeps no session. Before the loop's first call the runner runs the
repository wrapper `tools/pi/pi --version`; anything but the exact version
pinned in `tools/pi/package.json` refuses with exit 2, before the leak check.
The wrapper is the runner's only path to Pi (ADR 0019): a missing, mismatched
or unusable local install refuses with setup guidance before any model
request, and no call installs, uses `npx` or falls back to a global Pi. It starts the
review loop's rung as Pi (`--print`, no session) against OpenCode Go's
chat-completions address, with the rung under the `opencode-go` provider,
thinking `max`, the tools `read`, `grep`, `find` and `ls`, extensions, MCP
servers, skills, context files, prompt templates and themes switched off,
retries off, and a fresh home and agent directory per call. Small-change explore starts Haiku and
implement starts Sonnet through Claude Code with `--restricted` and the project's
settings, hooks and MCP servers skipped; Sonnet also gets `Edit` and `Write`,
never Bash or another command tool. The fresh Codex retry can run tests in its
writable sandbox but never commits. On a successful
implementation answer the runner runs its post-run check (targeted, or the
admitted full `make verify` on fallback); a failed post-check gets one fresh
Codex attempt in its configured sandbox, and every attempt repeats the leak check. A failed model
process stops instead of silently changing route, and a review-loop call (through Pi) that has
not ended `REVIEWER_MINUTES` (45 minutes since 2026-10-24) after it started is stopped.
Covered Codex and work-model calls, phase 6's Opus 5.5 calls included, have separate per-call limits configured in
`call_limits` in `model-endpoints.yaml`: explore, draft and review default to 30 minutes;
implement and repair default to 60 minutes. Spec review keeps its separate limit.
When a covered call times out, the phase artefact records `Stage-2 timeout, <date>:`
with its label, route and effective minutes; review records can appear in `findings.md`.
For the other foreign CLIs,
isolation settings are configured on every call, not measured
by these Pi contracts (the maintainer's decision of 2026-09-30, ADR 0007).
The loop's Pi flags were first measured by hand on the pinned version;
**since ADR 0019** the offline suite (`tests/test_pi_contract.py`) starts the
real pinned install. It measures the four-tool declaration and refusal,
extension and MCP startup suppression, skill/prompt/theme discovery reads,
context-file exclusion and scratch-agent separation from saved authentication
and command-valued model configuration. Positive controls run through Pi;
project-resource controls also grant trust so trust refusal cannot mask a
missing discovery flag. Provider contracts read native addresses from the installed Pi catalog and
measure synthetic-key requests and model ids through loopback transport. These contracts do not
measure every other model CLI's isolation settings.
If hooks are not in fact off for a call, the tracked `.codex/hooks.json` shows
the kind of text such a switch would inject into a call that the leak check
does not scan; the runner starts Codex with hooks and memories off, and the ask rule
below still guards one typed by hand. The reviewer's credential
(`OPENCODE_GO_KEY` in `~/.config/cc-routing/secrets.env`) reaches the loop's
Pi call as `OPENCODE_API_KEY` in its environment, never in an argument or a
file; GLM's (`GLM_KEY`, the same file) stays in the runner's environment for
its own call only. Both are scrubbed from everything the runner prints or
writes. GLM's file tools are outside the reach of the Claude Code file tools'
`--restricted` (see "Reads" below; not measured); the loop's are not. The
Stage-1 fallback uses normal Claude Code authentication and never reads
either key.

**The selected subscription profile is the one deliberate pass-through.**
When the calling session selects a Claude profile (`CLAUDE_CONFIG_DIR`), the
runner resolves a nonempty value to an absolute path once, against its own
startup working directory, and passes it to every subscription Claude call:
the keyless work routes (spec-review, the Sonnet fallback routes and the
explicit `--stage2-off` routes), the research swarm's Claude seats and the
Claude availability probe. Those calls then run on the account the calling
session chose and share its usage limit. They also run in the same profile
directory as the live interactive session; whether they read or write its
account state, caches or history was not measured, and that possible sharing
is accepted. Previously calls used the default
profile, whose exhausted limit stopped spec-review on 2026-11-24. An unset or
empty value passes nothing. A leading `~` is expanded, and a path that is not
an existing directory is refused by name before the call starts.

Measured on 2026-12-08 with Claude Code 2.1.336, the logged-in profile without
the runner's flags reached an instruction file (A2). With the flags
(`--restricted --safe-mode --strict-mcp-config`), no hook started and no
instruction file reached the model; the logged-in profile showed 18 skills
and 5 agents (B2), versus 18 skills and 4 agents in an empty directory (B).
Those two runs also differed in login state, so they do not isolate the
profile's contribution. An instruction file inside the profile directory and
settings keys other than hooks remain unmeasured
(`plans/changes/runner-caller-profile/research.md`).

The explore availability receipt binds that resolved profile beside
its other inputs (`claude_profile`, `None` when none is selected): a receipt
prepared under one profile refuses under another, and an older receipt
without the binding refuses too, before any research call starts. The keyed
GLM calls keep their own fresh, empty temporary configuration directory, and
no Codex, Pi or runner-owned verification child receives the caller's
profile; the allow-list holds unchanged for them.

`.claude/settings.json` asks before a `codex` typed directly in a Claude Code
session (`Bash(codex *)`). That is a brake, not a lock: `sh -c`, an absolute
path or a script file passes it, as it does for the merge rules in §2.

**Reads: confined for the Claude Code calls, asked for Codex and for the
loop.** Every Claude Code call (explore, the draft's GLM attempt, implement,
`spec-review`, `review` and the Sonnet 5.5 attempts) starts in the worktree
with `--restricted` and no `--add-dir`.
`claude --help` says `--restricted` "confines the file tools to the working
directories", so the credential file `~/.config/cc-routing/secrets.env`, which
lies outside the worktree, is outside what those calls' file tools reach.
**That is the program's documented behaviour, not measured here:** no test has
run it against a path outside the worktree. Codex's draft, implement and repair
calls are not confined in their reads: only the prompt's request bounds them.
ADR 0017 retains ADR 0016's residual risks for ignored files, external paths
and the git directory. **The review loop's Pi calls are not Claude Code calls,
and they are not confined:** a round's `read` reaches files outside the
worktree (measured with Pi 1.1.0), and the secrets file is among
them; only the prompt's request bounds it. Every Codex prompt and every
reviewer's prompt asks the model to read nothing outside the worktree and the
repository's git directory, and **that is a request, not a lock** — the program can read the
rest of the disk, the customer instance's checkout included. Pi's isolation
flags (no extensions, MCP servers, skills, context files, prompt templates or
themes; no approval; a fresh agent directory and home per call) are configured
on every call and were measured once by hand on the pinned version; the suite
starts no real Pi — a statement of 2026-10-08 that ADR 0019 retired: the
offline contract suite now starts the real pinned install against a loopback
stand-in and holds the tool declaration, the ambient-configuration isolation,
the session policy's foreign-read blocking and the provider address and key
mapping, while the reviewer's reads stay unconfined. The maintainer accepted the unconfined reads as a residual
risk for ADR 0007's reviewers on 2026-09-30, and ADR 0011 accepts it again for
the rungs, naming Pi and the secrets file: the unconfined reads ADR 0007
accepted for its reviewers extend to them. The leak check scans what this
repository presents, not what else the disk holds.

### The draft (phases 2, 2b and 3)

`python3 scripts/stage2.py draft <change>` has Codex (`gpt-6.1-terra`, effort
[`CODEX_EFFORTS["draft"]`](../scripts/stage2.py)) write `spec.md`, `design.md`
and `plan.md` in one call (ADR 0016). The
guards start with `implement`'s preflight: a `research.md` with its bead and
an endpoint declaration check inside that preflight. Next comes the refusal
of pre-existing changes outside the change's `findings.md`, then the draft's
own early statement refusal: before any attempt the runner reads the change's
`decisions.md` through the question-context gate's
statement reader and refuses — naming the file, the question and the remedy,
to complete the interview — an unreadable file or an answered record without
a readable decision statement; `implement` has no such check. The leak check
runs before each attempt's call, with credential scans and exactly one
commit when an attempt passes. A draft's Codex call runs in the CLI's
`workspace-write` sandbox; what the runner can
see — what git reports changed — it bounds: every path outside the change
folder is put back at the baseline before verification, a new ADR file under
`docs/adr/` excepted, and the change's `decisions.md` is put back with them.
If the call moved `HEAD`, the run stops without a rewrite. The draft's gate is
its document check: after the put-back the runner runs exactly the locally
runnable gates of the verify job that the gate registry assigns to the
document subset (`document_gates` in `scripts/stage2.py`), no pytest and no
code or kit gate, outside the machine-wide verify admission (bead
coding-harness-0swp). The check carries none of the admission's ownership,
token or context variables, so it neither waits for nor claims the lock. Its
evidence names the gates it ran and says that no tests ran and that it is not
the full `make verify`. A red check fails the attempt — with
one exception: the runner sets `ADR_ANSWERS_TOLERATE_CHANGE=<change>` for that
one run, and the gate `adr-answers` then reports this change's own missing ADR
answer without failing (another change's missing answer, a refused answer file
and every other gate still do), so the check's exit code decides and the
runner reads no gate output. `implement` and `repair` take the targeted
check, with the admitted full `make verify` as their fallback; a fresh full
`make verify` still runs before phase 6. Only the draft drops to the
document subset. Only the
maintainer's stated answer may create
that file (`decisions/answers/<change>/adr.yaml`); `findings.md` then says the
answer is owed. A new ADR file is one that exists now and that the merge base
of the baseline and `origin/main` does not hold, so a second draft edits (or
renames) the first draft's ADR instead of adding another. The chain is three attempts: Codex, a second
Codex attempt with the first one's diagnostics, then `glm-5.3` with both — a
failed call is put back and moves along the same chain, a failed post-run
check leaves its tree and its quoted block, and three failures exit 1. The
GLM key is read only when the GLM attempt is due, and a draft takes no
`--stage2-off <REASON>`: where Stage 2 is off, Opus 5.5 drafts as §3 says, by hand.

A drafted change runs in this order:

1. `python3 scripts/stage2.py draft <change>` — Codex writes `spec.md`,
   `design.md` and `plan.md`, up to three attempts, GLM 5.3 after two failed
   Codex attempts.
2. The orchestrating session reads the whole draft against the change's
   problem.
3. `python3 scripts/stage2.py spec-review <change>` — Opus 5.5 reviews the
   spec (phase 2a), its rows into `findings.md`; not for a `spike`.
   Before the first Opus round the same verb runs the cheap first round
   (ADR 0016, amendment of 2026-12-08): five parallel passes of the Go model
   declared in `spec_review.first_round` — four with a role, one without —
   write rows `F<pass>-<n>` into a block of their own. The call then ends
   with `next: decide the Flash rows of <change> in findings.md, then
   spec-review <change>`. The orchestrator settles each row (`taken` and a
   redraft, `rejected` with a reason, or a `[DETAIL] F<pass>-<n>: <answer>`
   line in `decisions.md` for a `MINOR` or `[AMBIGUITY]` row) and calls the
   verb again; Opus starts once every row is settled. A round that could not
   run is skipped and retried once; after two skips in a row Opus starts
   without it. The first round runs once per change and does not count
   against the three spec-review rounds.
4. The orchestrator triages the rows: decisions go to the maintainer one at a
   time, details it decides with reasons; the maintainer answers every
   `[AMBIGUITY]` a row raised. From the second round a `MINOR` or
   `[AMBIGUITY]` row may instead be settled as one `[DETAIL] <row id>: <answer>`
   line in the spec's Open decisions section, where it keeps the review
   current (§4, "The spec review before the plan card").
5. When a row needs a spec edit, a second `draft <change>` works the rows in,
   and step 3 runs again on the changed spec: draft and review repeat until a
   current review leaves only settled rows that need no further spec edit, or
   until the third review round has run.
6. After the third round one final draft may work the last rows in without a
   new review; rows still open that are no BLOCKER become named limits in
   `plan.md`. A BLOCKER, or an `[AMBIGUITY]` whose answer changes the spec,
   goes to the maintainer, who authorizes a further round or has the change
   re-sliced. Eligible detail answers alone keep the review current; a detail line
   beside another edit refuses it. An ineligible detail-only draft may use
   the final-draft route.
7. The plan card reaches the maintainer unchanged — the veto stays theirs.

What the runner cannot see: which paths a draft's Codex call reads, and
whether its sandbox in fact confines its writes. The put-back bounds what git
sees, not what the program touched elsewhere — not an ignored file, not a
path outside the worktree, and not the repository's git directory (`.git`:
hooks, config), which `git restore` and `git clean` never touch although the
runner commits right after the draft; that residual risk is ADR 0016's to
state, and the first real draft is a later change's.

### The spec review before the plan card

A `bounded`, `feature` or `architectural` change reaches its plan card, and
`implement`, only with a current spec review; a `spike` stands outside this
rule (bead coding-harness-ttic). The rule is enforced where it costs: the
`implement` verb refuses before any model starts, on every route,
`--stage2-off <REASON>` included, and a change implemented earlier faces it again on
its next `implement`.

- **What counts.** Only a block the runner wrote: an Opus 5.5 block, or a
  block of the declared fallback reviewer, with readable rows or the exact
  answer `No finding.`, and the runner's matching `Stage-2 call … ·
  spec-review` line directly above it. Prose, a refusal, a failed call, a
  Codex block or a hand-held review counts as no review; one table line that
  does not parse makes the whole block unreadable.
- **What makes it current.** The block records the SHA-256 fingerprint of the
  spec body, everything after the front matter, as the review prompt carried
  it; a body that differs, an uncommitted edit included, makes the review
  stale, and a front-matter edit does not. A block without a fingerprint
  counts only when its day lies before the fixed implementation day written
  in the runner; it is compared by day with the committer day, in UTC, of the
  last commit that changed the spec body, and an uncommitted body edit makes
  it stale. From the second round one exception holds: an Opus review - the
  Opus re-check of a fallback included, a fallback block itself excluded -
  stays current when the only body changes after it are one-line
  `[DETAIL] <row id>: <answer>` entries and blank lines added in the spec's Open decisions
  section, each naming exactly one row of that block, by the id the reviewer
  assigned, whose Severity cell is exactly `MINOR` or `[AMBIGUITY]`, with the
  reviewed lines kept in order and only the `None open.` placeholder removed,
  for the first answer. Any other change besides detail lines and blank lines refuses the
  review again, the final draft after round three included; a first-round
  edit or unavailable body history leaves the rules above in force. When the
  reviewed section is unreadable but the current section is readable, a newly
  added detail line alongside any other body edit still refuses the final draft.
  Other unreadable sections leave the existing rules in force.
- **Open ambiguity.** In the newest qualifying block, a row whose Severity or
  Finding begins `[AMBIGUITY]` and whose Status begins `open` refuses
  `implement`, and the refusal names the row. A matching eligible detail
  answer - a line that names the row's id and whose row's Severity cell is
  exactly `MINOR` or `[AMBIGUITY]` - releases the row while the exception above holds;
  an answer the newest review already read releases no newly raised row.
  Otherwise the row holds. While no further round is released, the maintainer
  may settle such a row in `decisions.md`, with a question of the change headed
  `Q-<n> · Ambiguity <row id>` and an answer.
- **Three rounds.** After the third round one final draft passes without a new
  review: one changed spec body after the newest qualifying review; a later
  body change needs a current review again. A draft without detail lines keeps this route; an ineligible detail-only
  draft may also use it, but a detail line beside another edit cannot.
- **Further rounds.** Every round beyond the third needs its own maintainer
  record: a question in the change's `decisions.md`, answered by the maintainer
  with an answer beginning `authorized`, headed
  `Q-<n> · Further spec-review round <N>`, where `<N>` is the number of the next
  round without leading zeroes and nothing follows it. For round four the
  heading `Q-<n> · Fourth spec-review round` counts too. A record releases only
  the round it names. Without one, or instead of one, the change is re-sliced.
- **When Opus fails.** A call that exits nonzero, runs over the call limit, or
  answers empty or unreadably is retried once after the configured pause;
  then the declared fallback reviews through the runner's Pi on OpenCode Go,
  the leak check first, and a leak-check BLOCK starts no fallback call. The
  call limit, the pause and the fallback model, a DeepSeek model admitted on
  OpenCode Go, stand in one place, the `spec_review` block of
  `model-endpoints.yaml`. A fallback block is headed
  `## Phase 2a — fallback <model>, <date>` and keeps the model it records, so
  switching the declaration never voids it.
- **The Opus re-check.** A current fallback review is re-checked by Opus in
  the next day session: the next `spec-review` call on the unchanged spec.
  The re-check replaces the fallback review in the same round and counts as
  no new round; a BLOCKER from it after round three goes to the maintainer as
  above. The re-check counts as an Opus review for the detail-answer
  exception; the fallback block itself never does.
- **The morning inventory.** `python3 scripts/stage2.py
  --spec-review-inventory` measures every non-archived change folder that
  holds a `spec.md`, implemented changes included, with the same admission
  `implement` faces. It lists, each in a group of its own, the changes whose
  class is missing, invalid or disagreeing; the changes whose spec review is
  missing, unreadable, stale or ambiguous; and the changes whose newest
  current review is a fallback, for the Opus re-check. The morning handover
  includes its output; whether a missing review is caught up is the
  maintainer's decision, per change.

### The interactive session (`session`)

`python3 scripts/stage2.py session <change> --model <id>` starts one interactive
model session for the change in a new macOS Terminal window, from the same
checked runner as every other call. The `--model <id>` is required and taken
literally: a plain id selects what `openai-codex` lists and dispatches the
official Codex CLI; a full `opencode-go/<model>` id selects `opencode-go` when
that entry lists the bare `<model>`, as the reviewer declaration writes it, and
dispatches the pinned Pi through the repository wrapper `tools/pi/pi` with the
full id: the id names the endpoint, not the
program, and the OpenCode CLI is never called. No alias, no prefix guessing, and the
session approves no endpoint: a model the declaration does not list for a session
transport is refused before anything starts, and the Pi path opens only for the
models that `opencode-go` lists for framework content in `model-endpoints.yaml`.
A Pi that is not the pinned version is refused; the runner checks the pin after
its argument and handover checks and before any call, so nothing is sent first —
the pin check and the confirm-load, like the dispatch itself, go through the
wrapper (ADR 0019), never a global `pi`. `--handover <path>` names another
handover inside the worktree; without it the change's own `handover.md` under
`plans/changes/<change>/` is the first prompt. The file must be a readable,
nonempty UTF-8 regular file inside the dedicated worktree; the prompt is bounded
at 32 KiB and the whole command at 64 KiB.

A session runs only in the change's own dedicated worktree
(`<main checkout>/.claude/worktrees/<change>`, attached branch, that directory
as the working one) and only on macOS. Before anything opens, the runner checks
the declaration, reads the handover, and runs the leak check over the tree, the
index, the history and the exact outgoing prompt — the check runs twice in the
same invocation: once after the handover is read, and a second time immediately
before Terminal is told to start. It covers this launch only: nothing later is
scanned — not later prompts, not edits, not a model switched in the session's
own user interface — so another model goes through the runner again. The tool
permissions are a configuration, not a confinement at the operating-system
level. Codex gets `workspace-write` with approval on request. Pi asks for no
approval and has no sandbox, so the runner supplies one policy extension, copied
into the session's private directory and loaded alone (`--no-extensions -e`).
The session also takes `--no-mcp`, `--no-skills`, `--no-prompt-templates` and
`--no-themes`, so an MCP server cannot add a file tool that the extension does
not see; context files stay on, so the session reads the repository's
`AGENTS.md` (maintainer, 2026-10-09). The extension keeps `read`, `grep`, `find`, `ls`, `edit` and `write` inside the worktree,
keeps `edit` and `write` off its own file, `.stage2-sessions/` and `.pi/` (not
`.git/`), and asks before a recursive `rm`, `sudo`, `chmod` or `chown` with 777,
and before the git commands that discard unsaved work (`git reset --hard`,
`git clean`, `git checkout -- <path>`, `git checkout .`, `git checkout -f`, and
`git restore` unless it only unstages), blocking them when no UI can ask. The
patterns read the command's text and do not parse the shell: a word split by
quotes (`s""udo`), built by expansion or run through `eval` or `sh -c` is not
recognised, and everything else the list leaves out runs unasked. The runner
confirms only that the extension loaded (Pi lists its flag in `--help`); how its
handlers behave is held by tests that run without Pi. Every shell command
outside the dangerous patterns runs without a question, network programs and
`git push` included, and a shell command, asked or not, can read what the user
can read, the sign-in directory `~/.pi/agent` included: `cat` on it does not
ask, and its output goes to the endpoint. The Pi session signs in with that
directory, which may hold other providers' credentials, so a model switched
inside the session can leave the declared endpoint unscanned. The runner
passes neither `PI_CODING_AGENT_DIR` nor `SSH_AUTH_SOCK` on, so a custom agent
directory is ignored and `git push` over SSH fails inside the session.

One audit line goes into the change's `findings.md` per attempt, first with
`dispatch pending.`, then `dispatch accepted.` or `dispatch failed (<why>).`
(the file's `updated:` date follows the write; no other line changes) Accepted means Terminal took the command, nothing
more: whether the CLI started, authenticated or answered shows in the new
window, and a missing CLI or `osascript` is refused beforehand as a
prerequisite. The runner's launch files live in a fresh private directory under
the gitignored `.stage2-sessions/` in the worktree; they carry the launch script
and, for Pi, the policy extension, no prompt and no credential. A refused or failed attempt, or one
stopped before the dispatch, removes its directory, an accepted one keeps it for the session to load, and
nothing user-owned there is ever written or deleted. The runner reads no
credential file, copies no caller token, hands Pi no key and sets no Pi agent
directory, and starts no headless verb — no `codex exec`, no Pi print or RPC
mode, and no call to the OpenCode CLI. The verb neither runs the review loop nor
changes which reviewer sees what: the review order is not this verb's business.
Its decision record is ADR 0012.

### The review loop (phase 4b)

**Fresh availability-enabled runs (Q-16, ADR 0021):** first run
`python3 scripts/stage2.py prepare-loop <change>`. The runner refreshes Pi's
catalog and probes admitted candidates with static input and no tools.
Timed exclusions are skipped without a call; GLM through OpenCode Go is not
excluded (the 2026-10-21 GLM outage covers the Z.ai route only). Paid candidates require known cost, admitted terms and catalog presence.
Report its timestamped reachable/failed/skipped list and selected stages in
the main Claude Code or Codex conversation, then invoke `review-loop <change>
--availability-reported <id>` with the printed report id. This acknowledges
the report; the runner cannot inspect the conversation UI. The external
receipt is bound to the worktree, configuration and diff and expires after
900 seconds. Changed inputs or failed preparation invalidate it. Preparation
adds one actual call per tested candidate and is no review-quality or billing
measurement. Fresh focused runs use reachable models for two seats per lens
and, when required, a free second round over the whole diff, both without the
research evidence sidecars. Earlier snapshots
retain their frozen stages and two-round cap. A run with history cannot be
reset by preparation.

**Paid terms expire (ADR 0022, bead coding-harness-abra).** Every
`modelle_terms` record of a paid model carries `valid_until`, a quoted ISO
calendar date the reading is valid through; the following UTC day it is
expired, and the judgement reads UTC, never the local calendar. A record
without a usable `valid_until` — missing, not a quoted date, or an impossible
calendar date — grants no admission, and the runner never infers, extends or
renews a date at runtime. A refusal names the model, says whether the expiry
is missing, invalid or passed, and names the recorded date once it has
passed. From seven UTC days before expiry through the expiry day,
preparation and every round — fresh, legacy or resumed — print a warning
with the model id and date, and the round's notes carry it, so the released
findings keep it; a warning neither admits nor refuses, an expired reading
is a skip with its reason, not a warning, and a skipped record with a valid
date warns too. A saved selection or a fresh receipt does not keep an
expired member admissible: the round is refused before the call, and the
run's history stands. Renewal is not the runner's: a reading is introduced
or renewed by an agent's dated source re-read and a decision pull request
merged by the maintainer; where the source states an end date it is
recorded, and otherwise a record expires `gelesen` plus 30 calendar days.
Migrated 2026-10-26 on that rule; both DeepSeek readings carry the
documented 2026-10-25 source re-read and expire 2026-10-31.

**The focused loop is what a fresh run does when the central declaration
stands** (bead coding-harness-3rtn, ADR 0030). The `review_loop` section of
`model-endpoints.yaml` is the one authority for the lenses, the seat counts,
the round count, the finding cap, the minor-only early end, the phase-6
re-check budget and the shadow/live mode; the runner validates it before any
call and refuses, naming the field, when a value is unknown, duplicated,
out of range or contradictory. One round per call still holds. Round 1 seats
each of the five approved lenses twice: the fixed DeepSeek Flash seat and one
challenger drawn per lens with a recorded seed from the reachable challenger
pool; each lens's prompt carries only that lens's check questions and the
evidence self-check, and every seat is a separate read-only call through the
same admission, leak and credential boundaries as any paid member. A seat-1
model that admission no longer admits falls to the lens's first eligible
substitute and is reported; a lens with no reachable candidate persists a
waiting state, and every later call draws its missing seats (or a waiting
free round's roster) again. A round that aborts after some seats answered
keeps their answers with the run, so its resume calls only the missing seats
on the same input. The run stops five hours after the waiting state was
persisted; after that stop `python3 scripts/stage2.py prepare-loop <change>`,
its report shown in the main conversation, and then `review-loop <change>
--availability-reported <id>` prepare it anew. At most one reviewer of an
implementer family sits on a lens, and a sole reviewer sits in none (the
implementers are the models whose `implement` attempt in the plan's
`## Time used` was accepted and so left edits in the reviewed diff; rejected
attempts and repair models add none). A `bounded` change and a text-only
change skip the free round entirely; a text-only change skips the loop and
goes to phase 6. For a full change in shadow mode the runner schedules one
free second round over the whole post-repair diff, evidence sidecars left out
as in the lens stages — up to three models of
distinct families drawn at round start from a fresh availability report
(`prepare-loop`, then `review-loop --availability-reported <id>`, where the
central file declares the availability preparation), never the OpenAI
family or the Codex endpoint, a family shortfall reported, never silently
filled — unless
the minor-only early end applies: round 1 brought at least one accepted
finding, all of them MINOR, and every repair-requiring MINOR (logic, state,
tests, security, false statements) is repaired; maintainability, clear style
and taste MINORs defer to the weekly clean-up without blocking the early
end. After the free round at most one final repair precedes phase 6. Phase 6
bounds its re-checks to the configured ordinary budget (initially one); the
budget is kept beside the loop record and survives the release of the first
review. A re-check is booked before its call and the booking stays spent when
no verdict follows: nothing releases it yet (a follow-up bead, "Release a
phase-6 re-check booking when no verdict follows", is named in `plan.md`,
Known limits); each re-check's verdict names the budget route it spent, so a lost
budget counts the re-checks and the authorizations `findings.md` shows as spent.
`review --night` spends the run's single night exception on one evidenced
repaired mechanism linked to all unresolved rows, recorded first with
`python3 scripts/stage2_review_lenses.py night --change <change> --mechanism
<id> --repair-revision <commit> --rows <ids>`; `review --authorization <id>`
spends a maintainer choice recorded with `python3
scripts/stage2_review_lenses.py authorize --change <change> --id <id>
--mechanism <id> --repair-revision <commit>`, single-use and valid only while
the reviewed head is that repair revision. MINOR rows reported on the maintainability or clear-style nature
are collected weekly by ISO merge week into one clean-up bead and its own
pull request, with change-qualified source row ids; the orchestrator writes
the bead, no reviewer or repair model does. A snapshot created before this
policy keeps its frozen settings: the legacy route below runs at most two
rounds before it completes or the maintainer restarts it. A fresh run starts
only from the declared section: a central file without it, or with a
malformed one, refuses before any model call and names the field (criterion
5); no legacy ladder starts. Before its first call every start also refuses
an endpoint the declaration does not clear and names each paid model it
skips (`scripts/stage2_review_start.py`, decisions Q-47).

After implementation and before phase 6, the legacy `review-loop` runs one round per
call, and the loop runs until a round is clean — every row of a round
decided and none accepted (ADR 0021) — or the ladder is consumed, with a
maximum of two rounds for a legacy snapshot. Round 1 is the **free swarm**: a
forced live catalog refresh (`pi update --models` before `pi --list-models`,
no stale cache listed) discovers the models the `opencode-go` provider offers,
and the `free_stage` rule in `model-endpoints.yaml` — provider, id suffix,
includes, excludes — selects the members; they review in parallel, each with
no tools, from a scratch directory, and their only input is the
implementation diff: bounded hunks of source and test code against the merge
base with `origin/main`, uncommitted and untracked code included. The catalog
is a live intermediary (`pi.dev`): the check proves which catalog was read,
not what OpenCode Go bills. The prompt carries the implementation diff up to
the shared bound of `REVIEW_DIFF_MAX_LINES` (4000 lines); a cut, whether by
that bound or by the free stage's own file or total limits, is recorded in the
round, and a round over a cut diff never counts as clean (R-12, R-15). When
every free member fails with a rate-limit (429) or unavailability error, the
run drops the free stage and the Flash swarm takes the round in the same
call, with a notice naming each member and its error (bead
coding-harness-pj98); the Flash round then has its own deadline, so that call
can take two round limits. Any other failure still writes nothing. Round 2
is the **Flash swarm**: the three cheapest reachable admitted models of the
`flash` subgroup in parallel — without the preparation, the first three in cost
order; the `flash_swarm` list is legacy configuration no code reads — with the
paid rounds' read-only tools. The Flash swarm and the ladder rounds receive
the full change diff, subject to the same shared 4000-line bound, not the free
stage's implementation-only diff.
One deadline of `REVIEWER_MINUTES` covers the round's members and every
replacement (R-8).

**The read boundary is a request today, not a mechanism (R-5, accepted in
writing 2026-10-20).** A paid member gets the read tools and a prompt sentence;
the pinned Pi has no sandbox, and `read` resolves absolute paths without
containment, so nothing keeps a member out of a sibling checkout — house rule 6
(the customer instance out of bounds) has no mechanism on this path. The
maintainer's answer to Q-3 of the night interview: document it here, and enforce
it as its own work. Enforcing means a member runs inside a copy that holds only
what it may see, with the filesystem — not the prompt — as the boundary; the
`red_first` worktree shows the pattern, and `tmux`, `herdr` and `orca` are to be
read as possible carriers of that isolation (bead `coding-harness-8df`). Every later round calls one eligible rung of the
`review_ladder` subgroup by `anfragen_5h` descending (ties by id, missing values last).
A member that fails is named beside its round's rows; a round completes when at least one member answered, and an
attempt whose every member failed completes no round and consumes no stage.
A member whose answer is malformed — no six-cell row and not exactly `No finding.` — is asked once more with the
format reminder: the second call is checked, audited and under the round's one deadline like every other, the record
keeps both answers, and a second malformed answer fails the member as today (bead coding-harness-70rw).
When every stage of a run is consumed and the last round was not clean, the
ladder is consumed and the loop starts nothing: no model is substituted, and
no maintainer decision is needed for that alone. A rung or Flash member the
current declaration no longer admits (expired, missing or malformed terms, a
dated skip, an exclusion, a removal, unread retention or training terms)
counts as consumed; a Flash stage counts as consumed only when no member is
admitted and no unconsumed admitted rung could replace one. With at least one
completed round since the last restart, `review-loop` exits 0 after the
existing stops (undecided rows, unmarked `fixed` rows, origin and record
integrity, the clean stop, the repair brake) and prints exactly one line on
standard output:
`next: repair <change>` while any round of the run since the last restart holds
a taken row that no repair has marked `fixed` — an unmarked taken row
included — and `next: review <change>` once every taken row is repaired. A
cut last round with no accepted finding names `review` as well. Diagnostics,
such as each passed-over model with its reason, go to standard error. The same
instruction is written as schema-validated JSON (`scripts/next_step_schema.json`:
schema version 1, change, verb `review`, `repair`, `hand` or `review-loop`, row
ids, producing verb and UTC time) to `next.json` beside `loop.md`, never into
Markdown; a failed validation or write exits 1 without the line. Every
`review-loop` call removes the previous `next.json` first; a successful
`repair` writes one for `review-loop` (or `review` when the repaired batch held
a phase-6 row); `triage`, `release-loop` (also
`--stage-failed` and `--restart`) and the phase-6 release remove it. A run
without a completed round whose stages are consumed still refuses with exit 2.
After the last repair, phase 6 follows as ever: a fresh full `make verify` and
the independent reviewer's read of the whole diff, also when the loop's diff was
cut, come before the release. A later re-check may read the repair only
("What a phase-6 re-check reads"). The rows
go into a **loop record** outside the worktree and outside the git directory
(`${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/<change>@<digest>/loop.md`),
not into the repository: the phase-6 reviewer writes its verdict before it
reads any loop row. The record carries the run's snapshot — the discovery
check, the stage membership and what is consumed — and neither a release nor
an edited configuration resets a stop or replays a consumed stage.

A record is written whole or not at all: each write goes to a temporary file
beside `loop.md` and replaces it in one step. The record is the only memory
of a run, so a lost one stops the loop rather than starting it over: while a
review-loop audit line remains unaccounted for in `findings.md` after the last
release or restart, and no record exists, `review-loop`, `release-loop`
(also the release inside `review`), `prepare-loop` and
`release-loop --stage-failed` refuse. `triage` separately refuses whenever this worktree
has no record of the change, regardless of pending audit calls. When unaccounted audit calls reveal a missing record, the
refusal names the expected record path. When active records of the same change stand under other
worktree keys of this repository in the same state directory, it names every such key.
The keys are derived from `git worktree list` alone; a listed worktree remains discoverable
even if its directory is gone. Records of worktrees no longer listed by git, of other
repositories and of other changes are never named, and
neither is anything already archived. A review-loop call that wrote audit lines and then ended without
writing its round appends the runner's **no-round line**, `Loop attempt:
<date> — no round was written; …`, so a retry after an attempt whose every
member failed still runs. Each no-round line's `audit calls: N` accounts for
only the last N pending audit lines at that point; earlier unaccounted calls
still refuse, even if they precede the last no-round line. A marker without
a count accounts for no calls. This bookkeeping line is also appended after
a `Refused` stop that follows audit writes: it is an explicit exception to
runner review R-4's rule against writes after refusal, needed so a refused
replacement does not make a retry look like a lost record. It consumes no
stage and records no round. When findings.md carries a completed round, the
maintainer can pass this refusal with `release-loop --restart --reason
<reason>`: the restart line excludes the earlier unaccounted calls and the
next `review-loop` starts a fresh run. It does not recover the lost record.
Without a completed round, restart refuses; the maintainer must reconcile
the missing record. This resolves the lost-record recovery question: the
existing restart is the way past the refusal when its precondition holds.

A record that is not lost but stands under **another worktree's key** — the
change was continued in a second worktree of this repository — is never
adopted by an ordinary verb; each worktree's record stays private, and the
plain `--restart` refuses while such a record is active, naming its keys. The
maintainer supersedes it explicitly: `release-loop <change> --restart
--supersedes <key> --reason <text>`, repeating `--supersedes <key>` in that one call for every active other-worktree key.
Supersession reads each selected record only under its lock, moves everything
a release would delete — `availability.json` included — into one unique
archive directory
`${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2-superseded/<change>@<superseding-digest>@<UTC timestamp>/`, one subdirectory per key, keeps the research state
at its own key, and then writes one `Loop restarted:` line whose tail begins
with the fixed clause `superseded record` and names every key, its
round-number range, its archive subdirectory, the audit calls pending since
the last release or restart (zero allowed and reported as zero) and the
reason. An interrupted supersession is completed by repeating the same
command: the staged archive's manifest carries the complete key set and the
superseding worktree key, the retry matches its accounting line to the archive
by the archive directory name, and it completes only that worktree's own key
set. The next `review-loop` in this worktree is a fresh run; its rounds — and
every later release's — continue after the highest round ever assigned, a later
plain restart takes the highest round ever assigned, the clean stop and the
repair brake read only the rounds after the restart, and a release before the
first fresh round fails without writing. A record that is genuinely lost —
its key is not derivable from any listed worktree, or it sits in another state
directory — is not recovered by this: the command refuses it exactly like any
other missing record.

The orchestrator writes beside each row its `Status` — `taken — <test or
criterion>`, `taken — not a test — <reason>` for a finding no test can show,
or `rejected — <reason>` — and, for a taken row, `Broke a test`. The
orchestrator also sets each accepted row's `Origin`, the provenance the repair
brake reads, and never leaves it to a reviewer: `base` for a finding that
existed before any repair and that no repair caused, or `fix-r<N>` (N a
positive whole number without a leading zero) for a finding that repair round
N caused. `review-loop`, `review`, ordinary `release-loop` and `repair` refuse,
naming the row and its place, while a taken or fixed row in the loop record
or a phase-6 table carries any other value; the orchestrator corrects the cell
and runs the verb again. These checks read the loop record and the newest
phase-6 table. Repair uses one resolver for target selection and the
target-Origin check: the latest row of each finding ID across tables is current,
with the active loop record after findings history. Repeated IDs across tables
are a finding's history; IDs must be unique only within one table: duplicates
involving a taken row refuse repair; decided duplicates in passive history
produce a notice. Every selected current
taken row needs valid Origin before any call or write, including older phase-6
and released tables. The refusal names each offending resolved row by ID and
file (`loop.md` or `findings.md`), without back-computing headings or occurrences.
Ordinary release checks the record before writing the released block; released
and superseded history that repair does not select needs no backfill.
`release-loop --restart` and `release-loop --stage-failed` do not check Origin.
A round whose
rows are all rejected, or that reports no finding at all, is clean: the loop
ends there, after the first round included. The runner's
`repair` verb repairs the taken rows ("Repairing taken findings" below) and
runs the repair's targeted check (the touched and linked test files and gates; the full `make verify` when the repair touches shared infrastructure, would run `tests/test_stage2.py` whole, or meets another fallback of the runner's targeted selection (`targeted_selection` in `scripts/stage2.py`: for example a `conftest.py`, production code without a linked test, an unreadable link inventory)), which must be green before the next round starts; the review verb requires a fresh full `make verify` before phase 6. **The
evidence rule of §2 holds here:** a finding is taken
only when a test demonstrates it or the spec supports it. A row left
undecided holds the next round and the release. Two consecutive rounds whose
only accepted findings begin `fix-r` trip the **repair brake**: the next
round is refused and the maintainer decides what continues.

The phase-6 reviewer writes its verdict first: the table, and under it the line
`Phase 6 verdict: <reviewer> <session>, <date>` (the runner writes it for its
own call; an Opus reviewer by hand writes its own). A block written by hand
takes the runner's form: the heading `## Phase 6 — Opus 5.5, <date>`, the
table, exactly one line `Reviewed commit: <full sha of the reviewed head>`, and
the verdict line; when the reviewer found nothing, the table is replaced by the
line `<reviewer> reported no finding.` (for example `Opus reported no
finding.`), so `scripts/enqueue_pr.py` reads it like a runner verdict. A block
written by hand carries no `Reviewer session:` line: the runner writes that
line for its own call, and nothing reads it. Only then does
`release-loop` carry every loop row into `findings.md` with the reviewer its
round had, and the reviewer marks each row in its `Phase 6` column, `agree` or
`disagree — <reason>`. The mark judges the row's recorded disposition, its
Status cell, alone: `agree` means the recorded status holds and `disagree`
means it does not (for a fixed row, no fault of the finding remains; for a
rejected row, the finding needs no repair; for a released `taken` row with a
filled `Broke a test` cell, the recorded repair holds). A wrong recorded reason
or a named test that does not exercise the fault changes no mark. The `Broke a
test` cell records the repair run's evidence and is no finding of its own: its
value alone, `yes` or `no`, changes no mark. A
`disagree` mark prevents queue admission: the queue check refuses the row, and
a historical mark is neither rewritten nor reinterpreted. A row that still
stands `taken` is refused as well, whatever its mark: only `fixed` and
`rejected` are settled. The queue check also refuses a released row whose
`Phase 6` cell is `—`, `no answer` or empty, and one whose mark it does not
recognise.

The phase-6 verdict is requested in English (`Answer in English.` in
`prompts/06-review.md`; bead coding-harness-tscc). The runner checks a valid
verdict with one fixed, dependency-free heuristic over the combined Finding
cells: German function words and words with ä, ö, ü or ß, outside paired
backticks and double quotation marks and outside tokens with a slash, a dot
between word characters, an underscore or a `:line` suffix. It is an
approximation, not a language classifier, and it can miss short or mixed German
prose. When a valid first verdict is detected as German, the runner saves that
answer as protected local evidence below the worktree's git directory (it is not
quoted in `findings.md` and goes with the worktree), then asks once, in a fresh
call that carries the first answer, for the same findings again in English in
the same table form.
The retry passes its own leak check and is audited as `review (language retry)`.
A valid replacement is recorded unchanged, without comparing its findings to the
first answer's, and the verdict block names the evidence file; a replacement
still detected as German is kept with a notice. When the replacement is
malformed or its call fails, or the evidence cannot be saved, the first verdict
stands with a notice naming the failure. The loop marks are one more fresh call
that carries the recorded verdict. A leak-check BLOCK on the retry is the exception: the
review stops with no fallback verdict and no release. This retry is not the
review loop's malformed-output retry above, and a malformed first verdict still
gets the rejected-evidence record and no retry.

A release needs a `Phase 6 verdict:` line written after the last released
block and after the last `Loop restarted:` line, so a restarted or continued
run never releases on an earlier verdict. Every released block carries the
runner's line `Record digest: sha256:<hex>` of the record it released; a
second `release-loop` over a record whose digest equals the last released
block's appends nothing, removes the record and says so. Each block also
carries `Record identity: sha256:<hex>`, a hash of the round headings and the
ID, Severity, Dimension, Where, Finding and Reviewer cells of each record row,
excluding Origin, Status and Broke a test. For compatibility, reconciliation
also accepts the earlier identity formula: the round headings and the first
seven cells of each row, including Origin but excluding Status and Broke a
test. New and reconciled blocks carry the identity that excludes Origin.
When identity matches the last released block but digest differs (for example
after repair or stage retirement), `release-loop` rewrites that block in
place from the record, including statuses, snapshot, kept words and digest,
preserving its heading and Phase 6 cells. It then removes the record without
appending a second block or requiring a new verdict. A released block can
therefore change on retry; its rounds are still counted once. If neither
hash matches, release refuses when a record row id is already released or
a record round number is at or below the released round count. The refusal
names the overlapping row ids and round numbers, appends and removes
nothing, and requires the maintainer to reconcile the extended record.
This includes extending a record left by a crash between append and removal;
such an extended record is not automatically reconciled.

### Repairing taken findings (repair)

**The orchestrator decides, the verb repairs, the reviewer re-checks.** The
orchestrator writes `taken` or `rejected` on a phase-6 finding as into a loop
row, marks a finding no test can show `taken — not a test — <reason>` when
taking it, and starts the re-check afterwards: the loop's next round for loop
rows, `review` for phase-6 findings. The verb starts no review of its own.

`python3 scripts/stage2.py repair <change>` takes every taken row — of the
loop record, of every released block and of every phase-6 table — to Codex
in one guarded call, using the latest row of each ID across tables, with the
active loop record after findings history. Repeated IDs across tables are history.
It refuses while a row stands undecided or an ID is doubled within one table
and either duplicate is taken; decided duplicates in passive history produce a
notice. Before the first call or write it checks every selected row's
`Origin`, an older block's selected row included: a selected row of any
block — the loop record, a released block, any phase-6 table — whose
complete trimmed cell is not `base` or `fix-r<N>` (N a positive whole
number without a leading zero) refuses the repair, which names every
offending row by ID and file (`loop.md` or `findings.md`), and the
orchestrator corrects the cell and starts the repair again. Released and
superseded rows that no repair selects keep their exemption: history is
never swept for provenance, and no other verb gains this check.

When the live record shadows a released copy in `findings.md`, repair fixes
only the live row and prints a notice. The released copy stays unchanged: an
outstanding status there remains outstanding after a successful repair until
the next `release-loop` rewrites the released block from the record.

Before any model call, repair classifies every selected row by the repository
paths its `Where` cell names, read the way the checkpoint's own protection
reads them — case-insensitive prefixes from the committed provenance map and
the runner-held paths, with the change's own folder exempt. A token counts
whether it stands bare, in backticks or as the text or target of a Markdown
link, without a trailing line location, and a directory counts with its
trailing slash: a bare word that equals a held directory prefix names it,
whether or not the directory holds a tracked file. An opening bracket, quote
or backtick whose partner sits on a later token (`(AGENTS.md, rule 9)`) is
stripped alone. External URLs and paths outside the checkout name
nothing, an unknown location is never a refusal, and prose names a path only
by accident: a bare word equal to a tracked directory name does name that
directory (`prompts`, `templates` and `docs/adr` each resolve to the directory
with its slash), so `see prompts.` is a held row. A row that names any
held path is handed to the orchestrator before the call: the runner prints
the row with its normalized held paths and the reason `runner-held path`,
appends one dated `Hand steps for the orchestrator` listing — one bullet per
row with its ID, held paths and reason — to `findings.md` before the attempt
snapshot, and leaves the row's Status and `Broke a test` cells untouched. A
row already listed there with the same held paths is reported again but not
listed again. A held-only run judges "already listed" against the committed
`findings.md` (`HEAD`), not the working tree: a listing a failed mixed run left
uncommitted is committed by the next held-only run, and only a run whose held
rows are all listed in `HEAD` commits nothing new and says so. The listing
names the file each row's Status is edited in: `findings.md` or the loop
record with its path. The listing is not a findings table: no later resolution
reads its bullets as rows. When every selected row is held, the run makes no
model call and repairs nothing; it runs the document gates over the listing,
writes its own measured time line when the plan has a `## Time used` heading,
and exits 0 after the existing checkpoint commits the listing under
`docs(<change>): hand steps for the orchestrator <ids>`. A red document gate
exits 1, commits nothing, adds no listing and returns `findings.md` to its
state before the run. That commit is a
hand-off record, never a repair: no test ran, and exit 0 does not say a row
is fixed. A mixed batch dispatches only the committable rows, tells the model
the held rows are not its work, ignores an answer line whose ids before its
first colon are all held rows, whatever words surround them, fails a line that
names a held row together with a taken one (the message names both), and names
the held rows as hand steps in the commit body while the subject carries only
the repaired IDs. The orchestrator books each handed row itself from the
listing: `fixed — tests/<path>::<function>` with its `Broke a test` mark when
a test shows the repair, `fixed — guard test — tests/<path>::<function>` only
for a row taken as `taken — guard test — <reason>`, and only a row taken as
`taken — not a test` may be booked `fixed — not a test — orchestrator hand
edit <sha>`.

After the model call, verification and answer check, repair checks every
selected row against its resolved contents and location on disk. If a selected
row changed since resolution, repair refuses before the checkpoint commit and
writes no fixed status to either `findings.md` or `loop.md`. The diagnostic
names the row ID and file and says that no fixed statuses were written. This
is a late check: the model call has already run, unlike the Origin refusal
before the first call or write.

The model answers one **fixed line** per row, `<ID>: fixed —
tests/<path>::<function>` or `<ID>: fixed — not a test — <reason>`, in the
form of ADR 0013's criterion ledger; only a row taken as `taken — not a test`
may be answered `not a test`. Headings, fences and report prose around the
fixed lines are ignored, and so is an explanation beside a row's one fixed
line; a colon line whose id looks like a finding id
(`L1-2`, `F-12`) and names no taken row still fails the attempt. A row takes
exactly one distinct fixed line: a repeated identical fixed line counts once,
and two different fixed lines for one row fail the attempt as `several fixed
lines`, with both claims quoted and the attempt's saved answer named. Loop ids
always count; letters-hyphen-digits ids count only when their prefix occurs
in the change's row ids, including rejected and fixed rows; `L` counts only
when the change has a loop row. A colon line whose right side is a fixed
status (`fixed — …`) also fails when its id names no taken row, whatever
the id's shape. Other prefixes (such as `ADR-0017:` or `UTF-8:`) remain
report prose when their right side is not a fixed status. A hand
repair books itself in the row's Status alone: replace the finished row's
`taken — …` with one of the three fixed statuses and set the loop row's
`Broke a test` mark from the evidence: `yes`, `no`, or
`yes — guard test — tests/<path>::<function>` after both guard proof legs pass. A Status that still begins `taken`
while naming a fix in the old form (`; fixed by …`, `; fixed: …`,
`; repaired by …`) stops the repair before any call, and the row stands as it
is. Backtick-quoted markers do not count; if the row is not repaired yet,
reword its reason so it names no fix instead of marking it fixed.
**Red first:** the runner proves each repair of code by running the named
test alone against the baseline's code, in a
temporary git worktree whose `tests/` is the attempt's, and accepts a test
only when pytest exits exactly 1 there, with a qualifying failure recorded. A refusal
names the actual exit code and the first recorded outcome (pass, empty selection,
collection error, skip, xfail or XPASS); when no case ran, it shows the protected tail of
the combined output, at most 40 lines and 4,000 characters. The repair prompt names the accepted
plan's standing ledger tests as pytest targets before handback, and commands Codex to run
ruff and those standing tests itself; missing written entries remain owed, while missing unwritten
entries are named but not owed; a file-only fallback delegates the same cheap checks to
the runner, which stops at the first red one before post-run verification. An
attempt's edit of the change's `findings.md` is restored from the runner's
pre-call snapshot before any check reads model-written state: the fixed lines
are validated against the restored file, and the restoration stands in the
attempt's bookkeeping with its real verdict — a note beside the failure when
the attempt is rejected, a quoted notice under its audit line when it passes.
Post-run verification runs the repair's targeted check: whole touched and
linked test files, accepted-ledger and retry selections, read-only ruff checks
of touched Python files, and applicable local gates. It requires full
`make verify` on fallback when targeted coverage is unsafe, including shared
infrastructure, prompts, or a selection of the whole `tests/test_stage2.py`.
The review verb requires a fresh full `make verify` before phase 6, including
re-checks; a green targeted repair does not replace that check.

**The lifecycle fields are protected the same way.** After every repair attempt the runner puts
`status` and `implementation_status` in the change's `spec.md`, optional `design.md` and `plan.md`
back to the values they had before that attempt's call — before a post-run check, the derived
preparation or the checkpoint reads the documents — and the attempt's bookkeeping names what was
restored, or says the fields stayed unchanged. Two limits hold (the change's Boundary): after a
safety refusal of the recovery preflight nothing is written and no restoration is reported, and
after a moved HEAD only the working-tree documents are restored — the moved commit keeps the
model's values and stays for the maintainer. A finding whose remedy requires changing one of
those two fields is therefore repaired by hand: the orchestrator repairs that finding itself before
handing the remaining taken rows to the model, and books the hand repair in the row's Status as
above. An approval or an implementation transition stays the orchestrator's act; a model attempt
never makes one. A protected document created by an attempt has no orchestrator lifecycle
baseline: the runner removes it before checks and before a retry can snapshot it, and reports
that removal explicitly. Existing documents have their fields restored; an absent optional
design stays absent. Effective lifecycle values are read with the plans registry's
YAML parser, including merge keys. When either protected value changes, the runner
restores the whole frontmatter block from trusted snapshot bytes, preserving the
attempt's body. Other header edits survive only when effective lifecycle values
stay unchanged. A linked leaf recovers trusted whole-document bytes without reading
its target; unreadable YAML is restored from the snapshot and rejects the attempt.

**The repair scope is frozen, and new files outside it refuse the checkpoint.** The scope is the
change's own folder, `tests/`, and the paths the taken rows' Where cells name, read by the shared
Where-path classifier (`where_named_paths`, the reader the held-row routing also uses, so there is
no second grammar): path-like tokens and Markdown link text and target, a trailing `:line`,
`:line-line`, `#L<line>` or `#L<line>-L<line>` selector dropped, a bare name resolved against the
change folder first. A path naming a tracked file grants that file; a path not tracked yet grants
that exact path; a directory grants its tree only when the cell writes it with a trailing `/`; a
bare word that merely names a tracked directory and prose grant nothing, and nothing is refused.
The runner freezes
the scope from the rows as they stand before the first model call; the plan is never a source, and
an attempt's own plan, findings or row writes cannot enlarge it. Both repair prompts state the rule
in words and forbid handover and journal writes — `docs/journal/` is held for the orchestrator, on
the runner's held list beside the other held paths. Right after the call, before verification
writes anything of its own, the runner compares every file git sees with the inventory taken right
before that attempt's call, judging ignored files by the ignore rules the attempt started under: an
edited `.gitignore` or `.git/info/exclude` cannot hide a new file, and removing an ignore line does
not turn a file that already existed into the attempt's. The guard digests those two kinds of
source and a file named by `git config core.excludesFile`; git's implicit global excludes file,
used when that key is unset, is read as it stands (the change's named Boundary). A failed
attempt's new files outside the scope are removed whatever failed - a check, a rejected answer or
the last route - so the next route, or the next `repair` run, never starts with them. At the checkpoint: a new file outside the
scope — an untracked non-ignored file, an indexed addition, an explicitly indexed ignored file or a
rename destination — refuses the attempt on the held-path refusal path. The refusal names every
offending path and the saved attempt under `refs/stage2/attempts/`, the baseline and the pre-call
findings go back, and the run stops without another route. Edits to existing tracked files are
judged as before, untracked files git ignores (test and tool caches) are not new files, and the
runner's own derived leftovers (the rendered `plans/INDEX.md`, a stamp, its bytecode) are not the
attempt's to answer for.

When every post-run check passes — the selected verification is green,
every fixed line checked — the runner writes each row's Status `fixed` in
its place, makes the one checkpoint commit `fix(<change>): repair taken findings <IDs>` and marks
the loop record after it. The attempts are Codex, one fresh Codex attempt
with the first one's diagnostics, and Sonnet 5.5 at effort `medium`, the last
only after two failed post-run checks; a failed call stops the run without a
fallback and `--stage2-off <REASON>` runs Sonnet 5.5 alone and records why. A
leak-check BLOCK stops without a fallback, and a Codex call that moves HEAD
stops the run unrewritten. Every attempt's complete answer is kept as
protected local evidence below the worktree's own git directory (git's
per-worktree directory: in a linked worktree that is
`.git/worktrees/<name>/` of the main checkout),
`stage2/attempts/<change>/attempt-<n>-<token>.md`, written before any
post-run check can stop the run and named in the attempt's diagnostics, so a
rejected answer can be read after the fact; a failed call keeps the output it
returned, and an evidence or protection failure stops the run before any
checkpoint. A fixed row counts as a taken one for the next
round and for the run count; **`Broke a test` stays the orchestrator's mark**,
written from the run's evidence before the next round or the release. The
rungs keep their read-only tools. **The exception (ADR 0017):** a reviewer's own
session never repairs; a phase-6 re-check (a `review` run after an earlier
`## Phase 6` block since the last loop restart line) is a fresh read-only
Opus 5.5 call, resuming neither the
repair nor an earlier call. Until 2026-12-15 Codex both reviewed phase 6 and
repaired, in separate sessions.
The sandbox is the CLI's configured `workspace-write`; the tests show the
configured call, not the CLI's confinement.

**Guard test (ADR 0023).** A repair that lives only in test code has no
baseline on which its test could be red, so ordinary red first cannot prove it.
Only the orchestrator authorises the exception, by writing the row's Status
`taken — guard test — <reason>` with a nonempty unquoted reason. A reason
that is only quoted or backticked is not authorisation. The repair then answers `<ID>: fixed — guard
test — tests/<path>::<function>`, and no other row may use that form. The
named test must reference `STAGE2_PLANT_FAULT` and plant its real fault only
under it. The runner proves the test twice on the attempt's own code: a
qualifying red with `STAGE2_PLANT_FAULT=1`, then a clean green with the
variable absent; the existing outcome, environment, runtime and integrity
guards of red first apply to both runs. Only after both legs pass does it
write `fixed — guard test — …` and the mark `yes — guard test — …` in the
record's Broke-a-test cell. Phase 6 reads every added or changed guard test
and records the real fault it plants and whether the test catches that fault
without the switch; a guard whose failure is only conditional, with no real
fault behind it, is a BLOCKER. The form applies to repairs alone: the first
implementation and the criterion ledger keep their rules. Planting branches
stay in the tests so the proof can be repeated, and the blocking gate
`guard-test-environment` refuses any verification run, local or hosted,
while the switch is present, whatever its value.

### Findings carry one mechanism; a multi-place proof covers every place

A review finding reports a shared failure mechanism, not one spot (bead
coding-harness-har2.1). The free loop rounds, the paid rounds and phase 6
group sibling places that share one cause into one row, name every affected
place the reviewer can establish in the Where cell, and end the finding cell
with a final `Mechanism: <name>` suffix — 2–64 lowercase letters, digits and
hyphen-separated groups — optionally followed by `; Choke point: <target>`
when the reviewer knows the one place whose correction closes the listed
instances, and by at most one trailing parenthesized or square-bracketed
reference such as `(criteria 3 and 5)`. A choke point outside the affected
places is named in the Where cell, never only in the finding text. The
spec review stays without the suffix: its answer format, its prompt and its
readers keep their own contract, and historical rows without a name remain
valid wherever they are read.

The runner normalizes before it validates: surrounding whitespace and
backticks and trailing punctuation come off, letters are lowercased, and runs
of whitespace, underscores and hyphens collapse to one hyphen — `Repair_Scope.`
and `repair scope` are one mechanism. An ambiguity finding (Severity `AMBIGUITY`
or starting with the `[AMBIGUITY]` mark, or a finding that starts with it)
reports no failure mechanism and needs no name. A finding without the suffix,
or with an empty, overlong or malformed name or choke-point target, is
malformed: a loop round takes the one format retry every malformed answer
takes, and a phase-6 verdict is refused without a retry, its text kept as
rejected evidence. An earlier quoted `Mechanism:` label in the finding text
never replaces the final suffix.

When a new finding repeats a mechanism an earlier round of the same change
already named, the runner reports `returning mechanism: <slug> (first seen in
<ID>)` beside the round or the verdict. The sources in order are findings.md's
released loop rows and phase-6 rows in document order, then the loop record's
earlier rounds in round order; the earliest recorded finding names the return,
and rows without a normalized name never compare. The notice is information:
taking the finding stays the orchestrator's decision.

A repair of a mechanism row whose Where cell lists two or more places proves
breadth: its fixed line may name several test anchors, comma-separated, and
the anchors' baseline or planted-fault runs together must show at least one
distinct failing case per listed place before the repair is accepted. Every
anchor is proven on its own — red first, or both guard legs — and every
selected case of every anchor must pass on the repaired or clean tree; the
fixed status and the Broke-a-test mark list the anchors in the answer's order.
The count is evidence of a proof's breadth, not runtime line tracing: it does
not guarantee that each case exercises its intended place, and phase 6
reviews that the tests address the listed places. A place is a distinct
tracked production file with its optional line or range; `:line` and `#Lline`
are one place, a bare path yields when a line entry names the same file,
distinct overlapping ranges stay distinct, a comma-separated bare range
inherits the path before it, and tests, the change folder's plans, untracked
paths and directory grants are no places. Rows without a mechanism name,
`not a test` rows and hand repairs keep their own routes.

### What a phase-6 re-check reads

The first phase-6 review reads the whole change. A re-check reads the repair
only when every row of the preceding phase-6 block has Severity exactly
`MINOR`, whatever its Status, and the repair can be established. Every other
re-check reads the whole change (bead coding-harness-har2). A fresh full
`make verify` of the committed head precedes every phase-6 call, scoped or
not, and the session rules stay as they are.

**A loop restart is the boundary of the phase-6 history** (`release-loop
--restart`; change routes-without-codex, criterion 20). Every reader that
asks about the current run's phase 6 reads `findings.md` from the last
`Loop restarted:` line on, or the whole file when there is none; a line that
only quotes a restart line is no boundary. So the first `review` after a
restart is a whole-change first review: it books no re-check, and a
`## Phase 6` block before that line is no preceding block. Readers of the
change's history keep the whole file: repair selection, the
returning-mechanism notice and the findings reader lose no row at a restart.

**The repair** is the non-merge commits on HEAD's first-parent chain after the
preceding block's `Reviewed commit:`. A merge that `scripts/enqueue_pr.py`
accepts as a clean merge of main is left out, measured against
`refs/remotes/origin/main` as it stands, without a fetch. The reviewer gets the
commit range, each of its commits as its id and its diff, the list of changed
files, the files the whole change touches and the preceding block's `fixed` or
`taken` rows, and judges whether each row's class is closed. The guard-test
instruction stays whole-change and reads the whole change's diff, which the
prompt carries as well. The first review's prompt carries the whole diff.

**The whole change is read** when the preceding block has no row, a row that is
not exactly `MINOR`, or an ambiguity row (also by its Finding cell); when a row
or the `Reviewed commit:` line cannot be read; when the newest line beginning
`## Phase 6` is not a heading of the form `## Phase 6 — <who>, <date>`; when the
preceding verdict marked `disagree` on a released loop row; when the reviewed
commit is not on HEAD's first-parent chain, or a later merge is not a clean
merge of main; and when the repair changes the change's `spec.md` or
`design.md`. Nothing is refused. The call line of every re-check says which it
was: the range and files of a scoped one, or why it could not be narrowed.

**Side findings.** A row of a scoped re-check whose `Where` names no file of the
repair's file list is out of repair. Rows of a first review or of a
whole-change re-check never are. The orchestrator fixes an out-of-repair
`MINOR` finding in the change when a few lines by hand do it, whether or not
that fix needs another phase-6 re-check. Otherwise, and
only when the accepted-minor-limit conditions hold (display, messages or rare
edge cases, never correctness or security; the pull request names the limit and
the bead), it records the finding in the change's one collecting bead and marks
the row `rejected — moved to bead <id>`, optionally followed by `: <reason>`. For
such a larger finding, a fix that would need another phase-6 re-check counts as
voiding an expensive review pass. `MAJOR`, `BLOCKER` and ineligible findings stay in the change. The
gate `finding-duplicates` refuses a moved row that is not exactly `MINOR`, an
ambiguity row, and a
second collecting bead in one change. The rule below on a returning mechanism
stays authoritative: a second finding of one mechanism is never disposed of as a
side finding.

**By hand.** The same scope rule applies by hand, to the read-only `reviewer`
agent that reviews where the runner's route cannot carry the change, and to a
spike's review: the orchestrator states the scope in its request and in the
block it records. No runner check covers these two paths. Until 2026-12-15 the
first of them was the night run's read-only sub-agent.

### When the same mechanism returns

On 2026-10-27 three runner pull requests (#228, #250, #258) took 14 phase-6
rounds: each re-check found the next case of a mechanism already repaired
(link chains, dispatch paths, refusal before a write). It stopped only when
one central check point or a fail-closed rule replaced the case repairs
(maintainer, 2026-10-27; bead coding-harness-7av1).

- **The second finding of one mechanism ends case-by-case repair.** When a
  phase-6 re-check finds a further case of a mechanism a repair already
  addressed, the orchestrator does not take it as another row. It proposes
  a structural remedy to the maintainer — one choke point every path goes
  through, a fail-closed rule, or a structural bead — and names the rounds
  so far. The maintainer chooses; a case repair stays possible when the
  maintainer says so.
- **By day the session stops and asks**; at night the rule below applies.
  An appetite that runs out is not such a stop and never parks a lane: by
  day and at night the session goes on with a doubled appetite and the
  question enters the 15:00 block for information; at twice the appetite the
  change is cut to a draft pull request listing the open findings (maintainer,
  2026-10-30 and 2026-12-06; "The question protocol"). By day it asks at an
  open `[DECISION]` or at a structural choice like this one; at night those
  two cases go to the night rules.
- **When no choke point closes it, the spec names the boundary.** On
  2026-10-30 the machine lock (bead coding-harness-p6mu) met the same
  mechanism in nine phase-6 rows: a protected descendant outliving the
  admission, each time on a new process path. The maintainer chose a simpler
  proof of belonging (an admission token in the environment instead of
  process ancestry) and a `Boundary` section in the change's spec that names
  the remaining case, a hard-killed intermediate process, as an accepted
  limit. Phase 6 judges against the spec, so a row that describes only the
  named limit is rejected as that limit, not repaired again.

### Hand repairs by the orchestrator

When the orchestrator repairs a row itself instead of through `repair`
(a held path, a one-line fix, a re-check row), three follow-ups are owed,
each learned on the night of 2026-10-29/30:

- **The re-check after it** reads what "What a phase-6 re-check reads" says:
  a hand repair's commits are part of the repair like the runner's.
- **The loop record learns the repair.** The orchestrator sets the row's
  status cell to `fixed — tests/<path>::<function>` (or `fixed — guard
  test — tests/<path>::<function>` or `fixed — not a test — <reason>`) and its `Broke a test` cell from the evidence, after a
  backup of `loop.md`. Otherwise the next round refuses with "taken rows are
  not repaired yet".
- **A header or status edit regenerates the index.** After a hand edit of a
  change file's frontmatter, `scripts/plans_registry.py --index` runs before
  the commit; a stale `plans/INDEX.md` turns `make verify` red.
- **After local midnight the stamps follow the local date.**
  `scripts/check_frontmatter_current.py --stamp` runs before a commit after
  local midnight: the `updated:` field takes the local date, which differs
  from UTC in the hours after midnight in Europe/Berlin.
- **A targeted check, not a full verify, before the next round**
  (maintainer, 2026-10-30; bead coding-harness-24ag). A full `make verify`
  takes 12 to 13 minutes under the machine's one verify lock (measured
  2026-10-30), and a hand repair touches a few files. After a hand repair the
  orchestrator runs, outside the lock: the test files the repair touched, the
  test files `scripts/touch_map.py` links to the touched code, `ruff` on the
  touched files, and the gates the touched kinds of file feed (for example
  `plans_registry.py --check`, `check_frontmatter_current.py`,
  `check_criterion_ledger.py`, `ci_gates.py --check-ci`). Green, the next
  round starts. The full `make verify` on the final head before phase 6 is the
  one `review` runs itself; the orchestrator starts none by hand before
  `review` or `repair` (maintainer, 2026-12-09). `repair` chooses its own
  check (targeted, or full as its named fallback); CI stays the full gate. A runner repair gets the same shape from the runner (bead
  coding-harness-gxwg): after its format step and cheap checks, `repair` runs
  the whole touched and linked test files, `ruff` on the touched Python files
  and the local gates the touched kinds of file feed, outside the lock, and
  checkpoints on green. A selected kit probe (`scripts/kit/probe.py`) runs its
  own pytest serially, without an xdist `-n` option, so it stays bounded
  outside the lock too, and its red blocks like any blocking gate (bead
  coding-harness-bxxt.13). Where that coverage cannot be determined safely - a
  prompt, a shared test or execution configuration, an unclassified input, code
  with no linked test, an unreadable link inventory - it runs the admitted full
  `make verify` instead and says why in `findings.md` and the checkpoint
  message. A targeted green is never worded as full verification: `review`
  (phase 6) runs a fresh full `make verify` of the current head under the lock
  before it calls the reviewer, on every invocation, a re-check included, and
  refuses a dirty tree or a head that moved during the check. `implement`
  takes the same targeted check on every route (bead coding-harness-0swp),
  with the same full fallback; a `scripts/stage2.py` edit or a selection of
  the whole `tests/test_stage2.py` still falls back. One refusal is its own:
  when the current link inventory proves that new production code (an added
  Python or shell file) has no reachable test, the attempt fails before any
  test runs and before a full fallback is admitted, and its diagnostics name
  the file and ask for its test. A targeted red fails the attempt; the full
  check never runs to override it. The draft runs its document check only
  ("The draft (phases 2, 2b and 3)").

### The commit hook stamps held documents

Since 2026-12-01 (bead coding-harness-yv9i.2) the tracked pre-commit hook
`.beads/hooks/pre-commit` — the hook Git runs through `core.hooksPath` — calls
`scripts/hooks/stamp_staged.py` before the Beads tracker step, so a stale
`updated:` can no longer survive a commit that changes the document.

- **What is stamped:** every staged held document the commit changes —
  additions, modifications and type changes, moves and copies without rename
  detection, and during a merge only blobs that differ from both parents —
  whose `updated:` is missing, older than the host's local date, or later
  than tomorrow UTC. The classification and the stamp are the currency gate's
  own, imported from `scripts/check_frontmatter_current.py`, and the held
  paths come from the staged `provenance.yaml`, never the working copy.
- **What refuses the commit:** a staged held document without frontmatter,
  with duplicate `updated:` lines, with an unreadable date or content that is
  not valid UTF-8 — the diagnostic on standard error names the path, the
  reason and the applicable fix, and the tracker step never runs for a
  refused commit. A failure after measurement (a failed object or index
  write, an index lock) refuses the commit and restores both indexes and all
  working files.
- **Which interpreter runs it:** in a framework worktree — one whose root
  `Makefile` has a rule line beginning `venv:` — the hook runs the stamping
  script with that worktree's own `.venv/bin/python`, whatever `PATH` says.
  When the script exists and that interpreter is missing or not executable,
  the commit is refused and the message names `make venv`. Elsewhere (a kit
  instance) the hook calls the `python3` on `PATH`.
- **What passes with a warning:** when the measurement itself cannot run — a
  shallow clone, an empty held set, unreadable or malformed staged
  provenance, no HEAD yet, an `ImportError` while importing the currency gate
  (a missing PyYAML, an interpreter before 3.11), a missing stamping script or
  repository root, and outside a framework worktree a missing `python3` — the
  commit goes through unstamped and the reason is printed on standard error.
  An unavailable interpreter in a framework worktree is not one of these: it
  blocks the commit.
- **Partial staging:** the commit carries the stamped staged content and
  never unstaged edits. The working copy is updated to the stamped content
  only when it matched the staged content before stamping; otherwise it is
  left unchanged and one notice names the path on standard error.
- **Commit modes:** for `commit -a`, `-i` and `--only` the hook stamps the
  index Git is committing (`GIT_INDEX_FILE`) and then brings the real index
  and the matching working copies to the same stamped blob, so no staged
  change survives that would undo the stamp; an abort after stamping keeps
  the stamped index.
- **Installation:** the call line is committed in the tracked hook, outside
  the Beads managed section. `scripts/hooks/install_stamp_hook.py` re-adds it
  idempotently; `tools/bd` runs it after `bootstrap` and `hooks install`
  (regeneration included), and
  `tests/test_commit_hook_stamp.py::test_tracked_hook_calls_the_stamp` fails
  `make verify` when the tracked hook lacks the line.
- **Limits:** a commit made with hooks disabled (`--no-verify`, hookless
  commands) is outside the hook's reach; an amend with no staged diff after
  midnight can leave a document stale, which the gate reports; a host whose
  local timezone differs from the committer offset can stamp a date the gate
  reports stale. A kit copy carries both scripts
  (`scripts/kit/manifest.yaml`) and wires its own hook.

### Night runs

A night run works its queue alone and sequentially; standing rules, each
carrying its own date (rule 1 replaced the rule of 2026-10-26, bead
coding-harness-yuw.4, on 2026-12-15), keep it moving where a day session would
ask:

1. **A spent Claude budget:** when the Claude call of a draft, implement,
   repair or phase-6 step fails because the plan's budget window is spent,
   the lane parks with the reason and goes on when the window renews. No
   substitute model takes the step, and no question goes to the maintainer.
   The orchestrating session lifts, with `clear`, a park mark set when the
   step failed because the budget window was spent — the step's job log shows
   it, since the lane driver records only the exit code — once the window has
   renewed, and names that reason in the run's handover file
   (maintainer, 2026-12-18). This rule does not cover the spec review (phase 2a): its declared fallback
   through Pi stays ("When Opus fails") (maintainer, 2026-12-15).
2. **A further case of the same mechanism at a phase-6 re-check:** record
   the finding and take the structural remedy that closes the mechanism at
   one choke point, recorded in the bead notes and named in the handover
   (standing grant, maintainer 2026-11-25). Only a `Boundary`, a remedy that
   changes the spec or its criteria, or a security question parks that pull
   request for the maintainer; the run continues with the next queue item.
3. **Class routing and bounded grants (maintainer, 2026-11-25):** An
   unattended run pulls ready beads by priority across two parallel lanes.
   `bounded` and `spike` changes run through to a pull request and queue
   admission; for `bounded` changes the orchestrator answers phase-2a
   spec-review rows except `BLOCKER`s itself: `MINOR` and `[AMBIGUITY]` rows
   as `[DETAIL] <row id>:` answers in the spec's Open decisions section when
   the newest review is Opus and at least two rounds have run. With a fallback
   review or before round two, the exception does not apply: an open `[AMBIGUITY]`
   row still holds admission. Settle the row and run another review when a round
   is available; otherwise the maintainer settles it with an ambiguity record, authorizes the next
   round with its further-round record, or has the change re-sliced. A `MINOR` answer that changes the spec follows
   the existing review-currency rules.
   Answer `MAJOR` rows as
   `[DETAIL]` entries in `decisions.md`; then it starts implementation without
   a separate plan-card sign-off (security, `Boundary` and substantive spec
   or criterion changes still park; an eligible detail answer is no such
   change). `feature` and `architectural` changes run phase 1
   (`prepare-explore`'s seat
   recommendation is taken directly; DeepSeek stays in the swarm until its
   data terms expire on `2026-11-30`), record drafted ADR-0018 interview
   questions in the bead's notes (`tools/bd update <id> --append-notes` then
   `tools/bd dolt push`), and park so the lane takes the next ready bead.
4. **Appetite (maintainer, 2026-11-25, revised 2026-12-06):** The appetite
   never parks a lane. At the declared appetite the lane goes on with a
   doubled appetite and says so in the run's status; at twice the declared
   appetite the change is cut to a draft pull request that lists the open
   findings ("The question protocol").
5. **Multi-day Antigravity runs (maintainer, 2026-11-25):** A 72-hour
   unattended run on Antigravity (`agy` with `gemini-4-neon-high`, started
   with `HARNESS_UNATTENDED=1` and a run settings file where every `ask` is
   `deny`) pairs the 30-minute session wake with an independent 2-hour
   watchdog sidecar (`~/.gemini/config/sidecars/`), opens handover pull
   requests daily at `09:00` local time and at the end of the run (with a
   call and cost report), and notifies through Antigravity Remote Control
   only on stop events (leak-check `BLOCK`, security `BLOCKER`, broken
   `main`, or all admitted routes down). Other sessions may work in their
   own worktrees without writing the tracker.

**The night profile (since the night-stall-guard change, 2026-11-09; bead
coding-harness-ibde; allow list since night-allow-list, 2026-12-04).** An
unattended session starts Claude Code through the night launcher so a
permission question cannot hold the run:
`python3 ~/.claude/night.py` followed by the arguments a normal `claude` call
would take. The launcher reads the explicit ask and deny rules of the supported
settings scopes, turns every sourced ask rule into a deny in a private overlay,
and runs `claude --settings <overlay> --permission-mode dontAsk` for this
invocation only; the day settings are never rewritten, and the overlay lives in
a temporary directory for the child's lifetime. The overlay also carries the
fragment's recorded allow list (`tools/claude-code/night-settings.json`): the
recorded shell commands and user-level path reads, and — only in a Git worktree
whose origin matches, by host, owner and name, a repository the fragment lists
under `nightRepositories` — Edit on that worktree's absolute root in
Claude Code's absolute `//` form. Elsewhere those repository rules are
omitted, and sourced denies and asks stay in force beside the allows. From a
running session, `/night <message>` starts the same profile in a new terminal
of the invoking directory — the launcher installed in the calling profile, the
message as the first prompt of an interactive session — through the one shared
terminal dispatch (`scripts/terminal_dispatch.py`); it refuses without a
message, outside a matching checkout, or inside an unattended night session, and only the person can invoke it. A
denied action therefore
returns control at once instead of waiting for a person: the session continues
with an authorised alternative, or parks the denied step and records it — it
never disables the brake to get through. The launch is refused before `claude`
starts when a present settings file cannot be read or parsed, or when a caller
argument would replace the profile (`--settings`, `--permission-mode`,
`--dangerously-skip-permissions`). What the profile does not cover stays as it
is: external policy and authentication dialogs, a stopped or usage-limited
session, and — until the maintainer chooses a push service — no phone alert
and no independent heartbeat exists.

**The 30-minute wake (standing since 2026-11-05/06; bead
coding-harness-7x3c).** Supervision of an unattended run rests on scheduled
returns of control, not on session-only timers that die with their session
and not on idle polling. A **wake** is a scheduled return of control to the
orchestrating session; elapsed time or a printed message alone does not
establish delivery. A **lane** is one worktree with the change it serves;
the run's active lanes — those with authorised work still eligible to run —
form the watch list. The lanes of every run on this machine live in the one
machine-local lanes file
`${XDG_STATE_HOME:-~/.local/state}/coding-harness/lanes.json`
(bead coding-harness-z40g): concurrent runs share it under the lane
driver's locks, and it is never edited by hand. The driver
(`python3 scripts/lanes.py`) is the sole writer of lane state:
`add <change> <worktree>` lists a lane when its work starts,
`remove <change>` drops the entry before the worktree goes, and
`hold <change> <reason>` and `clear <change>` keep a lane back and release
it. Before a run enters unattended operation, its session
creates a run-specific state directory under
`${XDG_STATE_HOME:-~/.local/state}/coding-harness/night/<run-id>/` holding
its wake and keep-awake handle records and an append-only `lane-watch.log`,
so a successor session can resume the run from the files without chat
memory. Choose `<run-id>` as the UTC start date plus an unused letter, for
example `2026-11-06-a`; concurrent runs on that date take different
letters. Record the run id and state-directory path in the run's handover
file under `docs/journal/handover/<date>-<name>.md`. This is the record for
parked questions, completed-lane outcomes and the end reason throughout
this routine, not a change's `handover.md` or the session-notes safety
net. A successor finds the run id in that handover and reuses its
directory, never creating a second directory for the resumed run. The
state directory records the run's wake and keep-awake handles; a successor
taking over that run uses this record to manage its resources, including
handles started by the preceding session. At each wake the session starts
lane work with `python3 scripts/lanes.py advance`: the driver reads the
runner's recorded next-step instruction for each listed lane in file
order, starts it in the lane's own worktree under the verb bounds of ADR
0021's lane-driver amendment and the central limits of `lane-driver.yaml`,
parks a lane on failure, a hand instruction or invalid input until `clear`
lifts the mark; a runner refusal stops without a park mark. It reports every stop and skip with its reason on standard error. These files
are session state: never a replacement tracker and never a committed task
list. After a successful preparation the driver holds the lane and names the
report id and receipt path. Read and report the selection and failures in the
main conversation, then run `python3 scripts/lanes.py acknowledge <change> <id>`;
the next `advance` starts the review loop with that acknowledgement.

The same setup schedules the first return 30 minutes ahead and verifies
delivery through an existing session scheduler wake, or a background tool
job running `sleep 1800` whose completion the harness delivers to the
orchestrating session. Check the scheduler's registered target session and
due time, or the background job's retained handle and enabled completion
delivery — never `&` or `nohup` inside a command (the standing background-mode rule, AGENTS.md
2026-11-04). A background process without delivery is not a wake. The
returned handle and due time are recorded in the run state; if no delivery
facility is available, the session reports the missing supervision instead
of declaring the run ready. It also starts keep-awake bounded to the
intended run period — on macOS, `caffeinate -i -t <remaining-run-seconds>`
as a separately owned background job — records that handle and expiry, and
verifies both before unattended work begins. Where no keep-awake command
exists, the session reports the missing keep-awake, as it does a missing
delivery facility, instead of declaring the run ready. No scheduler adapter is
introduced for this. The wake is time-based: it returns even when every
lane looks busy, and lane idleness alone triggers nothing.

**Detached runner jobs (ADR 0026).** Every runner verb and every bare
`make verify` in a night run begins through
`python3 scripts/jobs.py start -- <command>`, which runs it in its own
window of the dedicated tmux server `coding-harness`, so the job outlives
the orchestrating session. At each wake the session reads a job's
completion with `python3 scripts/jobs.py list`: `running`, `finished` with
its exit status or `signal N`, `lost`, or `failed to start`. A session that
waits for a job calls `python3 scripts/jobs.py wait <id>` (or without an id,
for the first active job to end) in the harness's background mode instead of
looping over `sleep` and `list`. The job's log
lies beside its record in the jobs state directory, and
`scripts/run_report.py` shows the same records. The lane driver starts each
watched lane's runner step through the same launcher in the lane's worktree, waits for the job to finish and uses its
recorded exit status. The session never hand-starts a lane's runner step.
Before starting a step, the driver checks the job records and skips a lane
whose job is still starting or running, including after a driver interruption.
Commands outside the runner keep the
harness background mode.

At each wake the session works one fixed order: rearm once for 30 minutes
and retain the new handle before any lane work; call
`python3 scripts/lanes.py advance` once and let it work the lanes file
under its locks, sequentially and one lane at a time; read its standard
error, where every stop and skip names its lane and reason; hold a lane
whose work needs a maintainer decision (`python3 scripts/lanes.py hold`,
its question into the run's handover record) instead of clearing it; take
a lane whose authorised work is complete off the lanes file with
`python3 scripts/lanes.py remove` before its worktree goes, its outcome
into the handover record; and append exactly one UTC summary line to
`lane-watch.log` covering every watched lane's observed state and action
plus the next due time (or `run ended: <reason>` at teardown), logging a
lane it could not check — for instance because another concurrent run held
its lock, which advance reports on standard error and skips as nothing to
do — as `unknown` rather than healthy. A park or hold mark is a record of a stop, not an obstacle: the
session never clears one to get a lane running again, except the park of a
spent budget window that rule 1 of "Night runs" lets it lift once the window
has renewed; the mark names its reason until the orchestrator clears it.

If a usage limit, a stopped session or a missed wake interrupts
supervision, the resuming session first rearms for 30 minutes and retains
the handle before any lane work, then refreshes the lane state from the
lanes file and actual job activity and records the unobserved interval
since the last actual check as a gap in its first summary line; missed
wakes are never backfilled as successful checks, and the gap is not
claimed as service. Park and hold marks survive the interruption in the
lanes file. When the run ends or all remaining work is parked or held (work
parked only for a spent budget window excepted, which resumes at renewal),
the session cancels the run's own wake and keep-awake handles, records in the
run's handover file why the run ended, and leaves other runs' handles,
lanes and marks untouched.

### Two columns for every stage-2 change

Beyond the vocabulary of §2, a stage-2 change's `findings.md` carries two
columns, defined here because the findings template is not in this repository
yet:

- **`Reviewer`** — the rung that raised the finding (an id of the ladder), Codex, or Opus: who raised it.
- **`Broke a test`** — for each taken row, `yes` when its repair turned a test
  red that was green before it, `no` when it did not. The finding's own new
  test does not count: the evidence rule expects it to be red first.

### Measuring the first three stage-2 runs

A **stage-2 run** is a change whose review made at least one call; runs are
counted in the order their pull requests merge. Every finding records its
reviewer, whether it was taken or rejected and, if taken, whether it broke a
test. **After the third run, a short evaluation is written under
`docs/research/`. If at least one taken finding of Codex or of a rung broke a test, stage 2
falls back to Opus 5.5 until the maintainer decides again** — a taken finding
of a rung counts like a GLM finding counted before 2026-10-07, a Codex one
still counts as ADR 0007 set it, and
Opus 5.5 reviews every change, and phases 1 and 4 return to §3's Haiku 5.5 and
Sonnet 5.5. The rule is written, not counted by a script: a person reads the
evaluation, and its pull request applies the fallback. This replaces the three measured runs that
D-13 asked for before the first foreign call; what the replacement gives up is
the measured stage-1 baseline (ADR 0007).

**The count is generated, not typed.** `python3 scripts/stage2_runs.py
<change> … [--rev <commit>]` reads each change's `findings.md` and
`research.md` (active or archived) with the runner's own row and line
constants and prints, per change, the loop rows taken / rejected, the rows
whose repair broke a test, the phase-6 rounds, the phase-2a and phase-6 rows
by severity, the loop rows marked `disagree`, and the calls behind a clean
leak check; under that, D-13's criteria as numbers. It counts; it applies no
rule. At `cc020f5` (2026-10-08), over the first three runs:

| D-13 criterion | Number at `cc020f5` |
|---|---|
| 1 — replaced by the first three stage-2 runs | 3 runs measured; 0 rows marked as having broken a test |
| 2 — lakeswitch-ai's disclosure decision | no number: it governs content this repository never sends, and stays lakeswitch-ai's (ADR 0007) |
| 3 — leak check green in every run | 18 of 18 recorded calls clean; a refused call writes no line, so a refusal is not in the count |
| 4 — foreign endpoint declared with residency | 3 of 3 foreign routes cleared by `model-endpoints.yaml` |

Tokens and cost per vendor are not recorded by the runner and are not in
the count. The generated table and what it adds to the typed one:
`docs/research/2026-10-08-stage2-three-runs.md`, addendum of 2026-10-08.

> **Two caveats, and the second one holds here in particular.** The vendors'
> coding subscriptions are contractually limited to officially supported tools,
> and each runs through its own client: Claude Code for Z.ai, the Codex CLI for
> OpenAI and Pi for OpenCode Go. Pi is a client the Go page lists as validated,
> under terms of service that name no third-party client — a risk the
> maintainer accepted on 2026-10-08. In a self-built harness none of this is
> covered. The runner starts those programs, it does not replace them.
>
> **And: this repository contains abstracted knowledge from a productive
> customer project.** No customer names, schemas, entity names or figures go to
> endpoints outside one's own jurisdiction — not in a diff, not in a plan
> either. The leak check runs before every call.

## 5 · Stage 3 — a meta-harness (evaluative)

Replaces not the process but the manual session juggling of stage 2: an agent
becomes a short YAML file that references `AGENTS.md` as `instructions:`,
switches vendor in one `harness:` line and takes the phase roles from `prompts/`
one to one. An orchestrator spreads the implementation across parallel worktrees
and routes each diff automatically to a reviewer from another vendor. Policies
can enforce `make verify` as a hard gate and cost budgets in the middle of a
session.

Not set to production.

## 6 · The order, and why it is that order

**Process, then model diversity, then orchestration.**

Start with orchestration and you debug infrastructure instead of the workflow,
and with bad results you cannot tell whether plan, model or harness was at
fault. Start with multiple vendors before the artefact handover works and you
lose context at the switch and blame the model.

Stage 1 was to run for two to three weeks in real use first. **The original
signal to move on:** the phase gates hold without anyone thinking about them, and
the Sonnet implementation is the noticeable cost. **It was not waited for.** ADR
0007 (2026-09-30) opened stage 2 for framework content, with the first three
stage-2 runs measured in its place (§4) — model diversity came before the
two-to-three-week signal, knowingly, and the measurement is what can send it
back.

## 7 · What survives each stage

| Piece | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| `AGENTS.md` | ✅ | ✅ unchanged | ✅ as `instructions:` |
| `plans/` artefacts | ✅ | ✅ unchanged | ✅ unchanged |
| `prompts/` | ✅ | ✅ as text | ✅ as YAML prompt |
| `Makefile`, CI, git hooks | ✅ | ✅ unchanged | ✅ as a policy gate |
| `.claude/agents/` | ✅ | ✅ unchanged | ❌ replaced by YAML |
| `.claude/commands/` | ✅ | ✅ unchanged | ❌ replaced by YAML |
| Claude Code hooks | ✅ | ✅ unchanged | ❌ replaced by policies |

The lower half is thin on purpose. That is the price paid once, and the reason
the upper half survives the change.

## 8 · Departures from the template — and why

These points depart deliberately from the original handover. They stand here so
that the departure stays a decision and is not read as an oversight.

| Template | Here | Why |
|---|---|---|
| `Makefile` with `lint`, `typecheck`, `test` | `make verify` calls only `verify_all.sh` | `decisions/gates.yaml` is the one gate list (D-10). A check sequence spelled out in the Makefile **would be** the second list. |
| `ln -s AGENTS.md CLAUDE.md` | no `CLAUDE.md` | Since Claude Code 2.1.277, `AGENTS.md` is read directly as soon as no `CLAUDE.md` lies in the tree (maintainer decision, 2026-09-22). Conversation language and slash commands live in the user configuration, not in the repository. A known limit: the direct reading is a feature flag and fails with telemetry switched off, Bedrock/Vertex or an own `ANTHROPIC_BASE_URL` — then Claude Code reads nothing; for the Omnigent target (telemetry off) that has to be checked before M1. |
| `.pre-commit-config.yaml` | not created | It would be a second lint list beside `decisions/gates.yaml`, with the same risk of drift. Enforcement lies with the gate list and the CI generated from it. |
| `.mcp.json` | not created | This repository uses no MCP server today. An empty configuration would be a claim without content. |
| `uv`, `mypy` | `python3`, `ruff`, `pytest` | That is the toolchain pinned in `requirements-ci.txt` and run by the CI. `uv` only compiles that lock from `pyproject.toml` (`make lock`); CI and `make venv` install it with pip, and nothing calls uv to install. The local runner (`scripts/verify_all.sh`) installs nothing: it takes `$PYTHON` if that is set, otherwise the first of the checkout's `.venv/bin/python3` and the `python3` on `PATH` that imports PyYAML, and exits 2 when none does. |
| task tracking in the artefact | Beads (`bd`) | `AGENTS.md`: Beads only. The artefacts say **what** is built, the tracker says **where it stands**. |

## 9 · Standing and next thresholds

Stage 1 is set up. What is still outstanding belongs to a person:

- Check `/context` and `/status` once: does `AGENTS.md` load, does the
  sub-agents' model assignment take hold?
- Send the first real task through all seven phases and force spec and plan as
  files — not as chat.
- After two weeks, audit `plans/`: are there contradictory or orphaned
  artefacts? `make staleness` answers the mechanical part of that.

**Thresholds that change course.** Above about 30 artefacts, tighten archiving.
If the model repeatedly fails to find files despite good naming, add an LSP MCP
server — and only when that is not enough, think about a semantic index.
