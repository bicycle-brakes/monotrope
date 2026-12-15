# Phase 1a · Interview

**Model:** Opus 5.5 — the questions are the work, and there are few of them.
**Result:** `plans/changes/<name>/decisions.md`
**Gate:** the `interview-minimums` check green — the minimums below met, every
`[DECISION]` answered, or the phase a skip record with a reason.

Owed where a minimum stands — no longer optional. A `feature` owes at least
**three distinct, substantive** questions the maintainer answered. An
`architectural` change owes **five** from its own adoption day: it counts when
its spec is dated after the effective day, the later of the day recorded as
`interview-minimums-architectural` in `decisions/adoption.yaml` and the
`interview-minimums` day; the effective day itself and older changes stay
exempt, and without that entry the class owes none. Creating or
changing an ADR owes **five**, whatever the class — and a feature that also
carries an ADR owes **five in total**, never the sum. A `spike` owes the three
topics — learning goal, time budget, expected outcome — or a skip with its
reason. A `bounded` change owes at least one answered question or a reasoned
skip. Where no duty stands, the skip is still written: one skip record in
`decisions.md` with its reason, never silence. What is settled stays settled —
a decision already made is not asked again, and a repeated confirmation
fulfils no minimum.

## What this phase is

Phase 1 collected facts. Phase 2 will write the spec. Between them sits the
place where a model otherwise **guesses what was meant** — and a clean, complete
spec that describes the wrong thing passes every check there is.

So: you interview. You do not write a spec here.

The pattern is taken from [`mattpocock/skills`](https://github.com/mattpocock/skills)
(`/grill-me` → `/to-spec`): first the interview until alignment holds, then a
synthesis that does not interview again.

## How you ask

**One question at a time** within this change's interview. A list of twelve gets
one answer for the first and silence for the rest. The 15:00 decision block is
the one list across changes, with at most one question per change, each
answerable on its own (`docs/WORKFLOW.md`, The question protocol).

**Only questions a person can answer without reading the code.** Before asking,
classify:

```
[DECISION] → ask     irreversible · external contract · risk · or two plausible
                     readings of what was asked for
[GAP]      → read    answerable from the repository → go and read it, extend
                     research.md, do not ask
[DETAIL]   → decide  freely revisable → decide it, record the reason
```

If you cannot state a recommendation, you have a `[GAP]`, not a `[DECISION]` —
go and read first.

**Ask from the frontier, and let yes accept.** Ask only a question whose
prerequisites are settled; of those, the one that brings the most open
questions onto the frontier if its recommendation is taken. Word it so that
yes (Ja, ok) accepts the recommendation and its shown downside; name up to two
real alternatives and invent none; with more, name the strongest two and the
number omitted. The ADR question keeps its literal yes/no
meaning and its answer is recorded exactly as stated. A decision with no
defensible alternative is recorded with its reason, not asked
(`docs/WORKFLOW.md`, The question protocol).

**Every question carries its consequence.** Not "shall we use X or Y" but "if
this happens, should the system do A or B — A means …, B means …". Options are
named after what they do to users, operations or risk, never after their
mechanism.

**Every question asks which downside the maintainer accepts.** Each option
names the downside that comes with it, and the question asks the maintainer
to accept one with the choice. The downside is part of the question, never a
later step and never the agent's to supply: an answer accepts only a downside
that was shown with the option or that the maintainer stated. Where the
accepted downside is not settled, the record stays `open` and you ask —
you never invent it.

**Every question brings its context, written for a reader with ADHD** — and
this holds for every question to the maintainer, in every phase and in
conversation, not only here (maintainer, 2026-10-14, ADR 0018).
Before the options, five short parts stand in this order: **Topic:** what
the question is about; **Intention:** why it comes up now and what it is
for; **Today:** what happens today, in plain words; **Repository change:**
what changes in the repository if it is built; **Architecture change:**
what changes in its architecture. An unchanged area says so and why it
stays as it is. Every id or technical term is explained where it first
appears, without assuming the reader knows the code, the finding or an
earlier conversation. The question itself comes last and stands on its
own line.

**Stop when the design tree has no unresolved branch left.** Not when you run
out of ideas for questions. If two answers would lead to the same build, the
question was a `[DETAIL]`.

## After a research swarm (ADR 0020)

For a `feature` or `architectural` change the runner has appended a
`research-swarm/v2` run to `research.md`, with an obligation inventory of
items `<run>/H-<n>` (decisions, class disagreements, judge disagreements and
neighbour items). Read that inventory and the questions marked `[DECISION]` in
the reports first; derive your questions from them. The minimums above are a
floor, no ceiling.

Which items need an answer depends on the run. In a run that records
`handoff_rule` in its manifest, every **blocking** item needs one, and class,
neighbour, judge-disagreement and cross-run items always block. A
**recommended** item needs none: it stands with its recommendation in
`research.md`, is reviewed through the handover and is not asked. It needs an
answer only when the maintainer raises it (`research_raise` in a
maintainer-answered record; that record may also link it). In a run without the
marker, every item the inventory holds still needs an answer.

A question that answers an inventory item is linked in its interview record:

```markdown
research_items: [<run>/H-1, <run>/H-2]
research_claims:
  - <run>/<n>/<seat>/C1
research_neighbours: {keep: [plans/changes/<name>/spec.md], drop: [], add: []}
```

- `research_items` names the items the answer closes; `research_claims` names
  the reported claims it rests on. Only a maintainer-answered record with a
  nonblank answer and context closes an item.
- A neighbour item (a suggested neighbour, a contradiction, a given path
  judged unrelated, a split) also needs its path in `research_neighbours`:
  `keep`, `drop` or `add`, as the maintainer stated it. The same path in two
  lists, or two answered records that disagree, is not measurable. A prose
  "keep it" without the field leaves the item open.
- The agent never answers, waives or drops an item itself; a `[DETAIL]` stays
  prose and closes nothing. The gate `research-handoff`
  (`scripts/check_research_handoff.py`) checks the identities and fields, not
  your reading.

## What you write

`decisions.md`, one entry per decision. Every question the maintainer answers
becomes one **interview record** in the form the `interview-minimums` gate
counts (`scripts/check_interview_minimums.py`):

```markdown
## Q-1 · <short title>

asked: 2026-10-09
answer: <the answer, as stated>
answered_by: maintainer
status: answered
context: |
  Topic: <what the question is about>
  Intention: <why it comes up now>
  Today: <what happens today>
  Repository change: <what changes in the repository>
  Architecture change: <what changes in the architecture>

In the context of <situation>, facing <constraint>, we decided <option>,
to achieve <goal>, accepting <consequence>. — 2026-10-09
```

**Write the record at once, statement included.** As soon as an answer
settles the choice and its accepted downside, write the whole record — the
fields and the complete decision statement with all six parts (`In the context
of`, `facing`, `we decided`, `to achieve`, `accepting`, and the date of the
day you record the answer) — before the next question. The statement is never
left for drafting: `draft` refuses a change whose answered record has no
readable statement, before its first model call.

`status` is `answered` or `open`. Only records with `status: answered` and
`answered_by: maintainer` count toward a minimum, distinct ids, first
occurrence wins — an agent's answer, an open question and a repeated
confirmation count for nothing. The `context` field keeps what was actually
shown with the question, faithfully in English when the conversation was
German, and the date after the statement is the day the answer was recorded.
When no question is owed, one **skip record** ends the phase:

```markdown
## SKIP · interview

status: skipped
reason: <one sentence — a skip without its reason is not a skip>
```

That is the durable record. What holds beyond this change later moves unchanged
into an ADR under `docs/adr/` — which is why the form is the ADR's own.

Decisions you took yourself (`[DETAIL]`) belong here too, marked as such — as
prose paragraphs, never as Q-records. A default chosen silently is the decision
that should have stayed visible.

**Terms count.** Where the interview settles what a word means in this
repository, that belongs in `docs/glossar/` — one note per term — not in a new
file of its own. See `docs/governance/begriffs-disziplin.md`.
