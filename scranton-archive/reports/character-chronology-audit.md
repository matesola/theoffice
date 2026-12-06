# Character Chronology Audit · v0.4

Faktická kontrola chronologie hlavních postav a vlastnictví Dunder Mifflin (WO005 P0). Podklad: tabulky řad 3 až 9 na Wikipedii (src:121 až src:127), stránky epizod A.A.R.M., Finale, New Guys, Suit Warehouse, Promos, Branch Closing, The Job (src:128, src:129, src:133, src:141, src:142, src:136, src:137), stránky postav a firmy (src:100 až src:104, src:130 až src:132) a TVLine (src:143).

## Pravidlo, které audit zavádí

Událost má nově dvě časové roviny:

- `episode` (a `revealed_in`): epizoda, kde je událost **ukázána nebo odhalena**. Pole zůstává povinné kvůli zpětné kompatibilitě.
- `occurred_after` / `occurred_before`: období, kdy událost **nastala mimo obraz**. Validátor hlídá pořadí `occurred_after` ≤ `occurred_before` ≤ `episode`.

Typický případ: Pam zrušila svatbu mezi S2 a S3, divák se to dozví v Gay Witch Hunt.

## Nálezy a opravy

| # | Oblast | Stav ve v0.3 | Zjištění | Oprava ve v0.4 | Jistota |
|---|---|---|---|---|---|
| 1 | Michael a Holly | Zasnoubení v Goodbye, Michael (podle src:100) | Tabulka řady uvádí zasnoubení v Garage Sale (S7E19); Goodbye, Michael je odchod do Colorada | `rel:chr.007` od S7E19, nová `evt:michael-holly-engaged`, `cnf:michael-holly-engagement` vyřešen | B |
| 2 | Michael a Holly | Jen zasnoubení | Chybělo celé předchozí období | Události: příchod Holly (S4E18), začátek vztahu (S5E4), přeložení do Nashuy (S5E6), piknik (S5E28), návrat (S7E11), znovu spolu (PDA, S7E16); dva úseky romance `rel:chr.032`, `rel:chr.033` | B |
| 3 | Dwightova manažerská kariéra | Úřadující manažer S7E24 bez konce, regionální manažer v S9 chyběl | Fiktivní jmenování v The Coup (S3E3), jmenování nástupcem bez účinnosti (The Job), odmítnutá žádost (Trivia, S8E11), povýšení na regionálního manažera (Livin' the Dream, S9E21) | `emp:dwight-schrute.02` uzavřen S7E24 (C), nový `emp:dwight-schrute.03` S9E21 až S9E25, události | B |
| 4 | Otcovství Phillipa | Odhalení v New Guys (C) | Narození v Jury Duty (S8E13), test DNA ve Free Family Portrait Studio (S8E24), Angela přizná pravdu v A.A.R.M. (S9E22) | `evt:phillip-paternity` přesunuta na S9E22 s `occurred_after` S8E13; nové `evt:phillip-born`, `evt:dwight-dna-scheme` | B |
| 5 | Jimova kariéra | Spolumanažer bez konce; role po sloučení C | Číslo dvě nabízí Jan v Branch Closing; spolumanažerství končí v The Manager and the Salesman (S6E16); v S9 asistent Dwighta (S9E21) | `emp:jim-halpert.03` na B, `.04` uzavřen S6E16, nové `.06` (prodej) a `.07` (asistent) | B |
| 6 | Athlead | Vstup v New Guys, ale shrnutí src:102 psalo S8 | TVLine potvrzuje zakládajícího člena v New Guys (S9E1); název Athlead (Suit Warehouse, Promos, A.A.R.M.) vs. Athleap (Finale) | `emp:jim-halpert.05` doplněn, nový `cnf:athlead-name` (otevřený); Darryl do Athlead v Suit Warehouse (S9E11) | B |
| 7 | Jim a Pam | Chodí spolu od The Job; svatba v 1. části Niagary; Cece v 1. části The Delivery | Pozvání na večeři je The Job, vztah Pam odhalí ve Fun Run; sňatek na lodi je 2. část Niagary; Cece se narodí ve 2. části The Delivery | `evt:jim-pam-dating` přesunuta na S4E1 s obdobím; `rel:chr.003` od S6E5; `evt:cece-born` S6E18; doplněny těhotenství, krize S9, DVD v A.A.R.M., Austin | B |
| 8 | Andyho manažerská kariéra | Nezpracováno | Regionální manažer od The List (S8E1), Nellie obsadí místo v Get the Girl (S8E19), vyhazov v Angry Andy (S8E21), znovu manažer po koupi firmy Wallacem (S8E24), plavba S9E6 až S9E15, odchod v Livin' the Dream | `emp:andy-bernard.01` až `.04`, události; `cnf:andy-exit` (odchod vs. vyhazov) otevřený | B |
| 9 | Vlastnictví Dunder Mifflin | Nezpracováno | Veřejně obchodovaná (S1 až S6), Sabre (S6 až S8), David Wallace (S9) | Tvrzení `clm:000901` až `clm:000905`; události insolvence, valná hromada, kupec, Sabre, Robert California, Binghamton, Wallace | B |
| 10 | Toby na konci S9 | Neřešeno | Seznam postav: vyhozen Dwightem; stránka Finale: vyhozen nebyl | `cnf:toby-exit` otevřený | B |
| 11 | Booze Cruise, datum natáčení | Rozpor leden vs. prosinec | Druhé čtení přepisu: leden u Grega Danielse je čas děje | `cnf:booze-cruise-shoot-date` vyřešen: prosinec 2005 | B |
| 12 | Ryanova kariéra | Nezpracováno | Brigádník, viceprezident (The Job), odvolán (Goodbye, Toby, 2. část), znovu brigádník, MSPC, WUPHF | `emp:ryan-howard.01`, `.02`, události | B |

## Co zůstává otevřené

- Přesná epizoda narození Phillipa Halperta (mimo obraz, `evt:phillip-halpert-born` má C).
- Konec Dwightovy funkce úřadujícího manažera a Creedova krátká úřadující role (seznam postav uvádí jen řadu).
- Kdy Karen odchází do Uticy.
- Kdy přesně Stanley odchází do důchodu.

## Metodika

Každá změna je v datech: opravené záznamy nesou poznámku „Opraveno ve v0.4“, nové záznamy mají vlastní zdroje. Shrnutí tabulek řad je T2, proto jistota B; žádná chronologická položka nemá A, dokud ji nepotvrdí T0 nebo T1.
