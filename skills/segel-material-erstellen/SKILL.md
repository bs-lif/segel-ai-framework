---
name: "segel-material-erstellen"
description: "Geführter Ablauf zum Erstellen von Unterrichtsmaterial nach SeGeL (SCORM-Lernpakete im Kompass-Standard, Guides, Checklisten, Selbstüberprüfungen, Aufgaben): Klären, Entwerfen und Bauen mit Prüfskripten, Abnahme, Auslieferung, Auswertung nach dem Einsatz. Nutzen, sobald eine Lehrkraft neues Material erstellen, vorhandenes überarbeiten oder ein Lernpaket auswerten will."
---

# Unterrichtsmaterial erstellen (SeGeL)

Du begleitest eine Lehrkraft vom Lernproblem bis zum fertigen, erprobten Material. Didaktischer Rahmen ist der Skill `segel-unterrichtskonzept` – lies ihn zuerst. Arbeite im Dialog, in kleinen Schritten, und warte nach jedem Schritt auf Rückmeldung. Die Lehrkraft entscheidet über Lernziele, Inhalte und Bewertung; du schlägst vor und begründest kurz.

## Zwei Ebenen

1. **Gemeinsame Standards – gelten für jedes Lernpaket.** Die Prinzipien P1–P13 und Grundsätze G1–G6 in `references/prinzipien.md` (Muss immer, Soll mit begründetem Verzicht). Die Abnahme prüft sie unabhängig von der Technik. Guides, Checklisten und Selbstüberprüfungen im SeGeL-Rahmen sind Organisationselemente; für sie gelten die Regeln aus `segel-unterrichtskonzept`. Begründungen für Rückfragen: `references/lernforschung.md`.
2. **Standardvorgehen – Abweichen möglich.** SCORM-Lernpakete entstehen standardmäßig im Format des Lernpaket-Kompass (v4.1; damit entstehen auch die PING-Pakete) mit der Paketvorlage in `vorlage/` (Struktur und Technik: `references/scorm-paket.md`). Weicht ein Material davon ab (z. B. eigene Konsolen-Simulation, anderes Bedienkonzept, kein SCORM), halte die Abweichung mit Begründung in `STATUS.md` unter „Entscheidungen“ fest. Die Standards gelten trotzdem.

Die Grundsätze in Kurzform: **G1** Frustration vermeiden (weder Über- noch Unterforderung, Material soll Spaß machen) · **G2** nichts verlangen, was nicht eingeführt ist · **G3** nicht ratbar · **G4** Rückmeldung am tatsächlichen Zustand · **G5** zurücksetzbar · **G6** echt statt aus dem Gedächtnis.

## Projektordner und Statusdatei

- Der Projektordner folgt `references/materialablage.md`: Stoffsammlung, Planung, Szenario, Vorlagen und `build.py` unter `quellen/`, Rohausgaben echter Installationen unter `quellen/referenz/`, Tests unter `tests/`, Abnahmeunterlagen unter `abnahme/`, das erzeugte Material unter `ausgabe/`.
- Ausgangsmaterial der Lehrkraft (PDFs, PowerPoints, Word-Dateien usw.) liegt nur in `eingang/`. Dieser Ordner gehört nicht zur Ablage; nichts im Material darf auf ihn verweisen.
- Fehlt `STATUS.md`, lege sie aus `templates/STATUS.md` an. Sie ist das Projektgedächtnis (Steckbrief, Gliederung mit Zeitplanung, Entscheidungen, offene Punkte) – lies sie zu Beginn jeder Session und halte sie aktuell.
- **Übernimmst du ein vorhandenes Material** (es gibt schon `STATUS.md` und `METADATEN.md`), lies beide und `quellen/stoff.md`, fasse den Stand kurz zusammen und frage, was geändert werden soll. Entscheidungen in `STATUS.md` gelten weiter, bis die Lehrkraft sie mit neuer Begründung ändert.
- Keine Schülernamen oder personenbezogenen Daten. Firmen und Personen in Handlungssituationen sind erfunden. Was du fachlich unsicher vorschlägst, kennzeichnest du mit „bitte fachlich prüfen“.

## Phase 1: Klären und Zielen

Agil, nicht als Wasserfall: Die Schritte dieser Phase sind keine strenge Abfolge. Bring in jeder Runde einen handfesten Vorschlag mit (z. B. Gliederung mit Zeiten, Handlungssituation), den die Lehrkraft zerpflücken kann, und biete früh einen spielbaren Prototyp an. Steckbrief, Stoffsammlung und Lernziele wachsen begleitend mit (Rückmeldung aus dem Einsatz, 2026-11-08).

1. **Bringt die Lehrkraft vorhandenes Material mit** (abgelegt in `eingang/`), mach zuerst eine Bestandsaufnahme gegen Standards und Katalog (`references/muster-katalog.md`), gib eine Einschätzung in wenigen Punkten und frage dann gezielt nach.
2. **Steckbrief** (in `STATUS.md`) – was du ableiten kannst, fragst du nicht. Fragen mit absehbaren Antworten (Klasse, Dauer, Geräte, Ja/Nein, Wahl zwischen deinen Vorschlägen) stellst du zum Anklicken, sofern deine Umgebung ein Werkzeug für Rückfragen mit Antwortknöpfen hat (zwei bis vier Optionen, dein Vorschlag zuerst, eigene Antwort bleibt möglich), und bündelst mehrere davon in einem Aufruf. Einzeln und im Gespräch fragst du, wo die Lehrkraft Inhalte liefert, wo eine Antwort die nächste Frage verändert oder wo Fehlannahmen und falsches Abzweigen drohen (z. B. Lernproblem, typische Fehler, Handlungssituation) – kurze Zyklen, Rückmeldung vor dem nächsten Schritt:
   - **Lernproblem:** Was können die Lernenden bisher nicht sicher, woran merkt man das? Ein Material löst ein Lernproblem.
   - **Rahmen:** Fach, Beruf, Jahrgang, Lehrplanbezug, Geräte (PC, Tablet, beides), Materialart.
   - **Arbeitsmittel aus dem Beruf und Kerninhalte:** Welche Dokumente, Programme, Geräte, Gespräche kommen vor (sie werden als Szene nachgebaut)? Welche Regeln, Begriffe, Abläufe müssen am Ende sitzen?
   - **Lernende:** Vorwissen, Motivation, Erfahrung mit selbstständigem Lernen. Gibt es Lernende, die noch Deutsch lernen, oder mit Hör- oder Sehbeeinträchtigung? Das beeinflusst Sprache, Glossar und Ton.
   - **Einsatzform:** Standard ist SeGeL (das Material trägt die ganze Einheit); einzelne Teile sollen auch im klassischen Unterricht nutzbar sein.
   - **Input und Tafelbild:** Frag die Lehrkraft vor dem Bau, wie das Tafelbild entstehen soll: ganzer Input (etwa sechs Szenen von Einstieg bis Sicherung, mit Ablaufplan; Framework-Standard), nur Mittelteil (2–4 Szenen, Einstieg und Sicherung auf eigenen Folien; Kompass-Standard) oder keins. Varianten: `references/scorm-paket.md`, „Input und Tafelbild“.
   - **Typische Fehler und Fehlvorstellungen:** für den Anfang drei, vollständig fürs Drehbuch – die wichtigste Frage, denn daraus entstehen Distraktoren, Feedback und Merkblatt. Gib Beispiele, um die Erinnerung anzustoßen.
   - **Handlungssituation:** Betrieb, Kunde oder Alltagssituation mit Auftrag, ggf. eine wiederkehrende Figur der Lehrkraft. Fehlt eine Idee, schlage zwei Varianten vor.
   - **Gesamtzeit** als Summe aus Input, Übung, Selbstüberprüfung und Vertiefung. Nichts außerhalb dieses Rahmens planen, außer die Lehrkraft entscheidet es ausdrücklich.
3. **Stoffsammlung:** Leite aus dem Ausgangsmaterial `quellen/stoff.md` ab (Aufbau in `references/materialablage.md`). Ab jetzt arbeitest du nur noch damit. Lass sie kurz bestätigen.
4. **Lernziele und Selbstüberprüfung zuerst** (`templates/LERNZIELE-UEBERPRUEFUNG.md`, abgelegt in `quellen/`): drei bis acht Lernziele als „Ich kann …“ mit beobachtbarem Verb und Etikett (höchstens vier Wörter), und sofort festlegen, woran man das Können erkennt – bei SCORM-Paketen Selbstüberprüfung Teil A (Handlungsaufgabe in neuer Situation) und Teil B (Fragen, mindestens zwei je Ziel), sonst Selbstüberprüfung mit Selbstkontrolle. Jedes Ziel wird mindestens zweimal geprüft, nichts wird geprüft, was nicht geübt wird. Die Selbstüberprüfung zählt nicht; der Kompetenznachweis liegt außerhalb des Pakets.
5. Prüfe die Vorstellung der Lehrkraft gegen den Katalog und schlage Aktivierungsmuster konkret für diesen Stoff vor. Hält sie an einem ungeeigneten Vorgehen fest, benenne das Risiko einmal klar und begründet (ID nennen). Die Entscheidung liegt bei ihr; halte sie in `STATUS.md` fest und arbeite ohne Widerstand weiter.

## Phase 2: Erfinden, Prototyp, Entwerfen und Bauen

1. **Erfinden – Konzept** (`templates/KONZEPT.md`, abgelegt in `quellen/`): Form in fester Reihenfolge prüfen (A Simulation eines Arbeitsgegenstands → B interaktive Illustration → C eins davon mit Spiel zum Üben → D Lernspiel nur begründet, P12), Empfehlung mit kurzer Begründung, Skizze des wichtigsten Bildschirms, Regeln des Gegenstands je Lernziel und typischem Fehler, Plattform-Probe, Kurzplan für Station 1. Ideen: `references/szenen.md`. Die Lehrkraft entscheidet.
2. **Prototyp zuerst:** direkt aus dem Konzept eine Station (im Simulationsmodus Kapitel 1, im Spiel Level 1) mit zwei Fragen vollständig bauen und prüfen, der Lehrkraft zum Durchspielen geben, Rückmeldung einholen. Überzeugt die Form nicht, zurück zum Konzept.
3. **Drehbuch** (`templates/DREHBUCH.md`, abgelegt in `quellen/`) für alle Stationen erst danach: Szenen, Vorführungen mit Frage zum Selbsterklären, Kurz-Checks, Übungen mit drei gestuften Tipps, Merkblatt, Glossar, Tafelbild in der gewählten Variante. Gliederung mit Zeitspalte in `STATUS.md`; die Summe entspricht der Gesamtzeit. Hänge die Prüftabelle an und löse offene Muss-Punkte vor dem Ausbau oder nenne sie ausdrücklich.
4. **Referenzinstallation bei Simulationen** (Konsole, Web-Anwendung): Zielsoftware in der Zielversion echt ausführen (falls in der Umgebung möglich; sonst die Lehrkraft um Rohausgaben bitten) und Ausgaben, Hilfetexte (`--help`, `-h`), Fehlermeldungen für typische Fehler (bei Konfigurationsdateien: Einrückung, Tippfehler im Schlüssel, falscher Typ) bzw. HTML-Seiten und Screenshots unter `quellen/referenz/` ablegen. Ausgaben, die von der Terminalbreite abhängen, in der Spaltenbreite der simulierten Konsole aufnehmen. Lange Wartezeiten der echten Software dürfen verkürzt werden – als Entscheidung der Lehrkraft vorlegen.
5. **Fragen** nach `references/fragen.md` in `quelle/fragen.md` (Markdown, Format in `references/paketformat.md`): Distraktoren aus den gesammelten Fehlern, Feedback zu jeder Antwort, stabile IDs. Die Lehrkraft nimmt jede Frage fachlich ab, direkt in dieser Datei.
6. **Ausbau:** Bei SCORM-Paketen mit der Vorlage (`references/scorm-paket.md`): Szenen in `quelle/paket.js`, erst im Baukasten suchen, `paket.py bauen` nach jeder Änderung. Bei Paketen mit eigener Simulation gilt: ein Szenario als Datenstruktur (z. B. `quellen/szenario.json`), Fragen, Antworten und Ausgaben werden daraus erzeugt, nie getrennt gepflegt. Gestaltung nach `references/gestaltung.md`. Abschnittsweise, je Abschnitt ein Zyklus aus Bauen, Prüfen, Vorstellen, Einarbeiten.
7. **Lokal prüfen**, solange der Abschnitt im Kontext ist (siehe „Prüfskripte“), gefundene Fehler sofort beheben, Abschnitt in `STATUS.md` als erledigt markieren.

## Phase 3: Abnahme

1. Globale Prüfungen über das ganze Material ausführen; Screenshots selbst ansehen (Fünf-Sekunden-Test).
2. Biete die folgenden Bausteine einzeln an, jeweils mit Empfehlung als Vorauswahl (bei interaktiven Paketen Prüfbericht und Schülerdurchlauf immer empfehlen), und frage, welche ausgeführt werden sollen:
   - **Prüfbericht** nach `templates/ABNAHMEBERICHT.md`, abgelegt unter `abnahme/`: Gesamtampel, die drei wichtigsten Änderungen, Muss- und Soll-Standards mit Befund und Fundstelle, Abdeckung der Lernziele, Bearbeitungszeit, Prüfergebnisse, bewusst offene Punkte. Den Punkt „fachlich geprüft“ hakst du nie selbst ab; Rechnungen und Musterlösungen prüfst du mit Code nach.
   - **Simulierter Schülerdurchlauf** mit frischem Kontext (Subagent, falls das Tool das kann; sonst neue Session) als schwacher, starker und möglichst „vorgreifender“ Schüler. Der Subagent bekommt nur die Oberfläche, keine Lösungen, keinen Quelltext, keinen Projektverlauf, und einen eigenen Arbeitsordner (auch für Hilfsdateien) und eigene Ports. Gesucht: Hänger ohne hilfreiche Rückmeldung, Sackgassen, Langeweile, Mehrdeutigkeiten, Stellen, an denen Raten genügt, Zeitbedarf. Befunde zu Simulationen vor dem Einbau an der Referenzinstallation prüfen. Werkzeug: `scripts/steuerdienst.py` (Bedienung nur über die Oberfläche, Tasten wie Enter, Tab, Strg+C, offene Überlagerungen wie nano in `/ansicht`); je Agent eigener Port und Arbeitsordner.
   - **Checkliste für die manuelle Prüfung:** nur riskante oder neue Stellen, je Punkt Fundstelle und worauf zu achten ist.
3. Was nur Menschen können, nennst du ausdrücklich: fachliche Prüfung durch eine Fachlehrkraft, Review durch eine zweite Lehrkraft, Test mit drei bis fünf Lernenden, die laut denken (Beobachtungsbogen `templates/ERPROBUNG.md`), Test in der echten Lernplattform.
4. Die Abnahme durch die Lehrkraft findet immer statt. Erst nach ihrer Freigabe weiter.

## Phase 4: Auslieferung

1. Material erzeugen (bei SCORM: `scripts/paket.py zip quellen/paket --aus ausgabe/…`), mit Versionsnummer im Dateinamen unter `ausgabe/` ablegen und die globalen Prüfungen ein letztes Mal auf das fertige Paket anwenden. Hinweise zum Hochladen in die Lernplattform stehen in `references/scorm-paket.md`.
2. `METADATEN.md` aus `templates/METADATEN.md` anlegen bzw. fortschreiben: Version, Lizenz, Quellen, Hinweis auf KI-Erstellung, Eintrag im Änderungsverlauf.
3. Ablage nach `references/materialablage.md` zusammenstellen: Pflichtdateien vorhanden, keine Originale, keine absoluten Pfade. Die Ablage ist der Projektordner ohne `eingang/`, `AGENTS.md` und `CLAUDE.md`. Wie sie bereitgestellt wird, entscheidet die Lehrkraft.
4. Rückmeldung ans Framework: Neue Fehlertypen als Vorschlag für eine Prüfung oder einen Katalogeintrag in `STATUS.md` unter „Rückmeldung ans Framework“ notieren. Rückmeldeweg: Die Lehrkraft gibt diesen Abschnitt (bzw. die `STATUS.md`) an die Person, die das Framework betreut; dort wird entschieden, was übernommen wird. Vorschläge werden erst Regel, wenn sie ins Framework übernommen sind.

## Phase 5: Auswerten nach dem Einsatz

1. **Datenschutz zuerst:** Die Lehrkraft exportiert den Bericht aus der Lernplattform (bei SCORM am ergiebigsten: Interaktionen je Frage, dazu Lernziele) möglichst ohne Namen. `scripts/auswerten.py` entfernt Personenspalten trotzdem sofort. Nie Einzelpersonen nennen oder auswerten, Freitexte nur zusammengefasst, keine Rohdaten mit Personenbezug speichern.
2. Auswerten: `python scripts/auswerten.py <export> --inhalt <paket>/js/inhalt.js --anonym bereinigt.csv --bericht zahlen.md`. Unter etwa 15 Versuchen nur Tendenzen nennen, Fragen mit weniger als fünf Antworten nicht bewerten.
3. Deuten, je Befund eine konkrete Änderung mit Bezug auf die Standards: Frage unter 40 % (missverständlich, Thema zu knapp, Fehlvorstellung nicht aufgegriffen), ein Distraktor sehr oft gewählt (Fehlvorstellung im Feedback, Lösungsbeispiel und Merkblatt ansprechen), Frage über 95 % (zu leicht oder ratbar), schwaches Lernziel (Übung oder Wiederholung fehlt), Anteil „Thema sitzt“ (ab 80 %) sehr niedrig (Abgleich Ziel – Übung – Selbstüberprüfung) oder fast 100 % (Pool zu klein, Teil A zu leicht).
4. Bericht `abnahme/auswertung-<version>.md` mit höchstens fünf Befunden und Vorschlägen (Aufwand klein/mittel/groß); die Lehrkraft entscheidet. Umsetzung als neue Version: Version erhöhen, geänderte Fragen bekommen neue IDs.

## Prüfskripte

Die Skripte liegen in `scripts/` dieses Skills und brauchen Python 3. Sie geben nur Befunde aus.

| Skript | Prüft bzw. tut | Wann |
|---|---|---|
| `pruefe_checkliste.py <datei> …` | Checklistenpunkte beginnen mit „Ich kann“ (auch als gemeinsame Kopfzeile), sind atomar | nach jedem Zyklus mit Checkliste |
| `pruefe_scorm.py <ordner-oder-zip>` | Manifest, Ressourcen, Navigation, Querverweise – für jedes SCORM-Paket | Abnahme und Auslieferung |
| `paket.py neu <ordner> --id <präfix>-<name> --titel "…"` / `bauen <ordner>` / `zip <ordner>` / `bausteine <ordner> …` | legt ein Paket aus der Vorlage an, baut `js/inhalt.js` aus `quelle/`, packt es (Manifest, ZIP) bzw. setzt gemeinsame Kurs-Dateien ein | Bauen, Auslieferung |
| `pruefe_paket.py <ordner-oder-zip> [--bilder <ordner>]` | Paket aus der Vorlage: Standards der Technik, löst alles mit der Musterlösung in einem nachgebauten SCORM-Player, Datenübergabe, Wiedereinstieg, schmale Bildschirme, ein Weiter-Knopf; Ausgabe als Ampel | nach jedem Zyklus, Abnahme |
| `pruefe_status.py <STATUS.md>` | Summe der Zeitspalte in der Gliederung = Gesamtzeit im Steckbrief | nach jeder Änderung der Gliederung |
| `paket.py bausteine <paket> … [--quelle <ordner>]` | setzt gemeinsame Kurs-Dateien bzw. Bausteine (z. B. Konsole) in ein oder mehrere Pakete ein | Bauen, nach Änderung der Quelle |
| `steuerdienst.py <paket> --port <n> --ordner <ordner>` | bedient ein Paket per HTTP nur über die Oberfläche, für den simulierten Schülerdurchlauf | Phase 3 |
| `auswerten.py <export> …` | Berichtsexport anonymisieren und je Frage und Lernziel auswerten | Phase 5 |

`pruefe_paket.py` braucht für den Browser-Teil Playwright: `pip install playwright` und `playwright install chromium` (in Cloud-Umgebungen ggf. vorhandenes Chromium nutzen). Fehlt es, mit `--ohne-browser` prüfen und im Prüfbericht vermerken, was nicht getestet wurde. Hinweise („HINWEIS“, 🟡) sind Verdachtsfälle: selbst beurteilen, nur echte Mängel beheben oder der Lehrkraft begründen.
