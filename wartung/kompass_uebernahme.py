"""Übernimmt Vorlage, Skripte und Vorlagen des Lernpaket-Kompass als feste Kopie ins Framework.

Erst kompass_abgleich.py laufen lassen (legt den neuen Stand unter <abgleich>/neu ab), dann:

  python wartung/kompass_uebernahme.py <abgleich> --stand v4.1

Kopiert die Dateien, erhält die eigenen Dateien in der Vorlage (css/segel.css) und wendet die
Anpassungen aus anpassungen.py an (dazu UTF-8-Ausgabe der Skripte, Herkunftshinweise in kopierten
Markdown-Dateien). Bricht ab, wenn eine Quelle fehlt oder eine Anpassung nicht mehr greift; dann
den Eintrag in anpassungen.py an den neuen Stand anpassen und erneut laufen lassen.
"""
import argparse, pathlib, re, shutil, subprocess, sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import anpassungen  # noqa: E402

SKILL = pathlib.Path(__file__).resolve().parent.parent / 'skills' / 'segel-material-erstellen'
KOPIEN = {  # Kompass-Pfad -> Pfad im Skill
    'skills/lernpaket-bauen/vorlage': 'vorlage',
    'skills/lernpaket-bauen/beispiele': 'beispiele',
    'skills/lernpaket-bauen/scripts/paket.py': 'scripts/paket.py',
    'skills/lernpaket-bauen/scripts/pruefe_paket.py': 'scripts/pruefe_paket.py',
    'skills/lernpaket-bauen/scripts/quellen.py': 'scripts/quellen.py',
    'skills/lernpaket-auswerten/scripts/auswerten.py': 'scripts/auswerten.py',
    'skills/_gemeinsam/fragenformat.md': 'references/paketformat.md',
    'skills/_gemeinsam/szenen.md': 'references/szenen.md',
    'skills/lernpaket-planen/vorlagen/konzept.md': 'templates/KONZEPT.md',
    'skills/lernpaket-bauen/vorlagen-lehrkraft/erprobung.md': 'templates/ERPROBUNG.md',
    'skills/lernpaket-bauen/vorlagen-lehrkraft/tafelbild-notizen.md': 'templates/TAFELBILD-NOTIZEN.md',
}
ERHALTEN = ['vorlage/css/segel.css']  # eigene Dateien in kopierten Ordnern
SKRIPTE = ('paket.py', 'pruefe_paket.py', 'auswerten.py')
UTF8 = ("\n# Anpassung gegenüber Lernpaket-Kompass {stand}: UTF-8-Ausgabe, damit Umlaute und "
        "Ampel-Symbole unter Windows nicht abbrechen.\nif hasattr(sys.stdout, 'reconfigure'):\n"
        "    sys.stdout.reconfigure(encoding='utf-8')\n")
KOPF = "> Feste Kopie aus Lernpaket-Kompass {stand} (`{quelle}`).{zusatz}\n\n"
ZUSATZ = {
    'templates/TAFELBILD-NOTIZEN.md': ' Gilt für die Variante „nur Mittelteil“; für den ganzen Input als Tafelbild: `INPUT-ABLAUF.md`.',
    'references/paketformat.md': ' `referenz/…` meint hier `references/…` bzw. `templates/…` dieses Skills, `fragenformat.md` ist diese Datei, `belege.md` ist `lernforschung.md`. Ergänzungen des Frameworks: `scorm-paket.md`, Abschnitt „Eigene Anpassungen“.',
    'references/szenen.md': ' `referenz/…` meint hier `references/…` dieses Skills, `fragenformat.md` ist `paketformat.md`, `belege.md` ist `lernforschung.md`.',
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('abgleich', type=pathlib.Path)
    ap.add_argument('--stand', required=True, help='Release des Kompass, z. B. v4.1')
    a = ap.parse_args()
    neu = a.abgleich / 'neu'
    gesichert = {p: (SKILL / p).read_bytes() for p in ERHALTEN if (SKILL / p).exists()}
    for quelle, ziel in KOPIEN.items():
        q, z = neu / quelle, SKILL / ziel
        if not q.exists():
            sys.exit(f'Fehlt im Kompass {a.stand}: {quelle}')
        if q.is_dir():
            shutil.rmtree(z, ignore_errors=True)
            shutil.copytree(q, z)
        else:
            z.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(q, z)
        if ziel.endswith('.md'):
            t = z.read_text('utf-8')
            erste, rest = t.split('\n', 1)
            kopf = KOPF.format(stand=a.stand, quelle=quelle, zusatz=ZUSATZ.get(ziel, ''))
            z.write_text(erste + '\n\n' + kopf + rest.lstrip('\n'), 'utf-8', newline='\n')
        print(f'  kopiert  {ziel}')
    for p, inhalt in gesichert.items():
        (SKILL / p).write_bytes(inhalt)
        print(f'  erhalten {p}')
    for s in SKRIPTE:
        p = SKILL / 'scripts' / s
        t = p.read_text('utf-8')
        m = re.search(r'^(?:import|from) .*\n(?:(?:import|from) .*\n)*', t, re.M)
        if not m:
            sys.exit(f'Keine Import-Zeilen in {p}')
        p.write_text(t[:m.end()] + UTF8.format(stand=a.stand) + t[m.end():], 'utf-8', newline='\n')
    fehler = []
    for datei, liste in anpassungen.DATEIEN.items():
        p = SKILL / datei
        t = p.read_text('utf-8')
        for name, anker, ersatz in liste:
            n = t.count(anker)
            if n != 1:
                fehler.append(f'{datei}: „{name}“ – Anker {n}-mal gefunden')
                continue
            t = t.replace(anker, ersatz)
        p.write_text(t, 'utf-8', newline='\n')
        print(f'  angepasst {datei} ({len(liste)} Stellen)')
    if fehler:
        sys.exit('Anpassungen greifen nicht mehr:\n  ' + '\n  '.join(fehler))
    # js/inhalt.js der Vorlage aus den angepassten Quellen neu bauen
    subprocess.run([sys.executable, str(SKILL / 'scripts' / 'paket.py'), 'bauen', str(SKILL / 'vorlage')], check=True)
    print('Fertig: Kopien übernommen, eigene Dateien erhalten, Anpassungen angewendet.')


if __name__ == '__main__':
    main()
