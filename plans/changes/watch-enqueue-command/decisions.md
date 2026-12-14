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
answer: '"B – Alle außer Entscheidungs-Pull-Requests (Label decision oder eine Datei unter docs/adr/): Die reihst du weiter nur selbst im Terminal ein."'
answered_by: maintainer
status: answered
context: |
  Topic: `enqueue_pr.py --maintainer` skips the conditions change, trailer, phase-6, reviewed-commit, post-review and decision; checks, head and script stay.
  Intention: he releases knowingly, not only by number.
  Today: five pull requests wait for this command (577, 578, 579, 580, 582), for different reasons; 578 carries a decision, as the night session had told the watch session.
  Recommendation: the night session proposed A, every pull request, the dialog naming the conditions that would have failed; the watch session recommended B to him.
  Repository change: none before the spec is accepted.
  Architecture change: none.

Answered on 2026-12-14 at 16:28 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. He copied the text of option B; "du" in it is he himself. The watch session told him that it is a party to this question and gave him its reasons: decision pull requests change the repository's rules, B would have been enough for most of today's five, it is not measured whether a dialog can show the extra text of A, and he can widen the scope later.

In the context of a command that skips protections, facing pull requests that change the rules themselves, we decided to leave decision pull requests with his own terminal (maintainer, relayed by the watch session), so that a dialog never admits a new rule, accepting that those still wait for him. — 2026-12-14

## Q-3 · Whether the dialog names the skipped conditions

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: the extra text was part of option A of Q-2; with B it is neither chosen nor refused.
  Intention: he sees in the dialog why the normal mode would have refused, as with pull request 582 on 2026-12-14 (an old disagreement mark of the final review).
  Today: the normal mode prints its reasons; the maintainer mode skips those conditions and does not name them.
  Recommendation: A, the dialog names them; if a dialog cannot show the text, the watch session prints it directly before. Alternative: B, number and head only.
  Repository change: none before the spec is accepted.
  Architecture change: none.

Answered on 2026-12-14 at 21:05 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. The question was "Soll der Bestätigungsdialog nennen, welche Schutzbedingungen der Standardmodus nicht erfüllt sieht?", A "Ja (empfohlen)", B "Nein, nur Nummer und Stand"; his whole message was the one letter. It covers that the unmet conditions are visible to him before he confirms. It does not say how they are shown; that is Q-4.

In the context of a mode that skips conditions without naming them, facing a pull request whose final review had disagreed unseen, we decided to show the unmet conditions before the confirmation (maintainer, relayed by the watch session), so that he releases knowingly, accepting a longer dialog or an extra step before it. — 2026-12-14

## Q-4 · Where the unmet conditions are shown

asked: 2026-12-14
status: open
context: |
  Topic: Q-3 settles that he sees the unmet conditions before he confirms, not where.
  Intention: the list comes from the check itself, not from what a session remembers or chooses to say.
  Today: not measured whether the permission dialog can carry text a command computed.
  Recommendation: A, the command computes the list and it stands in the dialog; if the measurement shows the dialog cannot carry it, B, the command prints the list in a run before the dialog. In neither case does a session write the list itself; the watch session holds the same view and is a party to the question.
  Repository change: none before the spec is accepted.
  Architecture change: none.

## Q-5 · How the watch session is started so that this one dialog can open

asked: 2026-12-14
answer: '"A mit messen"'
answered_by: maintainer
status: answered
context: |
  Topic: Q-1 needs a dialog in the watch session's window, and three layers of the night launcher deny every dialog: the hook (`HARNESS_UNATTENDED`), the overlay (every sourced ask becomes a deny) and `--permission-mode dontAsk` (`tools/claude-code/night.py`).
  Intention: one dialog opens for one command; everything else in the watch session stays denied at once, so that no other prompt can hold it.
  Today: both sessions use the same launcher; a prompt held the watch session for 7.4 hours on 2026-12-11.
  Recommendation: A, a watch profile of the same launcher, in which exactly this command may ask and every other ask stays a deny; the night session's profile does not change. Alternative: B, the watch session starts as a normal attended session, which needs no new code but lets every unlisted command open a dialog. Whether A is possible in Claude Code is not measured; the measurement comes before the spec is accepted.
  Repository change: none before the spec is accepted.
  Architecture change: open, see Q-8.

Answered on 2026-12-14 at 22:30 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. The maintainer first asked what the watch session recommends; it named itself a party and recommended A after a measurement, with the terminal as the way that stays if the measurement fails, and B as no substitute.

What follows: the measurement is prepared now and runs in a throwaway session with a harmless command in place of the enqueue command. It changes no settings of a running session and nothing in `scripts/agent_policy_hooks.py`, `tools/claude-code/night.py` or `scripts/enqueue_pr.py`. The confirmation from the maintainer's own device needs them present. If the measurement fails, the question goes back to them.

In the context of a launcher that denies every dialog, facing one command that needs one, we decided to give the watch session a profile of its own in the same launcher once a measurement shows that it works (maintainer, relayed by the watch session), so that no other prompt can hold that window, accepting that the terminal stays the only way if it does not work. — 2026-12-14

## Q-6 · What counts as a decision pull request for this command

asked: 2026-12-14
answer: '"A"'
answered_by: maintainer
status: answered
context: |
  Topic: Q-2 excludes decision pull requests and names the label `decision` and files under `docs/adr/`. The default mode of `scripts/enqueue_pr.py` (`_attended_conditions`) also refuses every path that `provenance.yaml` reserves for human decisions.
  Intention: a dialog never admits a new rule.
  Today: the maintainer mode skips this condition as a whole, so the command needs its own refusal.
  Recommendation: A, the wider definition the code already has, so that one definition holds everywhere. Alternative: B, only the two cases named in the answer to Q-2; a pull request that changes another reserved file could then pass through the dialog.
  Repository change: none before the spec is accepted.
  Architecture change: none.

Answered on 2026-12-14 at 22:38 UTC in the watch session's window and relayed by it; the night session did not hear the answer itself. Both sessions recommended A. The question named examples of reserved files that the watch session had read from `provenance.yaml`; they illustrate and do not define. The definition is the function the default mode uses (`is_human_decided` in `scripts/enqueue_pr.py`): the longest matching prefix decides, and it is reserved only where `human-decided` is the single allowed class.

In the context of a dialog that skips conditions, facing two definitions of a decision pull request, we decided to use the wider one of the default mode (maintainer, relayed by the watch session), so that one rule holds everywhere, accepting that more pull requests stay with the maintainer's own terminal. — 2026-12-14

## Q-7 · Whether code enforces "only directly after a message from the maintainer"

asked: 2026-12-14
status: open
context: |
  Topic: the sentence is part of the option the maintainer chose in Q-1.
  Intention: no dialog opens while nobody is there to answer it.
  Today: no code of the repository reads session messages, so nothing can check it.
  Recommendation: A, it stays a rule for the watch session, named as a known limit; the protection itself is the dialog, which only the maintainer can confirm. Alternative: B, a check in code; it would have to read the session's transcript, which is a new and fragile dependency.
  Repository change: none before the spec is accepted.
  Architecture change: none.

## Q-8 · Whether the change needs an architecture decision

asked: 2026-12-14
status: open
context: |
  Topic: Q-1 makes an exception to accepted criteria: every ask becomes a deny in an unattended run (agent-policy-list, criterion 8), no action opens an approval wait in the night profile (night-stall-guard, criterion 2), and `--maintainer` is not available to unattended agents (enqueue-pr, non-goals).
  Intention: an exception to a protection is findable later, with its reason.
  Today: the change has class feature; no architecture decision covers it.
  Recommendation: A, a short architecture decision of its own in this change's pull request, which the maintainer merges as a decision anyway. Alternative: B, only the spec and the answers here name the exception.
  Repository change: A adds one file under `docs/adr/`.
  Architecture change: this question.

## Settled by the orchestrator from the research of 2026-12-14

- The bead at P1 displaces no other: 13 open beads without epics stand at P1 (2026-12-14, `tools/bd list`), the cap is 15.
- "A question dialog is not technically blocked" in the start handover of 2026-12-13 means a question to the maintainer, not a permission dialog; it does not contradict Q-1.
- The grant of 2026-12-10 for pure handover pull requests is not widened or revived here; this change covers what the maintainer confirms in the dialog.
- The measurement for Q-1, Q-4 and Q-5 is one step: can a dialog open for one command only, does it carry text a command computed and the head commit, and can the maintainer confirm it from the device they write from. The last part needs the maintainer present.

## Priority of the bead

P1. The maintainer answered "B" on 2026-12-14 at 21:08 UTC in the watch session's window, relayed by it. A was P2, the night session's proposal; B was P1, recommended by the watch session, which named itself a party because the command gives its role more rights. The answer covers the priority only, not the spec.

## Known limit

The maintainer named the rights of the two sessions a question of principle on 2026-12-11 (bead coding-harness-bw73.5, answer P2) and wants to settle it in conversation; until then rights stay as they are. This change covers the one enqueue command only.
