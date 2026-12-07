<!--
Kit template: the repository settings the workflow's rules rely on. Apply
them by hand on the hosting service when the repository adopts the kit, and
check them again after any change of settings (maintainer, 2026-10-27).
Written for GitHub; another host needs the equivalent.
-->

# Repository settings the workflow relies on

## The default branch ruleset

Create one active ruleset that targets the default branch with these rules:

- **Require a pull request** before merging; required approvals may stay at
  zero for a single-maintainer repository.
- **Require status checks to pass**, naming the CI job that runs the gates
  (here `verify`).
- **Freshness, one of two alternatives** (rule RB-G7):
  - **A merge queue** (recommended where many pull requests merge in a row):
    merge method "merge commit", build and merge groups of one. The CI
    workflow must run its gates and the required check on the
    `merge_group` event (`types: [checks_requested]`) and leave the checkout at its
    event default (no `ref:`), so the group's merge candidate is what is tested. Each
    group yields one merge commit. Switch it on only after that workflow is
    on the default branch, then read the active rules back
    (`gh api repos/<owner>/<repo>/rules/branches/<branch>`).
  - **Or "require branches to be up to date"** on the status-check rule:
    every merge puts the other pull requests behind, and each is updated and
    re-checked before its own merge.
- **Block force pushes** and **restrict deletions**.

Check it with `gh api repos/<owner>/<repo>/rulesets` and the ruleset's id.

## Owners of the decision paths — roles first, then CODEOWNERS

Rule RB-M7 checks that every decision path has an own entry in the owners file
with a handle from this repository's roster.

1. Set this repository's roles in `provenance.yaml` first: replace the copied
   handles under `roles:` with the people who decide here, and each role's
   `identities:` with their git names and addresses.
2. Then write `.github/CODEOWNERS` from that roster: one line of its own for each
   path whose `allowed` is exactly `[human-decided]` in `provenance.yaml`, naming
   a handle from the roster. A catch-all line names no one for a path.
3. A later line over a decision path must still name the same owner; it may name further owners beside it.

`tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path`
reads both files and fails until each decision path is covered.

## Auto-merge — only together with the ruleset

Switch on "Allow auto-merge" (`gh api -X PATCH repos/<owner>/<repo> -F
allow_auto_merge=true`) **only after** the ruleset above is active. Without a
required check, auto-merge merges at once, before CI has run. The agent arms
it per pull request with `--match-head-commit <full sha>` and never with
`--admin`; a decision pull request is merged by the maintainer.

## Night-run permissions — a manual step

A night run pushes to its working branches and starts the foreign-model
runner without a person at the keyboard. In Claude Code the maintainer adds
the allow rules for exactly those commands by hand to the local, untracked
settings file (`.claude/settings.local.json`), for example the branch
prefixes `<fix/*>` for `git push` and the runner command. Whether the kit
installs such rules itself is an open decision of the maintainer; until it
is taken, nothing in the kit widens what runs without asking. Merge
commands stay behind a prompt.
