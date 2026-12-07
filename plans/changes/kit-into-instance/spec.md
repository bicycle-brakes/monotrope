---
title: "Spec — kit-into-instance"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-2uk
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, kit]
class: architectural
adr_files: [docs/adr/0027-kit-instance-boundary.md]
neighbours: [plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/archive/2026-09-30-template-bundle/spec.md, plans/changes/codeowners-coverage/spec.md, plans/changes/harness-decide-adr/spec.md, plans/changes/implement-without-zai/spec.md, plans/changes/research-currency/spec.md]
---

# Spec — kit-into-instance

Install and update a pinned kit in a project while preserving project ownership (bead `coding-harness-2uk`). Research: `research.md`; decisions: `decisions.md`.

## Problem

- On 2026-12-07 the research found no install or update command; manual copies cannot keep an instance current. The measured target held five of 129 travelling files at source commit `028a1700c` and target commit `e19df17`.
- The manifest leaves the runner home, and two independent manifests disagree about what travels; the target's gate file also collides with the source layout (research, scope and decisions Q-2, Q-7, Q-10).

## Acceptance criteria

1. When a user runs `python3 scripts/harness.py kit install <target>` on a fresh or existing repository, the classified kit is installed under `monotrope/`.
   *Refuted by:* The command omits a travelling file or places it in a general project directory.
   *Basis:* `decisions.md#Q-8`, `decisions.md#Q-11`, `decisions.md#Q-12`, `decisions.md#Q-16`

2. When an existing project has its own files outside `monotrope/`, install and update preserve their contents.
   *Refuted by:* An existing project file, including its gates, ownership or agent instructions, changes.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-16`, `decisions.md#Q-18`

3. When a root integration template is absent, install creates it without claiming subsequent ownership of it.
   *Refuted by:* An absent root integration is not created, or update replaces the resulting project-owned file.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-16`, `decisions.md#Q-18`

4. When install or update sees a missing manifest-declared mechanism file, it exits 2 without writing to the target.
   *Refuted by:* It writes any target file or returns another status.
   *Basis:* `decisions.md#Q-17`

5. When install or update encounters a path that would escape the target, it refuses without writing outside the target.
   *Refuted by:* A traversal or symlink causes a write outside the target.
   *Basis:* `decisions.md#Q-18`

6. When install or update obtains kit content, it uses the pinned commit without downloading content.
   *Refuted by:* It downloads content or copies a different revision.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-18`

7. When installation succeeds, `harness.lock.yaml` records the kit commit and checksums of copied files.
   *Refuted by:* The lock omits the commit or a copied file checksum.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-16`

8. When update applies a newer kit version, it performs a three-way merge using the pinned old kit, the new kit and the target file.
   *Refuted by:* A local edit is silently discarded instead of being merged.
   *Basis:* `decisions.md#Q-9`

9. When a three-way merge conflicts, update reports the affected file and preserves the target content for resolution.
   *Refuted by:* A conflict silently overwrites the target file.
   *Basis:* `decisions.md#Q-9`

10. When install or update completes, it reports changed files and runs the target verification through the kit-format gate list.
   *Refuted by:* The report omits a changed file or the target gate command does not run.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-16`

11. When verification fails, the command reports failure rather than success.
   *Refuted by:* A failing target gate produces a successful command result.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-16`

12. When install or update runs, it does not commit target changes.
   *Refuted by:* A new target commit appears.
   *Basis:* `decisions.md#Q-16`

13. When the kit or export determines what travels, both use one manifest and the separate export manifest is removed.
   *Refuted by:* Either consumer uses a second independent classification.
   *Basis:* `decisions.md#Q-7`

14. When the kit is installed, the runner and pinned Pi travel as code after the model registry lands.
   *Refuted by:* The runner or Pi is absent, or the runner ships before the registry.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-13`, `decisions.md#Q-18`

15. When the travelling runner start test runs in a target, it resolves that target’s declared models without a model call.
   *Refuted by:* The test uses source-repository model choices or calls a model.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-14`

16. When a fresh repository receives the kit, the reference folder layout is created.
   *Refuted by:* A documented reference directory is missing.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-11`

17. When an existing repository receives the kit, layout differences are reported without moving its existing files.
   *Refuted by:* A difference is omitted or an existing file is moved.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-16`

## Non-goals

- The real project proof and friction log are separate work; release to other users follows that proof.
- Building the model registry, changing a project's disclosure decisions or moving its existing files.
- Running the source repository's large runner test file in the target.

## Protected areas

Project-owned files, tracker, decisions, ownership records and existing root integrations remain under project control.

## Definition of Done

- `make verify` green; the decision pull request includes `docs/adr/0027-kit-instance-boundary.md` and the changed kit documentation.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes `coding-harness-2uk`; its last commit carries `Closes-Bead: coding-harness-2uk`.
- Special runs: a fresh and an existing fixture installation and update, with commits recorded in the pull request.

## Open decisions

[DETAIL] Conflicting updates leave the target file intact and report the conflict, because this preserves the local edit until a person resolves it; the next attempt can be repeated.
