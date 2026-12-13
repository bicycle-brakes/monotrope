---
title: "Research — model-catalog-catch-up"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-xzjs
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# model catalog catch up — Research

## Topic (bead coding-harness-xzjs)

> Class: bounded. Measured by prepare-loop on 2026-11-12 18:06 UTC: mimo-v2.5 and mimo-v2.5-pro answer 410 ModelDeprecated (successors mimo-v2.6-flash and mimo-v2.6-pro are reachable and already declared); deepseek-v4-pro, glm-5.2, glm-5.3, grok-4.7 and kimi-k3 answer 403 'Model access is disabled' (a setting in the operator's console, the maintainer decides whether to enable or to remove them). Reported by a sub-agent, not verified: the free rule's exclusion list names longcat-2.5-preview-free while the live catalog lists longcat-2.5-free, so the exclusion may not match; and the probe verb's docstring says 'No record is written' while a probe run left findings.md modified. Six terms readings expire on 2026-11-16 (longcat-2.0, glm-5.3-flash, qwen3.8-flash, gpt-6-luna, claude-haiku-5-5, minimax-m3). Wanted: model-endpoints.yaml without the deprecated ids, the exclusion name checked against the catalog, the probe docstring or behaviour corrected, the terms re-read or the models dropped. model-endpoints.yaml is a decision file: the change comes as a decide pull request.

Stage-2 call, 2026-12-05: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05 · leak check clean over 1411 files, 6706 commits, 12 rules.

## Runner exploration — 2026-12-05

Research for `model-catalog-catch-up` (bounded, GLM 5.3 Flash explorer route; read-only pass over the worktree, nothing edited). Facts below are from files read in this pass. Nothing was run, so the probe and the Z.ai call in the topic text are unverified.

## What exists today

**The catalog and its declarations.** `model-endpoints.yaml` is the one record of providers and models. The `opencode-go` provider holds `modelle:` (a set, 26 ids), `modelle_terms:` (per-model privacy and request data: `gelesen`, `valid_until`, `aufbewahrung`, `anfragen_5h`), and a `flash_swarm:` list (`deepseek-v4.1-flash`, `glm-5.3-flash`, `mimo-v2.6-pro`). The `free_stage:` block of the same provider holds `id_suffix: "-free"`, an `exclude:` list with dated reasons, and `input: implementation-diff`.

**Models already marked as unreachable, with an older date.** In `opencode-go` `modelle:`, the comments on `glm-5.2`, `mimo-v2.5` and `mimo-v2.5-pro` say "not reachable since 2026-10-30" (prepare-loop 403 or 410), kept "on the maintainer's word (plans/changes/kimi-admission Q-3)". The `modelle_terms:` entries for those ids carry the same marking comments.

**Models without such a marking.** `qwen3.8-max`, `kimi-k3`, `grok-4.7` and `glm-5.3` (under `opencode-go`) have no "kept, marked" comment in the yaml. Their `modelle_terms` entries read `gelesen: 2026-11-14`, `valid_until: 2026-12-14`, so the terms were re-read on 2026-11-14, after the 2026-11-12 measurement named in the topic.

**Skipped entries.** `gpt-6-luna`, `claude-haiku-5-5` and `gpt-5.6-luna` have `uebersprungen: 2026-11-06` with a `grund:` that quotes "Model access is disabled" for gpt-6-luna and gpt-5.6-luna (grok-4.7 is named as the Responses-API probe in those notes); claude-haiku-5-5 is skipped for a Pi thinking-type error.

**The free-rule exclusions.** `model-endpoints.yaml` `opencode-go` › `free_stage` › `exclude:` lists `longcat-2.5-free` (dated 2026-11-13, maintainer's words on longcat) **and** `longcat-2.5-preview-free` (dated 2026-11-06), along with `step-5-preview-free`, `iceman-contributor-free` and `cat-jam-free`. The topic's worry that the exclusion names `longcat-2.5-preview-free` while the catalog lists `longcat-2.5-free` is partly addressed in the file: both names are excluded. Whether the matcher compares these exact strings to the live catalog is not read here (see below).

**The exclusion check in code.** `scripts/stage2.py`, function `excluded_problem(root, model)` (around line 1844), delegates to `stage2_swarm.exclusion_problem`. The free-rule admission reads through `free_admission_problem` and `_free_admission`. `scripts/stage2_swarm.py` was not opened in this pass.

**The probe verb.** `scripts/stage2.py`, function `probe(root, change)` (around line 15668). Its docstring says: "No record is written; each id and the answer's first line are printed for the pull request body, and skipped paid models are named." The function body was read only up to the free-stage setup, so whether it writes `findings.md` is not established here.

**Decisions on record.** `plans/changes/model-catalog-catch-up/decisions.md` holds Q-1 (asked 2026-12-04): "A — re-measure the models with disabled access and remove those that are still disabled; changes to model-endpoints.yaml come as a pull request the maintainer merges." Its context names glm-5.3, grok-4.7, qwen3.8-max and kimi-k3 as 403 "Model access is disabled" on 2026-12-05, and mimo-v2.5 and mimo-v2.5-pro as 410 on 2026-11-12.

**Tests that name these ids.** `tests/test_pi_contract.py` names `qwen3.8-max` (around lines 825 and 851) and the other ids in lists of expected models. `tests/test_model_endpoints.py` tests the yaml loader. Several `tests/test_stage2_*.py` files and `tests/terms_fixtures.py` reference model-terms fixtures, not checked one by one.

**Neighbouring specs found.** `plans/changes/kimi-admission` (the Q-3 cited for the 2026-10-30 markings), `plans/changes/archive/2026-11-06-haiku-5-5`, `plans/changes/archive/2026-11-06-pi-catalog-redirect`, and the longcat removal (pull request 386 per `docs/journal/handover/2026-11-14-night-ten-lanes-parked.md`).

**Glm-5.3 has two entries.** The yaml has a `glm-5.3` under a Z.ai provider block (around lines 123 to 152, where `glm-5.4`, `glm-5.3` and `glm-5.3-flash` are listed with their own terms) and a `glm-5.3` under `opencode-go`. Which of the two the 2026-12-05 403 measured is not stated in the topic or the decision.

**Terms expiry.** The topic's list of six expiring readings (2026-11-16) is superseded in the file: the `modelle_terms` entries read `gelesen: 2026-11-14`, `valid_until: 2026-12-14` for most ids, and `deepseek-v4.1-flash`, `deepseek-v4-pro` and `mimo-v2.6-pro` read later. Today is 2026-12-05, so the 2026-12-14 dates fall in nine days.

## Where it lives

- `model-endpoints.yaml`: provider blocks `framework`, `kundencode`, `kundendaten`, `public-web`, and the `opencode-go` and Z.ai entries; `free_stage`, `flash_swarm`, `modelle`, `modelle_terms`.
- `scripts/stage2.py`: `excluded_problem`, `free_admission_problem`, `_free_admission`, `probe`, `GLM_FLASH` (line 221, Z.ai `glm-5.3-flash`).
- `scripts/stage2_swarm.py`: `exclusion_problem` (not opened here).
- `tests/test_pi_contract.py`, `tests/test_model_endpoints.py`.
- `docs/WORKFLOW.md` names `glm-5.3` as the draft fallback (ADR 0016, around lines 1005 to 1090 and 1334 to 1608) and `glm-5.3-flash` as the Flash explorer.

## What is unclear

1. Whether `excluded_problem` / `stage2_swarm.exclusion_problem` matches the exclusion strings exactly against the live catalog. Not read.
2. Whether `probe` writes `findings.md`. The docstring says it does not; the topic says a probe run left `findings.md` modified. Not reproduced here; the file behaviour needs a run to settle it.
3. Which `glm-5.3` (Z.ai or `opencode-go`) the 2026-12-05 403 measured. The topic and Q-1 name the id only.
4. Whether `longcat-2.5-free` and `longcat-2.5-preview-free` both exist in the live catalog today. The `docs/journal/handover/2026-12-04-night-claude-run-morning.md` table lists both as past run rows, which is history, not a current catalog read.
5. The Z.ai `glm-5.3-flash` answer "unrecognized_model" on 2026-12-05 is stated in the research header's Stage-2 note. Not verified here, and it concerns the Z.ai route, not `opencode-go`.
6. The yaml does not mark `qwen3.8-max`, `kimi-k3`, `grok-4.7` and the `opencode-go` `glm-5.3` with "not reachable" comments, while the decision says they were measured disabled on 2026-12-05. Whether any measurement record for those four exists beyond the topic text is not found in this pass.

## Which files a change would have to touch

- `model-endpoints.yaml`: the `modelle:` lists, the `modelle_terms:` entries of removed ids, the `flash_swarm`/`free_stage` text only if an id there changes, and the prose at around lines 615 and 645 that names `qwen3.8-max`, `grok-4.7` and `longcat-2.0`. The decision file says this change comes as a decision pull request.
- `tests/test_pi_contract.py` (around lines 825 and 851) and possibly `tests/test_model_endpoints.py`, if removed ids appear in expectations.
- `scripts/stage2.py` `probe` docstring (around line 15679), if the probe's behaviour is confirmed to differ from its docstring.
- `plans/changes/model-catalog-catch-up/research.md` (this file) and `decisions.md`.

## Measurement of 2026-12-05 (orchestrator, from two prepare-loop jobs)

The runner's availability probe answered these lines on 2026-12-05 between 07:01 and 07:23 CET, in jobs `20261205T060144Z-be26a0` (commit-identity) and `20261205T061649Z-014d81` (runner-caller-profile). The job logs are deleted after 14 days, so the lines stand here; the console address is shortened to `<console>`.

```text
Unavailable: deepseek-v4-pro: pi call failed: exit 1: 403: {"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}
Unavailable: glm-5.3: pi call failed: exit 1: 403: {"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}
Unavailable: grok-4.7: pi call failed: exit 1: opencode-go API error (403): {"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}
Unavailable: hy3: pi call failed: exit 1: 403: {"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}
Unavailable: hy4-flash-free: pi call failed: exit 1: 400: {"type":"server_error","message":"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at <console>"}
Unavailable: hy4-preview: pi call failed: exit 1: 403: {"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}
Unavailable: kimi-k2.7-code: pi call failed: exit 1: 400: {"type":"server_error","message":"Model kimi-k2.7-code isn't included in OpenCode Go. See the models it includes at <console>"}
Unavailable: kimi-k3: pi call failed: exit 1: 403: {"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}
Unavailable: mimo-v2.5-pro: pi call failed: exit 1: 410: {"type":"ModelDeprecated","message":"Model mimo-v2.5-pro has been deprecated."}
Unavailable: mimo-v2.5: pi call failed: exit 1: 410: {"type":"ModelDeprecated","message":"Model mimo-v2.5 has been deprecated."}
Unavailable: qwen3.8-max: pi call failed: exit 1: 403 {"type":"error","error":{"type":"permission_error","message":"Model access is disabled. Change model access at <console>"}}
```

Summary: 403 "Model access is disabled" for deepseek-v4-pro, glm-5.3, grok-4.7, hy3, hy4-preview, kimi-k3 and qwen3.8-max; 400 "isn't included in OpenCode Go" for hy4-flash-free and kimi-k2.7-code; 410 `ModelDeprecated` for mimo-v2.5 and mimo-v2.5-pro. gpt-6-luna, gpt-5.6-luna and glm-5.2 were not probed (skipped or not on the ladder).

## Provider attribution checked on 2026-12-06

`prepare-loop` delegates to `scripts/stage2_availability.py:prepare`. At the latest commits on the two named branches before the recorded measurement window (`9186d3a13` on `commit-identity` and `cb5e8caba` on `runner-caller-profile`), that function selects `runner.OPENCODE` and calls `probe_go`; `probe_go` launches Pi with `opencode-go/<model>`. The recorded jobs are described as `prepare-loop` jobs, so this code path attributes their results to OpenCode Go, including `glm-5.3`. The exact job commits were not recorded and are not claimed here; the earlier uncertainty in item 3 is superseded by this code-path evidence.

## Terms re-reading, 2026-12-06 (orchestrator, criterion 8)

Read through a fetch agent on 2026-12-06 (HTTP 200, full page): https://opencode.ai/docs/go.

| Model | Row on the page | Retention | Training column |
|---|---|---|---|
| glm-5.3-flash | GLM-5.3-Flash | 0 days | the privacy table has no training column any more |
| qwen3.8-flash | Qwen3.8 Flash | 0 days | as above |
| gpt-6-luna | GPT 6 Luna | 30 days | as above |
| claude-haiku-5-5 | Claude Haiku 5.5 | 30 days | as above |
| minimax-m3 | MiniMax M3 | 0 days | as above |

Retention is unchanged against the reading of 2026-11-14. The per-model
training statement is gone. What the pages still say about training, verbatim:

- docs/go: "By default, paid endpoints that train on request data are blocked, and allowed regions are Europe & United States."
- docs/go: "See [Privacy](#privacy) for each model's training and retention terms." (the linked table has no training column)
- console/go FAQ: "Training and retention terms vary by model." and "By default, Go blocks paid endpoints that train on your requests"
- legal/privacy-policy (effective 2026-12-01): "Prompts are passed through to the upstream model provider to provide the services and are not stored"; it names no Go provider's training terms.

The estimated requests per 5 hours are no longer on docs/go; the page points
to https://opencode.ai/console/go#limits, which was not read.

Criterion 9 applies (the source no longer states each model's training use):
the records stay as they are and implementation stops for the maintainer.

### Correction and resolution, 2026-12-06 (later the same evening)

The training column was not gone; it moved. The maintainer read the console
privacy tab (https://opencode.ai/console/go#privacy, column "Trains on your
data") and pasted it in the conversation on 2026-12-06. For the five retained
ids it reads: GLM-5.3-Flash No / 0 days; Qwen3.8 Flash No / 0 days;
MiniMax-M3 No / 0 days; GPT-6 Luna No / Not ZDR; Claude Haiku 5.5 No / Not ZDR
(docs/go gives 30 days for the last two). No longer retention and no training
use: criterion 9 does not stop the change, and the five records carry the
re-reading (gelesen 2026-12-06, valid_until 2027-01-05, the reading plus 30 days; corrected on 2026-12-07 from 2027-01-06).

The console table names one LongCat model, "LongCat-2.5" (No / 0 days), and
"Hy4 flash" (new). Ids are not printed there. Pi's live Go catalog was read
on the implementation day by the runner's prepare-loop (job
20261206T230840Z-f195bc, 2026-12-06 23:08 UTC, forced refresh): its only ids
under `longcat-2.5` are `longcat-2.5-free` (beside `longcat-2.0`). Criterion 6
holds: both free rules exclude `longcat-2.5-free`, and also the earlier
spelling `longcat-2.5-preview-free` (criterion 7). Criterion 12 does not apply,
because the read succeeded.

Hand implementation, 2026-12-06: `model-endpoints.yaml` is held for the
runner, so the three implement attempts changed no declaration. The
orchestrator removed the eight confirmed ids from `opencode-go` (`modelle` and
`modelle_terms`), wrote the five re-readings, and added `hy4-flash-free` to
both free rules and `longcat-2.5-preview-free` to `online_free`; the tests the
attempts wrote pass (200 in `tests/test_model_endpoints.py` and
`tests/test_stage2_research_catalog.py`).
