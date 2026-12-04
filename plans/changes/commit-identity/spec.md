---
title: "Spec — commit-identity"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-04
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

**In scope:** non-merge commits reachable from HEAD but not from the fixed anchor, which touch a path under a prefix whose only allowed class in the current `provenance.yaml` is `human-decided`. The anchor is the newest `origin/main` commit at implementation time, recorded with its date; it is excluded from the window.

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
6. When a commit is before or at the anchor, outside the decision paths, or a merge commit, the check does not reject it for identity or attribution.
   *Refuted by:* a planted violation in any of these excluded cases fails the check.
7. When the repository is shallow, the test skips with a named reason.
   *Refuted by:* a shallow checkout silently passes or fails as though its history were complete.
8. When the anchor is absent in the kit probe, the test skips with a named reason.
   *Refuted by:* the kit probe fails or silently passes without reporting the missing anchor.
9. When complete history outside the kit probe cannot resolve the anchor or cannot be read, the test fails with a diagnostic.
   *Refuted by:* a missing anchor or history-reading error in a full ordinary checkout is treated as a pass or skip.
10. When the enforcer is installed, the rule set names it at blocking level 4.
    *Refuted by:* the rule names another level or no existing enforcer.
11. When the rule is raised, the commit-identity ramp is removed from the registered valves.
    *Refuted by:* the raised rule or valve list still holds that ramp.
12. When planted-fault evidence is run, the commits are created in a temporary Git repository and read through the same history and trailer path as the live test.
    *Refuted by:* the evidence only tests invented records or bypasses the live reader.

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

[DETAIL] The fixed anchor excludes its own commit; this preserves a stable, non-sliding boundary. The kit probe skips when it lacks the anchor; other complete checkouts fail when the anchor or history cannot be read, so an unreadable history cannot masquerade as a pass. Faults use real temporary Git repositories, and the existing ramp gate holds closure; these choices are reversible within this change.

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
