# Format für Fragen und Paketinhalt (Kompass-Vorlage)

> Feste Kopie aus Lernpaket-Kompass v1.2 (`skills/_gemeinsam/fragenformat.md`). Teil ③ heißt im Framework „Abschlusscheck“ (Feldname in `inhalt.js` weiterhin `nachweis`).

Alle Inhalte eines Pakets stehen in `js/inhalt.js` als ein Objekt `window.PAKET`. Die Engine (`js/engine.js`) setzt daraus Start, Entdecken, Üben, Nachweis und Abschluss zusammen und erfüllt dabei die technischen Muss-Punkte des Leitfadens automatisch. Die Beispieldatei in der Vorlage („Bits & Bytes“) zeigt jedes Feld im Einsatz.

## Frage

```js
{ id: 'F7', lz: 'LZ2', einsatz: ['check', 'nachweis'], typ: 'mc',
  frage: 'Wie lautet <b>100</b> als 8-Bit-Binärzahl?',
  optionen: [
    { text: '<code>01100100</code>', richtig: true },
    { text: '<code>00100110</code>', feedback: 'Die Ziffern sind verdreht – die 64 steht weiter links als die 4.' },
    { text: '<code>01100000</code>', feedback: 'Das ist 96: Der Rest 4 fehlt noch.' }
  ],
  erklaerung: '100 = 64 + 32 + 4 → 01100100.' }
```

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `id` | ja | eindeutig im Paket, z. B. `F7`. Wird als `N<Versuch>_F7` an die Lernplattform gemeldet und in der Auswertung genutzt. Nach dem ersten Einsatz nicht mehr umbenennen. |
| `lz` | ja | Lernziel, z. B. `LZ2` |
| `einsatz` | ja | Liste aus `check` (Kurz-Check), `nachweis` (Pool für Teil B), `uebung`, `vorwissen` |
| `typ` | ja | `mc`, `zuordnen`, `zahl`, `text`, `hotspot` (siehe unten) |
| `frage` | ja | Fragetext, HTML erlaubt |
| `erklaerung` | ja | Warum die richtige Antwort richtig ist (Feedback, P6) |
| `bild` | nein | Inline-SVG oder HTML über den Antworten (Bildfrage) |
| `hinweis` | nein | kurzer Tipp, der nach falscher Antwort im Kurz-Check erscheint |

## Fragetypen

- **`mc` – Multiple Choice / Bildfrage:** `optionen: [{text, richtig, feedback}]`. Sind mehrere Optionen richtig, wird automatisch Mehrfachauswahl („Kreuze alle richtigen an“) mit Teilpunkten. Jede Falschantwort bekommt ein `feedback`, das die zugrunde liegende Fehlvorstellung anspricht. Optionen werden gemischt (`mischen: false` schaltet das ab, z. B. bei „1 Bit, 2 Bit, 4 Bit“). Alle Optionen etwa gleich lang und gleich begründet; die Inhaltsprüfung meldet eine richtige Option, die mehr als 25 % länger ist als der Schnitt der falschen (G3, A11).
- **`zuordnen`:** `paare: [{links, rechts}]` (mindestens zwei, sinnvoll 3–5), optional `feedbackFalsch`. Rechte Seite wird gemischt angeboten.
- **`zahl`:** `zahl: {wert, toleranz, einheit}`; Komma und Punkt werden akzeptiert. `typisch: [{wert, feedback}]` für typische Fehlergebnisse.
- **`text`:** `akzeptiert: ['…']` mit allen richtigen Schreibweisen (Groß-/Kleinschreibung und doppelte Leerzeichen werden ignoriert). `typisch: [{antwort, feedback}]`. Liegt eine Eingabe nur knapp neben einer akzeptierten Antwort (Editierabstand 1 bis 4 Zeichen, 2 bis 8, sonst 3), meldet die Engine „Fast – vielleicht ein Tippfehler?“ statt eines inhaltlichen Hinweises; für eigene Interaktionen stehen `LERNPAKET.abstand(a, b)` und `LERNPAKET.tippfehler(eingabe, akzeptiert)` bereit.
- **`hotspot`:** `svg: '<svg viewBox="0 0 B H">…</svg>'` und `bereiche: [{x, y, w, h, label, richtig, feedback}]` (Rechteck) oder `{cx, cy, r, …}` (Kreis). Genau ein Bereich ist richtig; `label` wird vorgelesen (Barrierefreiheit).

## Paket

| Feld | Bedeutung |
|---|---|
| `id` | `<präfix>-<name>` (Präfix für Projekt oder Fach, z. B. `ping-`), gleich dem Identifier im Manifest |
| `titel`, `untertitel`, `dauer` | Anzeige |
| `version` | Pflicht, Form `'1.0'`. Steht klein in der Kopfzeile („v1.0“), in der Fußzeile und auf Ergebnis-PDF und Merkblatt; `paket.py zip` überträgt sie ins Manifest. Bei jeder Änderung erhöhen: Korrektur 1.0 → 1.1, neue Inhalte 2.0. |
| `bestehen` | 80 (Leitfaden) |
| `figur` | `{name, rolle}` der Story-Figur (Sprechblasen) |
| `leitsituation` | Einstiegstext der Figur (HTML) |
| `lernziele` | `[{id: 'LZ1', kurz, text: 'Ich kann …'}]` – drei bis acht |
| `vorwissen` | Liste von Fragen-IDs für den freiwilligen Vorwissens-Check (eine je Lernziel) |
| `glossar` | `[{begriff, erklaerung, vorab}]` – alle Fachbegriffe; `vorab: true` stellt den Begriff schon auf der Startseite vor (Vortraining). Unter jeder Station und Übung aufklappbar. |
| `stationen` | `[{id, titel, lz: [...], auftrag, leitfrage, inhalt, bild, beispiel: {titel, aufgabe, schritte: [{tun, warum}], selbsterklaerung: {schritt, frage}}, vertiefung, interaktion, mitdenken: {auftrag, muster}, beruf, steckbrief, check: [Fragen-IDs]}]` |
| `uebungen` | `[{id, titel, lz, auftrag, frage (ID) oder interaktion, tipps: [Denkanstoß, Teillösung, Lösung], mitdenken: {auftrag, muster}, reflexion: {frage, muster}, steckbrief}]` |
| `nachweis` | `{dauer, gewichtA (Prozent, Standard 50), einleitung, teilA: {titel, auftrag, inhalt, interaktion}, teilB: {proLZ: 2}}` |
| `merkblatt` | `[{lz, titel, zeilen: [{text mit ___, loesung}], fehler, beispiel, schema}]` – genau eine Lücke `___` je Zeile (die Engine erzeugt ein Feld pro Zeile; Abweichung meldet die Inhaltsprüfung als Fehler), Lösung möglichst ein Begriff; eine gerade Zeilenzahl je Lernziel hält das zweispaltige Raster sauber |
| `selbsttest` | fünf Fragen-IDs für die Rückseite des Merkblatts |
| `tafel` | optional: Tafelbild für einen freiwilligen Lehrer-Input (siehe „Tafelbild“ unten). Ohne dieses Feld gibt es kein Tafelbild. |
| `fragen` | Fragenpool (siehe oben) |

## Zum Mitdenken anregen (generatives Lernen)

- **Gelöstes Beispiel schrittweise:** Die Engine zeigt die `schritte` einzeln mit „Nächster Schritt ▶“, „◀ Zurück“ und „↺ Von vorn“; der aktuelle Schritt ist gerahmt. Optional `beispiel.interaktion: function (box) { …; return { zeige: function (schritt) { … } } }`: zeichnet dieselbe Darstellung wie im eigenen Versuch, `zeige(k)` stellt den Stand nach Schritt k dar (0 = Ausgangslage) und hebt hervor, was sich geändert hat. Regeln: `gestaltung.md`, „Gelöstes Beispiel“.
- **`beispiel.selbsterklaerung: {schritt, frage}`** – an einem entscheidenden Schritt des Lösungsbeispiels (Nummer ab 1) wird dessen `warum` zunächst verborgen. Die Lernenden lesen die Frage („Warum rechnest du mit 72 weiter?“), überlegen und schreiben, dann klappen sie die Begründung auf. Jedes Lösungsbeispiel sollte eine solche Frage haben.
- **`mitdenken: {auftrag, muster}`** – kurzer Auftrag nach einer Station oder Übung: skizzieren, in eigenen Worten zusammenfassen, jemand anderem erklären. Die Musterlösung lässt sich zum Vergleich aufklappen. Einträge werden nicht gespeichert.

## Ton und Video

Die Vorlage nutzt keinen Ton. Wer Ton oder Video einbaut, liefert immer den Text mit (Untertitel per `<track>` oder ein Transkript direkt darunter) und vermittelt nichts nur über Ton.

## Interaktionen

Simulationen, Bit-Schalter, Zuordnungen am Bild usw. sind Funktionen in `inhalt.js`:

```js
interaktion: function (box, api) {
  // box: leeres <div>, in das gezeichnet wird
  // api.erledigt('Text')      → Station/Übung gelöst (zeigt Erfolg und nächsten Schritt)
  // api.meldung('Text', art)  → Rückmeldung; art 'ok' | 'bad' | 'warn' | ''
  return {
    loesen: function () { /* setzt die Musterlösung ein – Pflicht, für den automatischen Test */ },
    auswerten: function () { /* nur Nachweis Teil A: [{lz: 'LZ1', text: 'Prüfpunkt', ok: true}] */ },
    zuruecksetzen: function () { /* optional: Ausgangszustand; die Engine zeigt dann „↺ Seite zurücksetzen“ (G5) */ }
  };
}
```

Stellt eine Interaktion `zuruecksetzen()` bereit, zeigt die Engine darunter „↺ Seite zurücksetzen“ mit einer Rückfrage, die bis zur nächsten Aktion gilt (A15, A16). Der Durchlauftest setzt die Musterlösung ein, setzt zurück und prüft, ob der Ausgangszustand wieder da ist. Pflicht überall, wo man sich festfahren kann (Konsole, Editor, Konfiguration).

Weitere Felder je Station bzw. Übung:

- **`befehle: [{syntax, text}]`** – Befehlskasten „Befehle dieser Seite“ (M11), von der Engine an fester Stelle vor Beispiel und Aufgabe gezeigt: Syntax mit Platzhaltern (`docker run <image>`), kein fertiger Aufgabenbefehl.
- **`erwartet: ['docker run', '-p']`** – was die Aufgaben dieser Seite verlangen (Befehle, Optionen, Begriffe). Die Inhaltsprüfung meldet jeden Eintrag, der weder im Befehlskasten, Inhalt oder Beispiel dieser oder einer früheren Seite noch im Glossar vorkommt (A12).

Konsolen-Simulationen nutzen den Baustein `bausteine/konsole.js` (Beschreibung im Dateikopf), eingesetzt mit `scripts/paket.py bausteine`.

Regeln: Antippen statt nur Ziehen (Tablet), per Tastatur bedienbar (`<button>`), Beschriftungen direkt im Bild, Farben über CSS-Variablen (`var(--ok)` usw.), keine externen Dateien, keine `alert/confirm/prompt`. Im Nachweis Teil A gibt es keine Rückmeldung während der Bearbeitung; Fehler wirken sich, wo möglich, realistisch aus.

## Tafelbild (optional)

Für Pakete mit einem freiwilligen Lehrer-Input (Leitfaden C2). `js/tafel.js` zeigt die Szenen als Präsentation: groß, ohne erklärenden Text, Schritt für Schritt. Nicht jedes Paket braucht das – sinnvoll vor allem bei Simulationen, Abläufen und Vergleichen.

```js
tafel: {
  titel: 'Bits & Bytes – Überblick',
  dauer: '15 Minuten',
  szenen: [
    { id: 'stellenwerte', titel: 'Stellenwerte', station: 'S1',
      erklaerung: '<p>Kurz, für Schüler zuschaltbar …</p>',
      zeichne: function (buehne, api) {
        // buehne: leeres <div> (Flex-Spalte, füllt den Bildschirm)
        // api.werkzeug({ icon, text, taste, typ: 'knopf'|'schalter'|'modus', gruppe, an, aktion(an, knopf) })
        //   → Knopf in der unteren Leiste mit Tastenkürzel; Rückgabe { setze(an), knopf }
        // api.praesentation → true, wenn ohne Erklärungen gestartet (index.html#tafel)
        return { aufraeumen: function () { /* Animationen stoppen */ } };
      } }
  ]
}
```

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `titel`, `dauer` | nein | Anzeige im Dialog und auf der Startseiten-Karte |
| `szenen[].titel` | ja | kurzer Name (2–3 Wörter); erscheint nur mit eingeschalteten Erklärungen |
| `szenen[].station` | ja | ID der Station, die das Thema vertieft – das Tafelbild zeigt nichts, was im Paket fehlt |
| `szenen[].erklaerung` | ja | 2–4 kurze Sätze für Schüler, die das Tafelbild selbst öffnen |
| `szenen[].zeichne` | ja | baut die Szene; nutzt dieselben Bausteine wie die Interaktionen der Stationen |

Regeln:

- **Kein erklärender Text auf der Bühne.** Erlaubt: Beschriftungen im Bild, Zahlen, Symbole. Die Lehrkraft erklärt mündlich; die Erklärung steht in `erklaerung`.
- **Dauer aus den Szenen**, höchstens etwa 20 Minuten; je Szene eine Kernaussage. Optional `szenen[].minuten`: Die Prüfung meldet eine Summe über 20 Minuten; ohne Minutenangaben erst ab mehr als zehn Szenen einen Hinweis. Die **letzte Szene sichert** (z. B. Vergleich mit aufdeckbaren Kennzahlen).
- Jede Szene trägt das Muster **Vorhersagen → Klicken → Deuten**: Werkzeuge so anlegen, dass die Lehrkraft erst fragen und dann auslösen oder aufdecken kann (Schalter „Anzahl zeigen“, „Dezimal“ usw.).
- Groß zeichnen: Die Bühne ist so breit wie der Beamer; Schrift und Linien in der Szene größer als in der Station.
- Werkzeuge mit sprechendem Kurztext und Tastenkürzel; Kürzel `e`, `p`, `w`, `f`, Ziffern und Pfeiltasten sind vom Tafelbild belegt.
- Nichts speichern: keine SCORM-Aufrufe, kein `localStorage`.
- Zum Tafelbild gehört ein **Ablaufplan** für die Lehrkraft (`lehrer/input-ablauf.md`, Vorlage im Skill `lernpaket-bauen`).

## Mengen (Richtwerte aus dem Leitfaden)

- Kurz-Check: 3–5 Fragen je Station, mindestens eine je Lernziel der Station; ab Station 3 eine Frage zu früheren Stationen (P10). Als Wiederholung gilt eine Frage zum Lernziel oder aus dem Kurz-Check einer früheren Station oder eine Frage mit `wiederholung: true`; die Inhaltsprüfung meldet Stationen ohne.
- Nachweis Teil B: `proLZ` = 2 Fragen je Lernziel pro Versuch; im Pool mindestens 4 je Lernziel, damit Wiederholungen nicht dieselben Fragen ziehen.
- Teil A: Prüfpunkte so verteilen, dass jedes Lernziel zusammen mit Teil B mindestens zwei Prüfungen hat.
- Selbsttest: 5 Fragen, aus allen Lernzielen gemischt.
