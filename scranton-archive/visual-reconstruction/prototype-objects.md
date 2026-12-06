# Objekty pro první 3D prototyp

Cíl prototypu podle Bible (kap. 11): obstát jako screenshot, animace, desktop, mobil a designový artefakt. Proto malý počet kvalitních, znovupoužitelných modelů. Každý model nese ID z dat, aby šel napojit na encyklopedii.

## P1: shell a hlavní moduly (bez nich nic)

| Model | ID | Instancí | Poznámka |
|---|---|---|---|
| Shell S2 (podlaha, stěny, podhled s rastrem) | `shell:s02` | 1 | Geometrie D; stěny jako moduly kvůli posunům po kalibraci |
| Prosklená příčka se žaluziemi | glazing v `spatial-model-s02.json` | 2 | Michael, zasedačka |
| Falešné okno s kulisou (vyměnitelná textura) | `obj:window-backdrop` | 2+ | Sezónní varianty |
| Pracovní stůl s credenzou | `obj:desk-standard` | 15 | Jeden model, materiál „odřený“ |
| Recepční pult | `obj:reception-desk` | 1 | |
| Kancelářská židle | `obj:office-chair` | 16+ | |
| Monitor + klávesnice + telefon (set) | `obj:computer`, `obj:desk-phone` | 15 | Bez značek, dokud nejsou ověřeny |
| Zářivkové svítidlo | `obj:fluorescent-fixture` | podle rastru | Klíčové pro světelný charakter |
| Dveře | openings | 8 | |

## P2: rozpoznatelnost

| Model | ID | Poznámka |
|---|---|---|
| Přepážka účetních | `obj:accounting-partition` | Jediná v kanceláři |
| Kartotéka | `obj:filing-cabinet` | |
| Kopírka | `obj:copier` | Poloha D |
| Automat | `obj:vending-machine` | Herr's jako tichý easter egg |
| Lednice, toustovač | `obj:refrigerator`, `obj:toaster-oven` | |
| Sedačka a lampa na recepci | `obj:reception-sofa`, `obj:reception-lamp` | |
| Věšák | `obj:coat-rack` | |
| Cedule Dunder Mifflin | `obj:dm-sign-foam` | |

## P3: příběhové rekvizity S2 (vázané na epizody)

| Model | ID | Epizoda |
|---|---|---|
| Dundie (3 varianty: podnikatel, buřinka, vzpěrač) | `obj:dundie`, `obj:dundie-bowler-hat`, `obj:dundie-weightlifter` | S02E01 |
| Konvice | `obj:teapot-jim-pam` | S02E10 |
| Medaile z víček | `obj:yogurt-lid-medals` | S02E03 |
| Zelená kouzelná osmička | `obj:magic-8-ball-green` | S02E02, S02E04 |
| Žlutá kachnička | `obj:yellow-duck-jim` | S02E04 |
| Plakát se psem | `obj:dog-poster` | S02E18, S02E20 |
| Strýček Sam | `obj:uncle-sam-doll` | S02E18 |
| Pamina miska s bonbony | `obj:pam-candy-dish` | S02E18 |
| Britská vlajka | `obj:british-flag-michael` | S02E08 |
| Obří stromek (sezónní) | `obj:christmas-tree-giant` | S02E10 |

## Nedělat v prvním prototypu

Sklad, chodbu za recepcí, lokace mimo kancelář, osobní fotografie na stolech (nelicencovatelné a neověřené).
