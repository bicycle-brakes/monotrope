---
title: "Spec — stage2-off-reason"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-73gi.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, stage-2]
class: bounded
appetite: 2
adr_files: []
---

# Spec — stage2-off-reason

The Stage-1 fallback requires the caller to supply a reason (bead `coding-harness-73gi.6`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-28, `research.md` found that `scripts/stage2.py` accepts a bare `--stage2-off`, substitutes a default reason, and needs a special guard when a change name is consumed as the optional value. Current instructions and the process report also describe or interpret the value as optional.

## Acceptance criteria

1. When `--stage2-off` is supplied without a value, the runner refuses with exit 2 before a model call, with argparse retaining its existing `SystemExit(2)` behavior for in-process callers.
   *Refuted by:* A bare flag starts a call, exits successfully, or `main` catches and converts the parser exit.
2. When a caller supplies a reason and change for `explore`, `implement` or `repair`, the existing Stage-1 route receives the supplied reason.
   *Refuted by:* A supported invocation rejects or replaces its reason or chooses a different route.
3. When a Stage-1 call with a nonempty reason is recorded, the supplied reason remains in its existing phase artefact call record.
   *Refuted by:* The record omits, replaces or moves the reason.
4. When a caller supplies a change name as the flag's only value and no positional change, the runner refuses with exit 2 before a model call because the positional change is missing. The after-the-fact guard in `scripts/stage2.py` and its test `test_a_change_name_after_the_stage2_off_flag_is_named_as_eaten` are removed; the refusal comes from the missing change alone (S-2).
   *Refuted by:* The invocation launches a call without a change, or the old guard or its test is still present.
5. When `--stage2-off` has a value on an unsupported verb, the runner refuses with exit 2 before a model call.
   *Refuted by:* An unsupported verb is accepted or starts a call.
6. When the process report reads a detached job record for a valid invocation, it consumes the `--stage2-off` value and identifies the positional change from the original argument array, including when the reason equals a known change name.
   *Refuted by:* A job record reports the reason or an unknown change instead of its positional change.
7. When the process report reads a `ps` line, its existing token rule for `--stage2-off` remains unchanged, including for invalid historical forms.
   *Refuted by:* Any of the five rows in `test_stage2_off_without_reason_preserves_change` changes result, or a known change immediately after the flag is consumed as the reason.
8. When current runner instructions show the fallback invocation, they require a reason value. Current runner instructions are `docs/WORKFLOW.md`, `prompts/01-explore.md`, `prompts/04-implement.md`, `README.md`, the module docstring and `--help` text of `scripts/stage2.py`, and the runtime next-step messages of `scripts/stage2.py` (for example "rerun the verb or add --stage2-off", which becomes "… add --stage2-off <reason>") (S-3, S-4).
   *Refuted by:* One of these presents a bare flag or an optional reason as a valid invocation.

## Non-goals

- Change fallback models, routing, leak checks, or the location of the call record.
- Rewrite historical ADRs, archived changes or handovers, or reconstruct obsolete bare-flag process invocations.
- Add a design phase or ADR for this bounded change.

## Protected areas

Historical records remain unchanged; their wording describes the behavior at their recorded time.

## Definition of Done

- `make verify` green.
- `test_stage2_off_is_only_for_work_verbs` in `tests/test_stage2.py` and `test_the_session_switches_belong_to_no_other_verb` in `tests/test_stage2_session.py` pass a reason to exercise the unsupported-verb check (decisions.md Q-3).
- Update `docs/WORKFLOW.md`, `prompts/01-explore.md`, `prompts/04-implement.md` and `README.md` with the code in the same pull request; `AGENTS.md` is human-written, so its wording is proposed to the maintainer in the pull request body, not edited; the doctrine test `flash_runner_doctrine_problems` requires the new literal `--stage2-off <REASON>` in `docs/WORKFLOW.md`, `prompts/01-explore.md` and `prompts/04-implement.md`, and accepts the old or the new literal in `AGENTS.md` until the maintainer applies the proposed wording (S-6); the four further assertions in `tests/test_stage2.py` that pin the old literal `--stage2-off [REASON]` — `implement_line_problems` (used by `test_the_implement_prompt_names_flash_and_keeps_sonnet_5_5_at_medium`), `test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback`, `test_the_doctrine_and_prompts_say_the_flash_verbs_are_live` and `test_the_flash_rows_say_they_are_live_through_the_runner` — require the new literal `--stage2-off <REASON>` instead, each in the same file and place it checks today; no other test is changed for the literal (S-8); no ADR changes.
- Protected areas untouched and non-goals unbuilt, shown by the pull request file list.
- The pull request closes bead `coding-harness-73gi.6` and its last commit carries `Closes-Bead: coding-harness-73gi.6`.
- Special runs: none.

## Open decisions

- [DETAIL] Interpret a reason as the value accepted by the existing argument parser, without adding a new nonempty-content validation rule; the requested change makes the value mandatory but does not redefine its contents.
- [DETAIL] Keep the existing `ps` token rule, because its whitespace-split input cannot reconstruct argument boundaries; job records retain their original argument array and use the mandatory-value rule (decisions.md Q-2).
- [DETAIL] Keep historical ADRs as historical records; update the current instructions so the executable contract is clear.

None open.
