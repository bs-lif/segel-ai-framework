#!/usr/bin/env python3
"""Werkzeug zum Bauen von Lernpaketen aus der Kompass-Vorlage.

  python3 paket.py neu <zielordner> --id <präfix>-<name> --titel "Titel"
      Kopiert die Vorlage (Engine, Stil, Beispielinhalt, Manifest) in einen neuen Ordner
      und setzt Identifier und Titel im Manifest. Danach js/inhalt.js ersetzen.

  python3 paket.py zip <paketordner> [--aus <datei.zip>]
      Aktualisiert die Dateiliste im Manifest, gleicht Titel, Version und masteryscore mit
      js/inhalt.js ab und packt das ZIP so, dass imsmanifest.xml im Wurzelverzeichnis liegt.
      Standardname: <name>_scorm12.zip neben dem Paketordner.

  python3 paket.py bausteine <paketordner> [<paketordner> ...] [--quelle <ordner>]
      Setzt gemeinsame Kurs-Dateien in ein oder mehrere Pakete ein: *.js nach js/, *.css nach css/,
      und trägt sie in index.html vor js/inhalt.js ein. Standardquelle sind die Bausteine des Frameworks
      (bausteine/, z. B. Konsole); mit --quelle ein eigener Kursordner (eine Quelle für alle Pakete eines Kurses).
      Nach jeder Änderung an der Quelle erneut aufrufen, dann zip.
"""
import argparse, os, re, shutil, sys, zipfile
from xml.sax.saxutils import escape

# Anpassung gegenüber Lernpaket-Kompass v1.2: UTF-8-Ausgabe, damit Umlaute und Ampel-Symbole unter Windows nicht abbrechen.
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

HIER = os.path.dirname(os.path.abspath(__file__))
VORLAGE = os.path.join(HIER, '..', 'vorlage')
ID_MUSTER = re.compile(r'[a-z0-9]+-[a-z0-9]+(?:-[a-z0-9]+)*')  # <präfix>-<name>


def neu(a):
    if not ID_MUSTER.fullmatch(a.id):
        sys.exit('Die id muss "<präfix>-<name>" lauten, nur Kleinbuchstaben, Ziffern und Bindestriche, z. B. ping-dreisatz oder bwl-dreisatz.')
    if os.path.exists(a.ziel) and os.listdir(a.ziel):
        sys.exit(f'Der Ordner {a.ziel} existiert schon und ist nicht leer.')
    shutil.copytree(VORLAGE, a.ziel, dirs_exist_ok=True)
    m = os.path.join(a.ziel, 'imsmanifest.xml')
    t = open(m, encoding='utf-8').read()
    t = re.sub(r'identifier="[^"]*"', f'identifier="{a.id}"', t, count=1)
    t = re.sub(r'<title>[^<]*</title>', f'<title>{escape(a.titel)}</title>', t)
    open(m, 'w', encoding='utf-8').write(t)
    i = os.path.join(a.ziel, 'js', 'inhalt.js')
    s = open(i, encoding='utf-8').read()
    s = re.sub(r"id: '[^']*'", f"id: '{a.id}'", s, count=1)
    s = re.sub(r"titel: '[^']*'", "titel: " + repr(a.titel), s, count=1)
    open(i, 'w', encoding='utf-8').write(s)
    print(f'Neues Paket in {a.ziel} angelegt (id {a.id}). Als Nächstes js/inhalt.js mit den Inhalten füllen.')


def zippen(a):
    root = os.path.abspath(a.ordner)
    m = os.path.join(root, 'imsmanifest.xml')
    if not os.path.isfile(m):
        sys.exit('imsmanifest.xml fehlt im Paketordner.')
    t = open(m, encoding='utf-8').read()
    inhalt = os.path.join(root, 'js', 'inhalt.js')
    if os.path.isfile(inhalt):
        s = open(inhalt, encoding='utf-8').read()
        b = re.search(r'bestehen:\s*(\d+)', s)
        if b:
            t = re.sub(r'<adlcp:masteryscore>\d*</adlcp:masteryscore>', f'<adlcp:masteryscore>{b.group(1)}</adlcp:masteryscore>', t)
        k = re.search(r'\bPAKET\s*=', s)  # Titel erst ab dem PAKET-Objekt suchen, nicht in Hilfsfunktionen davor
        ti = re.search(r"titel:\s*'((?:[^'\\]|\\.)*)'", s[k.start() if k else 0:])
        if ti:
            t = re.sub(r'<title>[^<]*</title>', f'<title>{escape(ti.group(1))}</title>', t)
        v = re.search(r"\bversion:\s*'(\d+\.\d+(?:\.\d+)?)'", s)
        if v:
            t = re.sub(r'(<manifest[^>]*?\sversion=")[^"]*"', r'\g<1>' + v.group(1) + '"', t, count=1)
        i = re.search(r"id:\s*'([a-z0-9]+-[a-z0-9-]+)'", s)
        if i:
            t = re.sub(r'(<manifest[^>]*?identifier=")[^"]*"', r'\g<1>' + i.group(1) + '"', t, count=1)
    dateien = []
    for d, _, fs in os.walk(root):
        for f in sorted(fs):
            rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
            if rel != 'imsmanifest.xml' and not f.startswith('.') and '__MACOSX' not in rel:
                dateien.append(rel)
    dateien.sort(key=lambda x: (x != 'index.html', x))
    liste = '\n'.join(f'      <file href="{escape(x)}"/>' for x in dateien)
    t = re.sub(r'(<resource\s[^>]*>)(.*?)(\s*</resource>)', lambda mm: mm.group(1) + '\n' + liste + mm.group(3), t, count=1, flags=re.S)
    open(m, 'w', encoding='utf-8').write(t)
    ident = re.search(r'<manifest[^>]*identifier="([^"]+)"', t).group(1)
    name = ident.split('-', 1)[1] if ID_MUSTER.fullmatch(ident) else ident  # ZIP ohne Präfix: <name>_scorm12.zip
    aus = a.aus or os.path.join(os.path.dirname(root), f'{name}_scorm12.zip')
    if os.path.exists(aus):
        os.remove(aus)
    with zipfile.ZipFile(aus, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(m, 'imsmanifest.xml')
        for x in dateien:
            z.write(os.path.join(root, x), x)
    print(f'ZIP gebaut: {aus} ({os.path.getsize(aus) // 1024} KB, {len(dateien) + 1} Dateien).')


def bausteine(a):
    quelle = a.quelle or os.path.join(HIER, '..', 'bausteine')
    dateien = sorted(f for f in os.listdir(quelle) if f.endswith(('.js', '.css')))
    if not dateien:
        sys.exit(f'Keine .js- oder .css-Dateien in {quelle}.')
    for root in a.ordner:
        idx = os.path.join(root, 'index.html')
        if not os.path.isfile(idx):
            sys.exit(f'{idx} fehlt – ist {root} ein Paket aus der Vorlage?')
        html = open(idx, encoding='utf-8').read()
        for f in dateien:
            unter = 'js' if f.endswith('.js') else 'css'
            os.makedirs(os.path.join(root, unter), exist_ok=True)
            shutil.copyfile(os.path.join(quelle, f), os.path.join(root, unter, f))
            pfad = f'{unter}/{f}'
            if pfad in html:
                continue
            if unter == 'js':
                html = html.replace('<script src="js/inhalt.js">', f'<script src="{pfad}"></script>\n<script src="js/inhalt.js">', 1)
            else:
                html = html.replace('</head>', f'<link rel="stylesheet" href="{pfad}">\n</head>', 1)
        open(idx, 'w', encoding='utf-8').write(html)
        print(f'{root}: {", ".join(dateien)} eingesetzt.')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('neu'); n.add_argument('ziel'); n.add_argument('--id', required=True); n.add_argument('--titel', required=True)
    z = sub.add_parser('zip'); z.add_argument('ordner'); z.add_argument('--aus')
    b = sub.add_parser('bausteine'); b.add_argument('ordner', nargs='+'); b.add_argument('--quelle')
    a = ap.parse_args()
    {'neu': neu, 'zip': zippen, 'bausteine': bausteine}[a.cmd](a)


if __name__ == '__main__':
    main()
