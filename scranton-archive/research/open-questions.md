# Otevřené otázky, metodika a plán

## 1. Rozpory (X) k rozhodnutí

| # | Otázka | Varianty | Jak rozhodnout |
|---|---|---|---|
| X1 | Kde v Chandler Valley stál kancelářský set: soundstage, nebo kancelář ve 2. patře? | LAist [SRC-007] vs. Variety [SRC-002] | Greene: The Untold Story (Kessler, Harris, Gallenberg) |
| X2 | Stál Dundie na Michaelově stole i v epizodách S1, nebo jen v titulcích? | Office Ladies hostitelky nejisté [SRC-011] | Snímková kontrola S1 |
| X3 | Fungoval internet na setu už v S1? | [SRC-048] vs. [SRC-008] | Office Ladies Ep. 1 až 6 |

## 2. Mezery (bez zdroje)

1. Barvy: koberec, stěny, podhled, stoly, židle, žaluzie (viz `season-02/materials.md`).
2. Rozměry a půdorys. Originální plány Jeffa Becka nejsou veřejné [SRC-028]. Kandidátní cesty: aukce rekvizit NBCU (Propstore 2024 prodávala položky ze seriálu), archiv Art Directors Guild, přímý kontakt na Gallenberga nebo Flynna.
3. Elektronika a modely.
4. Značka neonu v Michaelově kanceláři.
5. Kuchyňka vs. break room: jedna, nebo dvě místnosti a kde.
6. Poloha schodiště / výtahu a cesta do skladu.

## 3. Snímková inventura (metodika T0)

Jediný způsob, jak dostat vrstvu `canon` na jistotu A u vizuálních údajů.

1. Zvolit referenční verzi: `ver:*.nbc` (pokud dostupná), jinak `stream`, a zapsat ji.
2. Pro každou epizodu S2 vybrat 3 až 6 širokých záběrů, zapsat časové kódy.
3. Ke každému záběru: viditelné zóny, stoly, natočení, předměty, barvy (vzorek hex z neutrální plochy).
4. Zapsat jako `claim` s `evidence.locator = {version, start_ms}`.
5. Druhý průchod jiným člověkem (nebo agentem bez znalosti prvního zápisu) pro kontrolu.

Snímky jsou interní pracovní reference. Nepublikovat, nesdílet mimo tým.

## 4. Plán pracovních balíků (Addendum 001)

Každý balík má stejný výstup: JSONL záznamy + krátký přehledový .md, všechna tvrzení se zdrojem.

| WP | Obsah | Hlavní zdroje | Závislost |
|---|---|---|---|
| WP-02a | Snímková inventura S2 (prostor, stoly, barvy) | epizody S2 | nic |
| WP-02b | Office Ladies S2 (Ep. 7 až 28): produkční a trivia tvrzení | officeladies.com přepisy | nic |
| WP-02c | S2 kompletní epizodické rozbory: děj po scénách, gagy, hudba, kulturní reference, vystřižené scény, Superfan rozdíly | epizody, DVD, Peacock | WP-02a |
| WP-00 | Postavy a herci: portrayal, kariérní linky (employment) S1 až S9 | Wikipedia, epizody | nic |
| WP-01 | S1 v plném rozsahu + `layout:s01` | epizody, Office Ladies Ep. 1 až 6 | nic |
| WP-03..09 | Řady 3 až 9 podle vzoru S2 | | WP-00 |
| WP-W | Webizody (The Accountants, Kevin's Loan, The Outburst, Blackmail, Subtle Sexuality, The Mentor a další) | NBC, TVDB, OfficeTally | nic |
| WP-B | Knihy: Greene (2020), Fischer a Kinsey (2022) | knihy | nic |
| WP-S | Statistiky (počty výskytů, minuty na obrazovce, mluvnost) | odvozené ze scén | WP-0Xc |

## 5. Pravidla pro teorie

Fanouškovské teorie se zapisují jen s odkazem na místo vzniku (subreddit, fórum, video) a vždy jako `layer=theory`, `confidence=D`. Redakce může přidat `interpretation` jako komentář, ale nikdy nesmí teorii povýšit na kánon.
