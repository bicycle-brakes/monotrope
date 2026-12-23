---
title: "Foundation for the restart: concept and architecture"
category: architecture
status: proposed
created: 2026-12-22
last_reviewed: 2026-12-22
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-22"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [concept, architecture, core, foundation]
---

# Foundation for the restart: concept and architecture

A proposal for the maintainer; nothing here is built. Part 1 is the concept. Part 2 is
the architecture, for whoever builds it. Why it looks like this:
[lessons from the old system](../research/2026-12-22-lessons-from-the-old-system.md).
**What to build and in which order: [the working concept](2026-12-23-working-concept.md);
read that first.** The rules below were changed on 2026-12-23 after a night of
[experiments](../research/2026-12-23-experiments.md#rules-the-night-changed).

> **Machines check, people decide, AI agents have fixed limits, and everything can be
> traced from the source to the signature. Independent of the vendor.**

# Part 1: the concept

## What Monotrope is

**Monotrope lets a coding agent work alone on your repository for hours. It hands you
only changes the program has checked itself, and it tells you what was not shown.**

It is for one developer with a git repository that has tests. It is not an agent, a
model gateway, a dashboard or a tool for teams.

## The idea

Before the start it is fixed what has to be shown. Each point that is not shown yet is a
**gap**. An agent may try whatever it likes; only the small program closes a gap, by
checking for itself. When no gap is left, you are asked to sign.

This is how proof assistants such as Lean work: a large, clever and unreliable author
searches, a small program checks, and an open gap stays visible. Monotrope takes the
discipline, not the mathematics. A test shows something for the cases that ran, not for
every case. So the program never says "proved" or "correct".

## One example

LakeSwitch has a command `sources coverage`. If a file is missing, it crashes and
returns the code that means "some gaps found".

1. **You agree.** Goal: a missing file is refused. Two criteria, each with an example.
   *New:* file `x.yaml` is missing → the command ends with code 2 and names `x.yaml`.
   *Stays:* real gaps still end with code 1. Allowed: one source file, one new test.
2. **An agent tries** in a throwaway copy, writes the code and names a test for each
   criterion.
3. **The program checks.** Only the allowed files changed. The old tests still hold. The
   test for *new* holds now and did not hold on the old code. The test for *stays* holds
   on both.
4. **A fresh agent tries to break it.** It builds a wrong result into the code, code 0
   instead of 2, and the program sees the test notice. It tries a second example with
   two missing files. It finds nothing.
5. **You sign** in the morning. The report says: *shown: 2 criteria. Not shown: nothing.
   Old tests that no longer hold: none. Decided on the way: a folder instead of a file is
   refused too.*

If the agent had asked "or should it be code 3?", the change would be parked with that
question, and the next one would have run.

## Seven words

| Word | Meaning |
|---|---|
| **Agreement** | What you want: criteria, each with an example, and the files that may be touched. A criterion is *new*, *stays*, or *to be read*. What must not happen is a *stays*. An agreement never changes; another wish is a new one. |
| **Attempt** | One try by an agent in a throwaway copy. A copy is never repaired. The next attempt starts from its result, with one reason. |
| **Check** | A command the program runs itself on one exact state, in a closed room without network or access to your files. Each test holds, breaks, or could not run. The tests a change names run three times; if the answer changes, it counts as "could not run". The whole suite runs once. |
| **Review** | A fresh agent that did not write the change tries to break it. |
| **Gap** | Something that has to be shown and is not shown yet. |
| **Record** | The list of everything that happened. Only the program writes it. |
| **Signature** | Your yes: you merge the change yourself. |

## The five gaps

Every change that is to be merged has the same five. There is no other way through.

| Gap | Closed when |
|---|---|
| 1. Only agreed files were touched | the program has compared them |
| 2. The old tests still hold | all of them hold, with everything they need. One that breaks and that the writing agent did **not** touch sends the work back. One that it changed or removed is listed for the reviewing agent and for you |
| 3. Every criterion has its test | *new*: it holds now and did not hold on the old code. *Stays*: it holds on both. *To be read*: it stands in the report |
| 4. Every fault found so far is gone | the test that showed it holds. It stays with the change until the end |
| 5. A fresh agent could not break it | for every criterion it made the **agreed example** come out wrong, and the test noticed; it tried one more example of its own; it found nothing it can show |

**What comes next is always one rule:** if something was checked and is not so, a new
attempt with that reason; otherwise the first gap that is still open.

**Who writes a test does not decide whether it counts.** The writing agent names the
tests, the reviewing agent builds in the wrong result, the program watches. A test
"breaks" only when its own expectation is not met; a crash does not count. The wrong
result must hit the agreed example, not some rare case beside it: free to choose, two
reviewing agents found a gap in every one of 24 tests, honest ones too, and nothing
would ever have passed.

**A fault the reviewing agent finds counts** when it names a criterion and brings a test
that the program sees break. Without such a test, a fault against a *stays* parks the
change for you, and everything else is a note.

**Two looks, one kind of answer.** A cheap reviewing agent goes first; when it shows
nothing more, the strongest model looks once. For the program both are the same: a review.

**Reviewing ends.** The first look of each of the two may send back whatever it shows. In
every later look only what got **worse** sends the work back:
something that held on the old code or in an earlier attempt, the agreed example, or a
fault already shown. The program decides that by running the fault's test there. The rest
is listed for you.

**Old tests that no longer hold are normal:** it was so in at least 47 of 119 finished
code changes here. You see every one of them, old beside new, before you sign. If the
reviewing agent doubts that a criterion demands it, the change is parked with that one
question. When an untouched one breaks, the next attempt hears both ways out: remove the
mistake, or change the test because a criterion demands it. An earlier form of this rule
made an agent build a detour into right code only to keep an old test green.

**All of it belongs to one exact state.** After a new attempt everything is shown again,
and what you accepted before, you are asked again. If `main` has moved, the checks run
again; the review is kept if not a line of the change itself is different.

A `spike` is not merged. It ends with a page to read and has no gaps.

## When a gap cannot be closed

| What happens | What follows |
|---|---|
| It was checked and is not so | a new attempt with that reason, at most two more, then parked. **The same reason twice is parked at once:** in the trials a third try at it did not help. So is a file outside the agreement |
| **Wait:** a usage limit, no network | the same again later; it uses up nothing |
| **No answer:** unreadable, too long, crashed | once more, then parked. It never counts as "nothing found" |
| **Only you can say:** a question, something outside the agreement | parked, with one sentence |

While a change is parked, the next agreed one runs. **Nothing can ask you anything during
a run.** When three changes wait for your signature, the run stops: more would only pile
up.

**A parked change** can go four ways: *once more*; *a new attempt*, with your reason; *I
accept this*, for one named gap; or *drop it*, perhaps for a new agreement. What you
accepted without a check stands in the report under "Not shown".

**You can say no at the signature.** Your reason starts a new attempt.

## Not shown

Every report ends with this list: what is only to be read, what you accepted, what could
not run, which old tests changed, what the writing agent says it left out or treated
specially. It is asked for that directly. **An empty list is the goal, a hidden one the
worst fault the program can have.**

## The classes

They set how much is agreed before the start. They never open another way.

- **`spike`:** a question. You get a page to read.
- **`bounded`:** goal, criteria and files. Runs alone, you sign.
- **`feature`:** several agreements below one page, the
  [spec](2026-12-23-from-wish-to-steps.md). Each step is a change of its own.
- **`architectural`:** the same as `feature`, and your recorded decision first.

Your way of working stays: explore, interview, specify and plan end in the agreement;
implement, verify, review and commit are attempt, check, review and signature.

## What you are asked

Before: **What do you want, and by which example will you recognise it? What must not
happen?** Then up to ten example rows to correct and at most three questions, with "do not build
it" among the options where it is one. After:
**Is this what you wanted?** For the rest the agent takes what can be undone and lists it.

The example is the most important thing you read. If it is wrong, everything after it
is well checked and wrong.

## How special cases stay out

1. **What does not fit is parked, never worked around.**
2. Before a new branch in the code: *would this case exist if we did not do X
   ourselves?* If not, X goes.
3. **The seven words, the five gaps and the four outcomes stand in one file.** Whoever
   changes it changes the concept: only you, in a change of its own.
4. **At every stop you see one list:** what was added since the last one, and what was
   removed. Words, settings, exceptions.
5. Taking away needs one green check and no reason in writing.

Until step 2 all five are held by you alone. From then on the program holds the third, as
a file nobody may touch without an agreement that names it, and prints the fourth.

## Decided on the way

Of four changes at which every cheap model failed, the strongest failed at three, on the
same tests. In one the agreement was wrong, in one a rule was never written down. So the writing agent is asked directly for **every
point the agreement left open, the input for which it matters, and what it chose.** The
list goes to the reviewing agent and to you. It will not be complete. Saying no to one
point is a new attempt with that reason.

## Who decides when you are asleep

A strong model may be asked about a parked change. It sees one card: the agreement, the
reason, what was tried. It may answer *once more with this hint*, or *this is for the
person*, with a plain question and a recommendation. It can not change an agreement, accept
a gap or sign. It never runs the work: a session that watches costs more than the
work it hands out.

# Part 2: the architecture

## The shape

```mermaid
flowchart TB
    D["driver: loop and commands"] --> H["heart: rules, no contact with the outside"]
    D --> W["workspace: git"]
    D --> G["agent: the vendor"]
    D --> K["check: the test tool"]
    D --> R["record: storage"]
    D --> O["host: GitHub, from step 3"]
    G --> B["box: the operating system"]
    K --> B
```

The parts are cut by **what they hide**, not along the flow. A new vendor, test tool or
host is one new file at an edge that exists. If it needs a change in the heart, it does
not fit the concept.

| Part | Hides | Must never know |
|---|---|---|
| **heart** | the rules, as three functions | files, processes, vendors, the time |
| **workspace** | git: private clone, an attempt as a commit, files changed, "the same change" | agents, results |
| **box** | the sandbox, clean environment, time limit, ending all children | what runs in it |
| **agent** | one vendor's program: flags, login, limit signals, answer format | the record, what follows a failure |
| **check** | one test tool: name, run and read single tests, plant a fault | who wrote the code |
| **record** | how events are kept safely | what they mean |
| **host** | offering a change, seeing a signature | how it was made |
| **driver** | nothing: ask the heart, call one edge, write one event, repeat | any rule |

## The heart

```text
judge(claim, raw answers)  -> holds | not so (reason) | no answer
state(record)              -> evidence, gaps, tries left
next(state)                -> try (reason) | show (gap) | offer | wait | parked | done
```

- `judge` is the small checker: it alone turns raw answers into a closed gap.
- `next` follows the one rule above. It has no other input than the record.
- **The types carry the rule.** Only `judge` can make evidence for a commit, and an offer
  cannot be built without all five. Forgetting a check does not compile.
- An answer about another state than the present one is no answer.

A throwaway sketch of `state` and `next` was run over **all 10,986 states** they can
reach, with waits, late answers, refusals and a moving `main`: nothing is offered or
signed while a gap is neither shown nor accepted by you, and from every open state a
signature can still be reached, if need be by your word. The same
test belongs to the real heart. It says nothing about git, the box or the test tool.

## The record

- One small file per event, never changed, with a version. A lock keeps a second run
  out. "Started" is written before a step; a second start without a result counts as no
  answer.
- It lies **outside the project**, in a folder beside it, together with the attempts'
  commits. A ref inside the project was tried and turned one of LakeSwitch's checks red.
- From step 3 the merge carries two lines, `Change:` and `Record: <hash>`. `trace` goes
  from any commit on `main` to the record, and a record rewritten later no longer
  matches. The signature itself is read from the host and added afterwards.
- Raw answers stay on the machine. Reports and pull requests hold only what the program
  has formed itself.

**From source to signature:** your own words → agreement → attempt (agent, model,
version) → each check and its result → review (agent, model, version) → who signed which
commit.

## Limits an agent cannot cross

| Limit | Held by |
|---|---|
| It changes only its copy | a private clone; nothing it leaves in `.git` is ever used. What its process can reach while writing depends on its vendor's sandbox, see below |
| Code it wrote is checked without network, home folder or keychain | the box around every check |
| It cannot ask | closed input; every permission question is answered with no |
| It ends in time | the box ends all its children |
| It cannot soften old tests unseen | they come from the base, with their fixtures; new helper files are left out; each one that breaks is listed |
| It cannot sign | an account of its own, and a rule that only you may change `main` |
| What may go to which vendor | the project's file; an agreement can only narrow it. Checked before the call |

- **The box is needed.** In a plain copy, test code reached the home folder, the network
  and the keychain; in macOS's own sandbox it did not. Apple calls that tool deprecated,
  so the box can be exchanged.
- **The room has always the same path,** and the time limit holds for every check, not only
  for calls of a model. A changing path made 33 tests "disappear"; one slow test file
  held a trial for an hour unseen.
- **The driver holds its children itself.** It never looks for a program by its name:
  two jobs once waited for a name that stood in their own command, for hours.
- **The room holds real projects.** All 2,169 tests of LakeSwitch ran in it as outside,
  in the same time. Tests that manage processes themselves fail in it; they count as
  "could not run" until the agreement allows more.
- **Not yet solved:** while writing, the agent runs its own trials in its vendor's
  sandbox, not in ours. Step 2 has to show whether that is enough.
- **GitHub:** whoever may push may merge, unless a rule on `main` forbids it. A second
  rule makes GitHub refuse a merge when `main` has moved since the checks.

## Data work later

The five gaps stay. A check then also names its input data by a fingerprint. The
expected result may come from the old program on the same input ("no difference in N
compared rows"); agreed differences are named beforehand. Rows and values never leave
the machine, and the report says how much was compared.

## The order of building

Every step is used on a real change, then stops: you run it yourself and say go on,
change or stop.

| | Step | Built | Done when |
|---|---|---|---|
| 1 | **Check** | check for pytest, box, workspace, `judge` | `monotrope check` says the right thing about ten finished changes, half of them from LakeSwitch, with the right answer written down before. The wrong results are built in by hand, as there is no reviewing agent yet |
| 2 | **One change** | the rest of the heart, record in a folder, one writer, one reviewer | the `sources coverage` change is ready to sign, written by Claude and started by hand from step to step; one change of Monotrope itself is, written by a cheap model |
| 3 | **Sign and trace** | host, account | it is signed, and `trace` shows its way |
| 4 | **The night** | driver, waiting, report, the cards for the deciding model | several changes run unattended with no question |
| 5 | **Compare** | nothing | the same change with GSD Core and with Claude Code alone |

Only `bounded` changes until step 4. Only pytest until a real need: Rust's tests sit in
the source files and cannot be run against the old code; the planted fault then decides alone.

**What step 2 has to measure:** whether an agreement you wrote is good enough for a cheap
model to be right, and how often a thorough reviewing agent sends back honest
work for a rare case. In a blind trial it was one or two of four. The limit of two new
attempts keeps this from going on for ever; whether it is the right limit is open.

**Tests of the core:** every state of the heart; every edge against the real program,
never only a stand-in; the
[fifteen cases](../research/2026-12-22-lessons-from-the-old-system.md#fifteen-cases-the-new-core-has-to-pass);
no test reads the date, the network or your settings.

## Decided here, with the other choice

| Choice | Instead of | Why |
|---|---|---|
| an own small heart, vendors' own programs at the edge | building on GSD Core, BMAD Loop or Sandcastle | in none of them was found: a check on the old code run by the tool itself, one record, a signature tied to the checked state |
| Rust, one program | Python | a forgotten case does not compile; no environment to set up; your decision of 2026-12-21 |
| a private clone | git worktrees | worktrees share refs, hooks and settings |
| one writer, one cheap reviewer, a strong model for decisions and one last reading | swarms; a strong model that runs the work | several seats cost three times as much and found no more; about four fifths of the counted cost lay in the watching sessions |
| one change at a time | parallel lanes | more lanes did not reliably bring more results |
| ideas from Lean and Rattle | using them, or Dafny, Verus, TLA+ | a wrong or self-written statement stays wrong when proved; a project may run such a tool as an ordinary check |

## Open, for you

1. **May code a model wrote run on your Mac, in a closed room without network and without
   access to your files?** Proposed: yes. The room holds for the checks. While writing,
   the agent runs in the sandbox of its own program.
2. **May something be merged that no machine can show?** Proposed: yes, as long as it
   stands under "Not shown".
3. **How many finished changes may wait for your signature before the run stops?**
   Proposed: three.

The first is needed before step 1, the other two before step 2.

Later, before a cheap model writes there: which content of LakeSwitch may go to a second vendor. Its rules ask
for a recorded decision, and none was found.
