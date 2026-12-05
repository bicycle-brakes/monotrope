---
title: "Research — adr-criteria"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-iabh
owner: Data Architect
provenance: human-written
tags: [research]
class: spike
---

# adr criteria — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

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
