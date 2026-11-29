#!/usr/bin/env python3
"""Prüft die STATUS.md eines Materials: Die Summe der Zeitspalte in „Gliederung“ muss der Gesamtzeit im Steckbrief entsprechen.

Aufruf:
    python3 pruefe_status.py <STATUS.md>

Gesamtzeit: erste Zahl in der Steckbrief-Zeile „Gesamtzeit“ (Minuten).
Gliederung: Spalte, deren Kopf mit „Zeit“ beginnt; je Zeile die erste Zahl (Minuten). Leere Zellen zählen als offen.
"""
import re, sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')


def zahl(t):
    m = re.search(r'\d+', t or '')
    return int(m.group()) if m else None


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    text = open(sys.argv[1], encoding='utf-8').read()
    gesamt = None
    for z in text.splitlines():
        if re.match(r'\|\s*\**Gesamtzeit', z):
            gesamt = zahl(z.split('|')[2])
    teil = text.split('## Gliederung', 1)
    if len(teil) < 2:
        sys.exit('🔴 Abschnitt „## Gliederung“ fehlt.')
    zeilen = [z for z in teil[1].split('\n## ', 1)[0].splitlines() if z.strip().startswith('|')]
    if not zeilen:
        sys.exit('🔴 Keine Tabelle unter „Gliederung“.')
    kopf = [c.strip() for c in zeilen[0].strip('|').split('|')]
    sp = next((i for i, c in enumerate(kopf) if c.lower().startswith('zeit')), None)
    if sp is None:
        sys.exit('🔴 Gliederung ohne Zeitspalte.')
    summe, offen = 0, []
    for z in zeilen[2:]:
        zellen = [c.strip() for c in z.strip().strip('|').split('|')]
        if len(zellen) <= sp:
            continue
        w = zahl(zellen[sp])
        if w is None:
            offen.append(zellen[1] if len(zellen) > 1 else z)
        else:
            summe += w
    if gesamt is None:
        print(f'🟡 Gesamtzeit im Steckbrief fehlt; Summe der Gliederung: {summe} min.')
    elif summe != gesamt:
        print(f'🔴 Summe der Gliederung {summe} min ≠ Gesamtzeit {gesamt} min (Differenz {summe - gesamt:+d}).')
    else:
        print(f'🟢 Summe der Gliederung = Gesamtzeit ({gesamt} min).')
    if offen:
        print('🟡 Ohne Zeitangabe: ' + ', '.join(offen))
    sys.exit(1 if gesamt is not None and summe != gesamt else 0)


if __name__ == '__main__':
    main()
