---
title: "Design — research-blocking-items"
category: design
created: 2026-12-12
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-6swr
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, research]
---

# Design — research-blocking-items

## Alternatives

- Judge classifies and groups the derived candidates, with deterministic validation and shared derivation. This reduces questions but trusts a model; the runner and gate must reject incomplete mappings.
- Fixed rules classify candidates. This is more repeatable but cannot recognise the substantive duplicates or judgement the maintainer asked the judge to make.

Chosen: the judge classifies and groups; the maintainer chose this responsibility (decisions Q-1 and Q-6). The merge decides the proposed amendment.

## Interfaces

The runner supplies the judge all independently derived candidate identities and evidence; its existing reconciliation answer returns decision-item groups, ratings and recommendations without another model call. Class, neighbour, disagreement and cross-run obligations remain blocking. The runner validates that response, and the gate independently reconstructs candidates and validates the persisted result. The report exposes recommended items to the maintainer; the handover instructions require copying them into the review list; an explicit maintainer record raises an item or answers a blocking item.

## Data model

New-run structured reconciliation records group source identities, a blocking/recommended rating and, for recommended items, a nonempty recommendation. Each decision question ID belongs to exactly one normalized equal-text unit and one judge fold; unknown, missing and repeated identities are invalid. The judge gives each resulting item one rating and at most one recommendation. Disagreements with the same claim set form one item containing each distinct summary once. The runner writes the versioned run record; the existing shared reader supplies both gate and presentations. A new-rule marker is frozen at run start; records without it retain their original format and derivation. The shared derivation accepts validated judge groups and ratings, preserving exact inventory comparison; invalid judge responses publish an incomplete run with partial evidence; malformed complete records make the gate exit 3. A decision record names raised items under `research_raise`; only a maintainer-answered record can raise an item and that same record may link its answer; unknown or old-run raises make the gate exit 3.

## ADR draft

The proposed amendment is drafted in `docs/adr/0031-research-blocking-items-draft.md` solely as the phase-2b draft. Decision Q-3 requires its substance to be transferred to ADR 0020 and the draft removed before the decision pull request is merged; it does not propose a second permanent ADR.

## Architecture delta

```mermaid
flowchart LR
    judge["Component: research judge"] -->|ratings and groups| runner["Component: research runner"]
    runner -->|validated run| reader["Component: shared handoff reader"]
    reader --> gate["Component: research handoff gate"]
    reader --> report["Component: report and handover review list"]
    person["Person: maintainer"] -->|raise or answer| gate
```

**Added**

- Judge ratings, grouping and recommendations with complete source coverage, preserving each source, claim and summary.

**Changed**

- The gate requires answers for blocking and raised items; historical runs retain their rule.

**Removed**

- The answer requirement for unanswered recommended items in new runs.
