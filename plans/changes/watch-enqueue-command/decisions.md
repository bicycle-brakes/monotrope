---
title: "Decisions — watch-enqueue-command"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-uzos
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — watch-enqueue-command

Nothing in `scripts/agent_policy.py`, `scripts/agent_policy_hooks.py` or `scripts/enqueue_pr.py` changes before the maintainer has accepted the spec of this change.

## Q-1 · How the command recognises the maintainer's word

asked: 2026-12-14
answer: '"Am Berechtigungsdialog in meinem Fenster (Vorschlag der Nacht-Session): Für genau diesen einen Befehl fragt meine Session dich direkt. Du siehst Nummer und Stand und bestätigst selbst."'
answered_by: maintainer
status: answered
context: |
  Topic: the watch session may enqueue what the maintainer releases; something has to prove the release.
  Intention: no text a session writes can stand in for the maintainer's word.
  Today: `scripts/agent_policy.py` puts `enqueue_pr.py … --maintainer` on "ask"; `scripts/agent_policy_hooks.py` turns every "ask" into "deny" while `HARNESS_UNATTENDED` is set, so in a night run neither session can use it.
  Recommendation: A, the permission dialog in the watch session's own window, for this one command. Alternatives: B a release file the maintainer writes in the terminal, naming number and head; C the chat answer, passed on verbatim, which the command cannot check.
  Repository change: none before the spec is accepted.
  Architecture change: open.

Answered on 2026-12-14 at 14:58 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. He wrote no letter: he copied the text of option A, with its strength ("Kein Text einer Session kann deine Bestätigung ersetzen.") and its price ("Ein offener Dialog blockiert mein Fenster (am 11.12.2026 waren es 7,4 Stunden). Der Befehl dürfte nur direkt nach einer Nachricht von dir komme"; the last word is cut off). Both sessions read that as the choice of A. "Mein Fenster" is the watch session's window, because the text came from its question.

What follows for the spec, from the same message of the watch session:

- The command may run only directly after a message from the maintainer; that sentence is part of what he chose.
- The watch session runs with `--permission-mode dontAsk` today, which denies every dialog at once. Option A needs a change to how that session is started; he decides that.
- Not measured: whether he can confirm the dialog from the device he writes from. That measurement is the first step; if it fails, A does not work and the question comes back.
- The watch session is a party to this question, and told him so.

In the context of a command that skips protections, facing sessions that can only report his word, we decided to let the permission dialog in the watch session's window carry it (maintainer, relayed by the watch session), so that he confirms number and head himself, accepting that an open dialog blocks that window. — 2026-12-14

## Q-2 · Which pull requests the command covers

asked: 2026-12-14
status: open
context: |
  Topic: `enqueue_pr.py --maintainer` skips the conditions change, trailer, phase-6, reviewed-commit, post-review and decision; checks, head and script stay.
  Intention: he releases knowingly, not only by number.
  Today: five pull requests wait for this command (577, 578, 579, 580, 582), for different reasons; 582 for an old disagreement mark of the final review.
  Recommendation: A, every pull request, and the dialog names the conditions that would have failed. Alternative: B, the same without decision pull requests (label `decision` or a path under `docs/adr/`), which stay with his own terminal.
  Repository change: none before the spec is accepted.
  Architecture change: none.

## Still to ask, one at a time

- The priority of the bead.

## Known limit

The maintainer named the rights of the two sessions a question of principle on 2026-12-11 (bead coding-harness-bw73.5, answer P2) and wants to settle it in conversation; until then rights stay as they are. This change covers the one enqueue command only.
