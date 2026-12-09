"""Abgleich mit dem Lernpaket-Kompass (früher PING).

Zeigt, was sich upstream zwischen zwei Ständen geändert hat, beschränkt auf die
Dateien, die das Framework übernimmt oder inhaltlich verarbeitet.

  python wartung/kompass_abgleich.py --alt dennismarcbusch/lernpaket-kompass@v4.1 \
      --neu dennismarcbusch/lernpaket-kompass@<neu> --aus <ordner>

Legt in <ordner> je Stand die Dateien ab (alt/, neu/) und je geänderter Datei
ein .diff; gibt eine Übersicht aus. Braucht die gh-CLI.
"""
import argparse, difflib, pathlib, shutil, subprocess, sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

GH = shutil.which('gh') or r'C:\Program Files\GitHub CLI\gh.exe'
# Ordner im Upstream-Repo, die das Framework übernimmt oder auswertet
BEREICHE = ('skills/_gemeinsam/', 'skills/lernpaket-planen/', 'skills/lernpaket-bauen/',
            'skills/lernpaket-auswerten/', 'skills/fragenpool-erstellen/SKILL.md', 'skills/_gesamt/SKILL.md')
# Referenz-Kopien je Skill sind Duplikate von _gemeinsam
OHNE = ('/referenz/',)


def gh(*args):
    r = subprocess.run([GH, *args], capture_output=True)
    if r.returncode:
        sys.exit(r.stderr.decode('utf-8', 'replace'))
    return r.stdout


def dateien(repo, ref):
    out = gh('api', f'repos/{repo}/git/trees/{ref}?recursive=1', '-q',
             '.tree[]|select(.type=="blob")|.path').decode().split()
    return [p for p in out if p.startswith(BEREICHE) and not any(o in p for o in OHNE)]


def holen(repo, ref, pfad, ziel):
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_bytes(gh('api', f'repos/{repo}/contents/{pfad}?ref={ref}',
                        '-H', 'Accept: application/vnd.github.raw'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--alt', required=True, help='repo@ref des bisher übernommenen Stands')
    ap.add_argument('--neu', required=True, help='repo@ref des neuen Stands')
    ap.add_argument('--aus', required=True, type=pathlib.Path)
    a = ap.parse_args()
    (ra, fa), (rn, fn) = a.alt.split('@'), a.neu.split('@')
    alt, neu = set(dateien(ra, fa)), set(dateien(rn, fn))
    for p in sorted(alt):
        holen(ra, fa, p, a.aus / 'alt' / p)
    for p in sorted(neu):
        holen(rn, fn, p, a.aus / 'neu' / p)
    print(f'Abgleich {a.alt} -> {a.neu}\n')
    for p in sorted(alt | neu):
        if p not in neu:
            print(f'  entfernt  {p}')
            continue
        if p not in alt:
            print(f'  neu       {p}')
            continue
        za = (a.aus / 'alt' / p).read_text('utf-8', 'replace').splitlines()
        zn = (a.aus / 'neu' / p).read_text('utf-8', 'replace').splitlines()
        d = list(difflib.unified_diff(za, zn, 'alt/' + p, 'neu/' + p, lineterm='', n=1))
        if d:
            (a.aus / (p.replace('/', '__') + '.diff')).write_text('\n'.join(d), 'utf-8')
            plus = sum(1 for z in d if z.startswith('+') and not z.startswith('+++'))
            minus = sum(1 for z in d if z.startswith('-') and not z.startswith('---'))
            print(f'  geändert  {p}  (+{plus} -{minus})')
    print(f'\nDateien und Diffs: {a.aus}')


if __name__ == '__main__':
    main()
