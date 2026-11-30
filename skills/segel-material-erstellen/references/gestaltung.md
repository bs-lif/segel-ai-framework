# Gestaltungsleitfaden

Überprüfbare Regeln für Seiten, Aufgaben, Rückmeldung und Simulationen. Sie setzen vor allem P2–P7, P9, P12 und G1–G6 um (`prinzipien.md`). Die Kompass-Vorlage (`vorlage/`) erfüllt viele davon schon; bei eigenen Lösungen gelten sie genauso.

Inhaltliche Grundlage: Leitfaden des Lernpaket-Kompass, Teil C3 (Bezug: Lernpaket-Kompass v4.1; Szenen: `szenen.md`) und die Bausteine aus Jürgens ITS11-Lernmodulen und dem Docker-Test (Rückmeldungen 2026-10).

## Seite und Darstellung

- Wort und Bild zusammen: Zu jeder Erklärung eine passende Grafik oder Skizze, die zum Inhalt passt (nicht zu einem angeblichen Lerntyp).
- Nur, was dem Lernziel dient: keine Deko-Bilder, keine Hintergrundmusik, keine „interessanten Nebenfakten“ („verführerische Details“ ziehen Aufmerksamkeit vom Wesentlichen ab). Ein witziges Bild passt in den Einstieg, nicht mitten in die Erklärung.
- Wichtiges hervorheben (Schlüsselbegriffe fett, Pfeil oder Rahmen genau auf die Stelle), Farben sparsam und im ganzen Material mit gleicher Bedeutung.
- Farben auch bei Farbfehlsichtigkeit unterscheidbar: `--ok` ist ein kräftiges helles Grün, das sich über die Helligkeit vom Rot (`--bad`) abhebt (Anpassung des Frameworks, `vorlage/css/segel.css`; Rückmeldung Jürgen, 2026-11-08). Grüne Schrift über `--ok-text`, weil `--ok` für Text zu hell ist. Bewertete Antworten zeigen zusätzlich ✓ bzw. ✗ (Engine), eigene Interaktionen in `inhalt.js` ebenso; Rückmeldetexte nie „rot markiert“, sondern „mit ✗ markiert“. Grün nur für echte Bewertungen: Musterlösungen, die nicht bewertet werden (Merkblatt), sind neutral gefärbt.
- Hell und dunkel: Material folgt der Systemeinstellung und hat einen Knopf zum Umschalten (Hell/Dunkel); gedruckt wird hell. Ein reiner Light Mode wirkt auf Azubis oft altbacken (Jürgen, 2026-11-08; Anpassung des Frameworks, `vorlage/css/segel.css`). Deshalb Farben nur über die Variablen der Vorlage, auch in Inline-SVG und `inhalt.js` – Schrift auf `--ink`-Flächen mit `--on-ink`, auf `--accent`-Flächen mit `--on-accent`. Feste Farben nur für Dinge, die in beiden Modi gleich aussehen sollen (z. B. eine leuchtende Lampe).
- Beschriftung direkt ans Bild statt Legende; Erklärung und Grafik gleichzeitig sichtbar. Bild vor dem zugehörigen Text.
- Alles, was eine Aufgabe braucht (Auftrag, Bild oder Konsole, Eingabe, benötigte Infos), ist gleichzeitig sichtbar, ohne Scrollen, Umschalten oder Pop-up; bei Platzmangel eine aufklappbare Seitenleiste.
- Inhalte in kleine Schritte teilen, die Lernende selbst weiterklicken; sichtbarer Text kurz (2–5 Sätze), Ausführliches aufklappbar.
- Fachbegriffe kurz einführen, bevor sie in einem komplexen Ablauf auftauchen; alle in einem jederzeit erreichbaren Glossar, die wichtigsten am Anfang vorstellen (Vortraining).
- Zum Mitdenken auffordern, nicht nur zum Lesen: im Lösungsbeispiel eine Frage zum Selbsterklären („Warum ist dieser Schritt nötig?“), erst überlegen, dann Begründung aufklappen; nach Stationen und Übungen regelmäßig ein kurzer Auftrag zum Skizzieren, Zusammenfassen oder Erklären für andere, mit Muster.
- Für Einsteiger einfache Skizzen statt Fotos oder realistischer Animationen.
- Text nicht gleichzeitig vorlesen und anzeigen; Ton ist optional (Ausnahme siehe „Sprache und Inklusion“).
- Persönlich und direkt ansprechen („du“ bzw. „Sie“), nicht im Lehrbuchton; Ansprache durch eine Figur optisch vom Lernstoff abheben (z. B. Sprechblase).
- Den Praxisbezug ausdrücklich nennen; signalisieren, dass die Aufgabe Anstrengung verlangt, aber zu schaffen ist.
- Auf dem Zielgerät prüfen, besonders auf dem Tablet.

## Sprache und Inklusion

- Gesprochenes ist nie die einzige Quelle: Wo Ton eingesetzt wird, gibt es Untertitel oder Transkript. Information nie nur über Ton oder nur über Farbe.
- Für Lernende, die noch Deutsch lernen, dürfen Untertitel zusätzlich zum Ton laufen; das Verstehen der Sprache wiegt hier schwerer als das Redundanzprinzip.
- Kurze Sätze, geläufige Wörter, eine Information pro Satz. Fachbegriffe bleiben, werden aber erklärt (Glossar).

## Orientierung: Wo geht es weiter?

- Jede Seite hat genau einen hervorgehobenen nächsten Schritt, immer an derselben Stelle und im selben Aussehen.
- Die Akzentfarbe ist für Handlungsaufforderungen reserviert.
- Was zu tun ist, steht als kurzer Auftrag oben, nicht im Fließtext.
- Erledigtes wird sofort sichtbar bestätigt, mit Benennung des nächsten Schritts.
- Fortschrittsanzeige (Teil, Station 3 von 7, Erledigtes).
- Noch nicht verfügbare Schritte sichtbar, aber erkennbar ausgegraut, mit kurzem Grund.
- Anklickbares sieht anklickbar aus, Dekoratives nicht; kein wichtiger Knopf außerhalb des sichtbaren Bereichs.
- **Fünf-Sekunden-Test:** Jemand sieht eine Seite kurz an und sagt, was als Nächstes zu tun ist. Klappt das nicht, fehlt ein Signal.

## Aufgaben und Übungen

- Jede Aufgabe beginnt mit einem Auftrag aus der Handlungssituation („Mira bittet dich …“), nicht mit „Aufgabe 3“.
- Erst Lösungsbeispiel, dann ähnliche Aufgabe, dann veränderte Aufgabe; Situationen variieren (andere Kunden, Geräte, Daten).
- Geprüft wird das Ergebnis, nicht ein bestimmter Lösungsweg; alternative richtige Wege und alle richtigen Schreibweisen werden akzeptiert.
- Kurz-Checks und Übungen deutlich als „zählt nicht“ kennzeichnen.
- Im Entdecken und Üben nicht hart sperren, sondern den nächsten Schritt vorschlagen (Katalog A19). Lenken ist erlaubt, solange ein Ausweg immer sichtbar bleibt (siehe Baustein „Weiter nach Erledigung“).
- Hilfe anbieten, nicht aufzwingen: Überspringen über die Wissensabfrage (Kurz-Check vorher ohne Hilfe), Erklärungen und Beispiele aufklappbar, übersprungene Teile bleiben erreichbar; der Abschlusscheck ist für alle gleich.

## Tipps: immer drei Stufen

1. Denkanstoß: Worauf solltest du achten?
2. Teillösung oder Verweis auf die passende Stelle.
3. Vollständige Lösung mit kurzer Begründung.

Tipps werden aktiv angefordert, zählen im Üben nicht gegen die Lernenden und verdecken nicht, worauf sie sich beziehen. In der Selbstüberprüfung gibt es keine.

## Rückmeldung

- Zu jeder Antwort: richtig oder falsch, warum, und bei Fehlern, was als Nächstes hilft – direkt an der Antwort.
- Typische Fehlvorstellungen bekommen eigenes Feedback; bei Auswahlfragen: „warum falsch“, dann neu wählen lassen.
- Tippfehler von inhaltlich falschen Antworten unterscheiden (z. B. geringer Editierabstand → „Fast – Tippfehler?“).
- Kein Lob ohne Information, kein Punktestand als einziges Feedback.
- In der Selbstüberprüfung wirkt sich ein Fehler, wo möglich, realistisch aus; die Erklärung folgt in der Auswertung.

## Story und Spielelemente

- Rahmengeschichte mit wiederkehrenden Figuren ist erwünscht; Figuren und Welt wählt die Lehrkraft bzw. die Materialreihe.
- Punkte, Abzeichen, Zeitdruck nur mit Lernfunktion; keine Ranglisten – Fortschritt an Lernzielen oder an der eigenen früheren Leistung.

## Input mit Tafelbild

Vor dem Bau entscheidet die Lehrkraft die Variante (`scorm-paket.md`, „Input und Tafelbild“): ganzer Input als Tafelbild (Framework-Standard), nur Mittelteil (Kompass-Standard) oder keins. Für beide Varianten mit Tafelbild gilt:

- **Nicht Ersatz:** Wer nicht teilnimmt, verpasst nichts; das Material bleibt allein vollständig. Das Tafelbild zeigt nichts, was im Material fehlt, jede Szene verweist auf ihre Station, mindestens eine Frage bleibt bewusst offen.
- **Ohne erklärenden Text:** groß, Schritt für Schritt, nur Beschriftungen, Zahlen, Symbole; die Lehrkraft erklärt mündlich. Für Lernende, die es selbst öffnen, sind kurze Erklärungen zuschaltbar.
- **Je Szene** Vorhersagen → Klicken → Deuten; eine Kernaussage je Szene, die letzte sichert das Ergebnis.
- **Dauer aus den Szenen ableiten**, nicht auf 20 Minuten strecken: Trägt der Inhalt nur 8 Minuten, dauert der Input 8 Minuten. 20 Minuten sind die Obergrenze, nicht das Ziel. Maßgeblich ist die Dauer, nicht die Zahl der Szenen: Kurze Szenen (z. B. ein Schaubild vor einem Ablauf, etwa eine Minute) sind ausdrücklich erlaubt; Minuten je Szene im Ablaufplan und in `szenen[].minuten`.
- Das Tafelbild speichert nichts und verändert weder Fortschritt noch Ergebnis.
- Dazu gehört für die Lehrkraft beim ganzen Input ein **Ablaufplan** (`templates/INPUT-ABLAUF.md`), beim Mittelteil Hinweise für die Folien-Notizen (`templates/TAFELBILD-NOTIZEN.md`): je Szene Zeit, Klicks, Impulsfrage, erwartete Fehlvorstellung, Merksatz; alle Zahlen darin mit Code gegen das Material nachrechnen.

## Gelöstes Beispiel (P3, M12)

Gelöste Beispiele sind azubifreundlich und lehrreich, nicht ein trockener Textblock. Die Muss-Bestandteile bleiben (vollständig gelöst, Warum je Schritt, Frage zum Selbsterklären an einem entscheidenden Schritt, überspringbar, vor dem eigenen Versuch). Die Form:

- **Schrittweise:** Die Lernenden schalten jeden Schritt selbst weiter („Nächster Schritt ▶“); der neue Schritt ist gerahmt (Engine).
- **Interaktiv:** wo möglich dieselbe Darstellung bzw. dasselbe Werkzeug wie im anschließenden eigenen Versuch (`beispiel.interaktion`), damit beides sichtbar zusammengehört.
- **Mit Fokuslenkung:** Das Warum erscheint genau dort und dann, wo sich die Anzeige ändert; die geänderte Stelle in der Darstellung wird hervorgehoben. Beim Selbsterklär-Schritt zuerst die Frage, die Begründung ist aufklappbar.

## Simulationen (Konsole, Web-Anwendung)

- **Referenz:** Alle Ausgaben, Hilfetexte und Fehlermeldungen aus einer echten Installation der Zielversion (G6), in der Spaltenbreite der simulierten Konsole.
- **Hilfe** des Werkzeugs (`--help`, `-h`) originalgetreu nachbilden.
- **Shell-Verkettung** (`&&`, `||`, `;`) nachbilden; nicht Nachgebildetes (Pipes, `$( )`) klar als solches melden.
- **Konfigurationsdateien:** Editor nachbilden (z. B. nano mit originalen Tastenkürzeln und Rückfragen) und die Datei wirklich parsen statt Zeichenketten zu vergleichen.
- **Zurücksetzen:** Knopf „Seite zurücksetzen“ überall, wo man sich festfahren kann (G5); Rückfragen gelten bis zur nächsten Aktion.
- **Befehlskasten** „Befehle dieser Seite“ an fester Stelle vor der ersten Aufgabe: Syntax mit Platzhaltern, kein fertiger Aufgabenbefehl (M11).
- **Konsole:** Zeilen umbrechen statt quer scrollen (`white-space: pre-wrap`), Autofokus auf Konsole bzw. Antwortfeld. Ein Klick irgendwo in den Konsolenkasten setzt den Cursor ans Ende der Eingabezeile, wie bei einer echten Konsole; Markieren zum Kopieren bleibt möglich.
- **Tab-Ergänzung wie in der Bash:** Am Zeilenanfang ergänzt Tab die Befehle, die in der Simulation vorkommen; danach nur, was der Befehl an dieser Stelle erwartet (Dateinamen bzw. Server- oder Gruppennamen). Ergänzt wird das Wort links vom Cursor, der Rest der Zeile bleibt stehen, der Cursor steht danach hinter der Ergänzung. Eindeutig: ganz ergänzen, dahinter ein Leerzeichen (bei Verzeichnissen `/`). Mehrdeutig: Der erste Tab ergänzt bis zum gemeinsamen Anfang aller Möglichkeiten; gibt es nichts mehr zu ergänzen, zeigt der zweite Tab alle Möglichkeiten unter der Zeile, danach erscheinen Prompt und Eingabe unverändert wieder. Keine Möglichkeit: Es passiert nichts.
- **Hinweise gehören nicht in die Konsole:** Die Konsole zeigt nur, was das echte Werkzeug ausgibt. Hinweise (z. B. „Pipes sind nicht nachgebildet“) stehen darunter bzw. in der Aufgabenliste.
- **Baustein:** `bausteine/konsole.js` setzt Tab-Ergänzung, Klick, Verkettung, `--help`, Verlauf, Strg+C, Zurücksetzen und den Editor nano um; einsetzen mit `scripts/paket.py bausteine <paketordner>`. Befehle, Ausgaben und Hilfetexte liefert das Paket aus der Referenzinstallation.
- **Rückmeldung am Zustand** (G4): Hinweise richten sich nach dem tatsächlichen Zustand der Simulation, typische Fehleingaben werden mit verständlichem Hinweis abgefangen.
- Simulationshinweis: Es ist erkennbar, dass nichts auf dem eigenen Rechner ausgeführt wird.

## Bewährte Bausteine aus den ITS11-Lernmodulen (Vorschlag, anpassbar)

- 💡 „Nice to know“: einmal einführen, dann dezent an der Fundstelle.
- Gestufter Hilfe-Knopf (entspricht den drei Tipp-Stufen).
- „Weiter“ wird aktiv, sobald die Aufgaben der Seite erledigt sind; „Schritt überspringen“ ist immer sichtbar. Lenkt, ohne zu sperren (Katalog A19).
- Client links, Server rechts, wenn zwei Systeme zusammenspielen.
- Konsole als root, wenn das Thema es nahelegt; sonst bewusst entscheiden.
