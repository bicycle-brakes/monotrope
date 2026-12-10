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

## Flash spec round — settled by the orchestrator (2026-12-10)

Twenty-five rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into seven groups. Each settlement stays inside Q-1 and the bead's text; the Opus round reviews the result. Nothing here was measured on an installed Pi 1.8.0 — the build measures first (FS-4).

- **FS-1 · the two mimo guards (F2-1, F3-1, F4-2):** Q-1 is the maintainer's word to remove `mimo-v2.5` and `mimo-v2.5-pro`; it replaces kimi-admission Q-3 and, for these two ids only, the keep-rule of model-catalog-catch-up that `tests/test_model_endpoints.py` guards (`test_inconclusive_results_do_not_authorize_removal`, `test_marked_models_remain_declared`). Those two tests may be edited: the two ids leave their kept lists, and the rule itself stays — a 410 result alone still authorizes no removal, and the test keeps proving that on what remains or on a planted declaration. If no id remains to carry a guard, the guard runs on a planted declaration and is not deleted. The spec names `tests/test_model_endpoints.py` as part of the change.
- **FS-2 · the paid/free collision contract (F1-3, F3-2, F4-3, F5-1):** the offline preparation contract in `tests/test_pi_contract.py` (`offline_world`, `run_offline_contract`, the planted-fault cases) stays and keeps proving that a `-free` id the declaration admits as paid is skipped as paid. It no longer rests on `beam-free` in the real declaration: the collision id is planted — a `-free` id the installed 1.8.0 bundle really ships, read at build time and written as a literal, admitted as paid in the copy of the declaration the contract already works on. If the installed bundle ships no `-free` id at all, the build stops and reports (FS-4). Deleting the contract or its fault cases is not allowed.
- **FS-3 · what the shipped-catalog contract asserts (F1-1, F2-2, F3-3, F4-1, F4-4, F5-3):** the source of "shipped" is the data file bundled in the installed package, as today; the pi.dev measurement in the bead is the reason for the move, not the test's oracle. Both wire ledgers are checked against the installed bundle (`openai-completions` and `anthropic-messages`), three named literal ids each, with API and base address, as today. An asserted id is replaced only when the installed 1.8.0 bundle no longer carries it; `step-5-preview` therefore leaves only if the bundle lacks it. On the completions ledger at least one asserted id is one that the 1.8.0 bundle carries and the 1.5.0 lock's bundle did not, where the bundle has such an id; if it has none, the pull request says so. Fewer than three ids per ledger is a weakening.
- **FS-4 · what happens when a contract fails on 1.8.0 (F1-2, F1-5, F2-3, F3-4, F5-2):** authorized updates are exactly: the version literals; the roster, API and base address of any shipped-catalog assertion, re-read from the installed bundle (the Go completions base, the Go messages base and the Zen base are such facts of the bundle, not routes of this repository); and FS-1, FS-2 and FS-7. Every such re-point is listed in the pull request. A contract on runtime behaviour — exit codes, the truncated-finish refusal, isolation flags, the working-directory override — is not re-pinned by this change. If one fails on 1.8.0, or 1.8.0 needs another Node major, the build stops: no part ships, the pin stays 1.5.0, the model list stays as it is, and the evidence (the failing contract, its output, the versions) goes back to the orchestrator and the maintainer. The four strikes never ship without the pin.
- **FS-5 · the free-model criterion (F1-4, F2-4, F3-5, F4-5, F5-4):** both free rules are meant — `free_stage` of the endpoint and `research_swarm.online_free`. The criterion gets an offline witness: a test hands each rule's selection a catalog list that carries `muse-ember-1.1-free` and `subq-savant-1.4-free` and asserts both are admitted, and that neither id stands in either exclusion list. No live call and no special run; whether the live Go catalog lists the two ids stays unmeasured and is named so in the pull request.
- **FS-6 · the retained terms records (F3-6):** "unchanged" means the four dated records under `modelle_terms` stay byte for byte, including any citation of kimi-admission Q-3: they are dated history. The comments that say "kept" stood on the model-list lines, which go; in their place one comment names the date, this change and Q-1, as the `longcat-2.0` line does.
- **FS-7 · text that names 1.5.0 (F4-6):** names, docstrings and comments in `tests/test_pi_contract.py` that present 1.5.0 as the current pin move to 1.8.0 with the literals (the test name `test_real_catalog_move_uses_locked_pi_1_5_0` included). A sentence that records what an earlier version did, with its version, stays as dated history.

Still not measured, as D-5 above says: whether Pi 1.8.0 passes the contract suite and whether it needs another Node major.
