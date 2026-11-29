#!/usr/bin/env python3
"""Steuerdienst für den simulierten Schülerdurchlauf (SKILL.md, Phase 3).

Ein frischer Agent bearbeitet das Paket nur über die Oberfläche, ohne Quelltext. Der Dienst öffnet das Paket
in einem Browser (Playwright) und nimmt einfache HTTP-Aufrufe entgegen:

    GET /ansicht                 sichtbarer Text der Seite (inkl. offener Überlagerungen wie nano) und
                                 nummerierte Bedienelemente [nr] Art „Beschriftung“
    GET /klick?nr=3              Bedienelement Nummer 3 anklicken (oder ?text=Weiter)
    GET /tippe?nr=5&text=ls -l   Text in Eingabefeld 5 tippen (ohne Enter)
    GET /taste?k=Enter           Taste drücken, z. B. Enter, Tab, Control+c, Control+o, Control+x, ArrowUp
    GET /bild                    Bildschirmfoto in den Arbeitsordner, Antwort: Dateiname

Aufruf (je Agent eigener Port und eigener Arbeitsordner, sonst überschreiben sich parallele Läufe gegenseitig):

    python3 steuerdienst.py <paketordner> --port 8701 --ordner durchlauf/schwach

Voraussetzung: pip install playwright && playwright install chromium (oder PW_CHROMIUM=<pfad zu chrome>).
Befunde aus dem Durchlauf vor dem Einbau an der Referenzinstallation prüfen.
"""
import argparse, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

ELEMENTE = """(() => {
  const sichtbar = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const els = [...document.querySelectorAll('button, a[href], input, select, textarea, summary, [role=button]')].filter(e => sichtbar(e) && !e.disabled);
  window.__sd = els;
  return els.map((e, i) => {
    const art = e.tagName === 'INPUT' ? 'eingabe' + (e.type && e.type !== 'text' ? ':' + e.type : '') : e.tagName.toLowerCase();
    const t = (e.getAttribute('aria-label') || e.innerText || e.value || e.placeholder || '').trim().replace(/\\s+/g, ' ').slice(0, 80);
    const wert = (e.tagName === 'INPUT' || e.tagName === 'TEXTAREA') && e.value ? ' = „' + e.value.slice(0, 60) + '“' : '';
    const an = e.checked ? ' [x]' : '';
    return '[' + i + '] ' + art + ' „' + t + '“' + wert + an;
  });
})()"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('paket')
    ap.add_argument('--port', type=int, default=8701)
    ap.add_argument('--ordner', default='durchlauf', help='eigener Arbeitsordner für Bilder und Notizen')
    a = ap.parse_args()
    os.makedirs(a.ordner, exist_ok=True)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit('Python-Playwright fehlt: pip install playwright && playwright install chromium')
    pw = sync_playwright().start()
    br = pw.chromium.launch(executable_path=os.environ.get('PW_CHROMIUM') or None)
    pg = br.new_page(viewport={'width': 1280, 'height': 900})
    pg.goto('file://' + os.path.abspath(os.path.join(a.paket, 'index.html')))
    pg.wait_for_timeout(400)
    nr_bild = [0]

    def ansicht():
        text = pg.evaluate("document.body.innerText")
        return text + '\n\n--- Bedienelemente ---\n' + '\n'.join(pg.evaluate(ELEMENTE))

    def element(q):
        pg.evaluate(ELEMENTE)
        if 'nr' in q:
            return pg.evaluate_handle(f"window.__sd[{int(q['nr'])}]").as_element()
        return pg.get_by_text(q['text'], exact=False).first

    class H(BaseHTTPRequestHandler):
        def log_message(self, *x):
            pass

        def do_GET(self):
            u = urlparse(self.path)
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            try:
                if u.path == '/ansicht':
                    antwort = ansicht()
                elif u.path == '/klick':
                    element(q).click(); pg.wait_for_timeout(250); antwort = ansicht()
                elif u.path == '/tippe':
                    e = element(q); e.click(); pg.keyboard.type(q.get('text', '')); antwort = ansicht()
                elif u.path == '/taste':
                    pg.keyboard.press(q.get('k', 'Enter')); pg.wait_for_timeout(250); antwort = ansicht()
                elif u.path == '/bild':
                    nr_bild[0] += 1
                    pfad = os.path.join(a.ordner, f'bild-{nr_bild[0]:03d}.png')
                    pg.screenshot(path=pfad, full_page=False); antwort = pfad
                else:
                    antwort = __doc__
                code = 200
            except Exception as e:  # Fehler als Text zurückgeben, Dienst läuft weiter
                antwort, code = f'Fehler: {e}', 400
            body = antwort.encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    print(f'Steuerdienst läuft auf http://127.0.0.1:{a.port}/ansicht (Arbeitsordner {a.ordner}). Beenden mit Strg+C.')
    try:
        HTTPServer(('127.0.0.1', a.port), H).serve_forever()
    except KeyboardInterrupt:
        pass
    br.close(); pw.stop()


if __name__ == '__main__':
    main()
