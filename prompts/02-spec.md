# Phase 2 · Spec

**Model:** gpt-6.1-terra — Codex (`gpt-6.1-terra`) at effort [`CODEX_EFFORTS["draft"]`](../scripts/stage2.py), started by
`python3 scripts/stage2.py draft <change>`: one call writes spec, design and
plan (phases 2, 2b and 3), and GLM 5.3 after two failed attempts; the highest
reasoning demand, little output. Where Stage 2 is off, Opus 5.5 at effort
`xhigh` (`claude --model claude-opus-5-5 --effort xhigh`) writes it.
**Result:** `plans/changes/<name>/spec.md`
**Gate:** the interview check green for this change — `python3
scripts/check_interview_minimums.py --change <name>`; phase 1a has met its
minimum or holds its skip record — plus `python3
scripts/validate_change_artefacts.py --check` green, and no open
`[DECISION]`.

You describe **what** shall hold — not how it is built.

Write `spec.md` in the form of `templates/spec.md`: copy it into the change folder and fill it in.

**You do not interview here.** Phase 1a did that, and its answers are in
`decisions.md`. This phase synthesises what `research.md` and `decisions.md`
already say. If you find yourself needing an answer that is in neither, that is
a `[DECISION]` — see below — not a question to slip into the prose.

Required sections:

- **Problem.** What does not work today, with evidence from `research.md`.
- **Acceptance criteria.** Checkable sentences, one condition each; where a
  trigger, a state or a failure applies, the sentence begins with When, While or
  If. Each one comes with what would *refute* it. A criterion that cannot go red
  is not one.
- **Non-goals.** What explicitly does not belong. Without this section the scope
  grows during implementation and nobody can say from when.
- **Open decisions.** Classify first, then ask.

## After a research swarm (ADR 0020)

When `research.md` holds a complete `research-swarm/v2` run, the spec carries
its handoff, and the gate `research-handoff`
(`python3 scripts/check_research_handoff.py`) measures it:

- **Neighbours.** Once the spec exists, its header `neighbours:` equals the
  paths given or confirmed in any complete run, plus the `keep` and `add`
  paths of the maintainer-answered records (`research_neighbours` in
  `decisions.md`), minus their `drop` paths. Write `neighbours: []` when there
  are none. A split path counts only after a structured `keep`.
- **Basis.** Every acceptance criterion carries a `*Basis:*` line that names
  what it rests on: supported claims of a complete run
  (`<run>/<n>/<seat>/C<k>`) and/or answered records of this change
  (`decisions.md#Q-<n>`). A basis that names a claim no run holds, or a
  question nobody answered, fails the gate.
- **Items.** Every blocking or raised research item (`<run>/H-<n>`), and every
  item of a run without the `handoff_rule` marker, needs a maintainer-answered
  record before the spec is final; you do not close one yourself
  (`prompts/01a-interview.md`). An unanswered **recommended** item does not
  block: follow its recommendation, or record the departure and its reason in
  the spec's Open decisions.

## Classify before you ask

```
[DECISION] → human   irreversible · external contract · risk · or two plausible
                     readings of what was asked for
[GAP]      → explore answerable from the repository → extend research.md,
                     do not ask
[DETAIL]   → agent   freely revisable → decide it, record the reason
```

What is reversible and binds nothing beyond this change — wording, demonstration
values, test seeds, ordering, numbering proposals — **you decide yourself**: the
decision and its reason go in this section, and you say so in one sentence. A
default chosen *silently* is the decision that should have stayed visible; a
written one is visible.

## The form of a `[DECISION]`

It is answerable by someone who has not read the code. Never a mechanism
question — those are `[DETAIL]` or `[GAP]`, and asking one of an intent owner is
a protocol violation, not thoroughness.

```
Topic:                 <what this is about, in plain words>
Intention:             <why this comes up now and what it is for>
Today:                 <what happens today>
Repository change:     <what changes in the repository if it is built>
Architecture change:   <what changes in its architecture; an unchanged
                       area says why it stays as it is>

Goal in one sentence:  <what this is about, in plain words>
Options:               the recommendation and up to two real alternatives,
                       each named after what it does, with its consequence
                       for users, operations or risk — not its mechanism;
                       say so when only one real alternative exists, invent
                       none; with more, name the strongest two and the
                       number omitted (the frontier rule: docs/WORKFLOW.md,
                       The question protocol)
Recommendation:        <one option> — because <one sentence>
If you say "yes" (Ja, ok): <exactly what will then be built — yes accepts
                       the recommendation and its downside>
What is lost:          <per alternative, what it would have given>
Downside you accept:   <per option, the downside that comes with choosing it>
```

The five context lines come first, in the maintainer's language, before any
option; identifiers are explained at first use, and the actual question
stands last, on its own line. When the answer is recorded, the context shown
here goes into the record's own `context` field
(`docs/WORKFLOW.md`, "The question protocol").

The question asks which downside the maintainer accepts with the choice, as
the interview does (`prompts/01a-interview.md`, "How you ask"): every option
names its downside, an answer accepts only a downside that was shown or that
the maintainer stated, and where it is not settled the record stays `open` —
you never invent it. The answered record carries the complete decision
statement with its `accepting` clause and the date of the day it is
recorded; `draft` refuses a change whose answered record has none.

Answers are, for every question except the ADR question (whose yes and no keep
their literal meaning): **yes** (Ja, ok — accepts the recommendation and its
downside) · **option N** · **change criterion N to "…"** · **no, because …**. That is the decision record (MADR) in question form. Shorthand
(work item, A-/G-point, invariant) only as a trailing note, never carrying the
sentence. You ask only once all of the above stands.

Frontmatter per `plans/_README.md`: `status`, `implementation_status`, `date`,
`last_reviewed`, `bead`. Also `class:` — one of `spike`, `bounded`, `feature`,
`architectural` (`docs/WORKFLOW.md`, "Change classes, the ADR question and
decision pull requests"). For a `feature`, also `change: <folder name>` and
`adr_question: {proposed: "yes"|"no", reason: "<one sentence>"}` — quote
`"yes"` and `"no"`: bare, YAML reads them as booleans, and the gate
`adr-answers` refuses the header. The proposal only proposes; the maintainer
answers, with `python3 scripts/harness.py decide adr`.

Every class lists under `adr_files: [docs/adr/<file>, …]` each file under
`docs/adr/` the change creates, changes or removes — `[]` or no line when it
touches none. The header lists every ADR file the change touches: the gate
`interview-minimums` attributes an ADR edit to that claim alone and holds a
feature's answer to it, "yes" with at least one claimed file and "no" with none
(ADR 0014, `docs/WORKFLOW.md`).

## After the spec review

Phase 2a returns its rows in `findings.md`. Before phase 3 starts, you work
each of them into `spec.md` itself: a hole is closed, a criterion that cannot
go red gets its refuting case. A row you do not take over gets its reason in
`findings.md`. An `[AMBIGUITY]` goes to the person, and their answer goes into
the spec. Each 2a row then says `in spec` or `rejected — <reason>`; none stays
open.

A spec you changed this way is reviewed again: draft and review repeat until a
current review, one that read the spec body as it now stands, leaves only
settled rows that need no further spec edit, or until the third review round
has run. After the third round one final draft works the last rows in without
a new review; rows still open that are no BLOCKER become named limits in
`plan.md`. A BLOCKER, or an `[AMBIGUITY]` whose answer changes the spec, goes
to the maintainer, who either authorizes the next round or has the change
re-sliced. Each round beyond the third needs its own answered maintainer record
in `decisions.md`: a question of the change headed
`Q-<n> · Further spec-review round <N>`, `<N>` being the number of that round,
with an answer that begins `authorized`. For round four the older heading
`Q-<n> · Fourth spec-review round` keeps working. One record releases one round. A `spike` needs no spec review.

The revised `spec.md` is the one yardstick from here on: plan, code and
the phase 6 review measure against it, not against the 2a rows. On the runner
path (`docs/WORKFLOW.md` §4) a second `draft <change>` does this, after the
maintainer has answered every `[AMBIGUITY]` a row raised, and
`spec-review <change>` then reviews the changed spec.
