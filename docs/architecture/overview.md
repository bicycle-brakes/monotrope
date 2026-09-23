---
title: "Architecture overview: the coding harness on one page"
category: architecture
status: proposed
created: 2026-09-23
last_reviewed: 2026-09-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-cowork
  version: "2026-09-23"
review:
  status: pending
  approved_by: null
  approved_at: null
tags: [architecture, overview, map, obsidian]
---

# Architecture overview

> [!NOTE]
> **A map, not an authority.** Each section names the file that decides;
> where this page and that file disagree, the file wins. Drawn from `main`
> at `f5c5968` on 2026-09-23.
>
> In Obsidian the same map is laid out as a [canvas](overview.canvas), and
> the documents behind it are listed in a [register](docs-register.base).
> In any other Markdown viewer this page stands on its own.

The coding harness is a process repository, not a runtime. Doctrine, change
artifacts, gates and the tracker live as files in the repository. Claude Code
and Codex attach through a thin adapter layer that is rebuilt for another
harness; the core stays.

## Three repositories and a boundary

```mermaid
flowchart LR
    P["portfolio-agentic-engineering<br/>framework governance"]
    H["coding-harness<br/>process source of truth"]
    L["lakeswitch-ai<br/>product instance"]
    C["customer instance<br/>read-only boundary"]
    P -- "mechanism migrates" --> H
    H -- "kit travels" --> L
    C -. "requirements, never expressions" .-> H
```

- **Decides:** the sibling table and house rule 6 in
  [AGENTS.md](../../AGENTS.md#sibling-repositories).
- **What travels:** the [export manifest](../../scripts/export/manifest.yaml)
  decides per prefix; the [kit manifest](../../scripts/kit/manifest.yaml)
  gives every tracked file a role — mechanism, inventory or scaffold.

## Five layers in this repository

```mermaid
flowchart TB
    subgraph A["A · Adapter — thin, rebuilt per harness"]
        direction LR
        A1[".claude/"] ~~~ A2[".codex/"] ~~~ A3["tools/claude-code/"]
    end
    subgraph B["B · Doctrine — what holds"]
        direction LR
        B1["AGENTS.md"] ~~~ B2["docs/WORKFLOW.md"] ~~~ B3["prompts/"]
        B3 ~~~ B4["docs/governance/"] ~~~ B5["docs/adr/"]
    end
    subgraph C["C · Change and continuity"]
        direction LR
        C1["plans/changes/…/"] ~~~ C2["docs/journal · dated handovers"]
    end
    subgraph D["D · Verification — one gate list"]
        direction LR
        D1["decisions/gates.yaml"] --> D2["scripts/ci_gates.py"]
        D2 --> D3["make verify · generated CI"]
    end
    subgraph E["E · State and policy"]
        direction LR
        E1["Beads via tools/bd"] ~~~ E2["model-endpoints.yaml"]
        E2 ~~~ E3["provenance.yaml"]
    end
    A ~~~ B ~~~ C ~~~ D ~~~ E
```

| Layer | Lives in | Read first |
| --- | --- | --- |
| A · Adapter | `.claude/`, `.codex/`, `tools/claude-code/` | [session display](../../tools/claude-code/README.md) |
| B · Doctrine | `AGENTS.md`, `docs/WORKFLOW.md`, `prompts/`, `docs/governance/`, `docs/adr/` | [AGENTS.md](../../AGENTS.md), [WORKFLOW.md](../WORKFLOW.md), [rule set](../governance/regelwerk.md) |
| C · Change and continuity | `plans/changes/<name>/`, `docs/journal/handover/` | [plans lifecycle](../../plans/_README.md), [handover template](../../templates/handover.md) |
| D · Verification | `decisions/gates.yaml`, `scripts/ci_gates.py`, `scripts/verify_all.sh` | [the gate file](../../decisions/gates.yaml) |
| E · State and policy | Beads through `tools/bd`, `model-endpoints.yaml`, `provenance.yaml` | [endpoints](../../model-endpoints.yaml), [provenance](../../provenance.yaml) |

Beads is the only tracker; it travels through `refs/dolt/data` on origin, and
any JSONL file is a render of it, never its source. The adapter layer holds
convenience, not authority: removing it leaves doctrine, gates and tracker
intact.

## Seven phases, gates between

```mermaid
flowchart LR
    X["1 Explore"] --> I["1a Interview"] --> S["2 Spec"]
    S --> SR["2a Spec-Review"] --> PL["3 Plan"]
    PL --> IM["4 Implement"] --> V["5 Verify"]
    V --> R["6 Review"] --> CM["7 Commit"]
    X -. "skip, with reason" .-> S
    S -.-> PL
    classDef optional stroke-dasharray: 5 5
    class I,SR optional
```

Every phase leaves a file, never a chat transcript; the artifact of one phase
is the input of the next. Session end adds a dated handover under
`docs/journal/handover/`. Questions follow one protocol: `[DECISION]` goes to
the human, `[GAP]` is explored rather than asked, `[DETAIL]` is decided by the
agent with its reason in the artifact.

- **Decides:** artifacts and gates per phase in
  [AGENTS.md](../../AGENTS.md#the-workflow-in-one-screen); model routing per
  phase and stage in [WORKFLOW.md](../WORKFLOW.md).

## One gate list

```mermaid
flowchart LR
    G["decisions/gates.yaml<br/>the one list"]
    R["scripts/ci_gates.py<br/>reads, checks, generates"]
    G --> R
    R --> L["make verify<br/>scripts/verify_all.sh"]
    R --> CI[".github/workflows/ci.yml<br/>generated"]
    CI -. "ci-drift holds it equal" .-> G
```

The gate file is the only list of machine gates. The local runner and the CI
workflow derive from it; a hand edit of the workflow turns the `ci-drift` gate
red. This page deliberately does not copy the gates — `make gates` prints the
current list.

## Target: Omnigent-first

```mermaid
flowchart LR
    HU["Human<br/>intent, exceptions"]
    CO["Omnigent coordinator<br/>sole tracker writer"]
    HU --> CO
    CO --> W1["Worker 1<br/>own worktree"]
    CO --> W2["Worker 2<br/>own worktree"]
    W1 --> CB["Candidate branch"]
    W2 --> CB
    CB --> VE{"Verifier"}
    VE -- "green" --> RV{"Independent review"}
    RV -- "clean" --> HM["Human merges to main"]
    CO --> BD[("Beads<br/>accepted outcomes")]
```

Proposed, not activated. Two bounded workers in isolated worktrees, one
coordinator that alone writes the tracker, the same verifier as today, and a
human who merges.

- **Decides:** the [target](2026-09-17-omnigent-first-target.md), with
  [ADR 0001](../adr/0001-early-parallelism.md),
  [ADR 0002](../adr/0002-exclusive-coordinator-writer.md) and
  [ADR 0003](../adr/0003-public-scan-naming-boundary.md); sequencing in the
  [implementation plan](2026-09-17-implementation-plan.md).

## Reading this in Obsidian

The page, the canvas and the register use core features only; no community
plugin is needed, and none may become a second tracker or gate list. The
[planning research](../research/2026-09-18-human-planning-and-harness-gaps.md)
sets the ground rules this section follows.

- **Vault root.** Open a planning checkout of this repository as the vault —
  not a checkout where a worker or another session writes. The canvas
  addresses files from the repository root.
- **Links.** Under *Files and links*, turn `Use [[Wikilinks]]` off and set
  *New link format* to *Relative path to file*. The link check
  (`scripts/check_docs.py`) reads Markdown links, not wikilinks.
- **Excluded files.** Hide `.beads/`, `.claude/`, `.codex/`, `.agents/`,
  `tools/`, `tests/` and the tool caches. This shapes navigation and search;
  it is not access control.
- **Keep `.obsidian/` out of Git.** Add it to `.git/info/exclude` or a global
  ignore file. Workspace state, plugin binaries and personal settings do not
  travel.
- **Entry point.** Bookmark this page; open the canvas for the spatial view
  and the register for the document list.
- **Register edits are file edits.** A cell edited in the register rewrites
  that document's frontmatter and goes through review like any other change.
