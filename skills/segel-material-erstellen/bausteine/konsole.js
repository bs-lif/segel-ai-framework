/* Baustein Konsole (SeGeL-Framework, Gestaltungsleitfaden „Simulationen“)
   Simulierte Shell für Interaktionen in inhalt.js. Einbinden: python3 scripts/paket.py bausteine <paketordner>
   (kopiert js/konsole.js und css/konsole.css ins Paket und trägt sie in index.html ein).

   var k = Konsole(box, {
     prompt: 'root@web01:~# ',                 // Text oder function () → Text
     befehle: {                                // je Befehl: function (args, k, zeile) → Text | {aus, status}
       ls: function (args, k) { return 'index.html  webserver.yml'; }
     },
     hilfe: { 'docker': '…', 'docker run': '…' },   // --help / -h, wörtlich aus der Referenzinstallation
     dateien: function () { return ['webserver.yml', 'inventory.yml', 'rollen/']; },  // Tab-Ergänzung der Argumente
     ergaenze: function (befehl, args, wort) { … }, // optional: eigene Kandidaten (z. B. Servernamen), sonst dateien()
     beiBefehl: function (zeile, status) { … },     // nach jeder Zeile, z. B. um Aufträge abzuhaken
     start: 'Willkommen …',                          // optionaler Text beim Start und nach dem Zurücksetzen
     hinweis: function (text) { … }                  // optional; Standard: Hinweis unter der Konsole (nicht in der Konsole)
   });
   k.eingabe('ls -l')   // führt eine Zeile aus wie getippt (für loesen() und Tests)
   k.schreibe(text), k.leeren(), k.zuruecksetzen(), k.fokus()
   k.nano(name, text, function (neu) { … })   // Editor nano als Überlagerung

   Verhalten (Beschlüsse Jürgen 2026-11-15/17, Rückmeldungen Docker 2026-10):
   - Tab-Ergänzung wie in der Bash: am Zeilenanfang Befehle, danach Dateien bzw. Server; eindeutig → ganz ergänzen plus
     Leerzeichen (bei Verzeichnissen „/“); mehrdeutig → bis zum gemeinsamen Anfang, zweiter Tab listet alle Möglichkeiten,
     danach Prompt und Eingabe unverändert; keine Möglichkeit → nichts.
   - Klick irgendwo in die Konsole setzt den Cursor ans Ende der Eingabezeile; Markieren zum Kopieren bleibt möglich.
   - Verkettung mit &&, || und ; wie in der Shell; Pipes, Umleitungen, $( ) und `…` werden als „nicht nachgebildet“ gemeldet.
   - Zeilen brechen um statt quer zu scrollen; Verlauf mit ↑/↓; Strg+C bricht die Eingabe ab, Strg+L leert.
   Alle Ausgaben und Meldungen der Befehle stammen aus einer echten Installation der Zielversion (G6). */
(function () {
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  // Zeile in Teile zerlegen: [{text, verbinder}] für ; && ||; Anführungszeichen respektieren
  function zerlege(zeile) {
    var teile = [], akt = '', q = null, i, c;
    for (i = 0; i < zeile.length; i++) {
      c = zeile[i];
      if (q) { akt += c; if (c === q) q = null; continue; }
      if (c === '"' || c === "'") { q = c; akt += c; continue; }
      if (c === ';') { teile.push({ text: akt, danach: ';' }); akt = ''; continue; }
      if ((c === '&' || c === '|') && zeile[i + 1] === c) { teile.push({ text: akt, danach: c + c }); akt = ''; i++; continue; }
      akt += c;
    }
    teile.push({ text: akt, danach: null });
    return teile.filter(function (t, k) { return t.text.trim() || k === 0; });
  }
  function nichtNachgebildet(text) {
    var q = null;
    for (var i = 0; i < text.length; i++) {
      var c = text[i];
      if (q) { if (c === q) q = null; continue; }
      if (c === "'" || c === '"') { q = c; continue; }
      if ((c === '|' || c === '&') && text[i + 1] === c) { i++; continue; }
      if (c === '|') return 'Pipes (|)';
      if (c === '>' || c === '<') return 'Umleitungen (> und <)';
      if (c === '`' || (c === '$' && text[i + 1] === '(')) return 'Befehlsersetzung ($( ) bzw. `…`)';
      if (c === '&') return 'Hintergrundprozesse (&)';
    }
    return null;
  }
  function woerter(text) {
    var w = [], akt = '', q = null, hat = false;
    for (var i = 0; i < text.length; i++) {
      var c = text[i];
      if (q) { if (c === q) q = null; else akt += c; continue; }
      if (c === '"' || c === "'") { q = c; hat = true; continue; }
      if (/\s/.test(c)) { if (akt || hat) w.push(akt); akt = ''; hat = false; continue; }
      akt += c;
    }
    if (akt || hat) w.push(akt);
    return w;
  }
  function gemeinsam(liste) {
    if (!liste.length) return '';
    var p = liste[0];
    liste.forEach(function (x) { while (x.indexOf(p) !== 0) p = p.slice(0, -1); });
    return p;
  }

  window.Konsole = function (box, opt) {
    opt = opt || {};
    var befehle = opt.befehle || {}, verlauf = [], vPos = 0, letzteTaste = '';
    var wurzel = el('div', 'konsole');
    var aus = el('div', 'konsole-aus');
    var zeile = el('div', 'konsole-zeile');
    var prompt = el('span', 'konsole-prompt');
    var inp = el('input', 'konsole-eingabe');
    inp.type = 'text'; inp.autocomplete = 'off'; inp.spellcheck = false; inp.setAttribute('autocapitalize', 'off');
    inp.setAttribute('aria-label', 'Eingabezeile der Konsole');
    zeile.appendChild(prompt); zeile.appendChild(inp);
    wurzel.appendChild(aus); wurzel.appendChild(zeile);
    box.appendChild(wurzel);
    var hinweisBox = el('div', 'konsole-hinweis'); hinweisBox.setAttribute('aria-live', 'polite');
    box.appendChild(hinweisBox);
    function hinweis(t) { if (opt.hinweis) opt.hinweis(t); else hinweisBox.textContent = t || ''; }
    function promptText() { return typeof opt.prompt === 'function' ? opt.prompt() : (opt.prompt || '$ '); }
    function zeichnePrompt() { prompt.textContent = promptText(); }
    function schreibe(t, cls) { if (t == null || t === '') return; var d = el('div', 'konsole-text' + (cls ? ' ' + cls : ''), String(t)); aus.appendChild(d); wurzel.scrollTop = wurzel.scrollHeight; }
    function fokus() { inp.focus(); var n = inp.value.length; inp.setSelectionRange(n, n); }

    function einzeln(text, alles) {
      var w = woerter(text);
      if (!w.length) return 0;
      var cmd = w[0], args = w.slice(1);
      if (cmd === 'clear') { aus.innerHTML = ''; return 0; }
      if (args.indexOf('--help') >= 0 || args.indexOf('-h') >= 0) {
        var schl = [cmd + ' ' + (args[0] || ''), cmd].filter(function (s) { return opt.hilfe && opt.hilfe[s.trim()] != null; })[0];
        if (schl) { schreibe(opt.hilfe[schl.trim()]); return 0; }
      }
      if (!befehle[cmd]) { schreibe(cmd + ': command not found'); return 127; }
      var r = befehle[cmd](args, api, alles);
      if (r && typeof r === 'object') { schreibe(r.aus); return r.status || 0; }
      schreibe(r);
      return 0;
    }
    function ausfuehren(text) {
      schreibe(promptText() + text, 'konsole-echo');
      if (text.trim()) { verlauf.push(text); }
      vPos = verlauf.length;
      hinweis('');
      var nn = nichtNachgebildet(text), status = 0;
      if (nn) { hinweis('Hinweis: ' + nn + ' sind in dieser Simulation nicht nachgebildet. Gib die Befehle einzeln ein.'); status = 2; }
      else {
        zerlege(text).forEach(function (t, k, teile) {
          var v = k ? teile[k - 1].danach : ';';  // Verbinder davor; übersprungene Teile lassen den Status stehen
          if (v === ';' || (v === '&&' && status === 0) || (v === '||' && status !== 0)) status = einzeln(t.text, text);
        });
      }
      if (opt.beiBefehl) opt.beiBefehl(text, status);
      zeichnePrompt();
      return status;
    }

    // Tab-Ergänzung wie in der Bash
    function ergaenzen() {
      var pos = inp.selectionStart, links = inp.value.slice(0, pos), rechts = inp.value.slice(pos);
      var m = links.match(/(\S*)$/), wort = m[1], vorher = links.slice(0, links.length - wort.length);
      var vorWoerter = woerter(vorher.split(/;|&&|\|\|/).pop());
      var kand;
      if (!vorWoerter.length) kand = Object.keys(befehle).concat(['clear']);
      else if (opt.ergaenze) kand = opt.ergaenze(vorWoerter[0], vorWoerter.slice(1), wort) || [];
      else kand = opt.dateien ? opt.dateien() : [];
      kand = kand.filter(function (k, i, a) { return k.indexOf(wort) === 0 && a.indexOf(k) === i; }).sort();
      if (!kand.length) return;
      var neu;
      if (kand.length === 1) neu = kand[0] + (/\/$/.test(kand[0]) ? '' : ' ');
      else {
        neu = gemeinsam(kand);
        if (neu === wort && letzteTaste === 'Tab') {
          schreibe(promptText() + inp.value, 'konsole-echo');
          schreibe(kand.join('  '));
        }
      }
      if (/ $/.test(neu) && /^ /.test(rechts)) rechts = rechts.slice(1);
      inp.value = vorher + neu + rechts;
      var c = (vorher + neu).length; inp.setSelectionRange(c, c);
    }

    inp.addEventListener('keydown', function (e) {
      var taste = e.key;
      if (taste === 'Tab') { e.preventDefault(); ergaenzen(); }
      else if (taste === 'Enter') { e.preventDefault(); var t = inp.value; inp.value = ''; ausfuehren(t); }
      else if (taste === 'ArrowUp') { e.preventDefault(); if (vPos > 0) { vPos--; inp.value = verlauf[vPos]; fokus(); } }
      else if (taste === 'ArrowDown') { e.preventDefault(); if (vPos < verlauf.length) { vPos++; inp.value = verlauf[vPos] || ''; fokus(); } }
      else if (e.ctrlKey && (taste === 'c' || taste === 'C')) { if (inp.selectionStart !== inp.selectionEnd) return; e.preventDefault(); schreibe(promptText() + inp.value + '^C', 'konsole-echo'); inp.value = ''; }
      else if (e.ctrlKey && (taste === 'l' || taste === 'L')) { e.preventDefault(); aus.innerHTML = ''; }
      letzteTaste = taste;
    });
    // Klick irgendwo in die Konsole: Cursor ans Ende der Eingabezeile, Markieren bleibt möglich
    wurzel.addEventListener('mouseup', function () {
      var s = window.getSelection && window.getSelection();
      if (s && String(s).length) return;
      fokus();
    });

    // Editor nano: Meldungen geprüft an nano 7.2 (Ubuntu 24.04, 80 Spalten); Fußzeile und Version der Zielversion über
    // opt.nanoFuss und opt.nanoVersion aus der Referenzinstallation übernehmen
    function nano(name, text, beiSpeichern) {
      var ov = el('div', 'nano');
      var kopf = el('div', 'nano-kopf', '  GNU nano ' + (opt.nanoVersion || '') + '    ' + name);
      var ta = el('textarea', 'nano-text'); ta.value = text || ''; ta.spellcheck = false; ta.setAttribute('aria-label', 'Editor nano: ' + name);
      var status = el('div', 'nano-status');
      var fuss = el('div', 'nano-fuss', opt.nanoFuss || '^G Help      ^O Write Out  ^W Where Is   ^K Cut        ^T Execute    ^C Location\n^X Exit      ^R Read File  ^\\ Replace    ^U Paste      ^J Justify    ^/ Go To Line');
      [kopf, ta, status, fuss].forEach(function (x) { ov.appendChild(x); });
      wurzel.appendChild(ov); zeile.hidden = true; aus.hidden = true;
      var geaendert = false, frage = null;
      ta.addEventListener('input', function () { geaendert = true; });
      function zu() { ov.remove(); zeile.hidden = false; aus.hidden = false; zeichnePrompt(); fokus(); }
      function speichern(dann) {
        frage = 'name';
        status.innerHTML = '';
        var f = el('input', 'nano-frage'); f.value = name; f.setAttribute('aria-label', 'File Name to Write');
        status.appendChild(el('span', 'nano-invers', 'File Name to Write: ')); status.appendChild(f);
        f.focus();
        f.addEventListener('keydown', function (e) {
          if (e.key === 'Enter') {
            e.preventDefault(); name = f.value; geaendert = false; frage = null;
            var n = ta.value.replace(/\n$/, '').split('\n').length;
            if (beiSpeichern) beiSpeichern(ta.value, name);
            status.textContent = '[ Wrote ' + n + ' line' + (n === 1 ? '' : 's') + ' ]';
            if (dann) dann(); else ta.focus();
          } else if (e.key === 'Escape' || (e.ctrlKey && (e.key === 'c' || e.key === 'C'))) { e.preventDefault(); frage = null; status.textContent = '[ Cancelled ]'; ta.focus(); }
        });
      }
      ov.addEventListener('keydown', function (e) {
        var t = (e.key || '').toLowerCase();
        if (frage === 'beenden') {
          e.preventDefault();
          if (t === 'y' || t === 'j') speichern(zu);
          else if (t === 'n') zu();
          else if (e.ctrlKey && t === 'c') { frage = null; status.textContent = '[ Cancelled ]'; ta.focus(); }
          return;
        }
        if (!e.ctrlKey || frage) return;
        if (t === 'o') { e.preventDefault(); speichern(); }
        else if (t === 'x') {
          e.preventDefault();
          if (!geaendert) return zu();
          frage = 'beenden';
          status.textContent = 'Save modified buffer?\n Y Yes\n N No           ^C Cancel';
          status.tabIndex = -1; status.focus();
        }
      });
      ta.focus();
      return { schliessen: zu, text: function () { return ta.value; } };
    }

    var api = {
      el: wurzel,
      eingabe: function (t) { return ausfuehren(t); },
      schreibe: function (t) { schreibe(t); },
      leeren: function () { aus.innerHTML = ''; },
      zuruecksetzen: function () { aus.innerHTML = ''; verlauf = []; vPos = 0; inp.value = ''; hinweis(''); var o = wurzel.querySelector('.nano'); if (o) { o.remove(); zeile.hidden = false; aus.hidden = false; } if (opt.start) schreibe(opt.start); zeichnePrompt(); },
      fokus: fokus,
      nano: nano
    };
    if (opt.start) schreibe(opt.start);
    zeichnePrompt();
    return api;
  };
})();
