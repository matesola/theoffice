# Changelog · Scranton Archive

## v0.4 · 2026-12-06 · Work Order 005 „The Deep Archive“

Frontend ani 3D modely nevznikly. Geometrie se nezměnila. Žádné ID nebylo odstraněno. Plošný překlad neproběhl (jen aktualizace tří existujících konceptů EN, aby odpovídaly opraveným CS textům).

### P0 · The Complete Skeleton
- **Complete Episode Catalog** (`catalog/README.md`, `data/derived/catalog.json`): všech 201 epizod. Stabilní ID, oficiální název, řada a díl, celkové pořadí, premiéra, režie, scénář, produkční kód, sledovanost, český souhrn, zdroje a redakční stav z manifestu.
- Řady 3 až 9 (173 záznamů) z tabulek řad na Wikipedii (src:121 až src:127), jistota B. Dvoudílné epizody mají dál dvě ID (`part`, oboustranné `combined_with`); názvy jsou nově oficiální (bez „Part 1“), u The Delivery režie a scénář po dílech.
- 36 dosavadních stubů doplněno, 137 záznamů nových. Katalogový záznam není dossier: bez dossieru má epizoda úroveň Basic.

### P0 · Editorial Quality
- **Character Chronology Audit** (`reports/character-chronology-audit.md`): 12 nálezů, opraveny chyby v0.3 (zasnoubení Michaela a Holly, odhalení Phillipova otcovství, Jim a Pam: začátek vztahu, sňatek a narození Cece ve správné části dvoudílné epizody, chybějící Dwight jako regionální manažer v S9, konec Jimova spolumanažerství).
- Událost odděluje, kdy nastala (`occurred_after`, `occurred_before`) a kde byla odhalena (`episode`, `revealed_in`).
- Kariéra: 33 úseků zaměstnání (nově Andy, Ryan, Darryl, Nellie, Kevin, Stanley, Meredith, Creed, Toby, Erin). Události: 104 (nově 72). Vztahy postav: 45 (nově 14) a 7 opravených.
- Vlastnictví firmy jako tvrzení s platností v čase (veřejná firma, Sabre, David Wallace).
- **Ověření S1 a S2 dokončeno** pro anotace se zdrojem T1: 84 dalších anotací prošlo druhým čtením (68 potvrzeno, 15 zpřesněno, 1 opravena). Nově opraveno: datum natáčení Booze Cruise (leden je čas děje, natáčelo se v prosinci 2005), muž, který skočil do vody (oknem, mimo záběr), Creedova první replika, náklady na hasičská auta, replika o annexu (z A na B). Zbylých 107 neověřených anotací S2 má jen zdroj T2 (Wikipedia), proti podcastu je ověřit nelze.
- Rozpory: 5 nových (`cnf:michael-holly-engagement` vyřešen, `cnf:athlead-name`, `cnf:andy-exit`, `cnf:toby-exit`, `cnf:jessica-breakup`), `cnf:booze-cruise-shoot-date` vyřešen.

### P1 · Season 3: The Merger
- **Season 3 Almanac** (`almanac/season-03/`): 25 stránek, dossier u každé epizody, 39 anotací (Gay Witch Hunt, Branch Closing, The Merger, The Job), doložený děj u tří klíčových epizod.
- Přepisy Office Ladies k The Merger a Branch Closing (src:138, src:139): zasedací pořádek po sloučení, trojmístné ostrůvky, Stamford točený jiné dny na jiných scénách, producentská verze Branch Closing.
- Historické konfigurace `layout:s03-stamford-era` a `layout:s03-merged` **bez geometrie**, 3 stavy lokací, 2 záznamy obsazení (Ryan na Jimově místě, Andy na Oscarově).
- Příchody a odchody S3 jako události (Stamford, Tony, Martin, Oscar, Dwight, Roy, Andy, Ryan, Jan).

### P1 · Thematic Encyclopedia
- 8 nových kolekcí: Jídlo a pití, Vánoce ve Scrantonu, Michaelovy podnikatelské pokusy, Firemní dějiny Dunder Mifflin, Technologické muzeum, Kancelářské romance, Auta, Dokumentární štáb. Čtyři stávající rozšířeny. Celkem 116 položek, každá odkazuje na existující entitu (epizoda, anotace, událost, vztah, tvrzení, postava) a nese zdroj.

### P2 · Character Depth
- 13 vedlejších postav rozšířeno (povaha, kariéra, rodina, vztahy, předměty, záliby, running gags, důležité epizody); hlavní čtyři doplněny o rodinu, předměty a klíčové epizody. 14 nových postav (Josh Porter, Tony, Hannah, Martin, Charles Miner, Jo Bennett, Deangelo, Robert Lipton, zvukař Brian a další).

### P2 · Editorial Coverage Manifest
- `data/derived/coverage-manifest.json` a `reports/editorial-coverage.md`: úroveň Stub, Basic, Developed, Gold Standard podle objektivních kritérií (metadata, souhrn, dossier, aspoň 8 anotací ve 4 kategoriích, zdroj T0/T1, gold záznam) a nezávislý příznak Verified (aspoň 90 % anotací se zdrojem T0/T1 ověřeno). Stav: 174 Basic, 26 Developed, 1 Gold Standard, 25 Verified.

### Nástroje
- `schemas_src.py`: katalogová pole epizody, hloubka postavy, časové roviny události. `validate.py`: souvislé pořadí 1..201, oboustranné `combined_with`, pořadí `occurred_*`. `build.py`: katalog, S3 almanach, manifest, rozšířené profily a kolekce.
- Authoring: `author_v04.py`, `v04_catalog.py`, `v04_content.py`, `v04_chrono.py`, `v04_collections.py`.

### Validace
- 0 chyb, 0 varování.

## v0.3 · 2026-12-06 · Work Order 004 „The Knowledge Expansion“

Frontend ani grafika nevznikly. Geometrie se nezměnila (žádné nové prostorové důkazy). Prázdná pole se nevyplňují odhadem.

### P0 · Season 2
- **Ověření anotací proti přepisům Office Ladies.** Druhé čtení plného přepisu každé z 22 epizod s požadavkem na časový kód podcastu. 264 anotací má nové pole `verification`: 225 potvrzeno (zvýšeno na A, doplněn lokátor), 37 částečně (text zpřesněn, B), 2 v rozporu (text opraven, B). Citace se neukládají.
- **Opravené omyly v0.2:** vypínače v Email Surveillance patří setu kanceláře, ne Jimovu domu; lednici v The Secret uklízí Angela s Phyllis, ne Pam; v The Client vypuštěna nedoložená skladba Travis „Sing“; „vúdú panenka“ je panenka na oprátce; Christmas in Hollis přesunuta pod správný zdroj (Wikipedia Christmas Party, vystřižená scéna); Bossert ze Chili's není doložen jako franšízant.
- **Doplněny chybějící části:** Booze Cruise (8 nových anotací z konce přepisu a z Wikipedie), Drug Testing (konec přepisu: dvě vystřižené scény, dva přebrepty), Casino Night (11 údajů z revisitu s Kenem Kwapisem, Ep 36, a údaje z Wikipedie; lokátory pro tři dříve neověřené anotace).
- **Dossiery epizod:** sledovanost u 21 epizod, doložený děj po bodech u 9, hudba a kulturní reference z Wikipedie, otevřené otázky vázané na rozpory. Celkem 70 nových anotací S2.
- **Rozpory:** vyřešen `cnf:dundies-mambo-instrument` (varianta „klávesy“ byla chyba extrakce); zpřesněn `cnf:ensemble-promotion`; nové `cnf:ryan-desk-s2`, `cnf:booze-cruise-shoot-date`, `cnf:booze-cruise-shoot-hours`, `cnf:secret-writing-time`, `cnf:dwights-speech-extras`.
- 37 nových zdrojů (src:084 až src:120): stránky epizod S2 na Wikipedii, revisit Casino Night, stránky postav, seznam epizod, S1, přepisy Office Ladies S1, mediální přehledy žertů a person.

### P1 · Postavy S1 až S9
- 26 profilů (`characters/`), 26 nových postav včetně rodiny Schrutových a dětí, 8 nových herců.
- `employment.jsonl` (14 kariérních úseků Michaela, Dwighta, Jima a Pam), `events.jsonl` (32 událostí), 31 vztahů postav v čase (`rel:chr.*`).
- 25 nových epizodových stubů S3 až S9 a celkové pořadí u všech stubů, aby šly časové vazby validovat.

### P2 · Season 1 a kolekce
- Season 1 Almanac (6 stránek), metadata S1 ověřena proti Wikipedii (produkční kódy, sledovanost, jistota zvýšena z C na B), 45 anotací z přepisů Office Ladies a Superfan Hot Girl.
- `layout:s01` jako historická konfigurace **bez geometrie** a 5 stavů lokace S1 (`location_states.jsonl`). Tvrzení „S1 se točila v Culver City“ zvýšeno na A (Office Ladies).
- Kolekce `col:dundies`, `col:jims-pranks`, `col:michaels-alter-egos`, `col:schrute-family`.

### P3 · Lokalizace
- `data-contract/localization.md`, schéma `translation`, overlay `data/i18n/en/` (12 konceptů). Bez změny ID, plně zpětně kompatibilní.

### Nástroje
- `schemas_src.py`: nová pole a typy (viz `data-contract/README.md` §9). `validate.py`: ověření, overlay, časová konzistence nových entit, tabulky pokrytí S1 a stavu ověření. `build.py`: S1 almanach, profily postav, kolekce, nové sekce epizod.
- Authoring: `author_v03.py`, `v03_verify.py`, `v03_content.py`, `v03_i18n.py`.

### Validace
- 0 chyb, 0 varování (`reports/validation-report.md`).

## v0.2 · 2026-12-06 · Work Order 002 „From Archive to World“

### Přidáno
- **Visual Reconstruction Pack v0.1** (`visual-reconstruction/`): půdorysná rekonstrukce S2 (SVG/PNG), strojový prostorový model s 16 pracovišti, 14 doložených topologických vazeb (T01 až T14), zóny, pracoviště, inventář, materiály s protokolem vzorkování, 12 referenčních pohledů, seznam chybějících záběrů, objekty pro prototyp.
- **Season 2 Almanac v0.1** (`almanac/season-02/`): 22 epizodických stránek generovaných z dat; 301 anotací (produkce, set, rekvizity, improvizace, vystřižené scény, Superfan, hudba, kulturní reference, kostýmy, obsazení, vznik scénáře, kontinuita, trivia).
- **The Dundies Editorial Gold Standard** (`gold-standard/`): vzorová stránka a její JSON.
- **Data Contract v0.1** (`data-contract/`): 28 JSON Schemat, validátor (schema, referenční integrita včetně scény, redakční pravidla, časová konzistence), build odvozených dat.
- **Validation Report** (`reports/validation-report.md`) a **Open Questions & Blockers** (`reports/open-questions-and-blockers.md`).
- 32 nových zdrojů (src:052 až src:083), hlavně přepisy Office Ladies ke všem 22 epizodám S2, rozhovor s Davem Rogersem o vzniku Superfan verzí a Superfan rozbor The Fire.
- Entita `conflict` pro evidenci rozporů; pět otevřených rozporů.

### Změněno
- Data přesunuta z `research/data/` do `data/source/` a rozdělena podle typů; soubory v0.1 jsou zachovány v `archive/`.
- Sjednocení ID: zápis `SRC-xxx` z v0.1 je alias `src:xxx`. Rozepsána pracoviště `ws-*` (dříve jen shluky).
- Pravidlo jistoty: A vyžaduje T0/T1 zdroj. Authoring automaticky snížil z A na B 26 tvrzení, 6 záznamů obsazení a 3 lokace (s poznámkou v záznamu); anotace s A bez T1 zdroje byly opraveny ručně.
- Zdroje se smíšeným tierem (T1/T2) zařazeny konzervativně na nižší tier.

### Zachováno
- `archive/v0.1-research/` a `archive/v0.1-references/`: beze změny, včetně původních JSONL.
- `research/` (dokumentace v0.1) platí; kde v0.2 přináší nové informace, má přednost `visual-reconstruction/` a `almanac/`.

## v0.1 · 2026-12-05 · Work Order 001 + Director's Addendum 001
- Rešeršní kostra: S2 architektura, zasedání, materiály, rekvizity, změny po epizodách; evoluce S1 až S9; znalostní schéma; 51 zdrojů; seed data.
