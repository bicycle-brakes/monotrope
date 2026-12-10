---
title: "Decisions — pi-pin-1-8-0"
class: bounded
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-r2cn
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — pi-pin-1-8-0

## Q-1 · The four declared models the Pi 1.8.0 catalog no longer lists are struck

asked: 2026-12-10
answer: "A — alle vier streichen (mimo-v2.5 und mimo-v2.5-pro sind laut model-endpoints.yaml ohnehin seit 2026-10-30 410 deprecated, beam-free seit 2026-10-30 aus dem Katalog; löst kimi-admission Q-3 für diese Einträge ab), datierte modelle_terms-Nachweise behalten und Vertragstest auf Modelle aus Pi 1.8.0 umstellen."
answered_by: maintainer
status: answered
context: |
  Topic: what happens to the four ids declared under `opencode-go` in `model-endpoints.yaml` that the catalog of Pi 1.8.0 no longer lists: `beam-free`, `mimo-v2.5`, `mimo-v2.5-pro`, `step-5-preview`.
  Intention: move the pinned Pi from 1.5.0 to 1.8.0 (bead coding-harness-r2cn) so the free swarm reaches the models the newer catalog lists, without carrying declarations that name ids no catalog has.
  Today (read on this branch at c978589d5, 2026-12-10): `modelle` lists all four. `mimo-v2.5` and `mimo-v2.5-pro` carry the comment "not reachable since 2026-10-30 (prepare-loop: 410, deprecated); kept, marked, on the maintainer's word (plans/changes/kimi-admission Q-3)". `beam-free` has a terms record marked skipped, "not in the live Go catalog (2026-10-30)", as the exploration read it. `step-5-preview` is declared without such a mark. `tests/test_pi_contract.py` asserts that the shipped Go catalog contains `step-5-preview`, among others. The catalog measurement (33 models under 1.5.0, 34 under 1.8.0, the four listed only under the pin) is the bead's, of 2026-12-09 14:08 UTC; it was not repeated for this record. Offered: A, strike the four, keep their dated terms records as evidence and point the contract test at models 1.8.0 ships (the orchestrator's recommendation); B, let the lane wait until both model-registry changes are merged.
  Repository change: the four ids leave `modelle` of `opencode-go`; their dated `modelle_terms` records stay as evidence. For `mimo-v2.5` and `mimo-v2.5-pro` this answer replaces kimi-admission Q-3, under which they were kept. The contract test names models the installed Pi 1.8.0 really ships, read from the installed package, not from this record.
  Architecture change: none. A version move of a pinned tool and the declarations that follow from its catalog.

In the context of moving the pinned Pi to 1.8.0, facing four declared ids that its catalog no longer lists, we decided to strike all four from the model list and keep their dated terms records, to have the declarations name only ids a catalog has, accepting that the earlier word to keep the two unreachable mimo entries (kimi-admission Q-3) is replaced for them. — 2026-12-10

## Standing from the bead (maintainer, 2026-12-09)

Not asked again; the bead's text carries it. Muse Ember 1.1 Free belongs in the free swarm. The Zen page's line ("Not used for model training. Data is retained for 30 days.", https://opencode.ai/docs/zen, read 2026-12-09) is accepted as the source of its terms although the Go page does not list the model yet. The free stage admits `-free` ids as a class, so no entry is needed, and the id must not go onto the exclusion list for "terms unknown". `subq-savant-1.4-free` arrives with the same move.

## Details settled by the orchestrator (2026-12-10)

- **D-1:** the class is bounded: one pin, its lock, the contract test's version literals and catalog expectations, and the declarations that follow.
- **D-2:** the move follows `tools/pi/README.md`, "Moving the pin": change `tools/pi/package.json`, regenerate the lock with `npm install --package-lock-only --ignore-scripts`, run `bash tools/pi/install.sh`, then the contract suite. A contract that fails is investigated or reported, never weakened (ADR 0019); replacing a catalog expectation is allowed only where this record or the installed catalog says the id is gone.
- **D-3:** exclusions that name ids the new catalog no longer has (`hy4-flash-free`, `longcat-2.5-free`) stay: an exclusion of an absent id is inert, and whether the live refresh still returns it was not measured.
- **D-4:** `model-endpoints.yaml` is also changed by the unmerged changes `model-registry-admission` and `model-registry-routes`. This change touches only the `opencode-go` model list and what Q-1 names; a conflict at merge time is resolved by merging `main`, not by restating their work here.
- **D-5:** not measured before the plan: whether Pi 1.8.0 passes the contract suite, whether it needs another Node major (`tools/pi/.node-version` and the lock's `engines` were not read), and whether any model answers. The plan names these as its first steps.
