# Data Contract v0.4

Implementační kontrakt pro Claude Code (a kohokoli, kdo bude stavět encyklopedii, 3D scénu, kolekce, časové osy a vyhledávání nad Scranton Archive).

## 1. Struktura

```
data/source/*.jsonl        ZDROJOVÁ PRAVDA. Jeden záznam na řádek. Ručně nebo authoring skriptem.
data/derived/              ODVOZENÁ PREZENTAČNÍ DATA. Generuje build.py. Nikdy needitovat.
almanac/, gold-standard/   Odvozené stránky (Markdown). Generuje build.py.
visual-reconstruction/spatial-model-*.json   SCÉNA. Jediné místo se souřadnicemi.
data-contract/schemas/     JSON Schema (draft 2020-12), generováno z tools/schemas_src.py.
data-contract/tools/       schemas_src.py, validate.py, build.py
reports/validation-report.md   Výstup validace.
```

Pořadí kroků (CI):

```bash
python3 -I data-contract/tools/schemas_src.py
python3 -I data-contract/tools/validate.py . --report reports/validation-report.md   # exit 1 = chyba
python3 -I data-contract/tools/build.py .
python3 -I visual-reconstruction/tools/render_floorplan.py .
```

Závislost: `jsonschema` (pip install jsonschema). Nic jiného.

## 2. ID konvence (sjednoceno)

- Formát `prefix:slug`, slug `[a-z0-9][a-z0-9.-]*`, tečka pro hierarchii (`loc:dm-scranton.annex.ws-kelly`), pomlčka mezi slovy.
- **Append-only**: ID se nikdy nemění ani nerecykluje. Přejmenování = změna atributu `name`.
- Číslované řady mají pevnou šířku: `src:052`, `clm:000049`. Epizody `ep:sNNeNN` podle konvence v `research/knowledge-schema.md` (díly NBC, dvojdíly zvlášť).
- V Markdownu se zdroje píší `[src:052]`. Starý zápis `SRC-052` z v0.1 je alias téhož ID.
- Odvozená ID: `ann:<ep>.<NNN>`, `occ:<chr>.<ep>`, `plc:<layout>.<node>`, `app:<ep>.<obj>`, `rel:<ep>.<NN>`.

| Prefix | Typ | Schema | Soubor |
|---|---|---|---|
| ser | seriál | series | series.jsonl |
| sea | řada | season | seasons.jsonl |
| ep | epizoda (díl) | episode | episodes.jsonl |
| ver | verze epizody | episode_version | episode_versions.jsonl |
| chr | postava | character | characters.jsonl |
| per | reálná osoba | person | people.jsonl |
| loc | lokace (kánon i produkce) | location | locations.jsonl |
| obj | předmět | object | objects.jsonl |
| app | výskyt předmětu | appearance | appearances.jsonl |
| gag | running gag | gag | gags.jsonl |
| ann | anotace epizody (trivia, improvizace, hudba, ...) | annotation | annotations.jsonl |
| epc | obsah epizody (souhrn, linky, události) | episode_content | episode_content.jsonl |
| gold | rozšíření gold standard | gold | gold.jsonl |
| rel | vazba mezi entitami | relation | relations.jsonl |
| cnf | rozpor zdrojů | conflict | conflicts.jsonl |
| clm | atomické tvrzení | claim | claims.jsonl |
| occ | obsazení pracoviště v čase | occupancy | occupancy.jsonl |
| layout | 3D konfigurace | layout | layouts.jsonl |
| plc | umístění ve scéně | placement | placements.jsonl |
| wsr | série webizod | webisode_series | webisode_series.jsonl |
| src | zdroj | source | sources.jsonl |
| thy, col, mus, ref, evt, emp, lst | připraveno pro další balíky (schéma existuje, data zatím ne) | | |
| org, shell, node | definováno mimo data (organizace, 3D shell, uzel scény) | | |

## 3. Nové typy entit ve v0.2

`annotation` (sjednocuje trivia, improvizace, vystřižené scény, hudbu, kulturní reference, kontinuitu, kostýmy, obsazení, vznik scénáře, Superfan), `episode_content`, `gold`, `conflict`, `occupancy`, `layout`, `placement`, `appearance`, `relation`, `gag`, `character`, `season`, `series`. Připravené: `theory`, `collection`, `music_track`, `cultural_reference`, `event`, `employment`, `location_state`.

Proč `annotation` jako jeden typ: všechny ty kategorie mají stejný tvar (epizoda, text, vrstva, jistota, evidence, volitelný časový kód) a liší se jen `kind`. Nová kategorie = nová hodnota enumu, ne nová tabulka. Jakmile se kategorie začne opakovat napříč epizodami (skladba, kulturní odkaz), dostane vlastní entitu (`mus:`, `ref:`) a anotace na ni odkáže přes `subjects`.

## 4. Povinná pole a pravidla

- Každý záznam kromě `season`, `source`, `character`, `conflict`, `collection`, `episode_version`: `confidence` (A až X) a `evidence` (pole `{source, locator?}`).
- `layer` povinná u lokací, anotací, obsahu, vztahů, tvrzení, gagů.
- `theory` má vždy `layer=theory` a `confidence=D` (vynuceno schématem).
- Jistota A vyžaduje zdroj T0 nebo T1 (validátor varuje; authoring skript automaticky snižuje na B s poznámkou).
- Časový kód: `{version, start_ms?, end_ms?, raw?}`; `version` je `ver:*` nebo sentinel `ver:unknown`.
- Žádné dlouhé ani střední pomlčky v datech.

## 5. Zdrojová tvrzení vs. odvozená prezentační data

- `data/source` obsahuje jen věci, které mají zdroj nebo jsou výslovně označené jako redakční (`layer=interpretation`).
- `data/derived/episodes/<ep>.json` je denormalizovaný balík pro jednu stránku epizody (epizoda, verze, obsah, gold, anotace, vazby). Smí se kdykoli smazat a znovu vygenerovat.
- Prezentační texty (titulky sekcí, pořadí, formát) žijí v `build.py`, ne v datech.

## 6. Rozhraní 3D scéna ↔ encyklopedie

```
Encyklopedie                         Scéna
loc:dm-scranton.bullpen.ws-jim  <->  node:ws-jim   (placements.jsonl: plc:s02.ws-jim)
layout:s02                      <->  visual-reconstruction/spatial-model-s02.json (id shell:s02)
```

Pravidla:
1. Encyklopedická data **nikdy** neobsahují souřadnice. Scéna **nikdy** neobsahuje fakta, jen ID a geometrii.
2. Kliknutí ve scéně vrátí `node:*` → `placement` → `subject` (loc/obj) → stránka entity.
3. Stránka entity zobrazí „ukaž v kanceláři“ jen pokud existuje `placement` platný pro zvolenou epizodu.
4. Jistota placementu (`D` = rekonstrukce) se v UI propisuje (např. jemné razítko), aby rekonstrukce nebyla vydávána za fakt.

Dotaz „stav světa v epizodě X“ (pseudokód):

```python
def world_state(ep):
    n = order[ep]                                  # vysílací pořadí
    valid = lambda r: order[r["valid_from"]] <= n <= order[r["valid_to"]]
    return {
      "layout":     [l for l in layouts if valid(l)],
      "occupancy":  [o for o in occupancy if valid(o)],
      "placements": [p for p in placements if valid(p)],
      "states":     [s for s in location_states if valid(s)],   # od v0.3
      "props":      [a for a in appearances if a["episode"] == ep],
    }
```

## 7. Model historické konfigurace kanceláře

- **Čas** = vysílací pořadí NBC (`overall_number`), protože kánon se odvíjí od vysílání. Produkční pořadí (`production_code`) je jen atribut.
- **Vrstvy**: `layout` (shell a moduly pro období) → `placement` (co kde stojí, s platností) → `occupancy` (kdo kde sedí, s platností) → `location_state` (atributy prostoru v čase: koberec, výzdoba) → `appearance` (rekvizity v epizodě).
- Dočasná změna v jedné epizodě = záznam s `valid_from == valid_to` (příklad: Michael u Jimova stolu v S02E14, `occ:michael-scott.s02e14`).
- Trvalá změna = uzavřít starý záznam (`valid_to`) a otevřít nový. Nic se nemaže.
- Platnost záznamů ve v0.2 končí S02E22, protože další řady nejsou zpracované; ve v0.3 se platnost prodlouží nebo uzavře podle dat.

## 8. Rozšiřování bez změny architektury

Nový typ = nový prefix v `PREFIXES`, nové schéma v `schemas_src.py`, nový řádek v `FILES`. Validátor a referenční integrita fungují automaticky (procházejí všechna ID ve všech polích).

## 9. Změny kontraktu ve v0.3 (zpětně kompatibilní)

Žádné existující ID ani povinné pole se nemění. Všechna nová pole jsou volitelná.

| Typ | Nové | Účel |
|---|---|---|
| `annotation` | `verification {status C/P/N/X, against src, method, date}` | Výsledek ověření proti T1 zdroji. C vyžaduje jistotu A, P a X nesmí mít A. |
| `episode_content` | `beats[] {text, source, confidence}`, `viewers_us_m`, `viewers_note`, `open_questions[]` | Doložený děj po bodech a dossier epizody. Starší `key_events` zůstávají. |
| `character` | `summary`, `based_on`, `billing`, volitelně `confidence`/`evidence`/`layer` | Profil postavy. |
| `relation` | typy `romance`, `engagement`, `marriage`, `parent_of`, `sibling_of`, `cousin_of`; `valid_from`, `valid_to` | Vztahy postav v čase (ID `rel:chr.NNN`). Epizodní vztahy beze změny. |
| `employment` | nový soubor `employment.jsonl` | Kariéra: postava, organizace (`org:` mimo data), pobočka, role, platnost. |
| `event` | nový soubor `events.jsonl`, povinná `layer` | Životní události postav vázané na epizodu. |
| `collection` | nový soubor `collections.jsonl` | Tematické kolekce; položky odkazují na libovolné ID. |
| `location_state` | nový soubor `location_states.jsonl` | Stav lokace v čase (S1: místo natáčení, pohyblivost nábytku, chodba, příborník, parkoviště). |
| `translation` | `data/i18n/<jazyk>/*.jsonl` | Lokalizační overlay, viz `localization.md`. |

Epizodové stuby S3 až S9 mají nově `overall_number` (podle seznamu epizod Wikipedie, dvoudílné epizody počítány zvlášť), takže časová validace funguje napříč řadami.

Validátor nově kontroluje časovou konzistenci i u zaměstnání, vztahů, stavů lokací a layoutů, pravidla ověření a lokalizační overlay.

Pořadí authoringu: `author_v02.py` (obnoví v0.2 z archivu v0.1 a obsahu S2), `author_v03.py` (aplikuje v0.3), `v03_i18n.py` (overlay s aktuálními hashi).

## 10. Změny kontraktu ve v0.4 (zpětně kompatibilní)

| Typ | Nové pole | Účel |
|---|---|---|
| `episode` | `synopsis`, `viewers_us_m`, `part` (1/2), `combined_with` | Katalogový záznam. Dvoudílné epizody zůstávají dvě ID; `combined_with` musí být oboustranné. Pole `stub` se u katalogově úplných záznamů vypouští, redakční stav určuje manifest. |
| `event` | `occurred_after`, `occurred_before`, `revealed_in`, `subjects` | `episode` = kde je událost ukázána nebo odhalena; `occurred_*` = kdy nastala mimo obraz. `subjects` pro organizace a lokace. |
| `character` | `personality`, `career`, `relations_text`, `family[]`, `signature[]`, `hobbies[]`, `key_episodes[]`, `gags[]` | Hloubka postavy. Strukturované vazby (zaměstnání, vztahy, události) mají přednost před textem. |
| `claim` | predikáty `founded`, `owned_by`, `headquarters` se subjektem `org:dunder-mifflin` | Vlastnictví firmy v čase. |

Redakční stav (Stub, Basic, Developed, Gold Standard, Verified) se **nezapisuje do zdrojových dat**. Počítá ho `build.py` z objektivních kritérií do `data/derived/coverage-manifest.json`, aby nemohl zastarat.

Pořadí authoringu: `author_v02.py`, `author_v03.py`, `author_v04.py`, `v03_i18n.py`.
