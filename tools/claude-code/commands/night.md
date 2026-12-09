---
description: Startet das Nacht-Profil in einem neuen Terminal-Fenster, mit der Startnachricht als erstem Prompt.
argument-hint: <Startnachricht>
disable-model-invocation: true
---

Starte das Nacht-Profil in einem neuen Terminal. `$ARGUMENTS` ist die
Startnachricht — sie wird der erste Prompt der neuen Sitzung.

Die Nachricht ist Daten, nie Shell-Text. Prüfe zuerst:

- Es gibt eine nichtleere Startnachricht. Fehlt sie oder ist sie leer, antworte
  mit der Benutzung unten und öffne kein Fenster.
- Der Aufruf läuft in einem Checkout, den die Nacht-Liste trägt. Das prüft das
  Skript selbst am Origin des Arbeitsverzeichnisses; außerhalb antwortet es mit
  der Erklärung und öffnet kein Fenster.

```text
usage: /night <Startnachricht>
```

Andernfalls führe den folgenden Aufruf aus. Setze die Nachricht unverändert
zwischen die Zeilen mit `NIGHT_MESSAGE`. Falls die Nachricht eine Zeile enthält,
die genau `NIGHT_MESSAGE` lautet, wähle für beide Begrenzungszeilen einen
anderen Bezeichner, der nicht als eigene Zeile in der Nachricht vorkommt.

```bash
python3 "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/night_session.py" --stdin <<'NIGHT_MESSAGE'
<Startnachricht>
NIGHT_MESSAGE
```

Zeige die Ausgabe unverändert. Verlässt das Skript das Programm mit einem
Fehler (nicht 0), melde seine Nachricht und den Exit-Code als Fehlschlag;
starte nichts neu und repariere nichts von Hand. Nimmt Terminal den Start an,
ist das keine Aussage darüber, was im neuen Fenster passiert — das Fenster
zeigt es.
