---
title: "Regelwerk — die normativen Regeln für Agents, Hooks, Gates, Human Gates, Provenienz und Struktur"
category: governance
subcategory: regelwerk
status: current
version: 13.0.0
created: 2026-08-14
last_reviewed: 2026-09-19
updated: 2026-12-09
owner: Data Architect
provenance: human-decided
produced_by: {kind: llm-session, name: claude-code, version: "2026-08-14"}
review:
  status: pending
  approved_by: null
  approved_at: null
adopted_by: [portfolio-agentic-engineering, lakeswitch-ai, project-instances]
lakeswitch_ref: "docs/reference/rules.md"
disclosure: extern
id_scheme: "RB-<Familie><n>; A Agents · H Hooks · G Gates · M Human Gates · P Provenienz · S Struktur; IDs stabil, nie wiederverwendet"
rating_scheme: "Durchsetzungsstufe 1–5 (§3); eine Regel ohne Erzwinger steht höchstens auf Stufe 2 und nennt dann ein Ventil"
tags: [governance, regelwerk, normativ, agents, hooks, gates, provenienz, struktur]
---

# Regelwerk

## 1 Wozu diese Seite

Dieses Repository hatte seine Regeln, aber es hatte sie **verteilt**: eine
Anti-Fabrikations-Erwartung in Prosa, eine Hook-Konvention in einem README, ein
Gate-Vokabular in einem ADR, eine Namensregel in einem Konzeptpapier. Jede
einzelne war richtig. Zusammen waren sie unprüfbar — man konnte nicht sagen, ob
eine Regel gilt, weil es keine Liste gab, gegen die man das hätte fragen können.

Diese Seite ist diese Liste. Sie **erklärt** nicht: warum es Human Gates gibt,
steht in [Quality Gates](quality-gates.md); warum Provenienz deklariert wird,
in [ADR-027](../adr/027-evidenz-und-provenienz.md); warum ein Gate INFO, DRIFT
oder BLOCK meldet, in [ADR-028](../adr/028-gate-und-guard-design.md). Sie **setzt**:
je Regel ein Satz, eine Durchsetzungsstufe, der Test, der sie hält, und wo sie
gilt.

Der Nutzen ist genau der: eine Regel, die nirgends steht, wird nicht befolgt —
eine Regel, die überall steht, auch nicht.

## 2 Wie man eine Regel liest

| Spalte | Bedeutung |
|---|---|
| **ID** | `RB-<Familie><n>`. Stabil. Wird eine Regel gestrichen, bleibt ihre Nummer verbrannt — sonst zeigt ein alter Verweis auf etwas Neues |
| **Regel** | ein Satz im Indikativ. Was gilt, nicht was wünschenswert wäre |
| **Stufe** | 1–5, siehe §3 |
| **Erzwingender Test/Gate** | `tests/<datei>.py::<funktion>` · `ci.yml#<step-id>` · `Ramp:<ventil>` · `lakeswitch:<pfad>` |
| **Gilt in** | **P** portfolio-agentic-engineering · **L** lakeswitch-ai · **I** Projekt-Instanz |

Ein Eintrag `Ramp:<ventil>` heißt: **dieser Teil der Regel ist noch nicht
erzwungen.** Das Ventil steht in `scripts/ramp_valves.py` und nennt seine
Fälligkeit. Eine Regel auf Stufe 1 oder 2 **muss** ein Ventil nennen — sonst ist
sie eine Bitte, die sich als Regel ausgibt.

## 3 Die Leiter

Fünf Stufen, von der Konvention bis zur Sperre. Sie stammen aus
[Component Guardrails](component-guardrails.md) §„Wie hart ist eine Regel
wirklich".

| Stufe | Was passiert, wenn jemand die Regel bricht |
|---|---|
| **1 Konvention** | nichts. Sie steht geschrieben, und jemand merkt es vielleicht |
| **2 Review** | ein Mensch sieht es im Pull Request — wenn er hinsieht |
| **3 CI berichtend** | der Lauf meldet es sichtbar und läuft weiter (DRIFT) |
| **4 CI blockierend** | der Lauf schlägt fehl (BLOCK); ohne Fix kein Merge. Ein Gate mit `placement: writer` blockiert nur den Lauf auf der Maschine des Maintainers (`make verify`): ein Merge über GitHub ohne diesen Lauf wird davon nicht aufgehalten — die Regelzeile sagt das |
| **5 Sperre** | der Vorgang kommt gar nicht erst zustande (Exit 2, überlebt jeden Permission-Mode) |

Die Stufe ist **keine** Wichtigkeit. RB-A1 ist die folgenreichste Regel dieser
Seite und steht auf 4, nicht auf 5 — weil ein Hook nicht prüfen kann, ob ein
Satz beobachtet wurde. Die Stufe sagt, **wie** eine Regel gehalten wird, nicht
wie sehr sie zählt.

**Zur Stufe 5 — der Sperre im Hook — gehört eine Warnung.** Ein Hook, der die falschen Vorgänge sperrt,
wird abgeschaltet — und dann sperrt er gar nichts mehr. Stufe 5 ist deshalb für
Vorgänge reserviert, die sich präzise benennen lassen: ein Schreibzugriff auf
einen Pfad, ein Kommando mit einem Ziel. Nicht für Urteile.

## 4 SYNC IMPACT — was eine Änderung dieser Seite auslöst

Diese Seite gilt in drei Repositories. Eine Änderung hier, die dort nicht
nachgezogen wird, ist schlimmer als keine Änderung: sie erzeugt zwei Fassungen
derselben Regel, und ab da beantworten zwei Dokumente dieselbe Frage
verschieden.

Deshalb: **jede Änderung erhöht `version:` und trägt einen Eintrag im
Änderungsverlauf (§7) mit genau vier Zeilen.**

| Zeile | Inhalt |
|---|---|
| `Geändert:` | die betroffenen IDs |
| `Tests:` | welche Erzwinger neu sind, umbenannt wurden oder wegfallen |
| `Agents/Hooks/Templates:` | was im Repo nachgezogen werden muss |
| `lakeswitch-ai:` | was dort nachzuziehen ist — oder „nichts" |

Ein Eintrag ohne eine der vier Zeilen ist ein Testfehler, keine Nachlässigkeit.

**Semver:** MAJOR = eine Regel entfernt oder ihre Bedeutung geändert · MINOR =
neue Regel · PATCH = Wortlaut oder Testname.

## 5 Die Regeln

### A — Agents

| ID | Regel | Stufe | Erzwingender Test/Gate | Gilt in |
|---|---|---|---|---|
| **RB-A1** | Ein Agent berichtet nur, was er in dieser Sitzung beobachtet hat; Nicht-Beobachtetes ist `UNKNOWN`, nie `NO`; jede Behauptung trägt `evidence:`; Proxys heißen Proxys; negative Antworten sind nicht symmetrisch; vor einem „liest nichts"-Urteil folgt er den Imports; er nimmt seine eigene Arbeit nie ab (§6) | 4 | `tests/test_regelwerk.py::test_rb_a1_clause_is_present_verbatim` | P L I |
| **RB-A2** | Read-only-Agents führen kein `Bash`, `Write` oder `Edit`; wer eine Shell hat, deklariert ihren Umfang; `permissions.deny` enthält mindestens Prod-Deploy, `bundle destroy`, Force-Push und `rm -rf` | 2 | `tests/test_agents.py::test_read_only_agents_have_no_bash` · `Ramp:agents-tool-scopes` | P L I |
| **RB-A3** | Eine selbst erklärte Verifikation ist keine: ein Verdikt gilt erst, wenn ein zweiter unabhängiger Leser oder ein Script es aus den Findings nachgerechnet hat | 2 | `Ramp:skill-outputs-transfer` | P L I |
| **RB-A4** | Ein schreibender Agent deklariert, wohin er schreiben darf — nie in den Entscheidungs-Baum, nie in seinen eigenen Abnahmebericht —, führt einen Abschnitt „was ein Mensch prüft" und liefert ein Ergebnis, in dem `UNKNOWN` vorkommen darf | 4 | `tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write` · `Ramp:agent-report-contract` | P L I |
| **RB-A5** | Wo ein Agent entscheidet, steht ein geschlossenes Vokabular, kein Freitext. Ein Freitextfeld lässt ihn das Ergebnis umdefinieren, statt es zu melden | 2 | `Ramp:closed-vocabulary` | P L I |
| **RB-A6** | Jedes Modell, das hier genannt wird, löst gegen einen deklarierten Endpunkt auf — mit Betreiber, Datenresidenz und Abrechnungsart. Kundencode geht nur an einen Endpunkt mit erklärter Residenz; Kundendaten an keinen. Nicht gelistet ist BLOCK, nicht „vermutlich in Ordnung" | 4 | `tests/test_model_endpoints.py`::test_every_agent_model_resolves_to_a_declared_endpoint · ::test_customer_code_never_reaches_an_endpoint_without_stated_residency · ::test_no_endpoint_is_cleared_for_customer_rows | P L I |

### H — Hooks

| ID | Regel | Stufe | Erzwingender Test/Gate | Gilt in |
|---|---|---|---|---|
| **RB-H1** | Auf einer Guard-Registrierung steht weder `\|\| true` noch `2>/dev/null`, und ein Guard-Script startet kein anderes Programm; Report-Hooks werden nicht stummgeschaltet | 4 | `tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer` | P L I |
| **RB-H2** | Ein Guard fällt geschlossen aus: fehlender Interpreter oder unlesbare Eingabe → Exit 2 mit Begründung auf stderr | 2 | `Ramp:hook-behaviour-tests` | P L I |
| **RB-H3** | Der Matcher ist ein Tool-Name; Argumente filtert ein Parser, nie `grep` in der Shell | 4 | `tests/test_hook_behaviour.py::test_guard_matchers_cover_tools_without_arguments` · `tests/test_hook_behaviour.py::test_guard_commands_delegate_argument_filtering` | P L I |
| **RB-H4** | Jedes Hook-Script ist registriert und jede Registrierung zeigt auf ein lauffähiges Script — bidirektional, auch in Vorlage und Skelett | 4 | `tests/test_hooks_registered.py::test_every_hook_script_here_is_registered` | P L I |

### G — Gates (Maschine)

| ID | Regel | Stufe | Erzwingender Test/Gate | Gilt in |
|---|---|---|---|---|
| **RB-G1** | Es gibt genau eine Gate-Liste. Der lokale Runner hält keine eigene | 4 | `tests/test_ci.py`::test_runner_holds_no_command_list_of_its_own · ::test_no_second_verification_workflow | P L I |
| **RB-G2** | Die Gate-Stufe folgt aus Signifikanz und Beweglichkeit: kritisch oder hoch und beide Seiten wandern per Commit → BLOCK; liegt die Gegenseite außerhalb → DRIFT mit Timer; mittel → DRIFT; niedrig → INFO | 2 | `Ramp:fehler-katalog-transfer` | P L I |
| **RB-G3** | Jeder DRIFT-Check hat einen Aufrufer am Timer **oder** einen deklarierten Grund. Ohne beides ist er ein Bericht, kein Gate | 4 | `tests/test_ci.py`::test_every_script_has_a_caller_or_a_declared_reason · ::test_drift_job_runs_on_schedule_and_dispatch_only · ::test_no_declared_reason_stands_for_a_script_that_has_a_caller | P L I |
| **RB-G4** | Jedes Gate hat einen Mutationstest: einen Lauf, der rot wird, wenn man das kaputtmacht, wovor das Gate schützt — oder einen Grund in der Sperrklinke, die nur schrumpfen darf | 4 | `tests/test_ci.py`::test_every_gate_step_has_a_mutation_test · ::test_the_mutation_ratchet_only_turns_one_way | P L I |
| **RB-G5** | Fehlender Input ist nicht „veraltet". Prüfer melden über das gemeinsame Vokabular, Schreiber über `check_verdict` — aktuell, veraltet, fehlend sind drei Zustände | 2 | `Ramp:kit-transfer` | P L I |
| **RB-G6** | `--check` ist ein deklariertes Flag; ein unbekanntes Flag ist ein Fehler und kein Lauf; `--check` schreibt nie | 2 | `Ramp:kit-transfer` | P L I |
| **RB-G7** | Eine leere Menge ist kein Ergebnis: jedes Gate behauptet seine Schlüsselmenge als nicht leer. Geprüft wird der Merge-Stand, nicht der Branch-Kopf. CI checks the merge candidate: the pull request's merge ref, and in a merge queue the merge group's ref. The ruleset makes the tested candidate the merged one: either by a merge queue that tests each group against the current target, or by requiring the branch to be up to date with its target before the merge. Ob das Ruleset das verlangt, misst nur die Maschine des Maintainers (Gate `ruleset`, `placement: writer`): wird die Einstellung abgeschaltet, hält das einen Merge über GitHub nicht auf, nur den nächsten lokalen `make verify` | 4 | `tests/test_ramp_valves.py`::test_the_valve_list_is_not_empty · `tests/test_regelwerk.py`::test_the_list_is_not_empty · `tests/test_ci.py`::test_the_verification_runs_against_the_merge_ref · `tests/test_ci.py`::test_merge_groups_run_the_gates_on_their_candidate · `tests/test_ci.py`::test_merge_groups_require_a_successful_summary · `tests/test_repo_settings.py`::test_merge_queue_supplies_freshness · `tests/test_repo_settings.py`::test_queue_supplier_is_measured_without_bypass · `tests/test_repo_settings.py`::test_queue_preserves_the_other_ruleset_requirements · `tests/test_repo_settings.py`::test_master_has_a_ruleset_with_required_checks | P L I |

### M — Human Gates

| ID | Regel | Stufe | Erzwingender Test/Gate | Gilt in |
|---|---|---|---|---|
| **RB-M1** | Ein Gate-Record durchläuft `DRAFT → IN_REVIEW → ACCEPTED → WITHDRAWN`, führt seine Geschichte mit und ist über den Hash seines Gegenstands gebunden: was nach der Signatur geändert wird, ist wieder unsigniert. Einen Zustand „abgenommen, aber ohne Unterschrift" gibt es nicht | 4 | `tests/test_gate_record.py`::test_accepted_is_derived_not_set · ::test_a_changed_subject_invalidates_the_signature · ::test_a_gate_with_a_missing_required_role_is_not_accepted · ::test_the_required_roles_match_the_governance_table · `Ramp:gate-record-validators` | P L I |
| **RB-M2** | Eine Signatur ist eine Zustimmung im Pull Request, transkribiert von einem Werkzeug, das nicht urteilen kann. Wer zustimmt, ist weder Autor noch letzter Pusher. Hält eine Person unter einem GitHub-Konto alle Rollen, ist die Zustimmung ihr Merge — durch sie selbst oder durch einen Agenten auf ihre ausdrückliche Bitte, nachdem er wiederholt hat, was der Pull Request entscheidet. Diese Ausnahme ist eine Regel, kein Beweis, und endet, sobald Agenten unter eigener Identität arbeiten | 2 | `Ramp:signature-transcription` | P L I |
| **RB-M3** | Ein abgenommener Contract setzt eine adversariale Quellverifikation voraus — jemand hat versucht, ihn zu widerlegen, und es nicht geschafft | 2 | `Ramp:adversarial-record` | P L I |
| **RB-M4** | Das Reconciliation-Ergebnis hat einen benannten Unterzeichner, und jede Toleranz trägt ihre Begründung. Eine nackte Prozentzahl ist keine Schwelle, sondern eine Vermutung | 2 | `Ramp:human-gates-transfer` | P L I |
| **RB-M5** | Alle Gates einer Liefereinheit schließen **vor** der Liefereinheit. Die Grenze ist keine Warteschlange. Die Reihenfolge selbst ist der Mechanismus: Protokoll vor Ergebnis, Duplikat-Befund vor Deduplizierung, Erwartung vor Verdikt, Generalprobe vor dem ersten Lauf | 2 | `Ramp:boundary-before-close` | P L I |
| **RB-M6** | Die Branch-Regeln werden aus dem Repository heraus behauptet und fordern, was ein Konto halten kann: Pull Request erforderlich, geforderte Prüfung `verify` (der Job, der die Gate-Liste fährt, gebunden an GitHub Actions), kein Force-Push, kein Löschen, kein Bypass. Die zweite Zustimmung — Code-Owner-Review und Zustimmung nicht vom letzten Pusher — kehrt zurück, sobald eine zweite Identität existiert, etwa eine GitHub App. Eine unerreichbare Verwaltungs-Schnittstelle ist BLOCK, nicht grün. Gemessen nur auf der Maschine des Maintainers (Gate `ruleset`, `placement: writer`): ein Merge über GitHub ohne lokalen `make verify` wird davon nicht blockiert | 4 | `tests/test_repo_settings.py`::test_master_has_a_ruleset_with_required_checks · ::test_an_unreachable_api_is_not_a_pass | P L I |
| **RB-M7** | Die Eigentümer-Datei deckt jeden Entscheidungs-Pfad ab Tag eins — mit einer **eigenen** Zeile, die eine Person aus der Rollenliste in `provenance.yaml` nennt. Ein Auffangeintrag benennt niemanden für einen Pfad, sondern jemanden für alles; eine Rollenliste ohne Entscheidungs-Pfad ist ein Fehler | 4 | `tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path` | P L I |
| **RB-M8** | Rollen sind Rollen. Der Roster löst Rolle auf Handle auf, nie umgekehrt; eine unbesetzte Rolle ist ein sichtbarer Befund mit Fälligkeit, keine Leerstelle | 2 | `Ramp:owner-roles-here` | P L I |

### P — Provenienz

| ID | Regel | Stufe | Erzwingender Test/Gate | Gilt in |
|---|---|---|---|---|
| **RB-P1** | Jedes Artefakt nennt seine Klasse und die Hand, die es erzeugt hat; abgenommene Klassen nennen zusätzlich, wer abgenommen hat und wann; maschinell gerenderte nennen ihren Generator und die Prüfsumme ihrer Eingaben | 2 | `Ramp:provenance-validators` | P L I |
| **RB-P2** | Klasse und Verzeichnis entsprechen einander eins zu eins, und die Karte steht neben dem Prüfer, nicht in ihm. Jede aktive Ebene hat einen Eintrag | 2 | `Ramp:provenance-validators` | P L I |
| **RB-P3** | Generierte Blöcke tragen ihre Marker samt Eingabe-Prüfsumme, die CI rendert neu und vergleicht; außerhalb steht keine handgetippte Bestandszahl. **Was gegen einen Fehler schützen soll, wird bei jedem Lauf erzeugt und geprüft — oder gar nicht geführt** | 2 | `ci.yml#export-identity` · `Ramp:kit-transfer` | P L I |
| **RB-P4** | Commits auf Entscheidungs-Pfaden, die in der Historie nach dem Anker-Commit liegen und am oder nach dem Datum des Ankers (00:00 UTC, Autorenzeit) verfasst wurden, tragen eine echte Identität aus der Rollenliste (oder die des Runners `stage2-runner`, oder GitHubs Merge-Identität, wenn der Autor in der Rollenliste steht), und ein Commit des Runners trägt einen Assistenz-Trailer (`Assisted-by`); die CI lehnt Verstöße ab | 4 | `tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` | P L I |
| **RB-P5** | Der Verlauf ist append-only und wird nie ohne sein Datum zitiert. Ein Befundblock ist unveränderlich; Widerspruch kommt darunter, nie hinein | 4 | `tests/test_feedback_channel.py`::test_handover_records_are_immutable · `tests/test_provenance.py`::test_journal_is_never_cited_without_a_date | P L I |
| **RB-P6** | Alle übrigen Commits tragen eine echte Identität, und jeder Commit, zu dem ein Assistent beigetragen hat, trägt den entsprechenden Trailer — auch auf Entscheidungs-Pfaden unter einer Identität der Rollenliste, wo keine Prüfung den Beitrag sehen kann, und je beitragendem Modell einer in einem Commit des Runners | 2 | `Ramp:commit-identity` | P L I |

### S — Struktur

| ID | Regel | Stufe | Erzwingender Test/Gate | Gilt in |
|---|---|---|---|---|
| **RB-S1** | Das Instruktionsbudget ist eine Grenze, keine Empfehlung: eine Instruktionsdatei (`AGENTS.md`, keine `CLAUDE.md` daneben), eine Obergrenze. Das README wird nie importiert | 4 | `tests/test_entry_points.py`::test_agents_md_is_the_only_instruction_file · ::test_instruction_file_is_under_200_lines · ::test_readme_is_never_imported | P L I |
| **RB-S2** | Prozeduren leben in Skills, Erklärungen in der Dokumentation hinter einem generierten Index, bereichsgebundene Regeln in pfadgebundenen Regeldateien | 2 | `Ramp:procedures-in-skills` | P L I |
| **RB-S3** | Eine Seite hat genau einen Aussagetyp; nur Referenz-Seiten werden aus Instruktionsdateien zitiert | 2 | `Ramp:doc-type` | P L I |
| **RB-S4** | Jede Wissensseite nennt ihren Eigentümer und wann sie zuletzt geprüft wurde; eine abgekündigte Seite ist nur noch ein Zeiger; Ablösungen sind gegenseitig verlinkt | 2 | `Ramp:freshness-per-page` | P L I |

## 6 RB-A1 im Wortlaut

Dieser Absatz ist **normativ und wird kopiert, nicht nacherzählt.** Er steht
byte-gleich in jeder Agent-Definition dieses Repositories und in der
gemeinsamen Klausel von lakeswitch-ai; `tests/test_regelwerk.py` vergleicht ihn.

Der Grund für die Byte-Gleichheit ist nicht Pedanterie. Vierzehn leicht
verschiedene Fassungen wären vierzehn Regeln, und die Unterschiede fielen
niemandem auf — weil jede einzelne für sich richtig klingt.

> **Evidence contract.** Report only what you observed in this session: a run, a deploy, a count, or a verdict you did not execute or read yourself does not exist for the purpose of your report. Anything you could not observe is `UNKNOWN`, never `NO` — a missing artefact, an unreachable endpoint or an empty result set is a fact about your observation, not about the world. Every claim carries `evidence:` naming the file, symbol, command or statement id it rests on; a proxy — a metadata call instead of a data read, a step conclusion instead of a job result, a list price instead of an invoice — must be named as a proxy inside the claim itself. Negative answers are not symmetric: `NOT_FOUND`, a permission error and "does not exist" are three different findings and are reported as three. Before you judge that code "reads nothing" or "touches nothing", follow its imports and includes. You never accept, pass or sign your own work: the verdict is computed from the findings by a validator, and a human signs it.

Vier Teile, einzeln referenzierbar:

| Teil | Satz | Woher der Befund stammt |
|---|---|---|
| **(a) nur Beobachtetes** | 1–2 | ein Reconciliation-Bericht, der sich bei sechs von sechs selbst abnahm (F-A-14); vier erfundene Messungen in einer Sitzung (F-A-42) |
| **(b) Proxys heißen Proxys** | 3 | eine Sonde, die eine Metadaten-Schnittstelle befragte und „erreichbar" meldete (F-A-41) |
| **(c) Negative sind nicht symmetrisch** | 4 | eine erfundene Aufgabe, entstanden aus einem `NOT_FOUND` (F-A-43); drei verschiedene Negativ-Antworten, als eine berichtet (F-B-16) |
| **(d) den Imports folgen** | 5 | ein flacher Suchlauf, der Lesezugriffe in importierten Modulen übersah (F-A-46) |

## 7 Änderungsverlauf

Append-only. Jeder Eintrag trägt die vier Pflichtzeilen aus §4.

### 13.0.0 — 2026-12-09

**RB-P4** is bounded by the anchor's date as well as by the anchor commit: a
commit after the anchor is checked only when its author time, in UTC, falls on
or after 00:00 UTC of the `date` the anchor record carries. A branch that
forked before the anchor no longer fails for commits made before the rule was
adopted; every commit authored on or after that day is checked as before
(maintainer, 2026-12-08, decisions.md Q-1 of `identity-window-from-anchor-date`).
The author time can be set by hand, so a commit whose author date was moved
before that day is not checked: the boundary guards against oversight, not
against intent, and this limit is accepted.
The anchor record's `date` becomes binding: it must be an unquoted date equal to
the UTC day of the anchor commit's committer time, and a record without it, or
with another day, is a named fault, never a whole or an empty window. A missing,
malformed or impossible `date` is refused wherever the record is read, before
any skip, a shallow clone and a branch without the anchor included. Only the
comparison of the recorded day with the anchor commit's own day needs the
anchor: in a shallow clone or on a branch that does not contain the anchor,
RB-P4 skips with its named reason and that comparison is not made there.

MAJOR, because the set of commits RB-P4 promises to check changes.

- **Geändert:** RB-P4 — its wording names both boundaries, the commits after the anchor commit and the anchor's date. No id changed, none removed
- **Tests:** `tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` reads the dated window; the anchor-date cases stand in `tests/test_adoption.py` and `tests/test_repo_settings.py`
- **Agents/Hooks/Templates:** `scripts/adoption.py` reads and validates the anchor's `date`; `decisions/adoption.yaml` is unchanged (it already carries the date)
- **lakeswitch-ai:** before taking this update, add `date: <the anchor commit's committer day, UTC>` to the `commit_identity_anchor` record in `decisions/adoption.yaml`; an anchor without a date, the plain commit string included, is refused with that instruction. A date already recorded there must equal the anchor commit's committer day in UTC; where it differs (a local-time day, for example), correct it with this update

### 12.0.0 — 2026-12-07

**RB-M7** moves from level 2 to 4: a new test reads the decision paths from
`provenance.yaml` (exactly `human-decided`) and the roster handles there, and
rejects a CODEOWNERS file without an own, effective entry for each such path
with a roster owner. A later line over a decision path may name the same owner
(maintainer, 2026-12-06, decisions.md Q-4). The valve `codeowners-here` closes.

MAJOR, because the promise of enforcement changes.

- **Geändert:** RB-M7 — level 2 → 4, names its enforcer; its wording now says what the check holds: the own line names a handle from the roster in `provenance.yaml`, and a provenance map without a decision path fails. No id changed, none removed
- **Tests:** `tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path` added; the valve `codeowners-here` in `scripts/ramp_valves.py` is closed; `tests/test_regelwerk.py::test_a_level_four_rule_without_an_enforcer_is_caught` now takes RB-M8 with `Ramp:owner-roles-here` as its mutation victim instead of RB-M7
- **Agents/Hooks/Templates:** `.github/CODEOWNERS` added with an own entry per decision path; `templates/repo-settings.md` tells an instance to set its roles first and then write its owners file from that roster
- **lakeswitch-ai:** the test travels with the kit; the kit probe writes its own roster with another handle (decisions.md Q-2), so a receiving repository is checked against its own `provenance.yaml`

### 11.0.0 — 2026-12-05

**RB-P4** is narrowed to commits on decision paths and moves from level 2 to 4: a new test
reads the history after a fixed anchor and rejects an identity outside the
roster or a runner commit without an assistant trailer. The new **RB-P6** keeps
all other commits at level 2 behind the ramp `commit-identity`, and with them the
trailer of an assistant that contributed under a roster identity: no check can
see that contribution, so RB-P4 does not promise it (phase-6 row F-1). RB-P4
checks that a runner commit carries an assistant trailer; one trailer per
contributing model stays in RB-P6, since the check cannot count the models
(phase-6 round 2, row F-1).

MAJOR, because the meaning of RB-P4 changes.

- **Geändert:** RB-P4 — narrowed to decision paths, level 2 → 4; RB-P6 added for the remainder at level 2. No id removed
- **Tests:** `tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` added; the ramp `commit-identity` now covers the remainder only
- **Agents/Hooks/Templates:** the runner's checkpoint commits carry one `Assisted-by` trailer per model; the anchor stands in `decisions/adoption.yaml`, set by the maintainer
- **lakeswitch-ai:** LakeSwitch sets its own anchor in its `decisions/adoption.yaml`; until then the check skips with a named reason

### 10.0.0 — 2026-12-04

**RB-H1** and **RB-H3** move from level 2 to 4. RB-H1 now forbids a guard script
to start another program (maintainer, 2026-12-04), because a silencer inside such
a call can be written in too many ways to search for. **RB-H2** stays at level 2
behind its valve.

MAJOR, because the meaning of RB-H1 and the promise of enforcement change.

- **Geändert:** RB-H1, RB-H3 — level 2 → 4; RB-H1 reworded. RB-H2 unchanged. No id changed, none removed
- **Tests:** `tests/test_hook_behaviour.py` added; the valve `hook-behaviour-tests` now waits for the RB-H2 test only
- **Agents/Hooks/Templates:** no hook, agent or template changes; all four guard modules already hold
- **lakeswitch-ai:** LakeSwitch checks its own guard registrations; the test stays `bestand` and does not travel with the kit

### 9.0.1 — 2026-12-04

- **Geändert:** RB-A2 remains level 2; partial enforcement names `tests/test_agents.py::test_read_only_agents_have_no_bash` and retains `Ramp:agents-tool-scopes` for the remaining obligations.
- **Tests:** `tests/test_agents.py::test_read_only_agents_have_no_bash` added for the five identified read-only agents.
- **Agents/Hooks/Templates:** No definitions, hooks or templates change.
- **lakeswitch-ai:** keine Nachführung nötig — Enforcer prüft Framework-Agenten unter .claude/agents/; der Test bleibt hier, bis das Kit ihn mitliefert

### 9.0.0 — 2026-12-01

**RB-H4** moves from level 2 to 4. A new test reads every hook registration of
the four hosts (Claude Code project and user settings, Antigravity, Codex) and
the tracked Git hooks, compares them with a pinned inventory, and checks that
every hook script is registered or a declared helper and every target runs.

MAJOR, because the promise of enforcement changes: `make verify` holds the rule
from now on, not a second look.

- **Geändert:** RB-H4 — level 2 → 4; enforcer `Ramp:hooks-registered-tests` replaced by `tests/test_hooks_registered.py::test_every_hook_script_here_is_registered`; the valve `hooks-registered-tests` is closed, not silently removed. No id changed, none removed
- **Tests:** `tests/test_hooks_registered.py` added, with planted-fault tests on fixture trees for each registration form
- **Agents/Hooks/Templates:** no hook changed; no template or skeleton holds hooks, and the test fails if `templates/` or `skeleton/` gains one
- **lakeswitch-ai:** LakeSwitch adds the same check for its own hook locations; the test stays `bestand` and does not travel with the kit

### 8.0.0 — 2026-11-30

**RB-A4** moves from level 2 to 4 for its first obligation. Every agent
definition that carries a write-capable tool declares in its front matter
(`writes:`) where it may write, and a guard test holds the form: no
unrestricted entry, no entry into a decision path or `plans/changes/`.

MAJOR, because the promise of enforcement changes for the write declaration.
The rest of the row (the section „was ein Mensch prüft", a result that may be
`UNKNOWN`, never landing in its own acceptance report) is not enforced yet and
stays under the new valve `agent-report-contract`, following the RB-M1
precedent of a level-4 row with a remaining valve.

- **Geändert:** RB-A4 — level 2 → 4; enforcer `Ramp:agent-writes-allowlist` replaced by `tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write` plus the new valve `Ramp:agent-report-contract` (due 2026-12-31); the valve `agent-writes-allowlist` is closed, not silently removed. No id changed, none removed
- **Tests:** `tests/test_agents.py` added; in `tests/test_regelwerk.py`, `test_a_level_four_rule_without_an_enforcer_is_caught` takes RB-M7 with `Ramp:codeowners-here` as its mutation victim instead of RB-A4
- **Agents/Hooks/Templates:** the four write-capable definitions gain `writes:` — `code-generation-orchestrator`, `entity-builder` and `reconciliation-orchestrator` `[src/, tests/]`, `entity-deployer` `none`
- **lakeswitch-ai:** LakeSwitch adds the same guard over its own agent definitions; the test stays `bestand` and does not travel with the kit

### 7.0.0 — 2026-11-18

**RB-A1** moves from level 2 to 4. The clause comparison already ran in
`tests/test_regelwerk.py::test_rb_a1_clause_is_present_verbatim`, over every
agent definition; the valve, by contrast, named a file that never existed. The
test was there; the assignment was missing.

MAJOR, because the promise of enforcement changes: a run holds the rule from
now on, not a second look.

- **Geändert:** RB-A1 — level 2 → 4; enforcer `Ramp:agents-evidence-contract` replaced by `tests/test_regelwerk.py::test_rb_a1_clause_is_present_verbatim`; the valve `agents-evidence-contract` is closed, not silently removed. No id changed, none removed
- **Tests:** no new test — the existing clause comparison becomes the named enforcer; `tests/test_ramp_valves.py` unchanged
- **Agents/Hooks/Templates:** the nine Markdown definitions already carry the clause byte-identically, and the test holds them. When the Codex definitions under `.codex/agents/*.toml` land, the enforcer must grow a TOML branch: they embed the clause in `developer_instructions`, and the current paragraph parser reads Markdown only. That extension belongs to the change that commits them, so section 6 does not claim more than the test measures
- **lakeswitch-ai:** nothing; the clause travels with the kit transfer

### 6.0.0 — 2026-10-30

**RB-G7** accepts a merge queue as the freshness requirement. Updating every
behind branch before its merge changed the heads against which merges were
armed and cost one CI run per merge (eight sequential merges on 2026-10-30).
A merge queue tests each group on GitHub's merge candidate against the
current `main` and merges exactly that. Decided by the maintainer on
2026-10-28 (change `merge-queue`, bead `coding-harness-eh42`). The rule text
takes effect with the merge of its decision pull request; the queue itself is
switched on afterwards, by a separate step on GitHub, and until then the
up-to-date alternative carries RB-G7.

MAJOR, because §4 says so: the rule's meaning changes — freshness may now come
from either of two alternatives, and CI must also run on merge groups.

- **Geändert:** RB-G7 — its second and third sentences: CI checks the pull request's merge ref and, in a queue, the merge group's ref; freshness comes from a merge queue or from the up-to-date requirement. enforcers extended by `tests/test_ci.py::test_merge_groups_run_the_gates_on_their_candidate`, `tests/test_ci.py::test_merge_groups_require_a_successful_summary`, `tests/test_repo_settings.py::test_merge_queue_supplies_freshness`, `::test_queue_supplier_is_measured_without_bypass` and `::test_queue_preserves_the_other_ruleset_requirements`; level (4) and scope unchanged. No id changed, none removed
- **Tests:** `tests/test_repo_settings.py` accepts either alternative, holds a queue-only ruleset to the same fail-closed bypass measurement, and keeps every other floor requirement; `tests/test_ci.py` requires the `merge_group` trigger and the gate and summary jobs to run on it
- **Agents/Hooks/Templates:** `prompts/07-commit.md`, "The merge", admits to the queue when it is active and keeps the branch update only for the strict alternative; `templates/repo-settings.md` describes both alternatives; `docs/governance/quality-gates.md` explains MG-2 for both; `docs/WORKFLOW.md`, "Pull requests stay mergeable", has the queue admission procedure, and its one-line summary in `AGENTS.md` names the queue
- **lakeswitch-ai:** nothing required — its ruleset still meets RB-G7 by the up-to-date alternative; adopting the queue there is a follow-up for that repository, not done here

### 5.0.0 — 2026-10-08

**RB-G7** prüft den Merge-Stand jetzt ganz. Die CI prüft den Merge-Ref des
Pull Requests (`refs/pull/N/merge`). Das allein reichte nicht: er wird
berechnet, wenn die CI läuft, und bewegt sich `main` vorher, bleibt `verify`
grün für einen Merge gegen ein älteres `main`. Darum verlangt das Ruleset
jetzt, dass ein Branch vor dem Merge auf dem Stand seines Ziels ist.
Entschieden vom Maintainer am 2026-10-08 (Änderung `rb-g7-merge-freshness`,
Bead `coding-harness-34z`).

MAJOR, weil §4 es so vorschreibt: die beiden Sätze der Regel bleiben, aber
sie verlangt mehr als vorher — jedes Repository, in dem sie gilt, braucht
die Ruleset-Einstellung „Require branches to be up to date before merging".

- **Geändert:** RB-G7 — zwei Sätze angefügt (was CI und Ruleset prüfen, und dass nur die Maschine des Maintainers misst, ob das Ruleset es verlangt — §3, Stufe 4); Erzwinger um `tests/test_ci.py::test_the_verification_runs_against_the_merge_ref` und `tests/test_repo_settings.py::test_master_has_a_ruleset_with_required_checks` ergänzt, `Ramp:merge-freshness` entfällt; Stufe (4) und Geltung unverändert. Keine ID geändert, keine entfernt
- **Tests:** neu `tests/test_ci.py::test_the_verification_runs_against_the_merge_ref` samt eingepflanzten Fehlern; `tests/test_repo_settings.py` verlangt als sechste Anforderung den aktuellen Branch (`strict_required_status_checks_policy`), gemessen im Gate `ruleset` auf der Maschine des Maintainers, nicht in der gehosteten CI; `tests/test_ramp_valves.py` nennt kein einzelnes Ventil mehr. Das Ventil `merge-freshness` ist geschlossen, nicht still gestrichen
- **Agents/Hooks/Templates:** `prompts/07-commit.md`, „The merge", hat einen Schritt für einen Branch, der hinter seiner Basis liegt; `docs/governance/quality-gates.md` sagt unter den Maschinen-Gates, warum der geprüfte Merge-Ref der gemergte ist
- **lakeswitch-ai:** nichts — das Ruleset dort („lakeswitch floor", gelesen am 2026-10-08) verlangt den aktuellen Branch bereits, und seine Workflows checken ohne `ref:` aus

### 4.0.0 — 2026-10-06

**RB-M6** fordert, was ein Konto halten kann. Maintainer, Agenten und jedes
Token handeln hier unter demselben GitHub-Konto, und GitHub lässt niemanden
den eigenen Pull Request freigeben — Code-Owner-Review und „Zustimmung nicht
vom letzten Pusher" waren so nie erfüllbar. Seit dem 2026-10-05 trägt `main`
ein Ruleset mit genau dem, was ein Konto halten kann; die Regel fordert jetzt
genau das und behauptet es gegen das echte Ruleset. Die zweite Zustimmung
kehrt zurück, sobald eine zweite Identität existiert — der Upgrade-Pfad aus
ADR 0008. Entschieden vom Maintainer am 2026-10-05 (Änderung
`rb-m6-one-account`, Bead `coding-harness-bma`).

MAJOR, weil §4 es so vorschreibt: die Regel fordert anderes als vorher.

- **Geändert:** §3, Stufe 4 — ein `writer`-Gate blockiert nur den Lauf auf der Maschine des Maintainers, und die Regelzeile sagt das (Maintainer, 2026-10-06, zum Befund F-2 der Änderung). RB-M6 — Wortlaut neu, Stufe 2 → 4, Erzwinger um `::test_an_unreachable_api_is_not_a_pass` ergänzt, `Ramp:ruleset-assert` entfällt; Geltung unverändert. Keine ID geändert, keine entfernt
- **Tests:** neu `tests/test_repo_settings.py`. Das echte Ruleset liest das Gate `ruleset` (`decisions/gates.yaml`, `placement: writer`): GitHub zeigt die Bypass-Liste nur dem, der das Ruleset ändern darf, also misst `make verify` auf der Maschine des Maintainers, nicht die gehostete CI. Das Ventil `ruleset-assert` ist geschlossen, nicht still gestrichen: die Behauptung, auf die es wartete, läuft jetzt
- **Agents/Hooks/Templates:** nichts. `docs/WORKFLOW.md` sagt, dass `tests/test_repo_settings.py` jetzt existiert, sein Container-Zaun noch nicht
- **lakeswitch-ai:** das Ruleset dort („lakeswitch floor", gelesen am 2026-10-06) fordert Pull Request, `verify`, kein Force-Push, kein Löschen und keinen Bypass, bindet `verify` aber nicht an GitHub Actions; diese Bindung setzt der Maintainer dort in GitHub nach

### 3.0.0 — 2026-09-30

**RB-M2** bekommt eine Ausnahme für den Fall, der hier der einzige ist: eine
Person hält unter einem GitHub-Konto alle Rollen. Sie ist Autorin und letzte
Pusherin jedes Pull Requests, und GitHub lässt niemanden den eigenen Pull
Request freigeben — die Regel war so nie erfüllbar. Die Zustimmung ist dann
ihr Merge, selbst ausgeführt oder auf ihre ausdrückliche Bitte von einem
Agenten, der vorher wiederholt, was der Pull Request entscheidet. Entschieden
am 2026-09-30 zusammen mit „kein Signieren in Coding Harness, der Merge
bestätigt" (Änderung `harness-decide-adr`, Pull Request #54; `AGENTS.md`
Hausregel 8).

MAJOR, weil §4 es so vorschreibt: die Ausnahme ändert, was die Regel
bedeutet, auch wenn ihr erster Satz stehen bleibt.

- **Geändert:** RB-M2 — Ausnahme für eine Person unter einem Konto angefügt. Stufe (2), Erzwinger (`Ramp:signature-transcription`) und Geltung unverändert; keine ID geändert, keine entfernt
- **Tests:** keine neuen, keine umbenannten, keine entfallenen. Die Merge-Bremse, auf die die Ausnahme sich stützt, halten `tests/test_merge_guard.py` und die Nachfrage-Regeln in `.claude/settings.json` (Pull Request #54)
- **Agents/Hooks/Templates:** nichts nachzuziehen — `AGENTS.md` Hausregel 8, `prompts/07-commit.md` und die Pull-Request-Vorlagen unter `.github/` sagen es bereits seit #54
- **lakeswitch-ai:** nichts, solange LakeSwitch mit signierten Commits entscheidet (Gate M-30); die Ausnahme gilt dort erst, wenn LakeSwitch auf den Merge als Bestätigung umstellt

### 2.0.0 — 2026-09-19

Dieses Repository hat das Regelwerk aus dem Ursprungs-Korpus geerbt — samt
Erzwinger-Verweisen auf Tests, die dort leben, nicht hier. Die 2ee-Triage hat
je Regel gemessen: **existiert der benannte Erzwinger in diesem Repo?** Diese
Fassung ist das Ergebnis des Mappings (Bead `coding-harness-2ee`, Welle 2):

- **Geändert:** Stufen verschoben — RB-A1, RB-A2, RB-A3, RB-H1–H4, RB-G2, RB-G5, RB-G6, RB-M4, RB-M7, RB-M8, RB-P1, RB-P2, RB-P3 stehen jetzt auf 2, je mit datiertem Ventil, dessen Prädikat die Arbeit misst (*existiert der benannte Test?*). Erzwinger neu gezeigt — RB-G7 auf `tests/test_ramp_valves.py` und die Regel-Liste selbst, RB-M1 auf `tests/test_gate_record.py` plus Ventil, RB-P5 auf die Unveränderlichkeits-Prüfung plus Ventil, RB-P3 auf `ci.yml#export-identity` als Teil-Erzwinger plus Ventil. Keine ID geändert, keine entfernt, kein Regeltext geändert
- **Tests:** neu `tests/test_ramp_valves.py` (RB-G7) und `tests/test_entry_points.py` (RB-S1, Bead `21f`); `scripts/ramp_valves.py` führt dreizehn neue Ventile mit Frist. Kein bestehender Test geändert
- **Agents/Hooks/Templates:** nichts. RB-A1 §6 bleibt unverändert — sein Verbatim-Vergleich wartet auf die Agent-Definitionen (Cluster D der 2ee-Triage); die Regel steht deshalb solange auf 2
- **lakeswitch-ai:** die Erzwinger, die im Ursprungs-Repo leben (Skill-Outputs, Human-Gates, Export-Schemas, Evidence-Pipeline, Repo-Settings), reisen mit dem Kit-Transfer; die Ventile `skill-outputs-transfer`, `human-gates-transfer`, `kit-transfer` und `fehler-katalog-transfer` nennen die Frist

MAJOR, weil sich die Durchsetzungs-Zusage ändert: siebzehn Regeln, die hier
behauptet hatten, eine Maschine halte sie, sagen jetzt ehrlich, dass ein Mensch
hinsieht — bis der benannte Test existiert oder die Frist fällt.

### 1.1.0 — 2026-09-08

**RB-A6** kommt hinzu: wo ein Modell läuft und was es sehen darf, stand bis
heute nirgends normativ. `docs/WORKFLOW.md` regelt, *welches* Modell je Phase
läuft — nicht, bei wem es läuft, unter welcher Datenresidenz und auf wessen
Rechnung. Die Deklaration steht in `model-endpoints.yaml`; nicht gelistet ist
BLOCK.

Die Residenzauflage ist als **Zulassungsliste** gefasst, nicht als Verbotsliste:
verlangt wird eine erklärte Residenz, nicht die Abwesenheit bestimmter Anbieter.
Eine Verbotsliste altert mit jedem neuen Anbieter, eine Zulassungsliste nicht.

MINOR, weil §4 es so vorschreibt: eine neue Regel hebt die Nebenversion. Der
erste Anlauf am 2026-09-08 trug die Regel ein und ließ die Version stehen — und
`test_regelwerk.py` blieb grün, weil es nur prüft, ob zur *deklarierten* Version
ein Eintrag existiert. Es fand den alten. Eine Prüfung, die die Änderung nicht
sehen kann, für die sie geschrieben wurde.

- **Geändert:** RB-A6 kommt hinzu. Keine bestehende ID geändert, keine entfernt, keine Stufe verschoben
- **Tests:** neu `tests/test_model_endpoints.py` mit den drei in der Regel benannten Erzwingern, dazu `::test_every_model_in_the_routing_table_resolves` und `::test_every_model_in_a_phase_prompt_resolves`. Kein bestehender Test fällt weg
- **Agents/Hooks/Templates:** `templates/run-log/run-log-schema.yaml` nannte `claude-opus-4`, das in keinem Endpunkt steht — auf `claude-opus-5` gezogen. Die sechzehn Agent-Definitionen lösen auf; dass vierzehn davon eine ältere Generation pinnen als `docs/WORKFLOW.md` routet, ist ein eigener Vorgang
- **lakeswitch-ai:** nichts. Dort läuft kein Modell aus diesem Repo; die Regel gilt dort, sobald es eines tut

### 1.0.1 — 2026-08-14

Das Zielrepositorium heißt jetzt **LakeSwitch AI**. Geändert hat sich ein Name,
keine Regel: keine ID, kein Regeltext, keine Stufe, kein Erzwinger. Der Eintrag
steht hier trotzdem, weil §4 ihn verlangt — eine Seite, die ihre eigene
Änderungspflicht bei der ersten unbequemen Gelegenheit übergeht, ist keine
normative Seite mehr.

Nicht mitgezogen wurden die Verlaufs-Dokumente unter `docs/journal/`. Sie
tragen den alten Namen weiter, und das ist richtig so: sie beschreiben einen
Stand zu einem Zeitpunkt, an dem das Repositorium anders hieß. Wer sie
umschriebe, vernichtete die Antwort auf die Frage, was wann galt (RB-P5).

- **Geändert:** keine Regel-ID. Nur der Name des Zielrepositoriums in `adopted_by`, in `lakeswitch_ref`, in der Referenzform `lakeswitch:<pfad>` aus §2 und in der Pflichtzeile aus §4
- **Tests:** `tests/test_regelwerk.py` erwartet die neuen Namen (Frontmatter-Schlüssel, Präfix `lakeswitch:`, Pflichtzeile `**lakeswitch-ai:**`). Kein Test kommt hinzu, keiner fällt weg
- **Agents/Hooks/Templates:** nichts. RB-A1 §6 ist unverändert — der Wortlaut der Klausel nennt kein Produkt, und genau deshalb überlebt er eine Umbenennung
- **lakeswitch-ai:** das Repository existiert seit dem 2026-08-14 privat unter diesem Namen. Die englische Fassung unter docs/reference/rules.md steht weiter aus

### 1.0.0 — 2026-08-14

Erstfassung. Die Regeln sind nicht neu — sie standen verstreut in ADRs, in
`AGENTS.md`, in Hook-READMEs, in Agent-Definitionen und in Testdocstrings. Neu
ist, dass sie **an einer Stelle** stehen und dass **jede** von ihnen sagt, wer
sie hält.

Der unbequeme Teil dieser Fassung ist die Spalte „Stufe": von den 33 Regeln
stehen zehn auf Stufe 2. Sie gelten, aber nichts fällt um, wenn jemand sie
bricht. Das ist keine Nachlässigkeit, sondern der gemessene Zustand — und jede
dieser zehn trägt ein Ventil mit Datum, dessen Bedingung **nicht** der Bestand
ist, sondern die Arbeit daran: *existiert der benannte Erzwinger?* Schreibt
jemand den Test, wird das Ventil fällig, und
`tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` verlangt, dass
die Regel hier hochgestuft wird. So kann „vorläufig nur Konvention" nicht der
Dauerzustand werden, der es sonst immer wird.

- **Geändert:** alle — alle 33 IDs der Familien A (fünf), H (vier), G (sieben), M (acht), P (fünf) und S (vier)
- **Tests:** `tests/test_regelwerk.py` und `tests/test_ci.py`::test_every_gate_step_has_a_mutation_test sind neu; `scripts/ramp_valves.py` führt dreizehn Regel-Ventile mit Frist. Kein bestehender Test ändert sich — die Erzwinger existierten bereits, sie hatten nur keine Liste, die sie einer Regel zuordnet
- **Agents/Hooks/Templates:** nichts. RB-A1 §6 steht bereits byte-gleich in allen vierzehn Agent-Definitionen (seit PR #88); dieser Eintrag macht die Quelle normativ, nicht den Text neu
- **lakeswitch-ai:** die englische Fassung unter docs/reference/rules.md wird aus denselben IDs gerendert. Steht noch aus — das Repository existiert zum Zeitpunkt dieser Fassung nicht

## 8 Verwandte Seiten

- [Quality Gates](quality-gates.md) — was HG-1…HG-4 und MG-0…MG-3 bedeuten und wer unterschreibt
- [Gate catalog](gate-catalog.md) — the declared machine gates, their execution and enforcement metadata, and the existing rule for enabling a gate
- [Fehler-Katalog](fehler-katalog.md) — die Befunde, aus denen diese Regeln entstanden sind
- [Component Guardrails](component-guardrails.md) — die Leiter aus §3 und was eine Kontrolle kostet
- [ADR-027](../adr/027-evidenz-und-provenienz.md) · [ADR-028](../adr/028-gate-und-guard-design.md)
