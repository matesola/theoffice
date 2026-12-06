# Validation Report

Výsledek: **PROŠLO**  
Chyby: 0  
Varování: 0

## Kontroly

1. Každý záznam proti JSON Schema (draft 2020-12).
2. Jedinečnost ID napříč všemi soubory.
3. Referenční integrita: každé ID v libovolném poli musí existovat (výjimky: `org:`, `shell:`, `node:` žijí mimo data; `ver:unknown` je sentinel pro časový kód bez známé verze).
4. Typografie: žádné dlouhé ani střední pomlčky.
5. Teorie smí mít jen jistotu D.
6. Jistota A (u kánonu, anotací a tvrzení) potřebuje zdroj T0 nebo T1 (varování).
7. Jistota A/B bez evidence (varování).
8. Časová konzistence `valid_from` ≤ `valid_to` podle vysílacího pořadí (obsazení, umístění, zaměstnání, vztahy, stavy lokací, layouty).
9. Ověření anotací (v0.3): status C vyžaduje jistotu A (varování), P a X nesmí mít A, ověřovací zdroj musí být v evidence.
10. Lokalizační overlay (v0.3): schéma, existence `ref` a textového pole, jedinečnost, aktuálnost `source_hash` (varování), typografie.

## Počty záznamů

| Soubor | Záznamů |
|---|---|
| annotations.jsonl | 416 |
| appearances.jsonl | 94 |
| characters.jsonl | 65 |
| claims.jsonl | 67 |
| collections.jsonl | 4 |
| conflicts.jsonl | 10 |
| employment.jsonl | 14 |
| episode_content.jsonl | 28 |
| episode_versions.jsonl | 72 |
| episodes.jsonl | 64 |
| events.jsonl | 32 |
| gags.jsonl | 31 |
| gold.jsonl | 1 |
| i18n:data/i18n/en/characters.jsonl | 4 |
| i18n:data/i18n/en/collections.jsonl | 8 |
| layouts.jsonl | 2 |
| location_states.jsonl | 5 |
| locations.jsonl | 68 |
| objects.jsonl | 120 |
| occupancy.jsonl | 17 |
| people.jsonl | 60 |
| placements.jsonl | 16 |
| relations.jsonl | 82 |
| scene:spatial-model-s02.json | 16 |
| seasons.jsonl | 9 |
| series.jsonl | 1 |
| sources.jsonl | 120 |
| webisode_series.jsonl | 6 |

## Rozložení jistoty

| Jistota | Počet |
|---|---|
| A | 279 |
| B | 739 |
| C | 132 |
| D | 17 |
| X | 9 |

## Rozložení vrstev

| Vrstva | Počet |
|---|---|
| canon | 317 |
| interpretation | 78 |
| production | 381 |
| trivia | 16 |

## Pokrytí S2 anotacemi

| Epizoda | production | set | prop | improv | deleted | music | culture | costume | casting | writing | continuity | superfan | trivia | celkem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ep:s02e01 | 7 | . | 4 | 4 | 3 | 3 | 2 | 3 | 1 | 2 | 1 | 1 | 4 | 35 |
| ep:s02e02 | 4 | 3 | 2 | 2 | 2 | . | 2 | . | 2 | 1 | 1 | . | . | 19 |
| ep:s02e03 | 2 | 3 | 2 | 2 | . | 1 | 1 | . | 2 | 1 | 1 | 1 | . | 16 |
| ep:s02e04 | 4 | 3 | 2 | 2 | . | 4 | 1 | . | . | 1 | . | 2 | . | 19 |
| ep:s02e05 | 4 | 3 | . | 1 | . | 1 | . | 3 | 2 | 1 | 1 | . | 1 | 17 |
| ep:s02e06 | 2 | 6 | 2 | 2 | . | 1 | 1 | . | 1 | 1 | 2 | . | . | 18 |
| ep:s02e07 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | . | 1 | 1 | 2 | . | 1 | 16 |
| ep:s02e08 | . | 7 | 1 | 2 | 1 | 1 | 2 | . | . | 2 | . | . | . | 16 |
| ep:s02e09 | 1 | 2 | 2 | 2 | . | 3 | . | 1 | 1 | 1 | 2 | 1 | . | 16 |
| ep:s02e10 | 3 | 3 | 4 | 1 | 1 | 1 | . | 1 | . | 2 | . | . | 1 | 17 |
| ep:s02e11 | 7 | 1 | 2 | 2 | 1 | 2 | 1 | . | 3 | 2 | 1 | . | . | 22 |
| ep:s02e12 | 1 | 3 | 2 | 1 | 1 | . | 1 | 1 | 1 | 1 | . | . | 1 | 13 |
| ep:s02e13 | 2 | 3 | . | 2 | 2 | 1 | . | . | 1 | 2 | 1 | . | . | 14 |
| ep:s02e14 | . | 5 | 1 | . | 1 | . | 1 | 1 | 1 | 1 | 1 | . | . | 12 |
| ep:s02e15 | 1 | 2 | 1 | 1 | 1 | . | 2 | . | . | 1 | . | 1 | 1 | 11 |
| ep:s02e16 | 2 | 2 | 2 | 1 | 1 | 1 | 2 | 1 | 2 | . | . | . | . | 14 |
| ep:s02e17 | 3 | 2 | 1 | 1 | 1 | 1 | 2 | . | . | . | 2 | . | . | 13 |
| ep:s02e18 | 2 | 4 | 2 | 1 | . | 2 | 2 | . | 2 | . | . | . | . | 15 |
| ep:s02e19 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | . | 1 | 1 | . | 1 | . | 12 |
| ep:s02e20 | 3 | 2 | 2 | 1 | 3 | . | . | 1 | . | . | 2 | 1 | 2 | 17 |
| ep:s02e21 | 1 | 3 | 2 | 1 | 1 | . | . | . | 1 | 2 | 1 | . | . | 12 |
| ep:s02e22 | 11 | 2 | 1 | 3 | 1 | 2 | . | 1 | 1 | 1 | 2 | 1 | 1 | 27 |

## Ověření S2 anotací proti Office Ladies (v0.3)

| Stav | Počet |
|---|---|
| C | 225 |
| P | 37 |
| X | 2 |
| neověřeno | 107 |

C potvrzeno, P částečně (text opraven), X v rozporu (text opraven), N nenalezeno.

## Pokrytí S1 anotacemi (v0.3)

| Epizoda | production | set | prop | improv | deleted | music | culture | costume | casting | writing | continuity | superfan | trivia | celkem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ep:s01e01 | . | . | 1 | . | . | . | . | . | . | . | . | . | . | 1 |
| ep:s01e02 | . | 4 | 4 | . | 2 | . | . | . | . | 1 | . | . | . | 11 |
| ep:s01e03 | 1 | 1 | 1 | 2 | . | . | . | . | 1 | . | 1 | . | . | 7 |
| ep:s01e04 | 3 | 1 | 2 | . | 1 | . | . | . | . | . | 1 | . | 1 | 9 |
| ep:s01e05 | . | . | 2 | . | . | . | . | . | . | . | . | . | . | 2 |
| ep:s01e06 | 1 | 2 | 3 | 2 | . | . | . | . | 2 | 3 | 1 | 1 | . | 15 |

Tečka = pro danou kategorii nebyl nalezen doložený údaj. Prázdná pole se nevyplňují odhadem.

## Chyby

Žádné.

## Varování

Žádná.
