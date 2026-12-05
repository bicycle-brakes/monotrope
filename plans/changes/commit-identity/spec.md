---
title: "Spec — commit-identity"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, provenance]
class: bounded
adr_files: []
---

# Spec — commit-identity

Enforce the identity and assistant-attribution rule on new commits to decision paths (bead `coding-harness-5ane.21`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `a32d815e` the commit identity rule is review-only; its ramp becomes due when the reserved test appears or on 2026-12-31. The blocking ramp gate requires the raise and valve closure together (`research.md`, “What exists today”). The runner uses `stage2-runner <stage2-runner@invalid>` and its checkpoint currently supplies no assistant trailer (`scripts/stage2.py`, read 2026-12-04).

## Terms

**In scope:** non-merge commits reachable from HEAD but not from the fixed anchor, which touch a path under a prefix whose only allowed class in the current `provenance.yaml` is `human-decided`. The proposed anchor is the newest `origin/main` commit at implementation time, recorded with its date; it is excluded from the window. A branch whose history does not contain the anchor is not checked until `main` is merged into it (decisions.md#Q-5). The anchor stands in `decisions/adoption.yaml` under `commit_identity_anchor`; only the maintainer sets or moves it (decisions.md#Q-6). A moved file counts at its old and its new path.

## Acceptance criteria

1. When the reserved test reads the full repository history after the recorded anchor, it passes on that history for the in-scope commits.
   *Refuted by:* the test fails on the actual in-scope history at the implementation commit.
2. When an in-scope commit has an identity outside the roster identities read from `provenance.yaml` and the explicitly permitted runner identity, the check rejects it.
   *Refuted by:* a planted in-scope commit with an unrelated identity passes.
3. When an in-scope commit has the identity `stage2-runner <stage2-runner@invalid>` and no `Co-Authored-By` or `Assisted-by` assistant trailer, the check rejects it.
   *Refuted by:* a planted runner commit with neither trailer passes.
4. When an in-scope hand-made commit has a roster identity and no assistant trailer, the check accepts it.
   *Refuted by:* such a commit fails solely because it lacks an assistant trailer.
5. When an in-scope runner commit has an assistant trailer with either accepted key, the identity and attribution check accepts it.
   *Refuted by:* a runner commit with an accepted assistant trailer is rejected for its identity or attribution.
6. When a commit is reachable from the anchor, outside the decision paths, or a merge commit, the check does not reject it for identity or attribution.
   *Refuted by:* a planted violation in any of these excluded cases fails the check.
7. When the repository is shallow, the test skips with a named reason.
   *Refuted by:* a shallow checkout silently passes or fails as though its history were complete.
8. When no anchor is configured, or the configured anchor is not an ancestor of HEAD, the history check skips with a named reason; so does an empty set of in-scope commits.
   *Refuted by:* a kit probe or receiving repository without that anchor fails or passes silently.
9. When history cannot be read, the check fails with a diagnostic.
   *Refuted by:* a history-reading error is treated as a pass or skip.
10. When the enforcer is installed, the rule set names its enforced scope at blocking level 4 and retains the remaining rule at its existing level.
    *Refuted by:* the rule claims the unchecked scope is blocked, names another level for the checked scope, or names no existing enforcer.
11. When the rule is split, the commit-identity ramp stays registered for the unchecked remainder at level 2, with its dated deadline.
    *Refuted by:* the remainder has no dated valve, or the checked part still points at the ramp.
12. When planted-fault evidence is run, the commits are created in a temporary Git repository and read through the same history and trailer path as the live test.
    *Refuted by:* the evidence only tests invented records or bypasses the live reader.

13. When the runner writes an attempt checkpoint, it includes one `Assisted-by: <program> <model>` trailer for each model whose edits the checkpoint contains.
    *Refuted by:* a checkpoint omits or misidentifies that trailer.
14. When this repository runs its CI checks, a separate check, kept in a test file that does not travel with the kit, requires its configured anchor to exist.
    *Refuted by:* CI passes when that anchor cannot be resolved.
15. When a receiving repository configures the check, it sets its own anchor in one place, its `decisions/adoption.yaml`.
    *Refuted by:* its anchor requires editing multiple independent definitions.

## Non-goals

- Enforcing the separate ownership-file rule or closing its ramp.
- Creating a separate agent account or rewriting existing commit history.
- Recreating the absent named ramp test: the existing blocking `ramp-valves` gate holds the raise.
- Inferring assistance on a roster-authored commit solely from the absence of a trailer.

## Protected areas

The sibling ownership ramp and its reserved test remain untouched because they cover another rule; generated CI configuration is unchanged.

## Definition of Done

- `make verify` green, after the open decision and review findings are resolved.
- The rule set and ramp move with the enforcer in the same decision pull request.
- The protected areas and non-goals are checked against the pull request file list.
- The pull request closes `coding-harness-5ane.21` and its last commit carries `Closes-Bead: coding-harness-5ane.21`.
- Special runs: none.

## Open decisions

[DETAIL] The fixed anchor excludes its own commit; this preserves a stable, non-sliding boundary. A missing anchor skips with a reason, including in the kit probe; this repository’s CI separately checks that its anchor exists. A history-reading error fails. Faults use real temporary Git repositories, and the existing ramp gate holds closure; these choices are reversible within this change.

[DECISION] Which identity fields and observable assistance evidence determine rejection?

Topic: Welche Angaben eines Commits zur Ablehnung führen.
Intention: Die zugesagte blockierende Prüfung muss gültige Arbeit erkennen und darf fehlende Angaben nicht erfinden.
Today: Die Antwort vom 2. Dezember nennt erlaubte Identitäten und Kennzeichnungen, aber nicht, ob Autor und Committer beide geprüft werden, oder welche sichtbaren Hinweise außer der Runner-Identität Assistenz nachweisen.
Repository change: Der Test lehnt die gewählten Verstöße auf Entscheidungspfaden ab; bei Runner-Commits ist eine Assistenzkennzeichnung bereits festgelegt.
Architecture change: Die bestehende Prüfkette bleibt erhalten; die gewählte Regel bestimmt, welche Commit-Metadaten sie blockierend bewertet.

Goal in one sentence: Festlegen, welche sichtbaren Commit-Angaben die Prüfung zuverlässig auswertet.
Options:
- Autor und Committer prüfen; Assistenzpflicht automatisch nur bei der Runner-Identität erkennen: Beide Identitäten müssen erlaubt sein und Runner-Commits eine Kennzeichnung tragen. Nachteil: Andere nicht gekennzeichnete Assistenzbeiträge bleiben unerkannt; abweichende technische Committer können blockiert werden.
- Nur den Autor prüfen; Assistenzpflicht automatisch nur bei der Runner-Identität erkennen: Die Committer-Identität bleibt ungeprüft. Nachteil: Eine falsche Committer-Identität und andere nicht gekennzeichnete Assistenzbeiträge bleiben unerkannt.
Recommendation: Autor und Committer prüfen — weil beide Angaben eine Identität behaupten und die vorhandene Antwort keine Erkennung unsichtbarer Assistenz ermöglicht.
If you say "ok": Beide Identitäten werden anhand der erlaubten Angaben geprüft; eine Kennzeichnung wird automatisch bei der Runner-Identität verlangt, handgemachte Commits mit erlaubter Identität benötigen keine.
What is lost: Die zweite Option würde abweichende technische Committer zulassen.
Downside you accept: Bei Option 1 können abweichende technische Committer blockiert werden und andere nicht gekennzeichnete Assistenzbeiträge bleiben unerkannt; bei Option 2 bleiben zusätzlich falsche Committer-Identitäten unerkannt.

Welche Option und welchen genannten Nachteil akzeptierst du?


Additional review ambiguities remain open: S-14 asks how roster names and email addresses match; S-15 asks whether a trailer value must identify an assistant; S-16 asks when a mixed runner/person author and committer requires a trailer; S-19 asks whether an older branch outside the anchor’s ancestry is included. The orchestrator’s proposed resolutions in `decisions.md` are not maintainer answers. These questions must be answered before the criteria can be final.
