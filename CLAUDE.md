# segel-ai-framework

## Repo-Art

Von Claude verwaltetes Repo: Claude committet, pusht, taggt und veröffentlicht Releases selbständig je Arbeitspaket, ohne Rückfrage. Versionen nach SemVer (Bugfix = Patch, neue Funktion = Minor, großer Umbau = Major), Tag und GitHub-Release je Version. Remote: `bs-lif/segel-ai-framework`.

## Pflege

- Vorlage, Skripte und einige Vorlagen sind feste Kopien aus dem Lernpaket-Kompass. Updates nur über `wartung/` (Ablauf in der README).
- Eigene Änderungen an `vorlage/js/engine.js`, `vorlage/js/tafel.js`, `vorlage/index.html`, `scripts/paket.py` oder `scripts/pruefe_paket.py` gehören in `wartung/anpassungen.py`, CSS in `vorlage/css/segel.css` – nie direkt in die Kopien, sonst gehen sie beim nächsten Update verloren.
- Nach Änderungen an Vorlage oder Skripten: Testpaket mit `paket.py neu` anlegen und `pruefe_paket.py` laufen lassen.
- Keine internen Arbeitskürzel und keine Nebenprodukte der Arbeitsumgebung im Repo.
