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
adr_files: [docs/adr/0028-kit-instance-boundary.md]
neighbours: [plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/archive/2026-09-30-template-bundle/spec.md, plans/changes/codeowners-coverage/spec.md, plans/changes/harness-decide-adr/spec.md, plans/changes/implement-without-zai/spec.md, plans/changes/research-currency/spec.md]
---

# Spec — kit-into-instance

Install and update a pinned kit in a project while preserving project ownership (bead `coding-harness-2uk`). Research: `research.md`; decisions: `decisions.md`.

## Problem

- On 2026-12-07 the research found no install or update command; manual copies cannot keep an instance current. The measured target held five of 129 travelling files at source commit `028a1700c` and target commit `e19df17`.
- The manifest leaves the runner home, and two independent manifests disagree about what travels; the target's gate file also collides with the source layout (research, scope and decisions Q-2, Q-7, Q-10).

## Acceptance criteria

1. When a user runs the source harness `kit install <target>`, mechanism files are installed under `monotrope/kit/` by kit-relative path, both before and after the home move.
   *Refuted by:* A classified file is missing or installed elsewhere.
   *Basis:* `decisions.md#Q-8`, `decisions.md#Q-20`

2. When install or update runs, it preserves existing project files, including declarations and work under `monotrope/config/` and `monotrope/work/`.
   *Refuted by:* An existing project-owned file changes.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-20`

3. When install finds a missing root integration file in `AGENTS.md`, `.claude/`, `.agents/`, `.codex/` or the designated CI workflow under `.github/workflows/`, it creates that file as a write-once template.
   *Refuted by:* A missing integration is not created, an existing file is replaced, or update replaces the template.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-16`, `decisions.md#Q-18`

4. When an exact-path mechanism rule matches no file in the selected commit, install or update exits 2 without target writes.
   *Refuted by:* A target file changes or the exit status differs.
   *Basis:* `decisions.md#Q-17`

5. When a destination escapes the target through traversal or a symlink, install or update exits 2 without target writes.
   *Refuted by:* Any target or outside file changes, or the exit status differs.
   *Basis:* `decisions.md#Q-18`

6. When install or update selects a source revision, it reads both content and manifest from git objects at source HEAD or the commit given by `--ref <commit>`, without downloading; a revision before the first installable commit is refused with exit 2 and that commit is named.
   *Refuted by:* Dirty working-tree content is copied, a different revision is used, or a download occurs.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-18`

7. When copying completes, `monotrope/harness.lock.yaml` records the source commit, the kit-base checksum of each copied file and write-once templates marked `vorlage`, even if verification fails.
   *Refuted by:* The lock is missing, contains target-merged checksums or omits a copied file or template.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-16`, `decisions.md#Q-20`

8. When `kit update <target> --ref <newer commit>` applies an update, it three-way merges each tracked file under `monotrope/kit/` against its recorded old kit base and the selected new commit.
   *Refuted by:* A nonconflicting local edit is discarded or config or work is merged.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`, `decisions.md#Q-20`

9. When a text merge conflicts, update writes nonconflicting changes and marks each conflict.
   *Refuted by:* A conflict is silent, unmarked, lost on the next update, or returns another status.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

10. When both sides change a binary file, update reports a conflict and preserves the target version without markers.
   *Refuted by:* The target binary is overwritten or the conflict is unreported.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

11. When an upstream deletion meets a locally edited kit file, update keeps and reports that file.
   *Refuted by:* The local file is silently deleted.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

12. When an upstream addition meets a file not recorded in the lock under `monotrope/kit/`, update reports a conflict, whether or not git tracks it.
   *Refuted by:* The existing file is silently overwritten.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

13. When update encounters a rename, it treats it as deletion and addition under the same conflict rules.
   *Refuted by:* A rename silently discards a local edit.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-19`

14. When the old base commit or the selected commit is unavailable locally, install or update exits 2 without target writes.
   *Refuted by:* The operation writes files, downloads the commit or returns another status.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-18`

15. When ordinary install finds `monotrope/` or its lock already present, it exits 2 without writes and points to `kit update`.
   *Refuted by:* It overwrites the kit, writes files or omits the update direction.
   *Basis:* `decisions.md#Q-9`, `decisions.md#Q-20`

16. When the target is not a git repository or has modified tracked files, install or update exits 2 without writes; ignored and untracked files do not count as modified tracked files.
   *Refuted by:* It modifies such a target or returns another status.
   *Basis:* `decisions.md#Q-16`, `decisions.md#Q-17`

17. When an update leaves any file pending, it retains its old base in the lock, records the incoming digest, writes the incoming content as `<name>.kit-incoming`, reports each pending file, exits 1 and skips target gates.
   *Refuted by:* A pending file loses its base or lock entry, incoming content, report, exit status or gate skip.
   *Basis:* `decisions.md#Q-19`

18. When install or update completes copying, it reports each changed file.
   *Refuted by:* A changed file is missing from the report.
   *Basis:* `decisions.md#Q-16`

19. When install or update has no pending files, it runs locally placed gates through the kit scheduler, reports hosted and drift gates as skipped, and reports advisory or report failures without failing the command.
   *Refuted by:* An eligible gate is skipped contrary to scheduler rules, a skip is unreported, or a nonblocking failure changes the exit status.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-20`

20. When the target gate list is missing or empty, install or update exits 0 after writing files and lock, reports that nothing was verified and marks the target unverified in the lock.
   *Refuted by:* It claims verification, fails to report it, omits the lock state or exits nonzero.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-16`, `decisions.md#Q-20`

21. When a blocking target gate fails, install or update reports the failure and exits 1.
   *Refuted by:* A failing gate returns success.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-16`

22. When install creates the target gate skeleton, it excludes the kit probe gate `leerprobe`.
   *Refuted by:* The skeleton includes the probe gate.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-20`

23. When install or update runs, it makes no target commit.
   *Refuted by:* The target gains a commit.
   *Basis:* `decisions.md#Q-16`

24. When source paths are classified, one manifest supplies one role per prefix and the independent export manifest is removed.
   *Refuted by:* A second independent classification remains.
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

29. When a git repository receives the kit, install creates the reference areas `monotrope/kit/`, `monotrope/config/` and `monotrope/work/`, including project work areas for changes, decisions, ADRs and handovers and configuration skeletons for gates, models, limits and roles.
   *Refuted by:* An area or skeleton is missing.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-20`

30. When a repository has any root work path among `plans/changes/`, `decisions/`, `docs/adr/` and `docs/journal/handover/`, install reports each existing path as a layout difference without moving it.
   *Refuted by:* An existing listed path is omitted or moved.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-16`, `decisions.md#Q-20`

31. When a travelling component resolves a path, kit paths resolve from the kit root and project declarations and work from their respective project roots.
   *Refuted by:* A planted project-path reference resolves inside the kit or a kit-path reference resolves in project work.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-20`, `decisions.md#Q-22`

32. When the home repository is migrated, mechanism and template files move into kit, declarations into config, the four root work paths into work, all other files remain at root, and references resolve at their new locations.
   *Refuted by:* A home component still depends on the old layout or a file is lost.
   *Basis:* `decisions.md#Q-20`, `decisions.md#Q-22`

33. When the tracked migration script runs on an open branch before merging moved main, it carries an edit, addition and deletion in moved paths and an added path reference across the move without removing or resetting a branch or worktree.
   *Refuted by:* Any of those changes is lost or a git subcommand removes or resets a branch or worktree.
   *Basis:* `decisions.md#Q-22`

34. When the reference layout is installed, project work has `monotrope/work/plans/changes/`, `monotrope/work/decisions/`, `monotrope/work/docs/adr/` and `monotrope/work/docs/journal/handover/`.
   *Refuted by:* Any listed directory is missing.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-20`

35. When the manifest classifies root integration files, it marks them as write-once `vorlage` templates.
   *Refuted by:* A root integration has a travelling mechanism role or no template role.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-16`, `decisions.md#Q-18`

36. When the kit probe runs, it builds its throwaway target through kit install in the installed layout.
   *Refuted by:* The probe builds at the target root or bypasses install.
   *Basis:* `decisions.md#Q-7`, `decisions.md#Q-20`

37. When install renders root templates, CI uses the target gate list, hooks use the policy renderer and kit paths, agents are generic workflow agents, and AGENTS is a workflow skeleton with a marked project section.
   *Refuted by:* A template contains source-project-specific agents or paths, or CI runs the kit probe.
   *Basis:* `decisions.md#Q-11`, `decisions.md#Q-18`

38. When a newer kit requires an absent template or skeleton, update reports each missing path and exits 1 without creating it outside the kit; `kit install --missing` creates only absent files never recorded in the lock.
   *Refuted by:* Update creates such a file, fails to report it, or the missing mode restores a previously recorded deletion.
   *Basis:* `decisions.md#Q-16`, `decisions.md#Q-20`

39. When install creates configuration skeletons, it writes `gates.yaml` empty with commented examples, empty model declarations in `model-registry.yaml` and `model-endpoints.yaml`, kit defaults in `harness-limits.yaml` and `research-swarm-limits.yaml`, and classes without source paths in `provenance.yaml` under `monotrope/config/`.
   *Refuted by:* A named skeleton or its required content is missing, or project-owned limits or roles are classified as mechanism.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-20`

40. When update selects the locked commit it exits 0 without changes; an ancestor or unrelated commit is refused with exit 2, and omitted `--ref` selects source HEAD.
   *Refuted by:* A downgrade is applied, the same pin changes files, or the default differs.
   *Basis:* `decisions.md#Q-9`

41. When a pending update becomes clean, its obsolete `.kit-incoming` companion is removed.
   *Refuted by:* The obsolete companion remains or enters the lock as a kit file.
   *Basis:* `decisions.md#Q-19`

42. When the manifest and lock identify a kit file, they use its kit-relative path and the manifest identifies the kit root at the selected revision.
   *Refuted by:* An update across the home move treats the same kit-relative file as a rename.
   *Basis:* `decisions.md#Q-20`, `decisions.md#Q-22`

## Non-goals

- A new export command is out of scope. The real project proof and friction log are separate work; release to other users follows that proof.
- Building the model registry, changing a project's disclosure decisions or moving its existing files.
- Running the source repository's large runner test file in the target.

## Protected areas

Receiving projects retain control of their existing files, tracker, decisions, ownership records and root integrations. The home migration preserves begun work on open branches.

## Definition of Done

- `make verify` green; the decision pull request includes `docs/adr/0028-kit-instance-boundary.md` and the changed kit documentation.
- Protected areas and non-goals checked against the pull request file list.
- The first pull request carries the ADR at its pre-move path; the separate final home-move pull request closes `coding-harness-2uk` with `Closes-Bead: coding-harness-2uk` in its last commit. Each names paths valid at its own head.
- Special runs: a fresh and an existing fixture installation and update, with commits recorded in the pull request.

## Open decisions

[DETAIL] The work subpaths mirror existing project concepts for familiarity; no export command exists, so none is claimed. Empty verification is reported as unverified, and the lock is written before verification, so a failed gate leaves a repeatable base. Pending conflicts retain their old base in the lock, so a later update can retry them. Parallel writing sessions remain governed by the target’s own rules; no unverifiable admission check is claimed. A fresh target lacks both `monotrope/` and the four root work paths; other accepted targets receive the same new areas and a difference report. Prefix rules may match no files. The first installable revision is named on refusal. The third review’s details are recorded in `decisions.md` (S-31–S-47). The earlier review details are also recorded in `decisions.md`.

[DETAIL] S-49: Reading B: the home repository's own root integrations (`AGENTS.md`, `.claude/`, `.agents/`, `.codex/`, the CI workflow) stay at the root as its project files; the role `vorlage` belongs to the template sources the kit renders from, which lie in one template directory inside the kit, and the lock's checksum of a template is taken over the rendered file written to the target.

[DETAIL] S-51: Reading B: the CI template is a fixed workflow that runs the kit's scheduler over `monotrope/config/gates.yaml` when CI runs, so a gate the project declares later runs without a new rendering; it carries one job for the interpreter the gate list names and no hosted or drift jobs, and the home repository keeps its derived workflow and its drift check as its own.

[DETAIL] S-52: Reading B: while any file is pending the lock keeps the old kit commit and records the selected commit beside it, each clean file carries its own new base, and a re-run at the same `--ref` looks at the pending files only; the lock's kit commit moves when no file is pending.

[DETAIL] S-55: Reading A: exit 2 for a refusal comes first, then exit 1 for any open item (a pending file, an absent skeleton, template or key, a red blocking gate), and the exit 0 of an empty or missing gate list holds only when nothing else is open.

[DETAIL] S-56: Reading B: "absent" means a path the lock has never recorded; a template or skeleton the project deleted is recorded, is not reported and does not change the exit status.

[DETAIL] S-57: the lock records every file install writes — copied kit files, rendered templates and configuration skeletons — and each work area through a recorded README stub, so `kit install --missing` never recreates a configuration file the project deleted.

[DETAIL] S-58: Reading B: a text conflict is a pending file and gives exit 1; the exit 3 of the earlier details S-9 and S-22 is replaced by this.

[DETAIL] S-59: the CI template is written as `.github/workflows/monotrope.yml`, a name of its own, so a target's `ci.yml` is not in its way; an existing file of that name is kept and reported as present.

[DETAIL] S-60: a travelling reader that misses a key in a project's limits file fails closed with exit 2 and names file, key and the kit's default; update reports each missing key with its default like an absent skeleton, with exit 1; no default lives in code.

[DETAIL] S-61: a commit is installable when its own manifest carries the kit format version; no commit hash and no ancestry decide it, so the two source commits of the fixtures on this branch are installable.

[DETAIL] S-62: this change creates `docs/adr/0028-kit-instance-boundary.md` and no other ADR file; 0027 belongs to the model registry.
