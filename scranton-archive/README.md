# THE OFFICE ATLAS · Scranton Archive v0.4

Produkční a znalostní podklad pro autorský almanach The Office Atlas (studio MATESOLA). Bez frontendu a bez finálních 3D modelů.

## Novinky Work Order 005 (v0.4)

| Deliverable | Kde |
|---|---|
| Complete Episode Catalog (201 epizod) | `catalog/README.md`, `data/derived/catalog.json` |
| Season 3 Almanac | `almanac/season-03/README.md` |
| Character Chronology Audit | `reports/character-chronology-audit.md` |
| Expanded Thematic Collections (12) | `collections/README.md` |
| Editorial Coverage Manifest | `data/derived/coverage-manifest.json`, `reports/editorial-coverage.md` |
| Validation Report | `reports/validation-report.md` |
| Changelog, Open Questions & Blockers | `CHANGELOG.md`, `reports/open-questions-and-blockers.md` |

Pro frontend: dokončený obsah je ten, který má v manifestu `frontend_complete: true`. Vše ostatní je pracovní archiv.

## Novinky Work Order 004 (v0.3)

| Deliverable | Kde |
|---|---|
| Ověření S2 anotací proti Office Ladies | `reports/validation-report.md` (tabulka ověření), pole `verification` v anotacích |
| Doplněné Booze Cruise, Drug Testing, Casino Night | `almanac/season-02/s02e11…`, `s02e20…`, `s02e22…` |
| Dossiery epizod S2 (sledovanost, doložený děj, hudba, reference, otevřené otázky) | `almanac/season-02/` |
| Profily postav S1 až S9 (kariéra, vztahy, události) | `characters/README.md` |
| Season 1 Almanac + `layout:s01` bez geometrie | `almanac/season-01/README.md` |
| Tematické kolekce: Dundies, Jimovy žerty, Michaelova alter ega, Rodina Schrutových | `collections/README.md` |
| Lokalizační kontrakt CS/EN | `data-contract/localization.md`, `data/i18n/en/` |
| Changelog a otevřené otázky | `CHANGELOG.md`, `reports/open-questions-and-blockers.md` |

## Deliverables Work Order 002

| Deliverable | Kde |
|---|---|
| Scranton Archive v0.2 | celý balík; změny v `CHANGELOG.md` |
| Visual Reconstruction Pack v0.1 | `visual-reconstruction/` (začni `floorplan-s02.png`) |
| Season 2 Almanac v0.1 | `almanac/season-02/README.md` |
| The Dundies · Editorial Gold Standard | `gold-standard/the-dundies.md` + `.json` |
| Data Contract v0.1 | `data-contract/README.md`, `schemas/`, `tools/` |
| Validation Report | `reports/validation-report.md` |
| Open Questions & Blockers | `reports/open-questions-and-blockers.md` |

## Tři věci, které je dobré vědět hned

1. **Půdorys je rekonstrukce, ne plán.** Doložená je topologie (14 vazeb), polohy a rozměry jsou odhad D. Důvod: nemám přístup k epizodám ani k licencovaným fotkám setu. Co přesně chybí, je v `visual-reconstruction/shot-list.md`.
2. **Hlavním zdrojem S2 jsou přepisy Office Ladies** (všech 22 epizod). Ve v0.3 prošly druhým čtením s časovým kódem: 225 anotací potvrzeno (A), 37 opraveno, 2 v rozporu opraveny. Nově vytěžené údaje zůstávají B.
3. **Data jsou zdroj pravdy, Markdown je výstup.** Stránky almanachu se generují z `data/source`; ručně se needitují.

## Jistota a vrstvy

Jistota A až X a vrstvy canon / production / trivia / theory / interpretation viz `research/README.md`. Validátor vynucuje, že A má zdroj T0/T1 a teorie nikdy nepřekročí D.

## Spuštění

```bash
pip install jsonschema
python3 -I data-contract/tools/schemas_src.py
# authoring (jen při změně obsahu): author_v02.py, pak author_v03.py, pak v03_i18n.py
python3 -I data-contract/authoring/author_v02.py . && python3 -I data-contract/authoring/author_v03.py . && python3 -I data-contract/authoring/author_v04.py . && python3 -I data-contract/authoring/v03_i18n.py .
python3 -I data-contract/tools/validate.py . --report reports/validation-report.md
python3 -I data-contract/tools/build.py .
python3 -I visual-reconstruction/tools/render_floorplan.py .
```
