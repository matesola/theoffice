# Visual Reconstruction Pack v0.1 · S2

Referenční balík kanceláře Dunder Mifflin Scranton ve 2. řadě pro první 3D prototyp.

## Nejdřív to podstatné: co tento balík není

**Nemám přístup k epizodám ani k obrazovým materiálům.** Nemohu přehrát video, nemohu stahovat fotografie ze setu (nejsou volně licencované) a nemohu vzorkovat barvy. Všechno vizuální v tomto balíku je proto:

1. **doložená topologie** (co existuje a co je vedle čeho), převzatá z výpovědí lidí, kteří na setu pracovali, hlavně z přepisů Office Ladies,
2. **transparentně označená rekonstrukce** polohy a rozměrů (jistota D), vyvozená z typických rozměrů kancelářského nábytku,
3. **přesný seznam chybějících záběrů** s epizodou a časem, ze kterých se rekonstrukce zkalibruje.

Rozměry v `spatial-model-s02.json` nejsou změřené. Nesmí se citovat jako fakt.

## Soubory

| Soubor | Obsah |
|---|---|
| `floorplan-s02.svg` / `.png` | Půdorysná rekonstrukce. Plná hrana = existence doložena, čárkovaná = odhad. Červená šipka = doložený směr pohledu. |
| `spatial-model-s02.json` | Strojová geometrie (scéna). Jediné místo se souřadnicemi; data encyklopedie na ni odkazují přes `node:*`. |
| `zones.md` | Zóna po zóně: doložené, odhadnuté, neznámé, reference. |
| `workstations.md` | Všech 16 pracovišť: obsazení, orientace, inventář stolu. |
| `inventory.md` | Nábytek a elektronika. |
| `materials-reference.md` | Materiály, světlo, barevnost a protokol vzorkování. |
| `reference-views.md` | Specifikace referenčních pohledů z více úhlů (kamera, cíl, referenční záběry). |
| `shot-list.md` | Chybějící záběry a alternativní zdroje. |
| `prototype-objects.md` | Seznam objektů pro první 3D prototyp s prioritou. |
| `tools/render_floorplan.py` | Renderer SVG ze `spatial-model-s02.json`. |

## Jak číst jistotu v rekonstrukci

| Pole | Význam |
|---|---|
| `existence` | Je doloženo, že zóna nebo objekt na setu S2 existoval |
| `position` | Je doložena poloha. V této verzi skoro všude D |
| `facing_conf` | Je doložen směr pohledu. Doloženy jsou jen Pam (čelem do kanceláře) a Jim (zády k recepci) |

## Metoda kalibrace (až budou snímky)

1. **Měřítko**: stůl 60 x 30 in (1,52 x 0,76 m) a rastr podhledu 2 x 2 ft (0,61 m) jako kotvy; dveře 36 in (0,91 m). Každý odhad rozměru zapsat s kotvou, ze které vznikl.
2. **Polohy**: pro každou zónu najít aspoň dva záběry z různých úhlů (viz `reference-views.md`), polohu odvodit z překryvů (co je za čím).
3. **Orientace stolů**: jeden záběr na stůl, kde je vidět monitor i židle.
4. Každou změnu zapsat jako `claim` s `evidence.locator = {version, start_ms}` a v `spatial-model-s02.json` zvednout jistotu dané položky.
5. Druhá kontrola nezávislým člověkem.

## Princip pro tým Art Direction (vrstva interpretation)

Bible chce stylizaci v materiálech, ne v architektuře. Proto: topologii (T01 až T14 v SVG) brát jako závaznou, polohy jako pracovní, rozměry jako dočasné. První prototyp lze stavět hned; po kalibraci se posunou uzly, ne logika scény.
