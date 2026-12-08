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

1. When a user runs `python3 scripts/harness.py kit install <target>`, the travelling mechanism files are installed under `monotrope/kit/`, mirroring their source paths.
   *Refuted by:* A classified file is missing or installed elsewhere.
   *Basis:* `decisions.md#Q-8`, `decisions.md#Q-20`

2. When install or update runs, it preserves existing project files, including declarations and work under `monotrope/config/` and `monotrope/work/`.
   *Refuted by:* An existing project-owned file changes.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-20`

3. When install finds a missing root integration file in `AGENTS.md`, `.claude/`, `.agents/`, `.codex/` or the designated CI workflow under `.github/workflows/`, it creates that file as a write-once template.
   *Refuted by:* A missing integration is not created, an existing file is replaced, or update replaces the template.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-16`, `decisions.md#Q-18`

4. When a manifest-declared mechanism file is missing from the selected commit, install or update exits 2 without target writes.
   *Refuted by:* A target file changes or the exit status differs.
   *Basis:* `decisions.md#Q-17`

5. When a destination escapes the target through traversal or a symlink, install or update exits 2 without target writes.
   *Refuted by:* Any target or outside file changes, or the exit status differs.
   *Basis:* `decisions.md#Q-18`

6. When install selects a source revision, it reads git objects at source HEAD or the commit given by `--ref <commit>`, without downloading.
   *Refuted by:* Dirty working-tree content is copied, a different revision is used, or a download occurs.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-18`

7. When copying completes, `monotrope/harness.lock.yaml` records the source commit, the kit-base checksum of each copied file and write-once templates marked `vorlage`, even if verification fails.
   *Refuted by:* The lock is missing, contains target-merged checksums or omits a copied file or template.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-16`, `decisions.md#Q-20`

8. When `kit update <target> --ref <newer commit>` applies an update, it three-way merges each tracked file under `monotrope/kit/` against its recorded old kit base and the selected new commit.
   *Refuted by:* A nonconflicting local edit is discarded or config or work is merged.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`, `decisions.md#Q-20`

9. When a text merge conflicts, update writes nonconflicting changes, marks and reports each conflict, exits 3 and records its old base alongside the new pin.
   *Refuted by:* A conflict is silent, unmarked, lost on the next update, or returns another status.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

10. When both sides change a binary file, update reports a conflict and preserves the target version without markers.
   *Refuted by:* The target binary is overwritten or the conflict is unreported.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

11. When an upstream deletion meets a locally edited kit file, update keeps and reports that file.
   *Refuted by:* The local file is silently deleted.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

12. When an upstream addition meets an untracked file in `monotrope/kit/`, update reports a conflict.
   *Refuted by:* The existing file is silently overwritten.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

13. When update encounters a rename, it treats it as deletion and addition under the same conflict rules.
   *Refuted by:* A rename silently discards a local edit.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

14. When the old base commit or the selected commit is unavailable locally, install or update exits 2 without target writes.
   *Refuted by:* The operation writes files, downloads the commit or returns another status.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-18`

15. When install finds `monotrope/` or its lock already present, it exits 2 without writes and points to `kit update`.
   *Refuted by:* It overwrites the kit, writes files or omits the update direction.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-20`

16. When the target is not a git repository or has uncommitted changes, install or update exits 2 without writes.
   *Refuted by:* It modifies such a target or returns another status.
   *Basis:* `decisions.md#Q-16`, `decisions.md#Q-17`

17. When install or update runs, it follows the target repository writing-session admission rules.
   *Refuted by:* It writes despite another session whose ownership rules forbid the write.
   *Basis:* `decisions.md#Q-17`

18. When install or update completes copying, it reports each changed file.
   *Refuted by:* A changed file is missing from the report.
   *Basis:* `decisions.md#Q-16`

19. When install or update completes without a merge conflict, it runs the target commands declared in the kit-format gate list under `monotrope/config/`.
   *Refuted by:* A declared gate is skipped.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-20`

20. When the target gate list is missing or empty, install or update reports that verification did not run and exits 1 after writing files and lock.
   *Refuted by:* It reports success, fails to explain the missing verification, or leaves no lock.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-16`, `decisions.md#Q-20`

21. When a target gate fails, install or update reports the failure and exits 1.
   *Refuted by:* A failing gate returns success.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-16`

22. When install creates the target gate skeleton, it excludes the kit probe gate `leerprobe`.
   *Refuted by:* The skeleton includes the probe gate.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-20`

23. When install or update runs, it makes no target commit.
   *Refuted by:* The target gains a commit.
   *Basis:* `decisions.md#Q-16`

24. When kit and export classify source paths, both consume one manifest with one role per prefix and export uses the travelling set.
   *Refuted by:* A second independent manifest controls export or the two outputs differ.
   *Basis:* `decisions.md#Q-7`

25. When this change is delivered, the runner and pinned Pi files travel with the kit after the model registry has landed.
   *Refuted by:* The registry is absent or the travelling set lacks the runner or pinned Pi files.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-13`, `decisions.md#Q-18`, `decisions.md#Q-21`

26. When installation finishes, it reports the Pi installation command without running it or downloading dependencies.
   *Refuted by:* Installation contacts a package registry or omits the command.
   *Basis:* `decisions.md#Q-18`

27. When the travelling runner start test runs, it resolves models from the project-owned declaration under `monotrope/config/` without a model call.
   *Refuted by:* It uses the source models or calls a provider.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-14`, `decisions.md#Q-20`

28. When Pi or a target model declaration is missing, the travelling start test fails with an actionable message, and the skeleton gate list does not run that test until the project adds it.
   *Refuted by:* The test silently passes, lacks the Pi installation direction, or runs by default.
   *Basis:* `decisions.md#Q-14`, `decisions.md#Q-18`, `decisions.md#Q-20`

29. When a fresh git repository receives the kit, install creates the reference areas `monotrope/kit/`, `monotrope/config/` and `monotrope/work/`, including project work areas for changes, decisions, ADRs and handovers and configuration skeletons for gates, models, limits and roles.
   *Refuted by:* An area or skeleton is missing.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-20`

30. When an existing repository receives the kit, install reports differences from the reference layout without moving its existing files.
   *Refuted by:* A difference is omitted or an existing file is moved.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-16`, `decisions.md#Q-20`

31. When a travelling component resolves a path, kit paths resolve from the kit root and project declarations and work from their respective project roots.
   *Refuted by:* A planted project-path reference resolves inside the kit or a kit-path reference resolves in project work.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-20`, `decisions.md#Q-22`

32. When the home repository is migrated, its kit, declarations and work move into the same three areas and path references continue to resolve.
   *Refuted by:* A home component still depends on the old layout or a file is lost.
   *Basis:* `decisions.md#Q-20`, `decisions.md#Q-22`

33. When the tracked migration script is run on an open branch before merging moved main, it carries that branch’s changes across the move without deleting or abandoning its worktree.
   *Refuted by:* A representative open branch cannot retain its changes through the script and merge.
   *Basis:* `decisions.md#Q-22`

34. When the reference layout is installed, project work has `monotrope/work/plans/changes/`, `monotrope/work/decisions/`, `monotrope/work/docs/adr/` and `monotrope/work/docs/journal/handover/`.
   *Refuted by:* Any listed directory is missing.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-20`

35. When the manifest classifies root integration files, it marks them as write-once `vorlage` templates.
   *Refuted by:* A root integration has a travelling mechanism role or no template role.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-16`, `decisions.md#Q-18`

36. When the export command runs, it remains available and reads the unified classification.
   *Refuted by:* The command disappears or reads the removed independent export manifest.
   *Basis:* `decisions.md#Q-7`

## Non-goals

- The real project proof and friction log are separate work; release to other users follows that proof.
- Building the model registry, changing a project's disclosure decisions or moving its existing files.
- Running the source repository's large runner test file in the target.

## Protected areas

Receiving projects retain control of their existing files, tracker, decisions, ownership records and root integrations. The home migration preserves begun work on open branches.

## Definition of Done

- `make verify` green; the decision pull request includes `docs/adr/0027-kit-instance-boundary.md` and the changed kit documentation.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes `coding-harness-2uk`; its last commit carries `Closes-Bead: coding-harness-2uk`.
- Special runs: a fresh and an existing fixture installation and update, with commits recorded in the pull request.

## Open decisions

[DETAIL] The work subpaths mirror the existing project concepts and export remains callable, because both choices preserve recognizable work and the existing interface. Empty verification is a failure, and the lock is written before verification, so a failed gate leaves a repeatable base. Text conflicts retain their old base in the lock, so a later update can retry them. These choices and the remaining review details are recorded in `decisions.md` under the first spec review.
