---
title: "From a wish to signed steps: spec, agreement and tracker"
category: architecture
status: proposed
created: 2026-12-23
last_reviewed: 2026-12-23
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [concept, specs, planning, tracker, project-management]
---

# From a wish to signed steps

How a wish becomes something a cheap model can build, without endless rounds and without a
tracker that only grows. A proposal; nothing here is built. It belongs to the
[working concept](2026-12-23-working-concept.md). The measurements behind it:
[from a wish to a good agreement](../research/2026-12-23-agreements.md).

## In one minute

1. **One step, one agreement, one item, one pull request.** An agreement has at most five
   criteria, each with an example.
2. **A wish that needs several steps gets one page above them: the spec.** In the tracker
   the spec is the epic and its steps are the items below it.
3. **Only what is next is written out,** at most three steps ahead. The others are one line
   each.
4. **You read examples, not prose.** Up to ten rows, *situation → what will happen*. You
   mark the wrong ones, and the writer gets all of them. Then it starts; there are no review
   rounds.
5. **Everything has an end.** A spec ends when its example runs. What turns up on the way
   becomes a line in a list kept with it, not an item.

Most wishes need no spec: one agreement is enough.

## Why like this

| Measured on this repository | So |
|---|---|
| The content of a reviewed spec, condensed to less than half, did nearly as well: 12 and 13 of 20 changes right. It was condensed afterwards, by a model that knew the result | short |
| Review rounds hardly made the *wished* part more right (39 → 42 of 45 tests). They settled what the wish had left open (14 → 28 of 35). Correcting rows won back only a part of that (18 of 35) | proposed: no rounds all the same. You settle the normal cases; what stays open is the writer's choice, and you see it listed |
| Up to 35 lines of program code 10 to 12 of 12 changes were right, above 60 lines 1 to 2 of 8 (short agreement and full spec) | **small steps matter most** |
| 21 epics were subjects; none was ever closed | an epic is a result with an end |
| 309 items of priority 3; 28 ever closed | no place to put things aside |

The size border was found by looking at the results, not set beforehand. That cutting a
large change into small steps *helps* is likely, not shown.

## The two papers

| | **Spec** | **Agreement** |
|---|---|---|
| For | a result you will notice and that needs several steps | one step |
| Length | one page | goal, at most five criteria with an example each, the rows, the files |
| In the tracker | the epic | one item, below the epic or alone |
| Written | before the first step | when it is next, at most three ahead |
| Changed by | only you | nobody; another wish is a new agreement |
| Done when | its own example runs on `main` | you have signed |

Both lie in the project as files, `work/<name>/`, so that a merge carries what was agreed.

**A spec, whole:**

```json
{"result": "`monotrope check` says of a finished change what is shown and what is not",
 "done_when": "for ten finished changes its answer equals the one written down before",
 "not_part": ["calling a model", "GitHub", "languages other than Python"],
 "must_hold": [
   {"rule": "the judge reads no file and starts no process",
    "held_by": "tests/architecture.rs::the_judge_is_pure"}],
 "steps": ["a private copy of the old and the new state",
           "a command runs without network and ends in time",
           "every single test is read, not only the exit code",
           "answers become holds, not so or no answer"],
 "at_most_steps": 6}
```

The form of an agreement stands in the
[working concept](2026-12-23-working-concept.md#step-1-in-detail). From step 2 on it also has
the rows. **A criterion is a row that gets a test.** The other rows bind the writer too, and
the reviewer may use each of them.

## From the wish to the start

| | Who | What | Limit |
|---|---|---|---|
| 1 | **You** | the wish in your words, and one example by which you will recognise it | two sentences |
| 2 | Researcher, a cheap model | the places in the code, starting from the existing tests | one call |
| 3 | Decider, the strongest model | drafts the agreement, up to ten rows, and questions only where two sensible developers would build visibly different things in a **normal** case | three questions, each with a recommendation |
| 4 | **You** | mark the wrong rows, answer the questions | one sitting |
| 5 | Decider | writes the agreement **anew**, so that no correction stands beside the mistake | once |
| 6 | The program | checks the form: files exist or are marked as new, each criterion has an example, each quoted line of code stands where it is said to stand | no model |
| 7 | **You** | say *start* | – |

**If the second draft still misses what you want,** the wish is two wishes, or it is a
question. Cut it, or make it a `spike`. There is no third draft.

**What nobody asked you** is not lost. The writer lists every point the agreement left open
and what it chose. You see the list before you sign. A *no* is a new attempt with that
reason and counts as one of the three; if none is left, the agreement was wrong, and you write
another one or drop it.

**A spec gets the same look,** plus one: for an `architectural` change a fresh strong model
reads it once. A remark counts only if it shows a line of code that says otherwise, or two
rules that cannot both hold.

### When outside knowledge is needed

The researcher asks at most five questions, each one sentence and up to three short queries
in public words. The program sends them and refuses private names. It keeps a statement only
if the quoted words really stand on the page. What stays unclear is a question for you or a
line under "not shown". Most small steps need none of this.

## How large a step may be

**A guide, not a hard limit: one behaviour, one place, about 35 lines of program code.** The
program reports the real size after each attempt, so you see whether the cut was good.

A step is cut well when

- it has an example of its own that a test can check,
- the project works after it,
- it changes one or two program files, not seven.

**If it cannot be cut smaller,** it waits for you. You may name the strongest model as its
writer. Whether that is enough is not known: of four changes that beat the cheap models it got
one right.

## When something turns up on the way

| What | Where it goes |
|---|---|
| The step does not do what was agreed | a new attempt, at most three in all |
| The spec is wrong, or silent on something large | the step is parked with one question. You change the spec. Finished steps stay, the coming ones are written from the new page |
| Something useful that the result does not need | one line in the list *found on the way*, which the program keeps with the spec. No item |
| An old fault that hurts now | a wish of its own; you say whether it goes first |

**When a spec ends,** you read that list and take at most three lines along as new wishes. The
rest stays with the closed spec.

## The tracker

**Each question has one place that answers it:**

| Question | Place |
|---|---|
| What do I want? | the spec and the agreement |
| What do I want later? | one file with your wishes, in your order |
| What is agreed and not finished? | **the tracker** |
| What happened? | the record of the program |
| What does the program do? | code and tests |

So the tracker holds only the running spec with its steps, and single agreements. An item has
a title, a link to its file and its state; the state is a copy that the program writes from
its record. No requirements, no discussion. In Beads: an epic per spec, `--parent` for its
steps, `--spec-id` for the link, `blocks` for the order of the steps.

**Six rules against growth**

1. **Only an agreement of yours or a step of the running spec becomes an item.** A wish, a
   finding, an idea of a model or a follow-up never does.
2. **No priorities.** Your wishes stand in one file, the next one on top. The tracker cannot
   sort by hand, only by priority or age.
3. **An epic is a result with an example.** A subject is a label.
4. **One spec runs at a time.** The next begins when it has ended or you have stopped it.
5. **Whenever a spec ends you read your wishes.** What you pass over twice goes. No date does
   that, you do.
6. **Epics are never offered as work.** The tracker does so by itself, so the call is
   `ready --exclude-type=epic`.

**The old list stays where it is.** Its open items belong to the old system. Nothing is
carried over by itself; what you still want, you wish for anew.

## How the target architecture is reached

1. **Every rule of the architecture names what holds it,** in the spec under `must_hold`:
   mostly a test that breaks when the rule is broken.
2. **Once it is there, it is an old test that only you may change.** Its file stands under
   `reserved` in the project file, so a step that touches it is parked. No extra gate and no
   further gap is needed.
3. **A rule no test can hold** is given to the last reader of every step and stands under "to
   be read".
4. **At the end of a spec** the strongest model reads all its steps together, once, against
   the result and the rules. What it can show becomes one closing step, checked like any
   other. This reading is not repeated; what is left is listed for you.

## Where it stops by itself

| What | At most | Then |
|---|---|---|
| questions before the start | 3 | the rest the writer decides and lists |
| rows for you to read | 10 | – |
| criteria | 5 | cut the step |
| drafts of an agreement | 2 | cut the wish, or a `spike` |
| attempts at a step | 3, the same reason twice is enough | parked, one card |
| steps of a spec | as planned and half as many again | **you choose:** cut the result, stop, or agree anew, which is possible once per spec |
| specs running | 1 | the others wait as wishes |
| changes waiting for your signature | 3 | the run pauses |

These are limits on effort, not on code. Reaching one never opens another round by itself. It
means that the cut was wrong or that you have to decide.

**What keeps tests from piling up** is above all the time budget of 60 seconds for the whole
suite. A new test that belongs to no criterion and no shown fault is listed, and you can have it
taken out. When a spec ends, what notices nothing of its own is thinned out.

## What it replaces

| Before | Now |
|---|---|
| research by a swarm, `research.md` | one researcher, a list of places |
| interview with a minimum number of questions | the ten rows, up to three questions |
| spec, up to three review rounds and more | an agreement, one look by you |
| design and plan as documents of their own | `must_hold` and `steps` on the spec's page |
| a follow-up item for every finding | attempt, question, line or wish |
| priorities 0 to 4 and a cap for priority 1 | one order |

The classes stay: `spike` is a question, `bounded` is one agreement, `feature` is a spec,
`architectural` is a spec with your recorded decision first.

## When it is built

**Nothing of this is needed for step 1,** `monotrope check`. It can be tried by hand today:

| When | What |
|---|---|
| **Now, by hand** | one small real wish goes from step 1 to 7 of the table above, in a chat. We note how long it took you, how many rows were wrong, and later whether the writer was right |
| With step 2 of the working concept | the program checks the form of an agreement |
| After step 2, as a trial by hand | one larger change is built twice, whole and in steps: does cutting help? |
| With step 4 | the program takes the next started agreement from the tracker and writes its state. A night runs what you started: single agreements, and steps that do not need each other |

## Not known

- **Whether it works with you.** In the trials a model played the owner and knew the answer.
- **Whether cutting helps,** and whether 35 lines is the right guide for other projects.
- **From the wish alone no way of drafting was right in more than 7 of 20 changes,** although the
  writer was told the exact names and files. Part of the
  rest are other sensible choices, part are faults; how much of each was not settled. That is
  why the check, the reviewer and your signature come afterwards.

## Yours to decide

1. **Does this way hold for the new core?** Proposed: yes, after one try by hand.
2. **Does the old list stay behind,** with nothing carried over by itself? Proposed: yes. The
   downside: a real fault may lie in it that nobody sees again until it hurts.
