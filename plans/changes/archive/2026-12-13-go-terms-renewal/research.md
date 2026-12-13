---
title: "Research — go-terms-renewal"
status: accepted
implementation_status: done
date: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Reading of the source pages — 2026-12-10, passed on by the watch session

**How this reading came about.** The night session has no web access. On the maintainer's word to it ("bitte übernehme das"), the watch session read the pages on 2026-12-10 between about 11:35 and 11:40 UTC through a web fetch of its own and passed the result on. It saw the fetch's report, not the pages in a browser. The night session did not see the pages either. Quotes were limited to short pieces; the table rows are complete according to the report. The full privacy table (33 rows) was offered and is not in this record yet.

**Source 1: `https://opencode.ai/v2/docs/console/go/`** — HTTP 200, no redirect reported. The privacy table has two columns only, `Model | Data retention`. There is no training column any more; training is named only in notes below the table. The only sentence with an end date on the page: "The current agreement is valid through December 31, 2026." (DeepSeek, zero data retention renewed monthly). No "last updated".

**Source 2: `https://opencode.ai/console/go`** — HTTP 200 without login. No privacy table in the fetch; one sentence: "By default, Go blocks paid endpoints that train on your requests, and an owner or admin can change that in Settings > Privacy." Plus the limits table (`Model | Relative request allowances | Est. requests / 5 hr | Monthly limit`; the assignment of values was derived from flatly rendered text) and "Included models", 30 display names without ids.

**The 13 entries with `valid_until: "2026-12-14"`** (file as on origin/main e86b714f2):

| Id | Row on the privacy table | Est. requests / 5 hr | Against the file |
|---|---|---|---|
| `mimo-v2.6-pro` | "MiMo-V2.6-Pro \| 0 days" | 3,260 | retention as in the file |
| `mimo-v2.6-flash` | "MiMo-V2.6-Flash \| 0 days" | 30,100 | retention as in the file |
| `qwen3.7-plus` | "Qwen3.7 Plus \| 0 days" | 4,310 | retention as in the file |
| `gpt-5.6-luna` | "GPT 5.6 Luna \| 30 days" | 2,050 | retention as in the file |
| `kimi-k3.1-pro` | "Kimi K3.1 Pro \| 0 days" | 588 | retention as in the file |
| `minimax-m3.1-flash` | "MiniMax M3.1 Flash \| 0 days" | 3,880 | retention as in the file |
| `gemini-4-argon` | "Gemini 4 Argon \| 55 days" (note: up to 55 days for abuse monitoring under Google's Gemini API terms) | 142 | **differs: the file says "0 days"** |
| `longcat-2.0` | not on the pages (only "LongCat 2.5 \| 0 days", another model) | — | no source |
| `glm-5.2` | not on the pages (only GLM-5.3-Flash, GLM-5.4, GLM-5.3) | — | no source |
| `mimo-v2.5` | not on the pages | — | no source |
| `mimo-v2.5-pro` | not on the pages | — | no source |
| `step-5-preview` | not on the pages (only "Step 5 \| 0 days"; whether the same model is not shown) | — | no source |
| `beam-free` | not on the pages (only "Beam Contributor \| 30 days"; note: free against permission to use prompts and answers for training; whether `beam-free` is that model is not shown) | — | no source; the file says training "Not used" |

**What follows, as the watch session reads it — nothing decided:**

1. None of the 13 has an end date of its own on the page. Under ADR 0022 the reading date plus 30 days holds: read 2026-12-10, `valid_until` 2027-01-09 — only for the seven models the page lists.
2. "Not used" for training no longer stands literally on the page for any model. Shown is only: the notes name training for Muse Spark 1.3/1.2 Contributor, Iceman Contributor Free and Beam Contributor, and the console says Go blocks paid endpoints that train by default. The `training` field needs this derivation in its source text, or the maintainer's decision.
3. `gemini-4-argon`: retention moves from 0 to 55 days. That is a change of the data terms, not a stamp.
4. The six models the pages do not list cannot be renewed (no source). Four of them leave the list with change pi-pin-1-8-0 (decision Q-1); `glm-5.2` and `longcat-2.0` need a decision (let the record expire, or strike).
5. Further "Est. requests / 5 hr" values, should `anfragen_5h` be carried along: Kimi K3 98, Qwen3.8 Max 162, Grok 4.7 169, GLM-5.4 198, Qwen4 Max 463, MiniMax M4 790, DeepSeek V4 Pro 1,040, Step 5 1,700, GLM-5.3 2,640, Hy4 2,710, MiniMax-M3 3,210, Claude Haiku 5.5 3,850, GPT-6 Luna 4,230, Qwen3.8 Flash 5,400, GLM-5.3-Flash 6,320, LongCat-2.5 11,400, DeepSeek V4.1 Flash 43,300, Hy4 flash 60,700.

## Verbatim text of the pages — 2026-12-10T11:36:11Z, loaded by the watch session itself

This replaces the fetch report above where the two differ. The watch session loaded the pages with curl (first hand for it; the night session has not seen the files) and passed the text on.

- **Docs page.** Requested `https://opencode.ai/v2/docs/console/go/` — HTTP 200, `text/markdown`, 24784 bytes; curl reports the final address after a redirect as `https://opencode.ai/docs/console/go/` (this corrects "no redirect" above). sha256 of the file: `76f277e0ef06e81d45993be87c50961e499452122c0e9f70a6e922e4ef03c3b5`.
- **Console page.** `https://opencode.ai/console/go` — HTTP 200, `text/html`, 186775 bytes, sha256 `6f9c0ec048a81c5ad06506bfb9e616a8f4cf578444a37bd5a17460ffb198b41f`.

**Section "## Privacy" of the docs page, verbatim** (31 rows; the "33" above was wrong):

See whether each model [trains on your data](https://opencode.ai/console/go#privacy).

| Model | Data retention |
|---|---|
| Grok 4.7 | 30 days |
| GPT 6 Luna | 30 days |
| GPT 5.6 Luna | 30 days |
| Claude Haiku 5.5 | 30 days |
| Gemini 4 Argon | 55 days |
| GLM-5.3-Flash | 0 days |
| GLM-5.4 | 0 days |
| GLM-5.3 | 0 days |
| Kimi K3.1 Pro | 0 days |
| Kimi K3 | 0 days |
| LongCat 2.5 | 0 days |
| MiMo-V2.6-Pro | 0 days |
| MiMo-V2.6-Flash | 0 days |
| Qwen4 Max | 0 days |
| Qwen3.8 Max | 0 days |
| Qwen3.8 Flash | 0 days |
| Qwen3.7 Plus | 0 days |
| MiniMax M4 | 0 days |
| MiniMax M3.1 Flash | 0 days |
| MiniMax M3 | 0 days |
| Muse Spark 1.3 Contributor | Not ZDR |
| Muse Spark 1.2 Contributor | Not ZDR |
| DeepSeek V4.1 Flash | 0 days\* |
| DeepSeek V4 Pro | 0 days\* |
| Hy4 | 0 days |
| Step 5 | 0 days |
| Beam Contributor | 30 days |
| Iceman Contributor Free | Not ZDR |
| SubQ Savant 1.4 Free | Not ZDR |
| Muse Ember 1.1 Free | 30 days |
| Hy4 flash | 0 days |

**Notes below the table, verbatim** (links shortened to their text where the watch session marked it):

- **GPT 6 Luna / GPT 5.6 Luna:** Abuse monitoring logs are generated for all API feature usage and retained for up to 30 days. [Learn more](https://developers.openai.com/api/docs/guides/your-data#data-retention-controls-for-abuse-monitoring).
- **Claude Haiku 5.5:** Requests are retained for 30 days in accordance with [Anthropic's Data Policies](https://docs.anthropic.com/en/docs/claude-code/data-usage).
- **Gemini 4 Argon:** Requests are retained for up to 55 days for abuse monitoring in accordance with [Google's Gemini API Terms](https://ai.google.dev/gemini-api/terms).
- **Muse Spark 1.3 Contributor:** Heavily discounted token pricing in exchange for permission to use your prompts and completions to train future Meta models. (The watch session reports that the note goes on with availability under Meta's Geographic Use Policy and that 1.2 Contributor has the same sentence; those words are not quoted.)
- **Iceman Contributor Free:** Free for a limited time in exchange for permission to use your prompts and completions to improve the model.
- **SubQ Savant 1.4 Free:** Free for a limited time. No data training: your prompts and completions are not used to train models, but requests are retained and may be reviewed by the provider to detect misuse.
- **Muse Ember 1.1 Free:** Free for a limited time. No data training: your prompts and completions are not used to train models. Data is retained for 30 days.
- **Beam Contributor:** Free in exchange for permission to use your prompts and completions to train models. Data is retained for 30 days in accordance with [Reflection's Terms of Service](https://reflection.ai/legal/commercial-terms-of-service).
- **LongCat 2.5:** Hosted in China. Requires **Global** regions in your workspace privacy settings.
- **DeepSeek:** ZDR agreement is renewed monthly. The current agreement is valid through December 31, 2026.

The Grok 4.7 note names only limits of ZDR features, neither training nor a period (per the watch session; not quoted).

**Section "### Enable restricted models" of the docs page, verbatim:** "Workspace privacy settings apply to Go. By default, paid endpoints that train on request data are blocked, and allowed regions are **Europe & United States**." — "- **Muse Spark 1.3 Contributor and Muse Spark 1.2 Contributor:** turn on **Allow paid endpoints that train on request data**." — "- **Beam Contributor:** turn on **Allow paid endpoints that train on request data**." — "See [Privacy](#privacy) for each model's training and retention terms."

**Console, FAQ entry "What about data and privacy?", verbatim:** "Training and retention terms vary by model. By default, Go blocks paid endpoints that train on your requests, and an owner or admin can change that in Settings › Privacy. See the privacy details for each model."

**Not read by anyone:** the console's Privacy tab (anchor `#privacy`). The HTML carries `id="privacy"` but no table content (0 hits for "training", "ZDR", "55 days"); the table seems to load in the browser only. A per-model "trains on your data" column — the very statement the docs page points to — is therefore not shown by this reading. It needs a look in a browser by the maintainer, or the maintainer's decision to accept the derivation from the notes above.

**The training statement per id, from the console's catalog script** (watch session, curl, about 2026-12-10T11:45Z): the console loads its model catalog from `https://opencode.ai/console/_build/assets/go-BTEGi9Lc.js` — HTTP 200, 74213 bytes, sha256 `ad80ec9e0108447b365ef1ff089fdbd67694d81ac3e4e3a7b38f12823461b9e1`, included as a script by the console page. Each catalog entry carries the API id and a block `go:{monthly_usage:{…},training:<bool>,zdr:<bool>,limited_regions:<bool>,…}`; the schema in the same script names the fields. The file name carries a build hash and changes with the next build, so the source to cite is the console address with the reading date and the checksum. Read (minified: `!1` is false, `!0` is true), 30 entries, 27 with a `go` block:

- `training=false, zdr=true`: `deepseek-v4.1-flash`, `deepseek-v4-pro`, `glm-5.3`, `glm-5.3-flash`, `glm-5.4`, `kimi-k3`, `kimi-k3.1-pro`, `mimo-v2.6-flash`, `mimo-v2.6-pro`, `minimax-m3`, `minimax-m3.1-flash`, `minimax-m4`, `qwen3.8-max`, `qwen3.8-flash`, `qwen3.7-plus`, `qwen4-max`, `hy4`, `hy4-flash`, `longcat-2.5`, `step-5`.
- `training=false, zdr=false`: `grok-4.7`, `gpt-5.6-luna`, `gpt-6-luna`, `claude-haiku-5-5`, `gemini-4-argon`.
- `training=true, zdr=false, limited_regions=true`: `muse-spark-1.2-contributor`, `muse-spark-1.3-contributor`.
- No `go` block in the extract (the pattern did not match; values not read): `iceman-contributor-free`, `beam-contributor`, `subq-savant-1.4-free`.

For the seven renewable entries of the 13, `training=false` is thus shown per id: `mimo-v2.6-pro`, `mimo-v2.6-flash`, `qwen3.7-plus`, `gpt-5.6-luna`, `kimi-k3.1-pro`, `minimax-m3.1-flash`, `gemini-4-argon`; `zdr=false` for `gpt-5.6-luna` and `gemini-4-argon` fits the 30 and 55 days of the docs table. The catalog's ids also settle two questions of names: it has `step-5` and `beam-contributor`, and no `step-5-preview`, `beam-free`, `glm-5.2`, `longcat-2.0`, `mimo-v2.5` or `mimo-v2.5-pro`. Still not read: the privacy view as rendered in a browser.

**New for two ids the bead of change pi-pin-1-8-0 names:** the Go docs page now lists Muse Ember 1.1 Free ("No data training … Data is retained for 30 days") and SubQ Savant 1.4 Free ("No data training … requests are retained and may be reviewed"), so the Go page itself is now a source for both.

**Limits of this reading.** The verbatim section above is one hand removed (the watch session's curl; the night session did not open the files). The section before it is second hand twice over (a fetch report, passed on); the anchors `#privacy`, `#limits`, `#models` of the console were not separately visible; exact sentences for the training notes are not quoted here. Before a record cites a sentence as its source, that sentence has to be in this file verbatim.
