"""Eigene Anpassungen des Frameworks an den Kopien aus dem Lernpaket-Kompass.

kompass_uebernahme.py wendet sie nach jedem Kopieren an. Jeder Eintrag ist (Beschreibung, Anker, Ersatz):
Der Anker muss genau einmal in der Datei vorkommen, sonst bricht die Übernahme ab und der Eintrag muss an
den neuen Kompass-Stand angepasst werden. Neue Anpassungen an engine.js, tafel.js, index.html, paket.py oder
pruefe_paket.py gehören hierher, nicht direkt in die Kopien. CSS-Anpassungen stehen in vorlage/css/segel.css.
"""
from _bloecke import ZAHL, KENNZ, CHECKS, RESET_TIPP, BEISPIEL, OFFEN, BEFEHLE, BEFEHLE2

KOPF_ENGINE = ('/* Anpassungen des segel-ai-frameworks (wartung/anpassungen.py): deutsche Zahlen, ✓/✗ an Antworten, '
               'Tippfehler-Hinweis, Seite zurücksetzen, Beispiel Schritt für Schritt, Befehlskasten, weitere Inhaltsprüfungen '
               '(A11, A12, P10, Merkblatt), offene Übungen beim Namen, Tafelbild als ganzer Input oder Mittelteil, Hell/Dunkel. */\n')

THEMA = r"""  /* ---------- Hell/Dunkel (Anpassung des Frameworks) ---------- */
  // Ohne gespeicherte Wahl folgt das Paket der Systemeinstellung. Die Wahl ist eine Bequemlichkeit im Browser
  // (localStorage, alle Pakete gemeinsam), kein Lernstand und nichts für SCORM. Gedruckt wird hell (segel.css).
  var THEMA_KEY = 'segel-thema';
  function themaGespeichert() { try { var t = localStorage.getItem(THEMA_KEY); return t === 'light' || t === 'dark' ? t : null; } catch (_) { return null; } }
  function themaSystem() { try { return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'; } catch (_) { return 'light'; } }
  function themaSetzen(t) {
    document.documentElement.setAttribute('data-theme', t);
    var b = document.getElementById('themaKnopf'); if (!b) return;
    b.setAttribute('aria-pressed', t === 'dark' ? 'true' : 'false');
    b.title = t === 'dark' ? 'Hell anzeigen' : 'Dunkel anzeigen';
  }
  function themaUmschalten() {
    var neu = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem(THEMA_KEY, neu); } catch (_) {}
    themaSetzen(neu);
  }
  (function themaStart() {
    var kopf = document.querySelector('.kopf');
    if (kopf && !document.getElementById('themaKnopf')) kopf.appendChild(el('button', { type: 'button', id: 'themaKnopf', class: 'thema-knopf noprint', 'aria-label': 'Hell oder dunkel anzeigen', html: '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" style="display:block"><circle cx="10" cy="10" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 2a8 8 0 0 1 0 16z" fill="currentColor"/></svg>', onclick: themaUmschalten }));
    themaSetzen(themaGespeichert() || themaSystem());
    try { window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () { if (!themaGespeichert()) themaSetzen(themaSystem()); }); } catch (_) {}
  })();

"""

MERKBLATT = r"""    else {
      LZ.forEach(function (z) { if (!P.merkblatt.some(function (m) { return m.lz === z.id; })) hinweise.push('Merkblatt ohne Abschnitt zu ' + z.id + '.'); });
      P.merkblatt.forEach(function (a) { (a.zeilen || []).forEach(function (zl, i) {  // SeGeL: genau eine Lücke je Zeile
        var n = (String(zl.text || '').match(/___/g) || []).length;
        if (n !== 1) fehler.push('Merkblatt ' + a.lz + ', Zeile ' + (i + 1) + ': genau eine Lücke „___“ je Zeile (jetzt ' + n + '), sonst passen Lücken und Eingabefelder nicht zusammen.');
        if (String(zl.loesung || '').replace(/<[^>]+>/g, '').trim().split(/\s+/).length > 4) hinweise.push('Merkblatt ' + a.lz + ', Zeile ' + (i + 1) + ': Lösung möglichst ein Begriff (höchstens vier Wörter).');
      }); });
    }
"""

TAFEL_UMFANG = r"""      // SeGeL: Umfang nach Entscheidung der Lehrkraft – ganzer Input (tafel.umfang: 'input', etwa 20 Minuten) oder nur der Mittelteil (Kompass-Standard)
      var tmin = sz.reduce(function (a, x) { return a + (Number(x.minuten) || 0); }, 0);
      if (P.tafel.umfang === 'input') {
        if (tmin > 20) hinweise.push('Tafelbild: Szenen zusammen ' + tmin + ' Minuten – der Input dauert höchstens etwa 20 Minuten.');
        else if (!tmin && sz.length > 8) hinweise.push('Tafelbild mit ' + sz.length + ' Szenen: Minuten je Szene (minuten) angeben, damit die Dauer prüfbar ist (höchstens etwa 20 Minuten).');
      } else if (sz.length > 4) hinweise.push('Tafelbild mit ' + sz.length + ' Szenen – als Mittelteil des Inputs genügen zwei bis vier. Soll es den ganzen Input tragen: tafel.umfang = \'input\'.');
"""

ENGINE = [
    ('Hinweis am Dateianfang', '/* =====================================================================\n   Lernpaket-Engine',
     KOPF_ENGINE + '/* =====================================================================\n   Lernpaket-Engine'),
    ('Deutsche Zahlen, ✓/✗', "  function zahlLesen(s) { s = String(s || '').trim().replace(/\\s/g, '').replace(',', '.'); return s === '' || isNaN(+s) ? null : +s; }\n",
     ZAHL + KENNZ),
    ('Zuordnen: Feld mit Zeichen', "grid.appendChild(el('div', { html: p.links })); grid.appendChild(s);",
     "grid.appendChild(el('div', { html: p.links })); grid.appendChild(el('div', { class: 'zfeld' }, [s]));"),
    ('Zuordnen markieren', "markieren: function () { sels.forEach(function (s, i) { s.style.borderColor = s.value === f.paare[i].rechts ? 'var(--ok)' : 'var(--bad)'; }); },",
     "markieren: function () { sels.forEach(function (s, i) { kennzeichnen(s, s.value === f.paare[i].rechts); }); },"),
    ('Zuordnen Rückmeldung', "'Rot markierte Zuordnungen stimmen noch nicht.'", "'Die mit ✗ markierten Zuordnungen stimmen noch nicht.'"),
    ('Zuordnen zurücksetzen', "zuruecksetzen: function () { sels.forEach(function (s) { s.value = ''; s.style.borderColor = ''; }); },",
     "zuruecksetzen: function () { sels.forEach(function (s) { s.value = ''; kennzeichnen(s, null); }); },"),
    ('Eingabe markieren', "markieren: function () { inp.style.borderColor = richtig() ? 'var(--ok)' : 'var(--bad)'; },",
     "markieren: function () { kennzeichnen(inp, richtig()); },"),
    ('Eingabe zurücksetzen', "zuruecksetzen: function () { inp.value = ''; inp.style.borderColor = ''; },",
     "zuruecksetzen: function () { inp.value = ''; kennzeichnen(inp, null); },"),
    ('Tippfehler-Hinweis', "          return t ? t.feedback : (f.feedbackFalsch || '');\n",
     "          if (t) return t.feedback;\n          if (f.typ === 'text' && tippfehler(inp.value, f.akzeptiert)) return 'Fast – vielleicht ein Tippfehler? Prüfe die Schreibweise.';\n          return f.feedbackFalsch || '';\n"),
    ('Zurücksetzen und Tippfehler (Funktionen)', "  /* ---------- Fragen-Baustein ---------- */\n",
     RESET_TIPP + "  /* ---------- Fragen-Baustein ---------- */\n"),
    ('Inhaltsprüfungen A11, P10, A12', "    if (WELTSPIEL && typeof WELTSPIEL.start !== 'function')",
     CHECKS + "    if (WELTSPIEL && typeof WELTSPIEL.start !== 'function')"),
    ('Merkblatt: eine Lücke je Zeile', "    else LZ.forEach(function (z) { if (!P.merkblatt.some(function (m) { return m.lz === z.id; })) hinweise.push('Merkblatt ohne Abschnitt zu ' + z.id + '.'); });\n",
     MERKBLATT),
    ('Tafelbild bewusst weggelassen', "    if (!P.tafel) hinweise.push('Kein Tafelbild (PAKET.tafel): Zwei bis vier Tafelbild-Szenen aus den Bildern des Pakets gehören zu jedem Paket (Soll).');",
     "    if (P.tafel === false) { /* SeGeL: bewusst ohne Tafelbild (Entscheidung im Steckbrief) */ }\n"
     "    else if (!P.tafel) hinweise.push('Kein Tafelbild (PAKET.tafel). Im Steckbrief entscheiden: ganzer Input, nur Mittelteil oder bewusst keins (PAKET.tafel = false).');"),
    ('Tafelbild-Umfang', "      if (sz.length > 4) hinweise.push('Tafelbild mit ' + sz.length + ' Szenen – es ersetzt nur den Mittelteil des Inputs (Erklären und Beispiel): zwei bis vier Szenen genügen.');\n",
     TAFEL_UMFANG),
    ('Befehlskasten neben der Szene', "        if (s.inhalt) b.feld('Kurz erklärt', s.inhalt);\n",
     "        if (s.inhalt) b.feld('Kurz erklärt', s.inhalt);\n" + BEFEHLE),
    ('Befehlskasten ohne Szene', "        if (s.inhalt) koerper.appendChild(el('div', { html: s.inhalt }));\n",
     "        if (s.inhalt) koerper.appendChild(el('div', { html: s.inhalt }));\n" + BEFEHLE2),
    ('Bühne: Meldungsfeld nach außen', "    var b = { el: raster, box: box, notiz: notiz, demoLaeuft: false };",
     "    var b = { el: raster, box: box, notiz: notiz, demoLaeuft: false, iMeld: iMeld };"),
    ('Station: Seite zurücksetzen', "        testHaken.push({ art: 'interaktion', obj: obj });\n      } else {",
     "        if (obj.zuruecksetzen) steuer.appendChild(zuruecksetzKnopf(obj, b.iMeld).firstChild);  // G5, im Stationskopf, damit die Szene ganz sichtbar bleibt\n"
     "        testHaken.push({ art: 'interaktion', obj: obj, el: b.box });\n      } else {"),
    ('Übung: Seite zurücksetzen', "      if (u.steckbrief) b.feld('Steckbrief', u.steckbrief, false);\n      testHaken.push({ art: 'interaktion', obj: obj });",
     "      if (u.steckbrief) b.feld('Steckbrief', u.steckbrief, false);\n"
     "      if (obj.zuruecksetzen) b.el.firstChild.appendChild(zuruecksetzKnopf(obj, b.iMeld));  // G5\n"
     "      testHaken.push({ art: 'interaktion', obj: obj, el: b.box });"),
    ('Beispiel Schritt für Schritt (Funktion)', "  function legacyBeispiel(s) {\n", BEISPIEL + "  function legacyBeispiel(s) {\n"),
    ('Beispiel Schritt für Schritt (Aufruf)',
     "    var se = s.beispiel.selbsterklaerung;\n"
     "    bsp.appendChild(el('ol', {}, (s.beispiel.schritte || []).map(function (x, k) {\n"
     "      if (se && se.schritt === k + 1 && x.warum) return el('li', {}, [el('div', { html: x.tun }), selbsterklaeren(se.frage, x.warum)]);\n"
     "      return el('li', {}, [el('div', { html: x.tun }), x.warum ? el('div', { class: 'warum', html: 'Warum: ' + x.warum }) : null]);\n"
     "    })));\n",
     "    bsp.appendChild(beispielSchritte(s.beispiel));  // SeGeL: Schritt für Schritt, optional mit Darstellung (beispiel.interaktion)\n"),
    ('Offene Übungen beim Namen',
     "      var offen = UEBUNGEN.filter(function (u) { return !S.ue[u.id]; }).length;\n"
     "      if (offen) c.appendChild(msg('Empfehlung: Du hast noch ' + offen + ' Übung(en) offen. Du kannst trotzdem starten.', 'warn'));\n",
     OFFEN),
    ('Druck immer hell', "w.document.write('<!DOCTYPE html><html lang=\"de\"><head>",
     "w.document.write('<!DOCTYPE html><html lang=\"de\" data-theme=\"light\"><head>"),
    ('Hell/Dunkel', "  /* ---------- Schnittstelle für automatische Tests ---------- */\n",
     THEMA + "  /* ---------- Schnittstelle für automatische Tests ---------- */\n"),
    ('Schnittstelle', "    scormAktiv: SC.aktiv\n  };",
     "    scormAktiv: SC.aktiv,\n    thema: themaUmschalten,\n    abstand: abstand,\n    tippfehler: tippfehler\n  };"),
]

TAFEL = [
    ('Knopf Hell/Dunkel', "          el('button', { type: 'button', class: 'tafel-mini', title: 'Vollbild (F)'",
     "          el('button', { type: 'button', class: 'tafel-mini', title: 'Hell/Dunkel', 'aria-label': 'Hell oder dunkel anzeigen', html: '<svg viewBox=\"0 0 20 20\" width=\"18\" height=\"18\" aria-hidden=\"true\" style=\"display:block\"><circle cx=\"10\" cy=\"10\" r=\"8\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"/><path d=\"M10 2a8 8 0 0 1 0 16z\" fill=\"currentColor\"/></svg>', onclick: function () { if (window.LERNPAKET && window.LERNPAKET.thema) window.LERNPAKET.thema(); } }),  // Anpassung des Frameworks\n"
     "          el('button', { type: 'button', class: 'tafel-mini', title: 'Vollbild (F)'"),
    ('Fest belegte Tasten', "        if (w.taste) Z.tasten[w.taste.toLowerCase()] = klick;\n",
     "        if (w.taste) {  // Anpassung des Frameworks: fest belegte Tasten nicht überschreiben\n"
     "          if (/^[1-9epwf?]$/i.test(w.taste)) console.error('Tafelbild: Werkzeug-Taste „' + w.taste + '“ ist fest belegt (1–9 Szenen, E, P, W, F, ?). Andere Taste wählen.');\n"
     "          else Z.tasten[w.taste.toLowerCase()] = klick;\n        }\n"),
]

INDEX = [
    ('Eigene Stile', '<link rel="stylesheet" href="css/tafel.css">\n',
     '<link rel="stylesheet" href="css/tafel.css">\n<link rel="stylesheet" href="css/segel.css">  <!-- Anpassungen des Frameworks -->\n'),
]

PAKET_PY = [
    ('Hilfe: bausteine', "  python3 paket.py bauen <paketordner>\n",
     "  python3 paket.py bausteine <paketordner> [<paketordner> ...] [--quelle <ordner>]\n"
     "      (Anpassung des Frameworks) Setzt gemeinsame Kurs-Dateien in ein oder mehrere Pakete ein: *.js nach js/,\n"
     "      *.css nach css/, und trägt sie in index.html vor js/inhalt.js ein. Standardquelle sind die Bausteine des\n"
     "      Frameworks (bausteine/, z. B. Konsole); mit --quelle ein eigener Kursordner. Nach jeder Änderung erneut aufrufen.\n\n"
     "  python3 paket.py bauen <paketordner>\n"),
    ('Funktion bausteine', "def main():\n",
     "def bausteine(a):  # Anpassung des Frameworks\n"
     "    quelle = a.quelle or os.path.join(HIER, '..', 'bausteine')\n"
     "    dateien = sorted(f for f in os.listdir(quelle) if f.endswith(('.js', '.css')))\n"
     "    if not dateien:\n"
     "        sys.exit(f'Keine .js- oder .css-Dateien in {quelle}.')\n"
     "    for root in a.ordner:\n"
     "        idx = os.path.join(root, 'index.html')\n"
     "        if not os.path.isfile(idx):\n"
     "            sys.exit(f'{idx} fehlt – ist {root} ein Paket aus der Vorlage?')\n"
     "        html = open(idx, encoding='utf-8').read()\n"
     "        for f in dateien:\n"
     "            unter = 'js' if f.endswith('.js') else 'css'\n"
     "            os.makedirs(os.path.join(root, unter), exist_ok=True)\n"
     "            shutil.copyfile(os.path.join(quelle, f), os.path.join(root, unter, f))\n"
     "            pfad = f'{unter}/{f}'\n"
     "            if pfad in html:\n"
     "                continue\n"
     "            if unter == 'js':\n"
     "                html = html.replace('<script src=\"js/inhalt.js\">', f'<script src=\"{pfad}\"></script>\\n<script src=\"js/inhalt.js\">', 1)\n"
     "            else:\n"
     "                html = html.replace('</head>', f'<link rel=\"stylesheet\" href=\"{pfad}\">\\n</head>', 1)\n"
     "        open(idx, 'w', encoding='utf-8').write(html)\n"
     "        print(f'{root}: {\", \".join(dateien)} eingesetzt.')\n\n\n"
     "def main():\n"),
    ('Befehl bausteine', "    z = sub.add_parser('zip'); z.add_argument('ordner'); z.add_argument('--aus')\n",
     "    z = sub.add_parser('zip'); z.add_argument('ordner'); z.add_argument('--aus')\n"
     "    bs = sub.add_parser('bausteine'); bs.add_argument('ordner', nargs='+'); bs.add_argument('--quelle')\n"),
    ('Aufruf bausteine', "    else:\n        zippen(a)\n",
     "    elif a.cmd == 'bausteine':\n        bausteine(a)\n    else:\n        zippen(a)\n"),
]

LOESE_NEU = '''    # Anpassung des Frameworks: vor der Musterlösung einmal lösen und zurücksetzen (G5: zuruecksetzen() muss den
    # Ausgangszustand herstellen) und Querscrollen in Konsolen erkennen; liefert Befunde.
    loese = """(() => { const b = []; LERNPAKET.aktuelleTeile().forEach(t => {
        const o = t.obj;
        if (t.art === 'demo' && o && o.alle) o.alle();
        if (t.art === 'interaktion' && o) {
          if (o.zuruecksetzen && o.loesen && t.el) {
            const vor = t.el.innerText; o.loesen(); o.zuruecksetzen();
            if (t.el.innerText !== vor) b.push('Zurücksetzen stellt den Ausgangszustand nicht her');
          }
          if (o.loesen) o.loesen();
        }
        if (t.art === 'frage') { o.loesungEinsetzen(); const k = o.el.querySelector('button.pruefen'); if (k && !k.hidden) k.click(); }
      });
      const quer = [...document.querySelectorAll('main *')].filter(e => e.scrollWidth > e.clientWidth + 1 && ['auto', 'scroll'].includes(getComputedStyle(e).overflowX) && /pre/.test(getComputedStyle(e).whiteSpace)).length;
      if (quer) b.push(quer + ' Element(e) mit Querscrollen (white-space: pre-wrap verwenden)');
      return b; })()"""
    reihen_js = "[...document.querySelectorAll('.frage')].map(f => [...f.querySelectorAll('label, select option')].map(x => x.textContent.trim()).join('|')).join('#')"
'''

PRUEFE_PY = [
    ('Chromium-Pfad aus PW_CHROMIUM', "            b = pw.chromium.launch()\n",
     "            b = pw.chromium.launch(executable_path=os.environ.get('PW_CHROMIUM') or None)  # Anpassung des Frameworks\n"),
    ('Lösen mit Prüfung des Zurücksetzens',
     '''    loese = """(() => { LERNPAKET.aktuelleTeile().forEach(t => {
        if (t.art === 'demo' && t.obj && t.obj.alle) t.obj.alle();
        if (t.art === 'interaktion' && t.obj && t.obj.loesen) t.obj.loesen();
        if (t.art === 'frage') { t.obj.loesungEinsetzen(); const b = t.obj.el.querySelector('button.pruefen'); if (b && !b.hidden) b.click(); }
      }); })()"""
''', LOESE_NEU),
    ('Befunde sammeln', "    weiter_frueh, weiter_fehlt = [], []\n",
     "    weiter_frueh, weiter_fehlt = [], []\n    befunde, reihen = [], {}  # Anpassung des Frameworks\n"),
    ('Reihenfolge merken', "        if bilder and i == 0:\n            pg.screenshot(path=os.path.join(bilder, '1-station.png'), full_page=False)\n        pg.evaluate(loese)\n",
     "        reihen[sid] = pg.evaluate(reihen_js)\n"
     "        if bilder and i == 0:\n            pg.screenshot(path=os.path.join(bilder, '1-station.png'), full_page=False)\n"
     "        befunde += [f'{sid}: {x}' for x in pg.evaluate(loese)]\n"),
    ('Übung lösen mit Befunden', "        pg.evaluate(loese)\n        pg.wait_for_timeout(60)\n",
     "        befunde += [f'{uid}: {x}' for x in pg.evaluate(loese)]\n        pg.wait_for_timeout(60)\n"),
    ('Mischen und Zurücksetzen bewerten', "    z = pg.evaluate('LERNPAKET.zustand()')\n    offen = [u for u in info['ue']",
     "    # Anpassung des Frameworks: Mischen (A10) und Zurücksetzen/Zeilenumbruch (G5)\n"
     "    gleich = []\n"
     "    for i, sid in enumerate(info['st']):\n"
     "        if '|' not in reihen.get(sid, ''):\n"
     "            continue\n"
     "        neu_r = set()\n"
     "        for _ in range(4):\n"
     "            pg.evaluate(f\"LERNPAKET.zeige('entdecken', {i})\")\n"
     "            neu_r.add(pg.evaluate(reihen_js))\n"
     "        if neu_r == {reihen[sid]}:\n"
     "            gleich.append(sid)\n"
     "    punkt(not gleich, 'Inhalt', 'Antworten im Kurz-Check werden bei jedem Aufruf neu gemischt.' if not gleich else 'Reihenfolge der Antworten bleibt bei 5 Aufrufen gleich: ' + ', '.join(gleich), gelb=True)\n"
     "    punkt(not befunde, 'Bedienung', 'Zurücksetzen und Zeilenumbruch in Ordnung.' if not befunde else 'Befunde: ' + '; '.join(befunde[:8]), gelb=True)\n"
     "    z = pg.evaluate('LERNPAKET.zustand()')\n    offen = [u for u in info['ue']"),
    ('Tafelbild-Umfang', "    if n > 4:\n        punkt(False, 'Tafelbild', f'{n} Szenen – das Tafelbild ersetzt nur den Mittelteil des Inputs (Erklären und Beispiel): zwei bis vier Szenen genügen.', gelb=True)\n",
     "    # Anpassung des Frameworks: Umfang nach Entscheidung der Lehrkraft (tafel.umfang: 'input' = ganzer Input, sonst Mittelteil)\n"
     "    if pg.evaluate(\"(PAKET.tafel || {}).umfang\") == 'input':\n"
     "        minuten = pg.evaluate('(PAKET.tafel.szenen || []).reduce((a, s) => a + (Number(s.minuten) || 0), 0)')\n"
     "        if minuten > 20:\n"
     "            punkt(False, 'Tafelbild', f'Szenen zusammen {minuten} Minuten – der Input dauert höchstens etwa 20 Minuten.', gelb=True)\n"
     "        elif not minuten and n > 8:\n"
     "            punkt(False, 'Tafelbild', f'{n} Szenen ohne Minutenangabe (szenen[].minuten): Dauer bitte prüfen, höchstens etwa 20 Minuten.', gelb=True)\n"
     "    elif n > 4:\n"
     "        punkt(False, 'Tafelbild', f'{n} Szenen – als Mittelteil des Inputs genügen zwei bis vier. Für den ganzen Input: tafel.umfang = \\'input\\'.', gelb=True)\n"),
]

BEISPIEL_PAKET = [  # Merkblatt des Beispiels: genau eine Lücke je Zeile, Lösung ein Begriff
    ('Merkblatt LZ1', "{ text: 'Die Stellenwerte eines Bytes von rechts nach links: 1, 2, 4, ___, ___, ___, ___, 128.', loesung: '8, 16, 32, 64' }",
     "{ text: 'Von rechts nach links verdoppelt sich der Stellenwert jeder Stelle; die höchste Stelle eines Bytes hat den Stellenwert ___.', loesung: '128' }"),
    ('Merkblatt LZ2', "loesung: '0 (die Stelle bleibt stehen)' }", "loesung: '0' }"),
    ('Merkblatt LZ3a', "loesung: '2ⁿ (2 hoch n)' }", "loesung: '2ⁿ' }"),
    ('Merkblatt LZ3b', "loesung: '2ⁿ − 1, bei 8 Bit also 255' }", "loesung: '2ⁿ − 1' }"),
]

MANIFEST = [
    ('Eigene Stile im Manifest', '      <file href="css/tafel.css"/>\n',
     '      <file href="css/tafel.css"/>\n      <file href="css/segel.css"/>\n'),
]

DATEIEN = {  # Pfad im Skill -> Liste der Anpassungen
    'vorlage/quelle/paket.js': BEISPIEL_PAKET,
    'vorlage/imsmanifest.xml': MANIFEST,
    'vorlage/js/engine.js': ENGINE,
    'vorlage/js/tafel.js': TAFEL,
    'vorlage/index.html': INDEX,
    'scripts/paket.py': PAKET_PY,
    'scripts/pruefe_paket.py': PRUEFE_PY,
}

# ---------------------------------------------------------------------------------------------------------
# v1.1 (2026-12-03, Rückmeldung von Azubis zu einem Elektro-Paket ITT11):
# Antworten und Szenen bleiben in der Sitzung erhalten, offene Station zeigt den Stoppgrund,
# Teil A im Abschluss mit Antwort, Lösung und Erklärung, Kurz-Check zählt nur den ersten Versuch als „auf Anhieb“.
SITZUNG_VAR = """  var suNr = 0;           // SeGeL: Nummer des Versuchs in dieser Sitzung (Schlüssel für gemerkte Szenen)
  var SITZUNG = { szenen: {}, fragen: {}, checks: {} };  // SeGeL: Antworten und Szenen dieser Sitzung, nicht gespeichert (suspend_data hat nur 4096 Zeichen)
"""

SZENE_START = r"""    // SeGeL: Die Szene bleibt in der Sitzung erhalten (Hin- und Herschalten). Sie spricht über eine Weiterleitung
    // mit der jeweils aktuellen Ansicht; Szenen ohne zuruecksetzen() bekommen „Szene neu beginnen“.
    b.start = function () {
      var key = modus === 'pruefung' ? 'A' + suNr : ANSICHT.teil + '|' + ANSICHT.i + '|' + modus;
      var alt = SITZUNG.szenen[key];
      if (alt && alt.x === x) {
        alt.box.classList.remove('demo');
        box.parentNode.replaceChild(alt.box, box); box = b.box = alt.box; alt.ziel.api = api; b.obj = alt.obj; b.merk = alt; b.ordne();
        if (alt.erledigt) setTimeout(function () { api.erledigt(alt.erledigt); }, 0);
        if (!b.obj.zuruecksetzen && modus !== 'pruefung') iMeld.parentNode.appendChild(el('button', { type: 'button', class: 'ruhig klein', text: '↺ Szene neu beginnen', onclick: function () { delete SITZUNG.szenen[key]; render(); } }));
        return b.obj;
      }
      var ziel = { api: api }, pa = { kit: KIT, modus: modus };
      ['erledigt', 'meldung', 'erklaere', 'sage', 'demo'].forEach(function (k) { pa[k] = function () { return ziel.api[k].apply(null, arguments); }; });
      b.obj = (x.interaktion(box, pa) || {});
      b.merk = SITZUNG.szenen[key] = { x: x, box: box, obj: b.obj, ziel: ziel };
      b.ordne(); return b.obj;
    };
"""

FRAGE_MERKEN = r"""    if (modus === 'lernen') {  // SeGeL: Antwort und Prüfstand bleiben in der Sitzung erhalten (Hin- und Herschalten)
      var sk = 'F|' + ANSICHT.teil + '|' + ANSICHT.i + '|' + f.id, merk = SITZUNG.fragen[sk];
      var merke = function (p) { var alt = SITZUNG.fragen[sk] || {}; SITZUNG.fragen[sk] = { s: E.stand ? E.stand() : null, p: p === undefined ? alt.p : p }; };
      ['change', 'input', 'click'].forEach(function (ev) { box.addEventListener(ev, function () { merke(); }); });
      bPruefen.addEventListener('click', function () { if (E.beantwortet()) merke('geprueft'); });
      bNochmal.addEventListener('click', function () { merke(null); });
      bLoesung.addEventListener('click', function () { merke('loesung'); });
      if (merk && E.setze) { E.setze(merk.s); if (merk.p === 'geprueft') setTimeout(function () { bPruefen.click(); }, 0); else if (merk.p === 'loesung') setTimeout(function () { bLoesung.click(); }, 0); }
    }
"""

STOPP = r"""      // SeGeL: Eine offene Station hat einen ruhigen „Weiter“-Knopf. Er zeigt, was noch fehlt, statt die Lernenden suchen zu lassen.
      function stoppText() { return !status.interaktion ? 'Weiter geht es, wenn die Szene geschafft ist' : 'Weiter geht es nach dem Kurz-Check'; }
      function stopp() {
        var t = msg('👉 ' + stoppText() + (status.interaktion ? ': Beantworte jede Frage und klicke auf „Prüfen“.' : '. Hier ist die Aufgabe.'), 'warn');
        var ziel;
        if (!status.interaktion && b) { ziel = b.el; b.iMeld.innerHTML = ''; b.iMeld.appendChild(t); }
        else if (checkBox) { ziel = checkBox; checkBox.open = true; var a = checkBox.querySelector('.stopp-text'); if (a) a.remove(); t.classList.add('stopp-text'); checkBox.insertBefore(t, checkBox.children[1] || null); }
        if (!ziel) return;
        ziel.scrollIntoView({ behavior: 'smooth', block: 'center' });
        ziel.classList.remove('stopp'); void ziel.offsetWidth; ziel.classList.add('stopp'); setTimeout(function () { ziel.classList.remove('stopp'); }, 4000);
      }
      // kein Knopf mit id „weiter“: er führt nicht weiter, sondern zeigt die offene Aufgabe
      function stoppKnopf(extra) { return el('span', { class: 'stopp-leiste' }, [extra || null, el('button', { type: 'button', class: 'ruhig', html: 'Weiter →', title: 'Zeigt, was noch fehlt', onclick: stopp })]); }
      function pruefeFertig() {
"""

TEIL_A = r"""  // SeGeL: Prüfpunkt aus Teil A mit eigener Antwort, Lösung und Erklärung (auswerten() liefert dazu optional antwort, loesung, erklaerung)
  function teilAErklaerung(p) {
    var h = '';
    if (p.antwort !== undefined) h += '<br><span class="klein">Deine Antwort:</span> ' + (p.antwort === '' || p.antwort === null ? '–' : p.antwort);
    if (p.loesung !== undefined && !p.ok) h += '<br><span class="klein">Richtig:</span> ' + p.loesung;
    if (p.erklaerung) h += '<br>' + p.erklaerung;
    return h;
  }
  function abgeben() {
"""

SITZUNG = [
    ('Sitzung: Speicher für Antworten und Szenen', "  var suLauf = null;      // laufender Versuch der Selbstüberprüfung (nicht gespeichert)\n",
     "  var suLauf = null;      // laufender Versuch der Selbstüberprüfung (nicht gespeichert)\n" + SITZUNG_VAR),
    ('Sitzung: Versuch bleibt beim Wechseln der Ansicht', "    if (teil !== 'pruefen' && suLauf && suLauf.phase !== 'fertig') suLauf = null;\n",
     "    // SeGeL: Ein angefangener Versuch der Selbstüberprüfung bleibt beim Wechseln der Ansicht erhalten.\n"),
    ('Sitzung: Versuchsnummer', "suLauf = { phase: SU.teilA ? 'A' : 'B', fragen: ziehen(), a: null, w: [] };",
     "suLauf = { phase: SU.teilA ? 'A' : 'B', fragen: ziehen(), a: null, w: [], nr: ++suNr };"),
    ('Sitzung: Teil B behält die Antworten',
     "      suLauf.w = suLauf.fragen.map(function (f, k) { var q = frage(f, 'pruefung', { nr: k + 1 }); c.appendChild(q.el); testHaken.push({ art: 'frage', obj: q }); return q; });\n",
     "      if (!suLauf.w.length) suLauf.w = suLauf.fragen.map(function (f, k) { return frage(f, 'pruefung', { nr: k + 1 }); });  // SeGeL: Antworten bleiben beim Wechseln\n"
     "      suLauf.w.forEach(function (q) { c.appendChild(q.el); testHaken.push({ art: 'frage', obj: q }); });\n"),
    ('Sitzung: Szene bleibt erhalten', "    b.start = function () { b.obj = (x.interaktion(box, api) || {}); b.ordne(); return b.obj; };\n", SZENE_START),
    ('Sitzung: erledigte Szene merken', "      erledigt: function (t) { if (b.demoLaeuft || modus === 'pruefung') return; iMeld.innerHTML = '';",
     "      erledigt: function (t) { if (b.demoLaeuft || modus === 'pruefung') return; if (b.merk) b.merk.erledigt = t || 'Erledigt.'; iMeld.innerHTML = '';"),
    ('Sitzung: Stand Auswahl', "        sperren: function (b) { rows.forEach(function (r) { r.inp.disabled = b; }); },\n",
     "        stand: function () { return rows.filter(function (r) { return r.inp.checked; }).map(function (r) { return r.x.i; }); },\n"
     "        setze: function (s) { rows.forEach(function (r) { r.inp.checked = (s || []).indexOf(r.x.i) >= 0; }); },\n"
     "        sperren: function (b) { rows.forEach(function (r) { r.inp.disabled = b; }); },\n"),
    ('Sitzung: Stand Zuordnen', "        sperren: function (b) { sels.forEach(function (s) { s.disabled = b; }); },\n",
     "        stand: function () { return sels.map(function (s) { return s.value; }); },\n"
     "        setze: function (w) { sels.forEach(function (s, i) { s.value = (w || [])[i] || ''; }); },\n"
     "        sperren: function (b) { sels.forEach(function (s) { s.disabled = b; }); },\n"),
    ('Sitzung: Stand Eingabe', "        sperren: function (b) { inp.disabled = b; },\n",
     "        stand: function () { return inp.value; },\n        setze: function (w) { inp.value = w || ''; },\n        sperren: function (b) { inp.disabled = b; },\n"),
    ('Sitzung: Stand Hotspot', "        sperren: function (b) { rs.forEach(function (r) { r.setAttribute('aria-disabled', b ? 'true' : 'false'); }); },\n",
     "        stand: function () { return gew; },\n"
     "        setze: function (w) { gew = w === undefined ? null : w; rs.forEach(function (r, i) { r.classList.toggle('gewaehlt', i === gew); }); },\n"
     "        sperren: function (b) { rs.forEach(function (r) { r.setAttribute('aria-disabled', b ? 'true' : 'false'); }); },\n"),
    ('Sitzung: Frage merkt Antwort', "    api.feedbackNachher = function () {", FRAGE_MERKEN + "    api.feedbackNachher = function () {"),
    ('Kurz-Check: Stand in der Sitzung', "    var geprueft = {}, richtig = {};\n",
     "    var kc = SITZUNG.checks[s.id] = SITZUNG.checks[s.id] || { geprueft: {}, richtig: {} }, geprueft = kc.geprueft, richtig = kc.richtig;  // SeGeL: bleibt in der Sitzung\n"),
    ('Kurz-Check: nur der erste Versuch zählt als „auf Anhieb“', "        geprueft[id] = 1; if (res.score >= 1) richtig[id] = 1;",
     "        if (!geprueft[id] && res.score >= 1) richtig[id] = 1; geprueft[id] = 1;  // SeGeL: nur der erste Versuch zählt als „auf Anhieb“"),
    ('Stoppgrund an offener Station', "      function pruefeFertig() {\n", STOPP),
    ('Stoppgrund in der Fußleiste',
     "        else if (darfUeberspringen(s)) leiste(ort, null, null, skipKnopf(i));\n        else if (S.uv[s.id] === 0) leiste(ort + ' · Zum Überspringen hat es nicht gereicht: erst die Szene, dann der Kurz-Check.');\n",
     "        else if (darfUeberspringen(s)) leiste(ort + ' · ' + stoppText(), null, null, stoppKnopf(skipKnopf(i)));\n"
     "        else if (S.uv[s.id] === 0) leiste(ort + ' · Zum Überspringen hat es nicht gereicht: erst die Szene, dann der Kurz-Check.', null, null, stoppKnopf());\n"),
    ('Teil A mit Antwort, Lösung, Erklärung (Funktion)', "  function abgeben() {\n", TEIL_A),
    ('Teil A mit Antwort, Lösung, Erklärung (Abschluss)',
     "      letzterVersuch.pp.forEach(function (p) { rb.appendChild(el('div', { class: 'msg ' + (p.ok ? 'ok' : 'bad'), html: (p.ok ? '✔ ' : '✘ ') + 'Teil A · ' + esc(p.lz) + ': ' + p.text })); });\n",
     "      letzterVersuch.pp.forEach(function (p) { rb.appendChild(el('div', { class: 'msg ' + (p.ok ? 'ok' : 'bad'), html: (p.ok ? '✔ ' : '✘ ') + 'Teil A · ' + esc(p.lz) + ': ' + p.text + teilAErklaerung(p) })); });\n"),
]
ENGINE += SITZUNG
