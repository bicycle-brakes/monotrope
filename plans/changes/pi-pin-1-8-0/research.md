---
title: "Research — pi-pin-1-8-0"
status: draft
implementation_status: partial
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-r2cn
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# pi pin 1 8 0 — Research

## Topic (bead coding-harness-r2cn)

> MEASURED 2026-12-09 14:08 UTC: the catalog at https://pi.dev/api/models/providers/opencode-go depends on the pi-version the caller sends. With the pin 1.5.0 it lists 33 models; with 1.8.0 (latest, published 2026-12-03) 34. Missing under the pin: muse-ember-1.1-free, subq-savant-1.4-free, glm-5.4, minimax-m4, step-5, hy4-flash, beam-contributor, longcat-2.5, gemini-decision-1, gpt-6-luna-decision, jev-1.14. Listed only under the pin: beam-free, hy3, hy4-flash-free, hy4-preview, kimi-k2.7-code, longcat-2.0, longcat-2.5-free, mimo-v2.5, mimo-v2.5-pro, step-5-preview. Versions 1.6.0 and 1.7.0 get 29 models.
>
> WHAT: change the pin in tools/pi/package.json, regenerate the lock file, pass the offline contract suite (tools/pi/README.md, ADR 0019); then read which declared models, exclusions and skip records in model-endpoints.yaml name ids the new catalog no longer has (longcat-2.0, beam-free, hy4-flash-free and others) and say what happens to each.
>
> MAINTAINER 2026-12-09: wants Muse Ember 1.1 Free in the free swarm; the Zen page's line ('Not used for model training. Data is retained for 30 days.', https://opencode.ai/docs/zen, read 2026-12-09) is accepted as the source of its terms although the Go page does not list the model yet. The free stage admits -free ids as a class, so no entry is needed; it must not go onto the exclusion list for 'terms unknown'. subq-savant-1.4-free arrives with the same move: the Go page says no training, requests retained and may be reviewed.
>
> NOT MEASURED: whether Pi 1.8.0 passes the contract suite; whether any model answers.

Stage-2 call, 2026-12-10: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1520 files, 7378 commits, 12 rules.

## Runner exploration — 2026-12-10

Research for `pi-pin-1-8-0`, read-only, ready for the runner to append to `plans/changes/pi-pin-1-8-0/research.md`. Nothing was edited. Every statement names its source. Items I did not read are listed under open questions.

## What exists today

**The pin and its lock.** `tools/pi/package.json` pins `dependencies["@earendil-works/pi-coding-agent"]` to `"1.5.0"`, an exact version. Its `description` says a version move changes this pin, regenerates the lock and passes the offline contract suite first. In `tools/pi/package-lock.json` the root entry `packages[""].dependencies` and `packages["node_modules/@earendil-works/pi-coding-agent"]` both carry 1.5.0, with `resolved` ending in `pi-coding-agent-1.5.0.tgz`. The sibling entries `pi-agent-core`, `pi-ai`, `pi-codemode`, `pi-mcp`, `pi-schema`, `pi-telemetry` and `pi-tui` are all 1.5.0.

**Installer and wrapper.** `tools/pi/install.sh` reads the pin from `package.json` with `sed`, requires `\d+\.\d+\.\d+`, then runs `npm ci --ignore-scripts`. It contains no version literal. `tools/pi/pi` also reads the pin from the manifest; I read only its grep hit, not the whole script. `tools/pi/README.md`, section "Moving the pin", gives four steps: change `package.json` (and `.node-version` if the Node major changes), regenerate the lock with `npm install --package-lock-only --ignore-scripts`, run `bash tools/pi/install.sh`, then run `tests/test_pi_contract.py` and `make verify`. A failed contract is "investigated or reported — never weakened".

**Runner.** `scripts/stage2.py`, `_pi_pin()` and `PI_VERSION` (about lines 263–292), read the pin from the manifest at import and stop the runner on a floating pin. `PI_VERSION_SECONDS = 30` (about line 300) bounds `pi --version`. The run state records `"pi_version": PI_VERSION` (about line 3295), so a run keeps the version it started on. `model-endpoints.yaml`, `bemerkung` under `opencode-go`, says existing runs keep their snapshots.

**Contract suite.** `tests/test_pi_contract.py` hard-codes the moved version:
- `PI_MOVED_PIN = "1.5.0"` (about line 87).
- `test_real_catalog_move_uses_locked_pi_1_5_0` (about line 751) asserts that the manifest, the lock root, the lock entry, the resolved tarball name, the installed `package.json` and the wrapper's `--version` output all equal 1.5.0.
- `test_real_catalog_move_contains_new_go_models` (about line 813) asserts that the installed package's shipped `opencode-go` `openai-completions` catalog contains `kimi-k3.1-pro`, `minimax-m3.1-flash` and `step-5-preview`, each on `GO_SHIPPED` (`https://opencode.ai/inference/go/openai/v1`).
- `test_real_catalog_move_keeps_messages_catalog_base` (about line 838) asserts that the `anthropic-messages` catalog contains `qwen3.8-flash`, `qwen3.7-plus` and `minimax-m3` on `GO_SHIPPED_MESSAGES`.
- `provider_data()` reads `tools/pi/node_modules/@earendil-works/pi-ai/dist/providers/data/<provider>.json`. Its docstring records the layout as measured on Pi 1.2.0.
- The comment at `ZEN_SHIPPED` (about line 80) says "Pi 1.5.0 ships Zen at this base".

`tests/test_pi_install.py` uses `PIN = "1.2.0"` for a synthetic fake tree (about line 35). It is not tied to the real pin.

**ADR.** `docs/adr/0019-repository-pinned-pi-and-contract-tests.md` (status accepted) requires real contracts (decision 4). Decision 5 says a version move ships only after the gates and real contracts pass. Decision 3 says the Node major is refused locally and minor or patch moves stay eligible.

**Model declarations.** `model-endpoints.yaml`, `endpunkte[name=opencode-go]`:
- `modelle` (about lines 192–211) has 18 ids, including `mimo-v2.5`, `mimo-v2.5-pro`, `step-5-preview` and `beam-free`. The `longcat-2.0` entry was removed; only a comment remains (about line 194).
- `modelle_terms` carries a dated record per id. Records exist for `longcat-2.0` (about line 231), `mimo-v2.5` (about line 300), `mimo-v2.5-pro` (about line 310), `step-5-preview` (about line 376) and `beam-free` (about line 385; `uebersprungen`, "not in the live Go catalog (2026-10-30)").
- `free_stage` (about lines 415–476) uses `id_suffix: "-free"` and `include: []`. Its `exclude` list names `longcat-2.5-free`, `step-5-preview-free`, `iceman-contributor-free`, `cat-jam-free`, `longcat-2.5-preview-free` and `hy4-flash-free`. Its `hinweis` says the free class admits every suffix match from a forced live catalog refresh, reviews the diff only, and does not read retention or training terms.
- `research_swarm.online_free` (about lines 657–661) repeats the exclusion list, and says "until one shared exclusion list exists, an exclusion added above is added here as well".
- `flash_swarm` (about lines 411–414) is `deepseek-v4.1-flash`, `glm-5.3-flash`, `mimo-v2.6-pro`.

**Measurement and maintainer decision (from the topic block in `research.md`, not re-measured here).** The catalog at `pi.dev/api/models/providers/opencode-go` depends on the calling Pi version: 33 models under the 1.5.0 pin, 34 under 1.8.0, and 29 under 1.6.0 and 1.7.0. Missing under the pin but present in 1.8.0: `muse-ember-1.1-free`, `subq-savant-1.4-free`, `glm-5.4`, `minimax-m4`, `step-5`, `hy4-flash`, `beam-contributor`, `longcat-2.5`, `gemini-decision-1`, `gpt-6-luna-decision`, `jev-1.14`. Listed only under the pin: `beam-free`, `hy3`, `hy4-flash-free`, `hy4-preview`, `kimi-k2.7-code`, `longcat-2.0`, `longcat-2.5-free`, `mimo-v2.5`, `mimo-v2.5-pro`, `step-5-preview`. The maintainer (2026-12-09) wants Muse Ember 1.1 Free in the free swarm. They accept the Zen page sentence "Not used for model training. Data is retained for 30 days." (read 2026-12-09) as its terms source, though the Go page does not list it yet. They do not want it on the exclusion list for "terms unknown". `subq-savant-1.4-free` is handled the same way.

**Where the listed ids appear in the repository today:**
- `beam-free`, `mimo-v2.5`, `mimo-v2.5-pro` and `step-5-preview` are in `modelle`, and each is listed only under the 1.5.0 pin.
- `longcat-2.5-free` and `hy4-flash-free` are named in the `free_stage` exclusion list and in `online_free`. `hy4-flash-free` is also listed only under the pin.
- `longcat-2.0` has a terms record (line 231) but is no longer in `modelle`.
- `glm-5.4` appears at about lines 124 and 131, in the Z.ai GLM route, not the `opencode-go` block. It is the GLM route's draft fallback, adopted 2026-11-23.
- `hy3`, `hy4-preview` and `kimi-k2.7-code` appear in `model-endpoints.yaml` on no line.
- `muse-ember-1.1-free` and `subq-savant-1.4-free` appear in no repository file I searched.

**Related Pi-version evidence.** `docs/research/2026-11-16-pi-1-5-0-prompt-paths.md` measures the system-prompt paths for 1.5.0. Handover `docs/journal/handover/2026-11-17-night-plan-2026-11-17-a.md` records "Pi 1.5.0 the working-directory override holds on every request (measured)". Only grep hits from these files were read.

**Neighbours (known, read by header or grep).**
- `plans/changes/archive/2026-11-06-pi-pin/` (feature, done, bead coding-harness-agx): the original pin.
- `plans/changes/archive/2026-11-06-pi-catalog-move/` (bounded, done, bead coding-harness-vku6): the 1.5.0 catalog move, whose contracts the tests above encode.
- `plans/changes/archive/2026-11-16-pi-no-compaction/` (bounded, done).
- `plans/changes/model-catalog-catch-up/` (bounded, draft, bead coding-harness-xzjs): source of the `hy4-flash-free` exclusion (its Q-3).
- `docs/adr/0019-repository-pinned-pi-and-contract-tests.md` (living ADR).
- `docs/research/2026-11-16-pi-1-5-0-prompt-paths.md` (research note).

## What is unclear

1. **Whether Pi 1.8.0 passes the contract suite.** The topic block says this was not measured. The shipped-catalog test in `tests/test_pi_contract.py` expects `step-5-preview` on the Go catalog. The topic says that id is listed only under the 1.5.0 pin, so the test would fail on a 1.8.0 catalog. That follows from the topic's measurement; I have not confirmed it.
2. **Whether 1.8.0 needs a different Node major.** `tools/pi/.node-version` was not read. The lock's `engines` fields were not read.
3. **Whether the runner's live catalog matches the `pi.dev` measurement.** `model-endpoints.yaml` says `pi.dev` is an intermediary that does not measure what Go bills. The live store is refreshed with `pi update --models` at run time. No check compared the two for 1.8.0.
4. **Source of the Muse Ember and Subq Savant terms.** The maintainer's acceptance cites the Zen page line. I found no record of that reading in `model-endpoints.yaml`. The free class does not require one.
5. **Whether `glm-5.4` on the Z.ai route depends on Pi's catalog at all.** The route at about lines 120–135 was not read in full.
6. **Whether `hy4-flash-free` is still needed as an exclusion.** The 2026-12-06 entry rests on a probe answer (400, "isn't included in OpenCode Go"). Under 1.8.0 it is absent from the catalog, so the exclusion may become inert. That depends on the live refresh, not the catalog alone.
7. **Header gaps in `research.md`.** The file has no `class:` declaration and no `neighbours:` key. Its frontmatter has `owner: Data Architect` and `provenance: human-written`, which the skeleton note says must be updated once a model fills it.

## Not read

- `tests/test_pi_contract.py` lines 1218–2213.
- `tests/test_stage2*.py`, beyond the grep hits.
- `scripts/stage2.py`, beyond about lines 258–304 and the `pi_version` record at about 3295. The `pi_version` check at about 3084 and the note near line 580 mentioning "the pinned Pi 1.5.0 evidence" were not read.
- `tools/pi/pi` in full.
- `tools/pi/.node-version`.
- Most of `tools/pi/package-lock.json`.
- The body of `docs/research/2026-11-16-pi-1-5-0-prompt-paths.md`.
- Handovers beyond the grep hits.
- `docs/WORKFLOW.md`, `Makefile` and CI configuration.
- Whether `tools/pi/node_modules` exists in this worktree. I did not check, so the installed state is unknown.
