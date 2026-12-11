---
title: "Findings — pi-pin-1-8-0"
category: findings
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-r2cn
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — pi-pin-1-8-0

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7383 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1524 files, 7384 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1524 files, 7385 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1524 files, 7385 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1524 files, 7385 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1524 files, 7385 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-10

Flash round record: {"fingerprint": "sha256:eafe50a8f8cc251ee9b6c02546da3b3f134d524a807ece8c1a915b883c517fe5", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F2-1", "F2-2", "F2-3", "F2-4", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F3-6", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F4-6", "F5-1", "F5-2", "F5-3", "F5-4"]}

- pass 1 (ambiguity): 5 rows
- pass 2 (testability): 4 rows
- pass 3 (contradiction): 6 rows
- pass 4 (gap): 6 rows
- pass 5 (role-free): 4 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("its contract asserts actual shipped model IDs and their API and base address"; "a required asserted model with a missing or wrong API or base address passing") | The set of models the contract must assert has no membership rule. Reading A: every id the installed 1.8.0 definition file lists is asserted, so any new or wrong entry fails the contract. Reading B: the existing trio per catalog stays, with only the disappearing `step-5-preview` replaced by any id the installed package really lists. Input where they differ: 1.8.0 ships `glm-5.4` on `opencode-go` with a wrong `baseUrl` — reading A goes red, reading B stays green because `glm-5.4` is not asserted. The phrase "required asserted model" is defined nowhere, and the plan's criterion-2 ledger entry names only the existing test, so the set is invented during the build. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("the installed Pi 1.8.0 shipped Go catalog") against AC3 ("authorized version and obsolete catalog expectation updates") | Which shipped catalogs this move may re-point is undecided. `tests/test_pi_contract.py` asserts three catalogs of the installed package: `opencode-go` openai-completions on `GO_SHIPPED`, `opencode-go` anthropic-messages on `GO_SHIPPED_MESSAGES` with `qwen3.8-flash`, `qwen3.7-plus`, `minimax-m3`, and Zen's base `ZEN_SHIPPED` under the comment "Pi 1.5.0 ships Zen at this base" (about line 80). Reading A: "the Go catalog" is the chat-completions list, so a stale messages or Zen expectation is an unweakened existing contract whose failure must be reported and the change stopped. Reading B: any shipped catalog assertion may be re-pointed as an "obsolete catalog expectation". Input: 1.8.0 moves the anthropic or Zen base and drops one of those ids — A reports and halts, B edits the literal and proceeds. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md, AC3 against AC4; tests/test_pi_contract.py, `offline_world` (about line 1970) and `test_shipped_catalog_prepares_both_swarms_offline` | AC3 requires every existing contract to pass without weakening, except version and obsolete-catalog updates; AC4 requires `beam-free` to leave `modelle`. The offline preparation contract needs `beam-free` in the installed shipped catalog (the `pytest.fail` at about line 1975) and paid-admitted by the real declaration ("Skipped: beam-free", "Dropped (free): beam-free", planted-fault diagnostics at about lines 2087, 2099, 2146, 2151); research says 1.8.0's catalog does not carry it, and this change removes it from `modelle`. Reading A: the paid/free collision contract must be re-based — another paid id, or a synthetic declaration edit — and stay green. Reading B: it counts as an obsolete catalog expectation and may be deleted. Neither reading is authorized by the spec, and "re-run unchanged" is impossible under both. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-4 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("When a fresh Go catalog contains `muse-ember-1.1-free` or `subq-savant-1.1-free`" — as written, `subq-savant-1.4-free`; and "the existing free-stage suffix policy") | Two readings of the criterion's input. Reading A: "a fresh Go catalog" is the run's forced live refresh that `stage2.free_selection` consumes, so the criterion can only go red live — which the non-goals forbid as a gate, the offline suite never produces, and which the Go catalog does not list today for `muse-ember-1.1-free`. Reading B: any catalog list handed to the selection, e.g. the synthetic shipped rows of `offline_world`, so an offline unit test can admit the id. The work differs (live probe versus unit test) and only B can go red offline. Also undecided: whether "free-stage policy" means only `free_stage` (via `stage2.free_policy`) or also `research_swarm.online_free` (`stage2_swarm.invocation_problem`), the path the free swarm actually runs on; the two lists diverge independently. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md, AC3 against Non-goals ("an incompatible Node requirement or broken contract is reported for separate resolution") and Definition of Done ("The offline contracts and `make verify` pass") | The spec names no outcome for the failure its own pre-mortem predicts: an existing runtime or provider contract that fails on 1.8.0 for a reason the authorized updates do not cover, e.g. `tests/test_pi_contract.py:1794-1807`, whose docstring says "this contract pins the installed 1.5.0 path" and which asserts exit 1 on a truncated finish. Reading A: the pin stays at 1.5.0 and the change cannot be delivered, because the Definition of Done's `make verify` cannot pass. Reading B: the pin lands and the red contract is reported for a separate change, as the non-goal's wording allows. Input: that contract alone fails under 1.8.0 — A leaves nothing merged, B merges a red suite, and the spec says neither which, nor that a further decision is needed. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-1 | [AMBIGUITY] BLOCKER | SPEC | reviewer | spec.md AC3, AC4, DoD vs tests/test_model_endpoints.py:1106-1244 | AC4 strikes `mimo-v2.5` and `mimo-v2.5-pro` from `modelle`, but two existing contracts assert the opposite: `test_inconclusive_results_do_not_authorize_removal` (INCONCLUSIVE: both ids must stay in `modelle` and keep their terms record) and `test_marked_models_remain_declared` (both ladder lines with the unchanged 2026-10-30 mark must stay). AC3 authorizes edits only inside the Pi contract suite, the protected areas do not name `tests/test_model_endpoints.py`, and DoD requires `make verify` to pass. Reading 1: this change may rewrite those two contracts, loosening an existing repository contract on no stated authorization. Reading 2: it may not, so AC4 and DoD cannot both hold on one branch. The spec has to say which. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-2 | [AMBIGUITY] MAJOR | SPEC | reviewer | spec.md AC2, AC3 ("authorized version and obsolete catalog expectation updates") | AC2 leaves the asserted set undefined, and the two readings differ in falsifiability. Reading 1: named literals with a stated minimum coverage — today 3 ids on `openai-completions` and 3 on `anthropic-messages`, one of which (`step-5-preview`) is gone — so a single asserted id or a dropped Messages block would still satisfy the wording, and AC2 can go red only if the coverage is stated. Reading 2: ids read from the installed `data/opencode-go.json` at test time — then nothing can make AC2 red and its "fabricated catalog data" refutation is unreachable. Also silent: which wire APIs must stay covered, and where an allowed "obsolete catalog expectation update" ends and "weakening" (AC3) begins. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-3 | [AMBIGUITY] MAJOR | SPEC | reviewer | spec.md non-goals and protected areas vs AC3 and DoD | No stated outcome when an existing Pi contract that is not a Go catalog expectation fails on 1.8.0. Live instances in the suite: `ZEN_SHIPPED` asserted for the `opencode` route (tests/test_pi_contract.py:1534), the "Pi 1.5.0 must refuse the length finish with exit 1" behaviour (about line 1807), and the unmeasured Node major (decisions D-5). Reading 1: report it and still ship the pin move and the four strikes — but then AC3 and DoD's `make verify` cannot pass. Reading 2: stop, leave the pin at 1.5.0 and deliver only a report — but DoD requires the pull request to move the pin and close the bead. The spec also does not say whether updating `ZEN_SHIPPED` is "another provider route" (protected) or a catalog expectation (authorized). (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-4 | [AMBIGUITY] MINOR | SPEC | reviewer | spec.md AC7 vs model-endpoints.yaml:415-419 and :657-661 | AC7 names one "existing free-stage suffix policy" while two suffix rules exist (`free_stage` on the endpoint and `research_swarm.online_free`), and AC6 explicitly covers both exclusion lists. Reading 1: only `free_stage` must admit `muse-ember-1.1-free` and `subq-savant-1.4-free`, so adding either to `online_free`'s `exclude` still passes AC7. Reading 2: both rules must admit them, so such an exclusion refutes AC7. The refuting input is unstated either way: a catalog fixture has to be named, because whether these two ids appear in the installed 1.8.0 package's shipped data file was not measured. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-1 | BLOCKER | SPEC | base | `spec.md` AC3 and AC4; `tests/test_model_endpoints.py:1099-1113,1173-1189,1190-1245` | AC4 requires `mimo-v2.5` and `mimo-v2.5-pro` to be absent from `opencode-go` `modelle`, but the existing offline contracts assert the opposite on the same ids: `INCONCLUSIVE` ("a 410 `ModelDeprecated` result authorizes no removal") and `MARKED_KEPT` (both ids declared, with their exact ladder comment and terms-block mark) both fail on AC4's change. AC3 authorizes only "version and obsolete catalog expectation updates", so no reading satisfies AC3 and AC4 together, and `make verify` in the Definition of Done cannot pass. The spec never names the model-declaration contracts as movable, although decisions Q-1's answer (strike all four) requires editing them. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-2 | MAJOR | SPEC | base | `spec.md` AC4, AC3; `tests/test_pi_contract.py:1974-1976,2117-2151` | The Pi offline contracts rest on `beam-free`: the `offline_world` fixture fails outright when the installed catalog lacks `beam-free` ("the collision is not exercised"), and the availability contracts require the declaration to admit `beam-free` as a paid id so the free preparation drops it as `PAID_REASON`. Research lists `beam-free` as listed only under the 1.5.0 pin, and AC4 strikes it from `modelle`, so both premises break at once. The spec neither authorizes changing that fixture/contract family nor decides which shipped, paid-admitted id plays the paid-collision role afterwards. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-3 | MAJOR | SPEC | base | `spec.md` AC2 | AC2 says the contract "asserts actual shipped model IDs and their API and base address" but names neither how many ids nor that one must be new in 1.8.0. Reading A: replace only the id that left the shipped catalog and keep ids that shipped in both 1.5.0 and 1.8.0 — the criterion passes and every refutation it lists is avoided, while the test proves nothing about the version move. Reading B: at least one id that is new in 1.8.0 and the same three-per-wire-API shape as today. The implementer must invent which, and under reading A no input can turn AC2 red. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-4 | MAJOR | SPEC | base | `spec.md` AC1, AC3, Non-goals, Definition of Done; `decisions.md` D-5 | The spec is silent on what becomes of this change when 1.8.0 needs another Node major (non-goals: "an incompatible Node requirement or broken contract is reported for separate resolution") or when an offline contract fails for a reason that forbids weakening. AC1 and AC3 then cannot be met and the Definition of Done cannot be satisfied, but nothing says whether the change stops without a pull request, stays on 1.5.0 with only the four strike-declarations, or opens a successor change. Reading A: the lane is abandoned and reported, keeping `modelle` untouched. Reading B: the model-declaration part ships while the pin stays behind, which contradicts the Problem's premise. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-5 | [AMBIGUITY] | SPEC | base | `spec.md` AC7; `model-endpoints.yaml:415-476` (`free_stage`) and `:657-661` (`research_swarm.online_free`) | AC7 names only "the existing free-stage suffix policy", yet two separate free policies with separate exclusion and include lists exist: the review loop's `free_stage` rule and the research swarm's `online_free` boundary. Reading A: only `free_stage` must admit the two ids, so an `online_free` exclusion or a narrowed `online_free` `include` would still refuse them and the criterion would pass while the maintainer's intent (the ids reachable in the free swarm) fails. Reading B: both lists must stay free of the two ids, which is the only reading the "lacks an explicit inclusion" refutation makes sense for. The spec does not say which code path is meant, and AC6 shows it knows there are two lists. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-6 | [AMBIGUITY] | SPEC | base | `spec.md` AC5; `decisions.md` Q-1; `model-endpoints.yaml:300,310` | AC5 requires the four dated records to "remain unchanged", while Q-1 replaces kimi-admission Q-3 for `mimo-v2.5` and `mimo-v2.5-pro`, whose retained records and marks read "kept, marked (kimi-admission Q-3)". Reading A: byte-identical retention, so the evidence cites a decision that no longer keeps them, and AC5's own refutation ("altered") forbids correcting the citation. Reading B: the dated readings stay but the citation is updated to Q-1, which is an alteration the same refutation names. The implementer must choose between a stale citation and a change the criterion forbids. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-1 | [AMBIGUITY] | SPEC | base | spec.md AC2 and Problem bullets 1–2; tests/test_pi_contract.py:814-837 (provider_data reads tools/pi/node_modules/@earendil-works/pi-ai/dist/providers/data/opencode-go.json) | AC2 requires the contract to assert "actual shipped model IDs" and is refuted by "an assertion for a removed ID", but "removed" has no source: the only measurement (research.md, topic) is of the version-dependent endpoint at pi.dev, while this contract reads the data file bundled in the installed package, and neither research nor decisions.md measured the 1.8.0 bundle. Reading A — the bundle is the shipped catalog: the implementer reads the installed file and leaves step-5-preview asserted if the bundle still carries it, because AC3 forbids weakening. Reading B — the measured pi.dev catalog decides: step-5-preview leaves the assertion even if the bundle carries it, and the three-id completions expectation may need wholesale replacement. The two readings produce opposite diffs on the same test. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-2 | MAJOR | SPEC | base | spec.md AC4 and DoD bullet 1; tests/test_model_endpoints.py:1106, 1174, 1221 | AC4 removes mimo-v2.5 and mimo-v2.5-pro from modelle, but two green guards require the opposite: test_inconclusive_results_do_not_authorize_removal (criterion 3 of model-catalog-catch-up: a 410 authorizes no removal) asserts both stay in modelle and keep their terms records, and test_marked_models_remain_declared (its criterion 4) requires the exact ladder mark "- mimo-v2.5  # not reachable since 2026-10-30 ..." in the file text. DoD requires make verify to pass, AC3 authorizes weakening only the Pi contract suite, and neither spec.md nor decisions.md says whether Q-1's replacement of kimi-admission Q-3 also supersedes model-catalog-catch-up's answered S-1/S-18 or authorizes editing those guards. The implementer must invent that authority or ship a red build; the Protected areas list does not decide it. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-3 | [AMBIGUITY] | SPEC | base | spec.md AC3 and AC4; tests/test_pi_contract.py:1963-1985 (offline_world), 2073-2110 (run_offline_contract), 2114 | The collision guard needs one id that is both shipped in the installed catalog and declared in modelle with a -free suffix: offline_world pytest.fails when the shipped catalog lacks beam-free, and run_offline_contract asserts beam-free was skipped as paid-admitted with PAID_REASON. beam-free is the only such id in modelle, and AC4 strikes it, so both tests fail; AC3 forbids a failed, removed, weakened or skipped contract and authorizes only "version and obsolete catalog expectation updates", which this fixture is not. Reading A — re-point the fixture at another shipped -free id declared paid: none exists after AC4. Reading B — build the declaration synthetically inside the contract: that rewrites an existing contract, which AC3 does not name. Deciding either in place is invention. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-4 | MINOR | SPEC | base | spec.md AC2 and AC3 | AC2 sets no floor on how many shipped ids the contract must assert, while AC3's exception for "obsolete catalog expectation updates" can be read as licence to shrink the completions expectation from three ids to one. A build that asserts a single shipped id satisfies AC2 as written and no criterion goes red, so the guard the 1.5.0 move added for kimi-k3.1-pro, minimax-m3.1-flash and step-5-preview can be hollowed out without a refutation. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-5 | MINOR | SPEC | base | spec.md AC7; Non-goals bullet 1; decisions.md standing from the bead | AC7 cannot go red. The change alters no code of the free-stage suffix rule (declaring that policy change a non-goal), so admission of muse-ember-1.1-free or subq-savant-1.4-free is unaffected by any diff this change may make, and nothing in the DoD or AC7 requires a test that plants either id in the forced-refresh overlay of tests/test_pi_contract.py:1963. A green make verify therefore cannot distinguish a build that honours AC7 from one that never touches the rule; the only input that would refute it is an edit to free_stage or stage2_free, which the spec forbids. If the criterion is meant to guard something, it is undecided whether a regression test is owed. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-6 | MINOR | SPEC | base | spec.md AC1, AC3; decisions.md D-1; tests/test_pi_contract.py:79-82, 752-757, 1529 | D-1 authorizes updating "the contract test's version literals", but the 1.5.0 evidence also lives in non-literals: the function name test_real_catalog_move_uses_locked_pi_1_5_0, its docstring "exactly Pi 1.5.0", the ZEN_SHIPPED comment "Pi 1.5.0 ships Zen at this base", and the comment at 1529. One implementer renames and rewrites them, another leaves a suite that certifies 1.8.0 under text naming 1.5.0, and AC1 and AC3 read identically for both diffs. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-1 | BLOCKER | SPEC | review | spec.md AC3 and Non-goals; `tests/test_pi_contract.py:1976`, `:2087`, `:2097-2101`, `:2117` | An existing real contract under AC3 depends on `beam-free` both being in the installed Pi's shipped catalog and being declared paid, and the spec decides nothing about it. `offline_world` does `pytest.fail("the installed Pi's catalog no longer carries beam-free; the collision is not exercised")`; `run_offline_contract` then requires `skipped["beam-free"]` to read "paid model", `reasons["beam-free"] == "paid-admitted"`, and the planted-fault diagnostics to name `beam-free`. Under 1.8.0 the id is absent (only under the pin), and Q-1 strikes it from `modelle`, so `test_shipped_catalog_prepares_both_swarms_offline` and the five planted-fault cases cannot pass, and AC3 forbids skipping them. Nothing in the spec or decisions says whether the collision id moves (no remaining declared id ends in `-free`, so no like-for-like swap exists), whether the contract is rewritten on a synthetic declaration, or whether the failure is "reported for separate resolution" and the pin move stops. This is filled in silently while building. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-2 | [AMBIGUITY] | SPEC | review | spec.md AC3 ("other than the authorized version and obsolete catalog expectation updates") and Non-goals | Two readings of what AC3's exception covers. Reading A: "version expectation updates" includes every existing contract that pins a 1.5.0 runtime behaviour, so `tests/test_pi_contract.py:1794-1807` `test_real_truncated_pi_print_failure_is_refused` (asserts `returncode == 1` and "Response was truncated", and its docstring records that 1.2.0 behaved differently) plus the 1.5.0 exit-code assumptions elsewhere may be re-pinned to whatever 1.8.0 measures. Reading B: only the version literals (`PI_MOVED_PIN`) and catalog rosters are authorized, so any behavioural difference in a runtime contract counts as weakening, and the Non-goals' "an incompatible Node requirement or broken contract is reported for separate resolution" applies — the change stops and the pin stays 1.5.0. The two readings produce different pull requests: A ships a re-pinned runtime contract, B ships nothing. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-3 | [AMBIGUITY] | SPEC | review | spec.md AC2 | "its contract asserts actual shipped model IDs and their API and base address" admits two readings about scope. Reading A: re-point only the `openai-completions` roster test (`test_real_catalog_move_contains_new_go_models`, three ids) and leave the `anthropic-messages` ledger (`qwen3.8-flash`, `qwen3.7-plus`, `minimax-m3`) as it stands, since AC2 names one catalog check. Reading B: both wire ledgers must be re-derived from the installed 1.8.0 package, because either can carry an id 1.8.0 no longer ships and AC2 refutes "an assertion for a removed ID" regardless of wire API. Under A a removed messages-ledger id survives review and only shows up as an AC3 failure after the lock move; under B the implementer also decides the number of asserted ids, which the spec leaves open ("actual shipped model IDs", no count or minimum). (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-4 | MAJOR | SPEC | review | spec.md AC7 | AC7 names no check this change owns, and its refuting state is not produced by any artifact it ships. The free stage already admits the `-free` class with `id_suffix: "-free"` and `include: []` (model-endpoints.yaml `free_stage`), so the criterion holds before the pin move and needs no edit; `muse-ember-1.1-free` and `subq-savant-1.4-free` appear in no repository file, the spec forbids special runs ("Special runs: none"), and DoD names only the pin, lock, contract tests and declarations in the pull request's file list. Nothing in the change therefore exhibits a fresh catalog carrying either id, so "excluded for unknown terms or not admitted solely because it lacks an explicit inclusion" cannot be shown false here — the criterion is a statement of intent unless a witness (a fixture catalog in the offline preparation contract) is required, which the spec neither requires nor forbids. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1524 files, 7386 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1524 files, 7387 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:4aa4d7a2ca3c51046645120d9cb98618e23794a2fa3fa39cb5a936d851c212b3

Spec review commit: 40331760efe0ffbc3ce9261c388d088cabc621a7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O-1 | [AMBIGUITY] | SPEC | base | spec.md AC2, AC3 and the paragraph after AC12 ("An asserted ID changes only if absent from the 1.8.0 bundle"); tests/test_pi_contract.py:825 | Input: the installed 1.8.0 bundle's `openai-completions` section still has `kimi-k3.1-pro`, `minimax-m3.1-flash` and `step-5-preview`, and it also has an ID that the 1.5.0 bundle lacked. This can happen because the bundle, not the pi.dev catalog, is the oracle, and the first two IDs are in both measured catalogs. Reading A: AC2's "three named literal IDs" means exactly three. Then AC3 forces swapping one of the three for the new ID, which the "changes only if absent" rule forbids. No diff satisfies both, so the implementer decides which rule to break. Reading B: three is a minimum (AC2 is refuted only by "fewer than three"), so the new ID is added as a fourth literal and nothing is swapped. The two readings produce different contract tests. | Opus | in spec | — |
| O-2 | [AMBIGUITY] | SPEC | base | spec.md AC4, AC12, the paragraph after AC12, Non-goals bullet 3; tests/test_pi_contract.py:706-716 (`provider_data`), :1513, :1543 | The spec gives no outcome for a Pi contract that fails on 1.8.0 when it is neither a runtime contract (AC12's stop) nor a roster, API or base fact (the allowed re-reads from the bundle). Inputs: (a) 1.8.0 moves the bundled catalog out of `pi-ai/dist/providers/data/<provider>.json`, the layout `provider_data` records as Pi 1.2.0's, so every shipped-catalog contract fails at the path; (b) the bundle files one Go ID under two wire APIs (:1543); (c) `--list-models` changes its header (:1513). Reading A: these are provider contracts. AC4 is refuted only by an "unreported failure", so the fixture path is adjusted like a base address, or the failure is reported, and the pin ships. Reading B: no allowed update covers them, so the build stops as under AC12 and the pin stays at 1.5.0. One reading ships the move and the other ships nothing. The DoD's `make verify` settles neither the path case nor which reading applies. | Opus | in spec | — |
| O-3 | [AMBIGUITY] | SPEC | base | spec.md AC12 ("does not ship the pin or the four model removals"), Definition of Done bullets 2 and 4; decisions.md FS-4 ("no part ships") | When AC12's stop applies, the spec withholds only the pin and the four removals. Reading A: nothing ships, no pull request closes `coding-harness-r2cn`, and the evidence goes back (FS-4's reading). Reading B: the parts that work on 1.5.0 still ship. These are the collision contract re-based on a planted bundled `-free` ID (AC5, which works on the 1.5.0 bundle) and the offline witness for `muse-ember-1.1-free` and `subq-savant-1.4-free` (AC10). Under the DoD, that pull request also closes the bead although the pin never moved. AC12's refutation ("shipping any of those changes") does not go red on that partial pull request under either reading, so the criterion does not settle it. | Opus | in spec | — |
| O-4 | MAJOR | SPEC | base | spec.md AC8 and the paragraph after AC12 ("The two mimo guards ... retain their protection"); tests/test_model_endpoints.py:1109-1113, :1221-1244 | This change has to rewrite `test_marked_models_remain_declared`, and no criterion can go red on that rewrite. The test's date-shift check replaces `"  # not reachable since 2026-10-30 (prepare-loop: 410, deprecated)"` (:1240). That text appears only on the two mimo `modelle` lines that AC6 removes. After the change the replace does nothing and `assert shifted` fails, so the test must be edited. AC8 covers only the 410 guard (`test_inconclusive_results_do_not_authorize_removal`), and AC4 covers only Pi runtime and provider contracts. A rewrite that drops the date-shift case, or drops `glm-5.2`'s model-list and terms-comment checks, refutes no criterion. "Retain their protection" names no input or state for this guard. | Opus | in spec | — |
| O-5 | [AMBIGUITY] | SPEC | base | spec.md AC7 and the paragraph after AC12 ("retain their original citations"); model-endpoints.yaml:299, :309 | Each of the two mimo records is preceded by the comment `# Not reachable since 2026-10-30: prepare-loop got 410, deprecated; kept, marked (kimi-admission Q-3).`, which after Q-1 wrongly calls the IDs "kept". Reading A: a record is the YAML key and its fields (:300-308, :310-318). The comments sit outside it, so they may be deleted or reworded, and a byte check over the loaded or sliced record stays green. Reading B: the comment is the record's "original citation" and must stay byte for byte. Deleting the comment refutes AC7 only under B. Once `MARKED_KEPT` loses the mimo IDs, no existing guard reads these lines. | Opus | in spec | — |
| O-6 | MINOR | SPEC | base | spec.md AC11, Definition of Done bullet 2; scripts/stage2.py:580 | There is current-pin text outside the Pi contract suite: `scripts/stage2.py:580` reads "The pinned Pi 1.5.0 evidence is `tests/test_pi_contract.py::test_real_context_overflow_fails_without_compaction`". AC11 covers only the suite, and the DoD's list of files that change together does not name `scripts/stage2.py`. One build edits a file the change does not list, another leaves the runner naming 1.5.0 as the pin, and neither turns a criterion red. | Opus | in spec | — |

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1524 files, 7392 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1524 files, 7395 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:397e1c00576bba41a7415e7ea2109996a59e583d17be1a53a4ecd727447832bd

Spec review commit: d01637a767b640e6e05607ebf3e479b582ecc89d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O2-1 | [AMBIGUITY] | SPEC | base | spec.md, the paragraph after AC15 ("the Go completions, Go messages and Zen bundled API/base facts may be updated from that bundle"), AC12; tests/test_pi_contract.py:1548-1554; model-endpoints.yaml:477-498 | The permitted update to a Go base does not stay inside the test literals. `test_real_opencode_provider_contracts` checks every ladder rung, both completions and messages, and requires its bundled `baseUrl` to equal the `adresse` record's `basis` for its wire API. That record lives in `model-endpoints.yaml`, and its comment says "a runner attempt never" maintains it. Input: the 1.8.0 bundle puts the Go chat-completions models, or the messages models, on a base other than `https://opencode.ai/inference/go/openai/v1` (or `/inference/go/anthropic`). Reading A: the permission covers only `GO_SHIPPED` and `GO_SHIPPED_MESSAGES`. The assertion at :1553 still fails, no permitted update covers it, and the build stops under AC12, so the permission for the two Go bases can never ship anything. Reading B: the permission also covers `adresse.basis`, so the contract goes green. That moves where every Go call is sent, based on a bundle fact instead of the Go page the record cites. One reading ships a route change and the other ships nothing. | Opus | open | — |
| O2-2 | [AMBIGUITY] | SPEC | base | spec.md AC5, AC12 ("the bundle has no `-free` collision ID"); scripts/stage2_free.py:146-161; model-endpoints.yaml:419-461, :661 | "Collision ID" is not defined. `stage2_free.select` treats an id that is both vetoed as paid and on the policy's exclude list as `skipped` "excluded", never as dropped with `PAID_REASON`. So a planted id that an exclusion list names cannot satisfy AC5's "skips that ID as paid". Input: every `-free` id in the 1.8.0 bundle is one the exclusion lists name (for example `step-5-preview-free`, `cat-jam-free`, `longcat-2.5-preview-free`). Reading A: any bundled `-free` id is a collision ID. The copied declaration's exclusion entry for it is removed along with the paid plant, AC5 goes green, and the change ships. Reading B: only a bundled `-free` id that neither exclusion list names counts. There is none, so the build stops under AC12 and nothing ships. | Opus | open | — |
| O2-3 | [AMBIGUITY] | SPEC | base | spec.md AC11; tests/test_pi_contract.py:1794-1798, :1807 | The docstring of `test_real_truncated_pi_print_failure_is_refused` cites a dated 1.5.0 measurement ("Pi 1.5.0 exits 1 …", "Repair measurement — 2026-11-07"). In the same sentence it says "this contract pins the installed 1.5.0 path", and the assertion message reads "Pi 1.5.0 must refuse the length finish with exit 1". Reading A: the docstring is a dated historical statement, and the assertion message is not a name, docstring or comment, so both keep 1.5.0 and AC11 stays green. Reading B: "pins the installed 1.5.0 path" and the assertion message present 1.5.0 as the current pin and must name 1.8.0. Input: the suite after the move with both lines unchanged. AC11 is red under B and green under A. | Opus | open | — |
| O2-4 | MINOR | SPEC | base | spec.md, the paragraph after AC15 ("A model-list comment records Q-1 and its date"); model-endpoints.yaml:192-211 | No criterion covers this requirement, and the spec does not say whether there is one comment for all four ids or one per id, or where it goes. Input: a pull request that removes the four `modelle` lines and adds no comment. AC6 checks only that the ids are absent, and AC15 covers only the two terms-block comments, so no criterion goes red. One build adds the comment and another does not, and both pass. | Opus | in spec | — |

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1524 files, 7401 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_endpoints.py::test_pi_1_8_0_go_declarations_remove_obsolete_models` (not yet written)
> `tests/test_model_endpoints.py::test_pi_1_8_0_keeps_free_exclusions` (not yet written)
> `tests/test_model_endpoints.py::test_pi_1_8_0_new_free_models_follow_suffix_policy` (not yet written)
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1524 files, 7401 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_endpoints.py::test_pi_1_8_0_go_declarations_remove_obsolete_models` (not yet written)
> `tests/test_model_endpoints.py::test_pi_1_8_0_keeps_free_exclusions` (not yet written)
> `tests/test_model_endpoints.py::test_pi_1_8_0_new_free_models_follow_suffix_policy` (not yet written)
> ```

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1524 files, 7406 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `model-endpoints.yaml` +3 -4
> - `plans/changes/pi-pin-1-8-0/plan.md` +3 -3
> - `scripts/stage2.py` +1 -1
> - `tests/test_model_endpoints.py` +198 -10
> - `tests/test_model_endpoints_pi_1_8_0.tmp` +1 -0
> - `tests/test_pi_contract.py` +44 -24
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_model_endpoints.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .F.............                                                          [100%]
> =================================== FAILURES ===================================
> _____________ test_pi_1_8_0_go_declarations_remove_obsolete_models _____________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_pi_1_8_0_go_declarations_remove_obsolete_models() -> None:
>         """Criteria 6 and 7: the four Q-1 ids leave the Go list, keep their terms records and leave one dated comment."""
>         text = ENDPUNKTE.read_text(encoding="utf-8")
>         problems = obsolete_model_problems(text, _assessment_entry())
> >       assert problems == [], "; ".join(problems)
> E       AssertionError: the modelle list carries no one comment naming the four ids, Q-1 and 2026-12-10
> E       assert ['the modelle...d 2026-12-10'] == []
> E         
> E         Left contains one more item: 'the modelle list carries no one comment naming the four ids, Q-1 and 2026-12-10'
> E         Use -v to get more diff
>
> tests/test_model_endpoints.py:1458: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_endpoints.py::test_pi_1_8_0_go_declarations_remove_obsolete_models
> 1 failed, 14 passed in 25.51s
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1525 files, 7406 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .F.............                                                          [100%]
> =================================== FAILURES ===================================
> _____________ test_pi_1_8_0_go_declarations_remove_obsolete_models _____________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_pi_1_8_0_go_declarations_remove_obsolete_models() -> None:
>         """Criteria 6 and 7: the four Q-1 ids leave the Go list, keep their terms records and leave one dated comment."""
>         text = ENDPUNKTE.read_text(encoding="utf-8")
>         problems = obsolete_model_problems(text, _assessment_entry())
> >       assert problems == [], "; ".join(problems)
> E       AssertionError: the modelle list carries no one comment naming the four ids, Q-1 and 2026-12-10
> E       assert ['the modelle...d 2026-12-10'] == []
> E         
> E         Left contains one more item: 'the modelle list carries no one comment naming the four ids, Q-1 and 2026-12-10'
> E         Use -v to get more diff
>
> tests/test_model_endpoints.py:1458: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_endpoints.py::test_pi_1_8_0_go_declarations_remove_obsolete_models
> 1 failed, 14 passed in 21.22s
> ```

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1524 files, 7417 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1524 files, 7419 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:d7541d13783d45470f1380054323844dd7ff8baafc1022b31506f838b2e6713b

Spec review commit: ecab8366b4e428605570b76448611eff318f8d30

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O3-1 | [AMBIGUITY] | SPEC | base | spec.md AC14, the paragraph after AC14 ("their preceding comments are outside the byte-identical entries"), Protected areas ("historical evidence"); decisions.md Q-5, Q-6; model-endpoints.yaml:286 | Q-6 strikes `glm-5.2`, and its terms record has the same kind of comment above it as the two mimo records: `# Not reachable since 2026-10-30: prepare-loop got 403, access disabled; kept, marked (kimi-admission Q-3).` Q-6 replaces kimi-admission Q-3 for `glm-5.2`. It covers only the byte-identical record and the model-list comment, though. AC14 and Q-5 name only the two mimo comments. Reading A: AC14 applies to mimo only, and the `glm-5.2` comment is protected historical evidence. It stays byte for byte, so after the change it still calls a struck id "kept" under a decision that no longer applies to it. Reading B: Q-5's intention ("no comment goes on calling a struck id kept") covers the fifth id too. The comment keeps the 2026-10-30 observation and cites Q-6 dated 2026-12-10 instead of "kept, marked (kimi-admission Q-3)". Input: a pull request that strikes `glm-5.2` and leaves line 286 unchanged. That is the correct result under A and wrong under B, and no criterion goes red under either reading, because AC14's refutation names only the two mimo entries. One build edits a comment next to protected evidence, another leaves it, and both pass. | Opus | taken — answered by the orchestrator as [DETAIL] O3-1 in spec.md, Open decisions (reading B) | — |

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1524 files, 7422 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `model-endpoints.yaml` +5 -5
> - `tests/test_model_endpoints.py` +25 -33
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `model-endpoints.yaml` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [leerprobe] $ python3 scripts/kit/probe.py --strict
> BLOCK (3):
>   - the coverage enforcer tests.test_repo_settings::test_codeowners_covers_every_human_decided_path did not pass in the probe
>       A skipped, missing or red case counts as not passed: the instance must cover its own decision paths.
>   - 1 red case(s) without a declared reason
>       ::tests.test_model_endpoints
>       
>       Add them with: python3 scripts/kit/probe.py --messen
>   - 52 entry/entries in REIST_NICHT have no case any more
>       tests.test_ci::test_der_echte_lesepfad_des_bead_gates_wird_erkannt
>       tests.test_ci::test_every_gate_step_has_a_mutation_test
>       tests.test_ci::test_every_script_has_a_test_or_a_declared_reason
>       tests.test_ci::test_no_declared_reason_cites_a_closed_or_unknown_bead
>       tests.test_ci::test_no_declared_reason_stands_for_a_script_that_has_a_caller
>       tests.test_ci::test_one_version_is_the_interpreter_floor
>       tests.test_ci::test_real_pi_is_provisioned_before_contracts
>       tests.test_ci::test_the_cloud_environment_builds_the_venv_with_the_floor
>       tests.test_ci::test_the_makefile_runs_what_the_one_list_runs
>       tests.test_feedback_channel::test_journal_index_lists_every_open_project_handover
>       tests.test_feedback_channel::test_the_field_checks_read_the_schema_instead_of_a_copy[GEMEINSAM-fehlende_gemeinsame]
>       tests.test_feedback_channel::test_the_field_checks_read_the_schema_instead_of_a_copy[PROJEKT_PFLICHT-fehlende_kanalpflicht]
>       tests.test_kit::test_the_kit_list_is_not_derivable_from_the_export_list
>       tests.test_kit::test_the_role_check_goes_red_when_a_rule_is_removed
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[code-generation-orchestrator.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[consistency-auditor.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[entity-builder.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[entity-deployer.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[explorer.md-claude-haiku-5-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[migration-supervisor.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[preconditions-gate-runner.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[reconciliation-orchestrator.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[reviewer.md-claude-opus-5-5]
>       tests.test_model_endpoints::test_every_model_in_a_phase_prompt_resolves[01-explore.md-Haiku 5.5]
>       tests.test_model_endpoints::test_every_model_in_a_phase_prompt_resolves[01a-interview.md-Opus 5.5]
>         …
>       
>       Either the test was renamed (then follow with the entry) or its file no longer travels. The second is the dangerous one: portability falls while the reported share rises.
>
> INFO  (1):
>   - 0 of 1 cases carry into a foreign repository (0 %)
>       mechanismus 130 · bestand 1394 file(s)
>
> BLOCK (3), repeated last:
>   - the coverage enforcer tests.test_repo_settings::test_codeowners_covers_every_human_decided_path did not pass in the probe
>   - 1 red case(s) without a declared reason
>   - 52 entry/entries in REIST_NICHT have no case any more
> ── [leerprobe] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 88932 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1524 files, 7432 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `model-endpoints.yaml` is an input kind the targeted selector does not cover
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [leerprobe] $ python3 scripts/kit/probe.py --strict
> BLOCK (3):
>   - the coverage enforcer tests.test_repo_settings::test_codeowners_covers_every_human_decided_path did not pass in the probe
>       A skipped, missing or red case counts as not passed: the instance must cover its own decision paths.
>   - 1 red case(s) without a declared reason
>       ::tests.test_model_endpoints
>       
>       Add them with: python3 scripts/kit/probe.py --messen
>   - 52 entry/entries in REIST_NICHT have no case any more
>       tests.test_ci::test_der_echte_lesepfad_des_bead_gates_wird_erkannt
>       tests.test_ci::test_every_gate_step_has_a_mutation_test
>       tests.test_ci::test_every_script_has_a_test_or_a_declared_reason
>       tests.test_ci::test_no_declared_reason_cites_a_closed_or_unknown_bead
>       tests.test_ci::test_no_declared_reason_stands_for_a_script_that_has_a_caller
>       tests.test_ci::test_one_version_is_the_interpreter_floor
>       tests.test_ci::test_real_pi_is_provisioned_before_contracts
>       tests.test_ci::test_the_cloud_environment_builds_the_venv_with_the_floor
>       tests.test_ci::test_the_makefile_runs_what_the_one_list_runs
>       tests.test_feedback_channel::test_journal_index_lists_every_open_project_handover
>       tests.test_feedback_channel::test_the_field_checks_read_the_schema_instead_of_a_copy[GEMEINSAM-fehlende_gemeinsame]
>       tests.test_feedback_channel::test_the_field_checks_read_the_schema_instead_of_a_copy[PROJEKT_PFLICHT-fehlende_kanalpflicht]
>       tests.test_kit::test_the_kit_list_is_not_derivable_from_the_export_list
>       tests.test_kit::test_the_role_check_goes_red_when_a_rule_is_removed
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[code-generation-orchestrator.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[consistency-auditor.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[entity-builder.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[entity-deployer.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[explorer.md-claude-haiku-5-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[migration-supervisor.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[preconditions-gate-runner.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[reconciliation-orchestrator.md-claude-sonnet-5]
>       tests.test_model_endpoints::test_every_agent_model_resolves_to_a_declared_endpoint[reviewer.md-claude-opus-5-5]
>       tests.test_model_endpoints::test_every_model_in_a_phase_prompt_resolves[01-explore.md-Haiku 5.5]
>       tests.test_model_endpoints::test_every_model_in_a_phase_prompt_resolves[01a-interview.md-Opus 5.5]
>         …
>       
>       Either the test was renamed (then follow with the entry) or its file no longer travels. The second is the dangerous one: portability falls while the reported share rises.
>
> INFO  (1):
>   - 0 of 1 cases carry into a foreign repository (0 %)
>       mechanismus 130 · bestand 1394 file(s)
>
> BLOCK (3), repeated last:
>   - the coverage enforcer tests.test_repo_settings::test_codeowners_covers_every_human_decided_path did not pass in the probe
>   - 1 red case(s) without a declared reason
>   - 52 entry/entries in REIST_NICHT have no case any more
> ── [leerprobe] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 88983 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ```

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1538 files, 7468 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `model-endpoints.yaml` +4 -7
> - `tests/test_model_endpoints.py` +9 -30
> - `tests/test_pi_pin_1_8_0.py` +30 -5
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `model-endpoints.yaml` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [leerprobe] $ python3 scripts/kit/probe.py --strict
> BLOCK (1):
>   - 1 entry/entries in REIST_NICHT went green
>       tests.test_model_endpoints::test_marked_models_remain_declared
>       
>       An expired reason reads like a living decision. Remove it.
>
> INFO  (1):
>   - 1766 of 1817 cases carry into a foreign repository (97 %)
>       mechanismus 130 · bestand 1408 file(s)
>
> BLOCK (1), repeated last:
>   - 1 entry/entries in REIST_NICHT went green
> ── [leerprobe] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 97058 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1538 files, 7476 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/pi-pin-1-8-0/plan.md` +1 -1
> - `tests/test_model_endpoints.py` +4 -0
> - `tests/test_pi_contract.py` +1 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_pi_contract.py::test_real_catalog_move_uses_locked_pi_1_5_0` (written)
> ```

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1540 files, 7491 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1540 files, 7493 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1540 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1569 files, 7536 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:0abeb9174ec731473989d3686bd99a4454ce954bd2b5259450055c45ade02901

Spec review commit: a90f8ff7f230f160915d391f14305e9e25a4e294

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O4-1 | [AMBIGUITY] | SPEC | base | spec.md AC6, AC12; decisions.md Q-7 ("Q-1 and Q-6 hold as long as the 1.9.0 bundle also lacks the struck ids"); plan.md steps 0 and 5; model-endpoints.yaml:301, :314, :327, :402, :414 | The spec does not say what happens when the installed 1.9.0 bundle carries one of the five struck ids again. Q-7 makes the strikes hold only while the 1.9.0 bundle lacks them, and plan step 0 measures exactly that. AC6 marks all five without that condition, and AC12's stop list does not name the case. The `grund` lines already written give "the Pi 1.8.0 bundle no longer carries it" as the reason, and an implementation attempt may not edit the file (plan step 5). Input: the 1.9.0 `opencode-go.json` holds `step-5-preview`, or `glm-5.2`, whose Q-6 strike rested only on the 1.8.0 bundle lacking it. Reading A: AC6 applies as written. The id stays marked `uebersprungen` with a reason about a version the repository never ships, and the change ships. Reading B: under Q-7 that strike does not hold on 1.9.0, so the build stops and goes to the maintainer. One reading ships and the other stops, and no criterion goes red under either. | Opus | taken — answered by the orchestrator as [DETAIL] O4-1 in spec.md, Open decisions | — |
| O4-2 | [AMBIGUITY] | SPEC | base | spec.md AC12 and the paragraph after AC14 ("An asserted ID changes only if absent from the 1.9.0 bundle"); decisions.md Q-7 ("An id the 1.9.0 bundle drops beyond them ... stops the build"); plan.md step 0; tests/test_pi_contract.py:830, :1554; model-endpoints.yaml:233-242, :377-380 | Q-7 adds a stop that the spec does not carry, and the spec's permitted update contradicts it. AC12 stops only when a contract fails beyond the permitted updates, and the paragraph lets an asserted id that is absent from the 1.9.0 bundle be replaced. `test_real_opencode_provider_contracts` checks only eligible `review_ladder` rungs (`stage2.ladder`). A declared id that is marked `uebersprungen`, or held only for `research`, is never checked against the bundle. Inputs: the 1.9.0 bundle lacks `kimi-k3.1-pro` (asserted at :830, declared but `uebersprungen` since 2026-10-30). Or it lacks `step-5` or `glm-5.4` (asserted on this branch, carried by the 1.8.0 bundle). Or it lacks `longcat-2.0` (declared with `purposes: [research]` and unmarked, listed only under the old pin in the 2026-12-09 measurement). Reading A (the spec): the asserted id is replaced from the bundle, the unchecked declaration stays as a protected area, every contract is green, and the change ships. Reading B (Q-7, plan step 0): the id is dropped beyond the five strikes, so the build stops and is reported. The spec also does not say whether "drops" is measured against the 1.8.0 bundle or against the declaration. One reading ships and the other ships nothing. | Opus | taken — answered by the orchestrator as [DETAIL] O4-2 in spec.md, Open decisions | — |
| O4-3 | [AMBIGUITY] | SPEC | base | spec.md, the paragraph after AC14 ("A model-list comment records the five removed IDs, Q-1 and Q-6 and their date"); Open decisions, [DETAIL] Q-9; plan.md step 5; model-endpoints.yaml:189-211 | The body still requires a model-list comment naming the five "removed" ids. The Q-9 detail says there is no `modelle` list to carry it, and that it supersedes O2-4, which only placed that comment and had the tests assert it. Under Q-9 nothing is removed, and the committed file has no comment naming the five ids with Q-1, Q-6 and 2026-12-10. Reading A: Q-9 voids the sentence, so a pull request without such a comment is complete. Reading B: only O2-4's placement fell away and the requirement stands. A comment naming the five ids, Q-1, Q-6 and the date must then be added elsewhere in the `opencode-go` block, which is an edit plan step 5 forbids an implementation attempt to make. Input: the branch's `model-endpoints.yaml` as it stands. Phase 6 accepts it under A and finds a missing requirement under B, and no criterion goes red under either reading. | Opus | taken — answered by the orchestrator as [DETAIL] O4-3 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1569 files, 7550 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_pi_contract.py::test_real_catalog_move_uses_locked_pi_1_9_0` (written)
> `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_go_declarations_remove_obsolete_models` (written)
> `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_keeps_free_exclusions` (written)
> `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_new_free_models_follow_suffix_policy` (written)
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1569 files, 7553 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_pi_contract.py::test_real_catalog_move_uses_locked_pi_1_9_0` (written)
> `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_go_declarations_remove_obsolete_models` (written)
> `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_keeps_free_exclusions` (written)
> `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_new_free_models_follow_suffix_policy` (written)
> ```

Stage-2 call, 2026-12-11: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1585 files, 7567 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1586 files, 7590 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1586 files, 7591 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1586 files, 7592 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1586 files, 7593 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1586 files, 7593 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1586 files, 7593 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1588 files, 7599 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1588 files, 7599 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1599 files, 7633 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1599 files, 7633 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1599 files, 7643 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1599 files, 7643 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1599 files, 7645 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1599 files, 7646 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1599 files, 7652 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1599 files, 7652 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1599 files, 7654 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1599 files, 7654 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-11

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-1 — `model-endpoints.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-1 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/pi-pin-1-8-0@91008853/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1599 files, 7660 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 1 · route codex — lifecycle fields: plans/changes/pi-pin-1-8-0/plan.md, plans/changes/pi-pin-1-8-0/spec.md — unchanged
