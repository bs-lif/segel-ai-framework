# SCORM-Lernpaket im Kompass-Standard

Standardvorgehen für SCORM-Material (Ebene 2, siehe SKILL.md). Grundlage ist die Paketvorlage in `vorlage/`, eine feste Kopie der Vorlage des Lernpaket-Kompass (Bezug: Lernpaket-Kompass v4.1; damit entstehen auch die PING-Pakete) mit den eigenen Anpassungen des Frameworks. Inhaltliche Grundlage dieses Textes: Kompass-Leitfaden Teil C2, C4, C5. Format der Quellen: `paketformat.md`; Szenen: `szenen.md`.

## Paketstruktur

Jedes Paket folgt demselben Grundmuster. Einheitlichkeit hat eigenen Nutzen: Lernende lernen die Bedienung einmal und konzentrieren sich dann auf den Inhalt.

| Teil | Zweck | Mindeststandard |
|---|---|---|
| 0 Start | Orientierung | Szene mit Leitsituation (höchstens etwa 40 Wörter), Lernpfad mit den vier Teilen und den Lernzielen als Etiketten, ein Knopf; sonst nichts |
| ① Entdecken | Neues verstehen | Je Station eine Szene zum Anfassen mit Auftrag aus der Leitsituation, Vorführung „Zeig’s mir“ mit Frage zum Selbsterklären, neue Begriffe („Neu hier“) und „Kurz erklärt“ in der Notiz daneben, Kurz-Check (2–3 Fragen, zählt nicht), einmal je Lernziel die Einschätzung. Überspringen nur über die Wissensabfrage (die Kurz-Check-Fragen vorher ohne Hilfe, ein Versuch). Je nach Form als Stationen, im Simulationsmodus (ein Gegenstand trägt alle Kapitel) oder im Spielmodus (Level) |
| ② Üben | Können aufbauen | Übungen wo möglich als Szene in neuen Situationen; drei gestufte Tipps; Feedback mit Begründung; Reflexionsfrage mit Musterantwort; Aufträge zum Mitdenken |
| ③ Selbstüberprüfung | Selbst prüfen, ob das Thema sitzt | Teil A: Handlungsaufgabe in neuer Situation, ohne Tipps und ohne Rückmeldung während der Bearbeitung; Teil B: Fragen aus einem Pool, zwei je Lernziel, gemischt; ab 80 % „sitzt das Thema“; beliebig oft; **zählt nicht** |
| 4 Abschluss | Sichern, Transfer | Auswertung je Lernziel neben der eigenen Einschätzung, Empfehlung; Merkblatt zum Ergänzen mit PDF und Selbsttest; Ergebnis als PDF |

**Zum Begriff:** Das Paket endet mit der Selbstüberprüfung; sie zählt nicht. Der Kompetenznachweis (bestanden oder nicht) liegt außerhalb des Pakets, z. B. als Test in der Lernplattform. Das entspricht der SeGeL-Bedeutung beider Begriffe.

**Größe:** Ein Paket deckt ein Thema ab, das sich in einem Satz benennen lässt; mehr als etwa acht Stationen → zwei Pakete.

**Merkblatt:** Öffnet sich nach der Selbstüberprüfung, gegliedert nach Lernzielen: Kernaussagen aus dem Gedächtnis ergänzen (genau eine Lücke je Zeile, Lösung möglichst ein Begriff), mit Muster vergleichen; als PDF mit eigenen Einträgen, typischem Fehler, kurzem Beispiel und fünf Selbsttest-Fragen („in 1–2 Wochen nochmal beantworten“). Im SeGeL-Unterricht gehört es ins Lernportfolio.

## Input und Tafelbild

Das Tafelbild zeigt die Szenen des Pakets groß, Schritt für Schritt und ohne erklärenden Text; die Lehrkraft erklärt mündlich. Es steckt im Paket (Knopf in der Kopfzeile, Aufruf über `index.html#tafel`), Lernende können es selbst öffnen und Erklärungen zuschalten. Es zeigt nichts, was in den Stationen fehlt, und speichert nichts. **Vor dem Bau fragt der Agent die Lehrkraft**, wie es entstehen soll, und hält die Antwort im Steckbrief fest:

| Variante | Umfang | Für die Lehrkraft | In `quelle/paket.js` |
|---|---|---|---|
| Ganzer Input (Framework-Standard) | etwa sechs Szenen von Einstieg bis Sicherung, höchstens etwa 20 Minuten | Ablaufplan `templates/INPUT-ABLAUF.md` | `tafel.umfang: 'input'`, je Szene `minuten` |
| Nur Mittelteil (Kompass-Standard) | 2–4 Szenen für Erklären und Beispiel, Einstieg und Sicherung auf eigenen Folien | Hinweise für die Folien-Notizen `templates/TAFELBILD-NOTIZEN.md` | `tafel` ohne `umfang` |
| Kein Tafelbild | – | – | `tafel: false` |

Regeln für die Szenen: `gestaltung.md`, Abschnitt „Input mit Tafelbild“.

## SeGeL und klassischer Unterricht

Pakete grundsätzlich für SeGeL bauen und so gliedern, dass einzelne Stationen auch im klassischen Unterricht nutzbar sind (umgekehrt ist es viel aufwendiger).

| Merkmal | SeGeL | Klassisch |
|---|---|---|
| Rolle des Pakets | trägt die ganze Einheit vom Einstieg bis zur Selbstüberprüfung | Baustein für eine Phase |
| Zeit | kein Stundenraster, Fortschritt gespeichert | Abschnitte von 20–30 Minuten |
| Steuerung | empfohlener Weg, freies Tempo, Überspringen mit Wissensabfrage | Lehrkraft gibt vor |
| Hilfe | Tipps, Vorführungen, Hintergrund immer erreichbar; Hinweis, wann man den Lerncoach fragen sollte | Tipps im Paket, Vertiefung durch Lehrkraft |
| Selbststeuerung | verbindlich: Einschätzung, Fortschritt, Reflexion, Empfehlung | optional |
| Lehrkraft | Lerncoach: wertet Daten aus, spricht gezielt mit Lernenden, die hängen | leitet den Unterricht |

**Wie offen darf ein Paket sein?** Eher fester Weg, wenn der Stoff aufeinander aufbaut, das Vorwissen gering oder ähnlich ist, selbstständiges Lernen wenig geübt ist und die Motivation von außen kommt. Eher freies Erkunden, wenn Themen nebeneinanderstehen, die Lernenden sehr unterschiedlich und geübt sind und Interesse trägt. Für die meisten Berufsschulklassen: empfohlener Weg mit freiem Tempo.

## Technische Standards

| Bereich | Standard |
|---|---|
| Format | SCORM 1.2, eine ZIP mit `imsmanifest.xml` und `index.html` im Wurzelverzeichnis; alles im Paket, keine externen Server, Schriften oder Bibliotheken; Manifest-Identifier `<präfix>-<name>` (Präfix für Projekt oder Fach, z. B. `ping-`; alle Pakete eines Projekts nutzen dasselbe) |
| Datenübergabe | Ergebnis der Selbstüberprüfung als Information in `cmi.core.score.raw`, Status „completed“, kein „passed“, kein `masteryscore`; Fortschritt in `suspend_data` (höchstens 4096 Zeichen); Name aus `cmi.core.student_name`; `cmi.objectives` je Lernziel, `cmi.interactions` je Frage |
| Versionsnummer | Pflicht: `version` in `quelle/paket.js`, klein in der Kopfzeile, in der Fußzeile und auf den Ausdrucken, dieselbe im Manifest; Prototyp 0.x, erste Fassung im Unterricht 1.0; bei jeder Änderung erhöhen und in `METADATEN.md` eintragen |
| Bildschirm | Szene auf 1366 × 768 ganz zu sehen; Tablet: Antippen statt nur Ziehen, Ziele mindestens 40 px |
| Ohne Lernplattform | läuft lokal (`index.html` öffnen), Fortschritt dann im Browser |
| Barrierefreiheit | Tastaturbedienung, Kontrast, Alternativtexte, skalierbare Schrift; Information nie nur über Farbe (✓/✗ an Antworten), nie nur über Ton oder Bewegung; Gesprochenes immer auch als Text; Glossar |
| Hell/Dunkel | folgt der Systemeinstellung, Knopf Hell/Dunkel im Kopf und im Tafelbild; Wahl als Bequemlichkeit im `localStorage` (`segel-thema`, kein Lernstand); Druck immer hell |
| Datenschutz | keine Daten an Dritte, kein Tracking, keine Konten außerhalb der Lernplattform; Merkblatt-Einträge nicht dauerhaft speichern |
| Qualität | `pruefe_paket.py` (alles mit der Musterlösung lösbar, Szenen ganz sichtbar, Textbudget, Datenübergabe, Wiedereinstieg, Tafelbild); Test in der echten Lernplattform und mit drei bis fünf Lernenden (`templates/ERPROBUNG.md`) vor dem ersten Einsatz |

## Mit der Vorlage bauen

- `python scripts/paket.py neu quellen/paket --id <präfix>-<name> --titel "Titel"` legt die Paketquelle aus `vorlage/` im Projektordner an. Das Präfix kommt aus dem Steckbrief; ist keins festgelegt, frag die Lehrkraft.
- **Quellen statt fertiger Datei:** Inhalt und Szenen stehen in `quelle/paket.js`, die Fragen als Markdown in `quelle/fragen.md` (lesbar, von der Lehrkraft direkt prüfbar). `python scripts/paket.py bauen <paket>` erzeugt daraus `js/inhalt.js`; Fehler in `fragen.md` meldet es mit Zeilennummer. `js/inhalt.js` nie von Hand ändern. Format: `paketformat.md`; Beispiele: `vorlage/quelle/` (Stationen), `beispiele/` (Simulations- und Spielmodus).
- `version` in `quelle/paket.js`: `'0.1'` für den Prototyp, `'1.0'` für die erste Fassung im Unterricht.
- **Szenen:** erst im Baukasten suchen (`api.kit`: Rechner, Browser, Postfach, Formular, Dokument, Gespräch, Sortieren, Reihenfolge, Regler …), dann eigene Geräte oder SVG-Grafiken in `quelle/`. Interaktionen: `function (box, api) { …; return { demo, zuruecksetzen, loesen, auswerten } }`; `loesen()` ist Pflicht (Musterlösung für den automatischen Test), `demo` und `zuruecksetzen` gehören zu jeder Station, `auswerten()` nur in Teil A. Bedienung mit `<button>`, Grafiken als Inline-SVG, keine `alert/confirm/prompt`.
- **`js/engine.js`, `js/baukasten.js`, `js/tafel.js`, `index.html` und `css/` nicht verändern** – fehlt etwas, in `quelle/` als Interaktion lösen und den Wunsch unter „Rückmeldung ans Framework“ notieren. **Gemeinsame Kurs-Dateien** für mehrere Pakete (z. B. die Konsole) haben eine Quelle: Bausteine des Frameworks in `bausteine/` oder ein eigener Kursordner. `paket.py bausteine <paket> [<paket> …] [--quelle <ordner>]` kopiert sie in jedes Paket und trägt sie in `index.html` ein; nach jeder Änderung an der Quelle erneut aufrufen, dann zippen.
- Im Prototyp zeigt eine rote Box „Hinweis für Autor:innen“, was noch fehlt – das ist normal; im fertigen Paket darf sie nicht mehr erscheinen.
- Packen: `python scripts/paket.py zip quellen/paket --aus ausgabe/<name>_v<version>_scorm12.zip` baut `js/inhalt.js`, aktualisiert das Manifest und erzeugt das ZIP (ohne `quelle/`).
- **Ältere Pakete** (aus Framework v0.x) laufen weiter: Engine, Baukasten, Tafelbild, `css/` und `index.html` aus `vorlage/` übernehmen, `js/inhalt.js` bleibt; alte Feldnamen (`nachweis`, `bestehen`) liest die Engine weiter. Umstellen auf `quelle/` nur bei Paketen, die weiter gepflegt werden.

## Eigene Anpassungen des Frameworks

Gegenüber der Kompass-Vorlage (nur im Framework, nie im einzelnen Paket; gepflegt in `wartung/anpassungen.py` und `vorlage/css/segel.css`, bei jedem Kompass-Update automatisch neu gesetzt):

- Farben bei Rot-Grün-Schwäche, ✓/✗ an Antworten, Hell/Dunkel
- deutsche Zahleneingabe (1.500 und 1,5), Hinweis auf Tippfehler bei Textfragen
- „Seite zurücksetzen“ für Szenen mit `zuruecksetzen()` (G5)
- gelöstes Beispiel Schritt für Schritt mit optionaler Darstellung (`beispiel.interaktion`), Befehlskasten (`befehle`)
- zusätzliche Inhaltsprüfungen: richtige Antwort auffällig länger (A11), Wiederholungsfrage ab Station 3 (P10), Verlangtes vorher eingeführt (`erwartet`, A12), genau eine Lücke je Merkblatt-Zeile
- offene Übungen vor der Selbstüberprüfung beim Namen genannt und verlinkt
- Tafelbild als ganzer Input oder Mittelteil (`tafel.umfang`), bewusst ohne (`tafel: false`)
- Antworten, Szenen und ein angefangener Versuch der Selbstüberprüfung bleiben beim Hin- und Herschalten erhalten, solange die Sitzung läuft (nicht in `suspend_data`); Szenen ohne `zuruecksetzen()` bekommen „Szene neu beginnen“
- offene Station: ruhiger „Weiter“-Knopf in der Fußleiste, der die offene Szene bzw. den Kurz-Check hervorhebt und sagt, was fehlt
- Kurz-Check: „auf Anhieb richtig“ zählt nur den ersten Versuch je Frage
- Teil A im Abschluss mit eigener Antwort, Lösung und Erklärung: `auswerten()` liefert je Prüfpunkt optional `antwort`, `loesung` (erscheint bei falscher Antwort) und `erklaerung` (Rechenweg, Begründung). Ohne diese Felder steht dort nur ✔/✘ mit dem Prüfpunkt
- `paket.py bausteine`; `pruefe_paket.py` prüft zusätzlich Zurücksetzen, Querscrollen, Mischen und liest einen Chromium-Pfad aus `PW_CHROMIUM`

## In die Lernplattform (ByCS) hochladen

1. Im Kurs eine Aktivität „Lernpaket“ (SCORM) anlegen, ZIP unverändert hochladen.
2. Versuche unbegrenzt, Bewertungsmethode „Höchste Bewertung“, Anzeige in neuem Fenster oder mindestens 1000 px breit. Aktivitätsabschluss an „Abgeschlossen“ binden, nicht an „Bestanden“ – das Paket meldet nie bestanden; die Punktzahl ist Information, keine Note.
3. Vor dem ersten Einsatz mit einem Schülertestkonto durchspielen: Kommen Punktzahl und „abgeschlossen“ an?
4. Tafelbild: für den Input `index.html#tafel` öffnen (F = Vollbild), einmal am echten Board ausprobieren.
