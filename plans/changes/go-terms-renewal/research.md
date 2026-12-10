---
title: "Research — go-terms-renewal"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-zl2l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# go terms renewal — Research

## Topic (bead coding-harness-zl2l)

> Class: bounded. Maintainer, 2026-12-10 (N2 of the block on the night report, relayed by the watch session and confirmed in the night session's window at 10:38 UTC). TIME-CRITICAL: before 2026-12-14. WHAT: read the OpenCode Go privacy page afresh and renew, under ADR 0022, by 30 days every entry with valid_until 2026-12-14 in model-endpoints.yaml (or in model-registry.yaml once coding-harness-psfl is merged). Take qwen3.7-plus out of the active review ladder for now (see coding-harness-8kht: it hits the 45-minute round limit again and again). Checked by the watch session on origin/main e86b714f2: 13 entries, all read 2026-11-14, 9 without a reason. Seen by the night session: the runner prints the expiry notice for twelve Go models on every loop call; after the date it no longer admits them. TO SETTLE FIRST: (a) which page is the source — the block names https://opencode.ai/v2/docs/console/go/, the file gives https://opencode.ai/docs/go; not checked by anyone. (b) On origin/main there is no purpose named review_ladder; qwen3.7-plus stands in the endpoint's model list. The purpose arrives with the unmerged registry changes (coding-harness-wq1m, coding-harness-psfl), so the change must say what it does in both states. (c) Four of the entries (beam-free, mimo-v2.5, mimo-v2.5-pro, step-5-preview) leave the model list with change pi-pin-1-8-0, decision Q-1 (coding-harness-r2cn); their dated records stay as evidence and need no renewal. Each renewed record names the page, the date read and the sentence it rests on; a term that cannot be read is reported, not carried over.

Stage-2 call, 2026-12-10: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1521 files, 7393 commits, 12 rules.

## Runner exploration — 2026-12-10

I'm the read-only explorer, so I can't run `stage2.py prepare-explore` or `explore`. I used Read, Grep and Glob only. The text below is for the orchestrator to append to `plans/changes/go-terms-renewal/research.md`. Nothing was written.

## Research — go-terms-renewal (bounded, single explorer, read-only pass of 2026-12-10)

**Runner steps not performed.** This pass was done by the Haiku explorer with read-only tools. `prepare-explore`, the availability receipt and the leak check were not run from here. The orchestrator must run `python3 scripts/stage2.py explore go-terms-renewal` with the usual route before this text is treated as the phase-1 record.

### What exists today

- **The record to renew.** `model-endpoints.yaml`, endpoint `opencode-go`, block `modelle_terms`. Each paid model has `gelesen` (reading date), `valid_until` (quoted ISO date), `quelle` (source), `aufbewahrung` (retention), `training` and `anfragen_5h`. The file header of `opencode-go` says the runner orders the paid ladder by `anfragen_5h`.
- **Entries with `valid_until: "2026-12-14"`.** I counted 13 in `opencode-go.modelle_terms`. They match the block's "13 entries" count:
  - Nine have no reason field: `mimo-v2.6-pro`, `longcat-2.0`, `glm-5.2`, `mimo-v2.5`, `mimo-v2.5-pro`, `mimo-v2.6-flash`, `qwen3.7-plus`, `minimax-m3.1-flash`, `step-5-preview`. All carry `gelesen: "2026-11-14"` and cite the Go privacy table at `https://opencode.ai/docs/go`.
  - Four carry `uebersprungen` with a `grund`: `gpt-5.6-luna`, `gemini-4-argon`, `kimi-k3.1-pro`, `beam-free`.
- **Membership in `opencode-go.modelle`.** Of the 13, `mimo-v2.5`, `mimo-v2.5-pro`, `beam-free` and `step-5-preview` are still listed. `longcat-2.0` is not, since the comment on the list says it left the ladder on 2026-11-13. The others in the list are `mimo-v2.6-flash`, `qwen3.7-plus`, `minimax-m3.1-flash`, `gemini-4-argon`, `gpt-5.6-luna`, `glm-5.2` and `mimo-v2.6-pro`. `kimi-k3.1-pro` has a record but is not in the list.
- **Records already renewed or not due.** `deepseek-v4.1-flash` expires 2026-12-31 (re-read 2026-11-30). `glm-5.3-flash`, `qwen3.8-flash`, `gpt-6-luna`, `claude-haiku-5-5` and `minimax-m3` were re-read 2026-12-06 and expire 2027-01-05. The `glm-coding-plan` entries are a separate subscription record (valid through 2026-12-08, the Z.ai end) and are not part of this block.
- **Renewal rule.** ADR 0022 (`docs/adr/0022-paid-model-terms-expire.md`), decision points 2 and 4: a reading is valid through its named UTC day and expires the next UTC day. A renewal is a dated source re-read recorded in a decision pull request that the maintainer merges. Use the source's explicit end date, otherwise the reading date plus 30 calendar days. The runner does not renew dates.
- **Runner behaviour.** `docs/WORKFLOW.md`, section on paid terms expiry (around the "Paid terms expire (ADR 0022, bead coding-harness-abra)" paragraph): from seven UTC days before expiry the runner warns, and after expiry it refuses the call. `scripts/stage2.py`, function `_valid_until`, parses the date. The `_valid_until` call sites are at `stage2.py` (the admission check and the warning path). I did not read the warning code path in full.
- **Test pins.** `tests/test_model_endpoints.py`:
  - Constant `VALIDITY_FLOOR = "2026-12-14"` (near `RE_READ_IDS` and `RE_READ_FLOOR`).
  - Test `test_retained_models_have_reread_terms` (criterion 8). It requires the listed re-read ids (`glm-5.3-flash`, `qwen3.8-flash`, `gpt-6-luna`, `claude-haiku-5-5`, `minimax-m3`) to have a reading that outlives 2026-12-14 and a source that can be verified. It also checks that a record for `gpt-6-luna` with `valid_until` set to the floor fails. Renewing those five entries keeps the test green. Renewing the 13 entries that expire on the floor does not touch these five ids, but a change that removes `minimax-m3` from `modelle` fails the test.
- **Source page.** The file's `quelle` strings name `https://opencode.ai/v2/docs/console/go/` for most entries and `https://opencode.ai/docs/go` for others. The 2026-12-06 entries cite `https://opencode.ai/console/go#privacy` and `#limits`. The 2026-12-09 handover (`docs/journal/handover/2026-12-09-afternoon-claude-run-2026-12-07-a.md`, "Needed from the maintainer") says `docs/go` was read on 2026-12-09 and that the model `Muse Ember 1.1 Free` has no published terms.
- **Earlier artefacts.** `plans/changes/archive/2026-11-06-terms-expiry/` (spec, plan, decisions, research) is the archived change that introduced the expiry rule. `plans/changes/archive/2026-11-06-terms-test-fixtures/` is its test fixture change.
- **Model registry.** There is no `model-registry.yaml` in the worktree. A glob for `model-{endpoints,registry}.yaml` returned only `model-endpoints.yaml`. The handover names `coding-harness-wq1m` and `coding-harness-psfl` as the unmerged registry work.

### What is unclear

1. **Source page (block item a).** The block names `https://opencode.ai/v2/docs/console/go/` and the file says `https://opencode.ai/docs/go` redirects there. I could not open either page: this explorer has no web access, and the rules allow reading only this worktree. The question stays open until someone reads the page and records the date.
2. **`review_ladder` purpose (block item b).** A repository-wide search for `review_ladder` finds it only in this change's own `research.md`, which means it appears nowhere in the code or the other files I searched. On `origin/main` the ladder is `opencode-go.modelle`, which the block already states. The purpose named in the registry changes (`coding-harness-wq1m`, `coding-harness-psfl`) is not in this worktree, so I cannot say what it does there.
3. **Pending removal (block item c).** `beam-free`, `mimo-v2.5`, `mimo-v2.5-pro` and `step-5-preview` are still in `opencode-go.modelle`. The block says change `pi-pin-1-8-0` (decision Q-1, `coding-harness-r2cn`) removes them. I did not find that change in `plans/changes/`, so its state is unread.
4. **qwen3.7-plus removal.** The block asks to take it out of the review ladder (`coding-harness-8kht`). It is listed at `opencode-go.modelle` and in the `adresse.apis.anthropic-messages` source note. I did not read `8kht`'s bead text, so the exact removal scope is not confirmed.
5. **Renewal dates for the 13 entries.** The rule gives the reading date plus 30 days, which is 2026-12-14 for entries read 2026-11-14. Whether a source states an explicit end date is not known until the page is read. The reading-date basis cannot be fixed until item 1 is settled.
6. **Entries with no reading in the file.** `kimi-k3.1-pro` and `minimax-m3.1-flash` each carry a reading from 2026-11-14 or earlier and no 2026-12-06 re-read. `minimax-m3.1-flash` is in `modelle`; `kimi-k3.1-pro` is not. Whether each needs renewal or only a removal decision is not decided by any artefact I read.

### Which files a change would have to touch

- `model-endpoints.yaml`: `opencode-go.modelle_terms` (the 13 entries listed above) and, if the ladder changes, `opencode-go.modelle`, `flash_swarm` and `free_stage` (the exclusion list). The block says the change must say what it does with and without `coding-harness-wq1m` and `psfl`, so it may also touch the registry files once they exist.
- `tests/test_model_endpoints.py`: `VALIDITY_FLOOR`, `RE_READ_IDS` and the criterion-8 test, if the renewed ids or the floor change. Criterion 8 mentions only the five re-read ids, so the 13 renewals are not covered by it.
- No code is named in the block as needing a change; `scripts/stage2.py` reads the record and does not carry the date.
- Decision pull request (ADR 0022, decision 4, and `.github/PULL_REQUEST_TEMPLATE/decision.md`): renewed records are a decision pull request, not a direct edit. The maintainer merges it.

**Open questions for the orchestrator, not decided here:** which page is the source (item 1) and who reads it; whether `8kht` and `r2cn` are merged or pending (items 3 and 4); and whether `kimi-k3.1-pro` and `minimax-m3.1-flash` are renewed or removed (item 6).
