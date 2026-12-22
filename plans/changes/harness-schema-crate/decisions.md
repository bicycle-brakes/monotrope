---
title: "Decisions — harness-schema-crate"
category: decisions
class: bounded
status: draft
implementation_status: none
date: 2026-12-21
created: 2026-12-21
last_reviewed: 2026-12-21
updated: 2026-12-22
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-21", model: "claude-opus-5-6"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview, rust, findings]
---

# harness-schema-crate — Decisions

Class: bounded (bead coding-harness-yv9i.5, first cut; one answered question or a reasoned skip is owed — a skip below).

## SKIP · interview

status: skipped
reason: The maintainer settled what this cut needs. On 2026-12-18, in the Antigravity question round behind pull request 594, the answers were Python plus Rust ('1, ich nutze diese projekt um rust zu lernen'), the findings types with triage and the leak check as the first piece, and the draft of the types, which names `serde` and `schemars`, taken on into the handover. On 2026-12-21 the maintainer moved Rust ahead of the LakeSwitch proof ('Mache Rust jetzt'), with the downside shown that the proof comes later. What phase 1 left open is mechanics, decided below with reasons.

## Decided by the agent

[DETAIL] **This cut is the types alone, and nothing calls them.** Reason: on 2026-12-08 the maintainer said 'Ich möchte nicht, dass mehrere Sachen gleichzeitig gepflegt werden' and 'Rust erst, wenn der Lieferweg steht'. A crate that replaces no Python code creates no second implementation, and it needs no delivery path because nothing starts it. The delivery path and the switch are later cuts of the same bead.

[DETAIL] **A workspace of its own under `tools/harness/`; `tools/supervisor/` stays as it is.** Reason: a test holds the supervisor crate to no dependencies and to a lock that lists itself alone (`tests/test_supervisor_skeleton.py`, `test_crate_manifest_and_lock`). Moving it into a shared workspace would drop that protection for no gain today.

[DETAIL] **Three direct dependencies: `serde`, `serde_json` and `schemars`, held by the committed `Cargo.lock` and built with `--locked`.** Reason: they are the crates of the draft the maintainer took on. The lock records a checksum for every package, which is the rule ADR 0019 sets for the pinned Pi. No rule of this repository names Rust packages (`research.md`, section 3), so the spec states this one for this workspace only.

[DETAIL] **A second platform gate, `harness-platforms`, uses the existing leg script.** Reason: the CI generator makes one job for each such gate (`research.md`, section 2). `decisions/gates.yaml` is reserved for the maintainer, so the pull request is a decision pull request and waits for the maintainer's merge.

[DETAIL] **The leg script also runs `cargo fmt --check` and `cargo clippy`.** Reason: the lints that forbid `unsafe` and `unwrap` in this workspace bite only when clippy runs, and today no gate runs it. The supervisor crate passes both already (run locally on 2026-12-21 at `0f66faa84`).

[DETAIL] **The draft in pull request 594 is corrected where it loses or refuses something that holds today.** Measured on 2026-12-21, either with a throwaway program built from the draft's types (serde 1.0.230, schemars 1.2.3) or on the finding tables under `plans/` at `0f66faa84`:

- An answer `no_finding` that also carries findings is accepted and its findings vanish. `NoFinding` becomes a variant with an empty body, which refuses them.
- An empty findings list, an empty location list, an empty summary, a path with `../` and an end line before the start line are accepted. Each becomes a refusal.
- Line 0 is refused, but it names an absent item today (`LOCATION_SENTENCE` in `scripts/stage2_review_lenses.py`). It stays allowed.
- An open question marked `[AMBIGUITY]` has no place. The tables hold 931 such rows out of 6,538. It becomes its own kind of finding, without a mechanism name.
- Only one duplicate target is allowed. The reader accepts several, and 14 rows use that. The type takes a list.
- `broke_test` is part of the reviewer's answer. That mark belongs to the runner, so the reviewer's type does not carry it.
- The dimension is missing. Both review prompts ask for `SPEC` or `MAINT`, so the type carries it.

[DETAIL] **A repository path refuses the characters today's reader cannot carry**: whitespace, backtick, colon, comma, semicolon, parentheses, brackets, pipe and backslash. Reason: the Markdown table stays the rendered view, and `LOCATION` in `scripts/stage2_review_lenses.py` excludes all of them except the backslash, which never separates a tracked path. Whether git tracks the path is not the type's question; the program that has the repository answers it.

[DETAIL] **Locations a reviewer wrote in words are replaced by path and line in the loop record, by hand, where they are unambiguous.** The maintainer allowed this for this change on 2026-12-22 ('Ja'), with the downside shown that the record is edited by hand; a location that is not clear is still asked about. Reason: the runner reads only path and line, and refuses to book even a rejection without them. Each case is listed here, and the record is copied before the edit:

- L1-5: `spec.md criterion 12 and Terms "Product code"` became lines 91 and 46 of `plans/changes/harness-schema-crate/spec.md`, which hold that criterion and that term. No place was dropped or added. The row was then rejected.
- L4-1: only the two backticks around the cell were taken away; its three places stayed as written.
- L5-9: the place `tools/supervisor/clippy.toml:0` was taken out, allowed by the maintainer for this row on 2026-12-22 ('Ja'). It names a file that does not exist, and the runner takes only tracked paths. The row's text still names the missing configuration, and its three other places stayed. The row was then rejected.
- L5-8: after the release, in `findings.md`, the semicolon behind `duplicate of L5-3` in this session's own reason became a colon; the gate `finding-duplicates` asks for that form. The reviewer's text and its mark stayed. The block's digest is that of the record as it was released.

The copies of the record made before the edits lay beside it and went with it when the runner released it; this list is what remains of them.

[DETAIL] **One repair outside this change's subject: `tests/test_tracker_trust.py`.** The full `make verify` before phase 6 failed on 2026-12-22 with two tests of that file running into their limits, and failed the same way alone. Its helper builds a PATH of small scripts, one of them for `rm`. On this machine Claude Code puts a protecting stand-in for `rm` first on the PATH of its commands (its folder dates from 2026-12-18); the script and the stand-in then call each other without end (reproduced with a harmless file). The helper now takes the system's `rm` for its sandbox; the protection itself stays on. Reason for doing it here: without it no full run started from such a session can pass, this change's own included.

[DETAIL] **Phase 6 disagreed that loop row L5-1 was settled, and it was right.** On 2026-12-22 the reviewer reported no finding, but marked that row `disagree`: only the copy between a summary and a reason had been merged. Now each set of characters and each length stands once in `text.rs`, and the four patterns are joined from them while the program is compiled. The exported schemas are the same text as before. That each rule exists as code and as schema stays (criterion 10). The mark of the released row is history and is not rewritten; the re-check judges the repair.
