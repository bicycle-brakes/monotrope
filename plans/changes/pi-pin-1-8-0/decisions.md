---
title: "Decisions — pi-pin-1-8-0"
class: bounded
status: draft
implementation_status: partial
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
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

## Q-2 · Ambiguity O-1 — at least three literal ids per wire API

asked: 2026-12-10
answer: "O-1: Mindestens drei literale IDs je Wire-API. Bleiben alle drei alten im 1.8.0-Bundle, kommt mindestens eine neue 1.8.0-Completions-ID als vierte dazu (nichts wird getauscht); fehlt eine alte (z. B. step-5-preview), rückt die neue stattdessen nach (weiter mindestens drei)."
answered_by: maintainer
status: answered
context: |
  Topic: how many model ids the shipped-catalog contract asserts, and what happens when all three old ids are still in the 1.8.0 bundle.
  Intention: the contract proves the version move without swapping out an id the bundle still ships.
  Today: `tests/test_pi_contract.py` asserts three named ids on `openai-completions` and three on `anthropic-messages`. Spec-review row O-1 (Opus, round 1): "three named literal ids" read as exactly three collides with "an id changes only if absent from the bundle" once a new id must also be asserted. Offered: at least three, a new id as a fourth (the orchestrator's recommendation); exactly three.
  Repository change: three is a minimum per wire API. If all three old ids are in the 1.8.0 bundle, at least one completions id new in 1.8.0 is added as a fourth and nothing is swapped; if an old id is missing, the new id takes its place, still at least three.
  Architecture change: none.

In the context of the shipped-catalog contract after the move, facing two rules that cannot both hold under "exactly three", we decided that three literal ids per wire API is a minimum and a new 1.8.0 id is added or moves up, to keep every still-shipped id asserted, accepting a contract that may assert four. — 2026-12-10

## Q-3 · Ambiguity O-2 — only a moved bundle path may be adjusted, in the tests' read paths

asked: 2026-12-10
answer: "O-2: Ein verschobener Paket-Dateipfad für die gebündelten Katalogdaten darf nur in den Test-Lesepfaden (tests/test_pi_contract.py, tests/test_stage2_go_access.py:1206) und nur bei unverändertem JSON-Schema angepasst werden. Alles andere (Schema-Wechsel, doppelte Wire-API, geänderter --list-models-Header oder betroffener Produktionscode) stoppt den Bau nach Kriterium 12."
answered_by: maintainer
status: answered
context: |
  Topic: what happens when a Pi contract fails on 1.8.0 that is neither a runtime contract nor a roster, API or base fact.
  Intention: a harmless move of the bundled data file does not stop the pin, and nothing else slips through as an "update".
  Today: `provider_data` in `tests/test_pi_contract.py` reads `pi-ai/dist/providers/data/<provider>.json`, a layout recorded for Pi 1.2.0; `tests/test_stage2_go_access.py` (about line 1206) reads the bundle too. Spec-review row O-2 names three inputs: a moved path, one Go id filed under two wire APIs, a changed `--list-models` header. Offered: adjust only a moved path, stop on everything else (the orchestrator's recommendation); treat all as provider contracts that may be adjusted or reported.
  Repository change: a moved package path for the bundled catalog data may be adjusted only in the tests' read paths (`tests/test_pi_contract.py`, `tests/test_stage2_go_access.py`) and only when the JSON schema is unchanged. A schema change, a doubled wire API, a changed `--list-models` header or any affected production code stops the build under criterion 12.
  Architecture change: none.

In the context of contracts that fail for a reason the spec did not name, facing a choice between adjusting them and stopping, we decided that only a moved bundle path with an unchanged schema is adjusted, and only in the tests' read paths, to keep the stop rule sharp, accepting that a small upstream change can halt the move. — 2026-12-10

## Q-4 · Ambiguity O-3 — a stop ships nothing

asked: 2026-12-10
answer: "O-3: Bei einem Stopp nach Kriterium 12 wird nichts ausgeliefert (auch nicht AC5 oder AC10), kein Pull Request schließt coding-harness-r2cn, nur die Belege werden berichtet (wie decisions.md FS-4)."
answered_by: maintainer
status: answered
context: |
  Topic: whether the parts that work on Pi 1.5.0 may ship when the stop of criterion 12 applies.
  Intention: the bead is not closed by a pull request in which the pin never moved.
  Today: the spec's criterion 12 withholds the pin and the four removals; the re-based collision contract (criterion 5) and the offline witness for the two free ids (criterion 10) would also work on 1.5.0. Spec-review row O-3. Offered: nothing ships (the orchestrator's recommendation, FS-4); the working parts ship.
  Repository change: on a stop under criterion 12 nothing ships, criteria 5 and 10 included; no pull request closes `coding-harness-r2cn`; only the evidence is reported.
  Architecture change: none.

In the context of a stopped pin move, facing a partial pull request that would close the bead, we decided that a stop ships nothing and only reports the evidence, to keep the bead's closure tied to the moved pin, accepting that finished test work waits. — 2026-12-10

## Q-5 · Ambiguity O-5 — the comments above the two mimo terms records are not part of the evidence

asked: 2026-12-10
answer: "O-5: Die beiden Kommentarzeilen über den mimo-Terms-Einträgen (model-endpoints.yaml:299, 309) gehören nicht zum byte-gleichen Nachweis. Die YAML-Einträge selbst (:300–308, :310–318) bleiben byte-gleich; die Kommentare darüber behalten den historischen 2026-10-30-Vermerk und nennen Q-1 (2026-12-10) statt kept, marked (kimi-admission Q-3)."
answered_by: maintainer
status: answered
context: |
  Topic: whether the comment line above each of the two mimo terms records belongs to the record that must stay byte for byte.
  Intention: the dated evidence stays untouched, and no comment goes on calling a struck id "kept".
  Today: in `model-endpoints.yaml` each of the two records is preceded by "# Not reachable since 2026-10-30: prepare-loop got 410, deprecated; kept, marked (kimi-admission Q-3)." (line numbers as on origin/main e86b714f2, per the review row). Spec-review row O-5. Offered: the comment is outside the record and names Q-1 from now on (the orchestrator's recommendation); the comment is part of the citation and stays.
  Repository change: the YAML entries themselves stay byte for byte. The two comment lines keep the historical 2026-10-30 note and name Q-1 (2026-12-10) in place of "kept, marked (kimi-admission Q-3)". This replaces FS-6's sentence on citations for these two comment lines.
  Architecture change: none.

In the context of retained terms evidence for struck ids, facing a comment that now says the wrong thing, we decided that the entries stay byte for byte and the comments above them name Q-1, to keep the history and drop the false "kept", accepting an edit next to the evidence. — 2026-12-10

## Q-6 · `glm-5.2` is struck as the fifth id

asked: 2026-12-10
answer: "a"
answered_by: maintainer
status: answered
context: |
  Topic: whether `glm-5.2`, which Q-1 left in the Go `modelle` list, is struck as well.
  Intention: every model the Go list declares is one the pinned Pi ships, so the existing provider contract holds unweakened after the pin move.
  Today: with the pin at 1.8.0 (551a3c99e) and the rejected implementation attempt kept (fc379deb1), `tests/test_pi_contract.py::test_real_opencode_provider_contracts` fails with "glm-5.2: no exact shipped catalog definition on any wire API": the test requires every rung of the ladder in the shipped catalog, and the Pi 1.8.0 bundle holds no entry with id `glm-5.2` (counted in the installed `opencode-go.json`, 2026-12-10). The id is declared in `model-endpoints.yaml` as "not reachable since 2026-10-30 (prepare-loop: 403, access disabled); kept, marked, on the maintainer's word (plans/changes/kimi-admission Q-3)". The watch session reports that the catalog of the Go console does not carry the id either (its reading of 2026-12-10, in the research record of change go-terms-renewal; not opened by the orchestrator). The other tests of the four files of the plan pass: 205 passed, 1 failed. Offered: A — strike it like the four of Q-1 and keep its dated terms record (the orchestrator's recommendation); B — keep it and open the contract test for marked ids the bundle does not ship, which weakens an existing contract. The maintainer answered "a".
  Repository change: `glm-5.2` leaves the Go `modelle` list; its `modelle_terms` record stays byte for byte as dated evidence, and the comment that names the struck ids names five ids and both questions (Q-1, Q-6), dated 2026-12-10. The marked-model guard in `tests/test_model_endpoints.py` no longer has `glm-5.2` to check: spec criterion 14 goes, and the removal witnesses of criteria 6 and 7 cover five ids. This replaces kimi-admission Q-3 for `glm-5.2` and Q-1's "four" wherever the count is meant.
  Architecture change: none.

In the context of the pin move to Pi 1.8.0, facing a declared id the pinned bundle no longer ships and a provider contract that is red because of it, we decided to strike `glm-5.2` like the four ids of Q-1, to keep the contract unweakened, accepting that a spec criterion changes after implementation began and the pull request therefore waits for the maintainer's own enqueue. — 2026-12-10

## Q-7 · The pin target moves from 1.8.0 to 1.9.0

asked: 2026-12-10
answer: "gehe direkt auf 1.9, sende das"
answered_by: maintainer
status: answered
context: |
  Topic: whether this change pins Pi 1.8.0 as specified, or moves straight to 1.9.0 with 1.9.0 not left as a later step.
  Intention: `muse-ember-1.1-free` on `opencode-go` reaches the free stage of the review loop first, then the research swarm, then implementation (the maintainer's order, relayed by the watch session, 2026-12-10). The maintainer says Pi must be 1.9 for that, and that he tested that Pi 1.9.0 lists the model and that it answers (relayed, not measured by the orchestrator).
  Today: the lane implemented 1.8.0 (package.json, lock, Q-1 and Q-6 strikes, tests), and the review loop had not run. npm lists `@earendil-works/pi-coding-agent` 1.8.0 and 1.9.0, latest 1.9.0 (measured by the watch session, 2026-12-10). The free stage admits `-free` ids on `opencode-go` by suffix; `muse-ember-1.1-free` stands in neither exclusion list (read by the watch session on origin/main a29be7ad5). The question was relayed by the watch session; the answer is the maintainer's, relayed by the watch session, 2026-12-10.
  Repository change: every place in `spec.md` and `plan.md` that names 1.8.0 as the target now names 1.9.0, including the version-named test file and test names. The folder and the change keep the name `pi-pin-1-8-0`. Q-1 and Q-6 hold as long as the 1.9.0 bundle also lacks the struck ids. An id the 1.9.0 bundle drops beyond them, or a failing runtime contract, stops the build and goes to the maintainer (FS-4). No hand edit of `model-endpoints.yaml`. The decisions above keep their dated 1.8.0 wording as history.
  Architecture change: none.

In the context of a pin move under way to Pi 1.8.0, facing the maintainer's need for `muse-ember-1.1-free`, which only Pi 1.9 ships, we decided to retarget this change to Pi 1.9.0 instead of shipping 1.8.0 first, to reach the model in one step, accepting that the implementation is redone on 1.9.0 and the change's name keeps its old version. — 2026-12-10

## Q-8 · Fourth spec-review round

asked: 2026-12-10
answer: "authorized — a fourth spec-review round for pi-pin, limited to the switch to 1.9.0 (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
context: |
  Topic: whether a fourth spec-review round may run for this change after its spec moved from Pi 1.8.0 to Pi 1.9.0 (Q-7).
  Intention: the retargeted spec is reviewed before implement runs again, without re-slicing the change.
  Today: three spec-review rounds have run on the 1.8.0 spec. The retarget (commit 22b079fd7) changed the spec body beyond [DETAIL] answers, so implement refuses: "the newest qualifying spec review ... is stale ... The maintainer authorizes round 4 in decisions.md ... or the change is re-sliced" (job 20261210T180151Z-7ef9e7). The orchestrator asked through the watch session at 18:05Z and recommended yes; the maintainer chose "Ja, vierte Runde (Empfohlen)" in the watch session's dialog at about 22:05Z.
  Repository change: one more spec-review round on this change; its scope is the switch from 1.8.0 to 1.9.0 (spec, plan step 0, Q-7).
  Architecture change: none.

In the context of a spec retargeted from Pi 1.8.0 to 1.9.0 after three review rounds, facing a runner that refuses implement on a stale review, we decided to authorize one fourth spec-review round limited to the switch, to achieve a reviewed spec without re-slicing, accepting one more review call. — 2026-12-10

## Q-9 · How the five struck Go ids stay after the one central list

asked: 2026-12-10
answer: "Als übersprungen markieren (Empfohlen) — the five records (beam-free, mimo-v2.5, mimo-v2.5-pro, step-5-preview, glm-5.2) stay and are marked uebersprungen since 2026-12-10 with a reason; they are never selected and the evidence stays, as in PR #545 for gemini-4-argon; the fourth spec-review round covers this adjustment (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
context: |
  Topic: how Q-1 and Q-6 (five Go ids leave the declaration, their dated records stay) are written once main has the one central list.
  Intention: the five ids are never selected and their dated terms records stay as evidence (FS-6).
  Today: model-registry-admission (#537, merged 2026-12-10) removed the opencode-go `modelle` list; every `modelle_terms` record must carry `purposes` and so is a member. Merging main into this lane conflicted in model-endpoints.yaml and tests/test_model_endpoints.py; the merge was aborted. The orchestrator asked through the watch session at 22:12Z with options (a) mark uebersprungen, (b) delete the records, (c) an `ausgeschlossen` entry; the maintainer chose (a).
  Repository change: the five records gain `uebersprungen: "2026-12-10"` and a `grund` citing Q-1/Q-6; the spec's criteria read "never selected" instead of "not declared"; the tests check the marks.
  Architecture change: none.

In the context of a registry without a separate member list, facing five Go ids the maintainer struck while keeping their dated records, we decided to mark them uebersprungen with the Q-1/Q-6 reason, to achieve never-selected ids whose evidence stays, accepting that they remain formal members. — 2026-12-10

## Q-10 · The comments above the three kept records stay as on main

asked: 2026-12-11
answer: "Wie auf main (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: the comment lines above the three kept terms records, where spec criterion 14 and the literal wording of Q-5 disagree (night run 2026-12-10-a, morning list item 7).
  Intention: one rule for those comments, so the lane does not edit next to dated evidence on two contradicting grounds.
  Today: the lane runs with criterion 14; the question was relayed by the watch session and answered in its dialog on 2026-12-11 (relayed, not seen in the orchestrator's window).
  Repository change: none. Criterion 14 holds and the comments stay as they stand on main. For this point the answer replaces the literal wording of Q-5 (the watch session's reading of the maintainer's choice).
  Architecture change: none.

In the context of comments above kept terms records, facing a spec criterion and an earlier answer that disagree, we decided to keep the comments as on main under criterion 14, to leave the evidence and its surroundings untouched, accepting that Q-5's literal wording no longer applies to this point. — 2026-12-11

## Q-11 · Restart the review loop after phase 6 disagreed

asked: 2026-12-11
answer: '"jetzt starten" (to "Pi-Pin: Schleife jetzt neu starten (meine Empfehlung), oder dem nächsten Lauf überlassen?")'
answered_by: maintainer
status: answered
context: |
  Topic: phase 6 (job d9fe23, 2026-12-11, make verify green, no new finding) disagrees with the released rows L1-1 and L2-3 (the glm-5.2 strike reason) and L4-2, L5-1, L5-2 (the free-rule witness rebuilds the policy instead of using the production constructor). The loop had stopped as clean after round 5, because the night session had rejected L4-2, L5-1 and L5-2 as duplicates of L2-1 although L2-1's repair had not removed the defect.
  Intention: a disagree mark keeps the pull request out of the queue and is never rewritten (docs/WORKFLOW.md, phase-6 marks); only a fresh loop with a new release settles it.
  Today: relayed verbatim by the watch session; the maintainer quoted its question and answered "jetzt starten".
  Repository change: one `Loop restarted:` line in findings.md (ADR 0021, restart amendment); the fresh run's lenses run in night run 2026-12-10-a as far as they get before 2026-12-11 14:00 UTC.
  Architecture change: none.

In the context of a phase-6 verdict that disagrees with five released loop rows of a loop that stopped as clean, facing the rule that disagree marks are never rewritten, we decided to restart the review loop now (maintainer, relayed by the watch session), to settle the rows by a fresh run, accepting that the lane does not reach the queue in this night run. — 2026-12-11

## Spec review round 1 — the two other rows (maintainer and orchestrator, 2026-12-10)

The maintainer agreed to taking both ("Einverstanden mit allen vier Empfehlungen sowie der Übernahme von O-4 und O-6").

- **O-4 (MAJOR), taken:** the rewrite of `test_marked_models_remain_declared` gets a criterion that can go red: after the change the guard still proves its date-shift case on a marked line that exists (a remaining marked id, or a planted declaration), and it keeps the model-list and terms-comment checks for `glm-5.2`. Dropping either refutes the criterion.
- **O-6 (MINOR), taken, with the maintainer's addition:** "O-6: scripts/stage2.py (:580, 1.5.0 → 1.8.0) im Neuentwurf auch in der Definition of Done mit aufführen." The current-pin text in `scripts/stage2.py` moves with the pin, and the Definition of Done lists the file.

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
