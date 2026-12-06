# S2 · Zasedací pořádek a orientace stolů

Rozsah: S02E01 až S02E22. Platí rovina C (seriálová geografie), zákulisní důvody jsou označené jako vrstva `production`.

## 1. Princip rozmístění (doloženo)

| Princip | Fakt | Zdroj | Jistota |
|---|---|---|---|
| Viditelnost | Přepážky mezi stoly byly odstraněny, aby byl vidět každý | [SRC-018] | C |
| Kamera | Otevřený prostor kvůli zachycení reakcí kohokoli | [SRC-003] | A |
| Jim a Pam | Pam sedí čelem k Jimovi, Jim sedí zády k ní a musí se úmyslně otočit, aby ji viděl | [SRC-003] [SRC-015] | A |
| Autor osy Jim/Pam | Ken Kwapis zkoušel různé polohy Jimovy židle, recepce zůstala stejná | [SRC-015] | A |
| Jim a Dwight | Stoly jsou k sobě natočené, ne přímo proti sobě; Jimův stůl nemíří k Pam, ale Pam na Jima vidí | [SRC-018] | C |
| Pamin stůl | Kulatý / zaoblený, Pam se může otočit do celé kanceláře | [SRC-018] [SRC-029] | B |
| Annex = scenáristé | Herci, kteří zároveň psali (Mindy Kaling, Paul Lieberstein, B. J. Novak), seděli vzadu, aby mohli odbíhat do writers' roomu bez narušení pozadí záběrů | [SRC-003] [SRC-009] | A |

## 2. Obsazení zón v S2

Tabulka popisuje **příslušnost ke shluku**, ne přesnou pozici a natočení. Natočení každé židle se doplní snímkovou inventurou.

| Postava | Zóna | Shluk / pracoviště | Zdroj | Jistota |
|---|---|---|---|---|
| Michael Scott | `zone:michael-office` | vlastní kancelář | [SRC-010] | A |
| Pam Beesly | `zone:reception` | recepční pult | [SRC-003] | A |
| Jim Halpert | `zone:bullpen` | `pod:sales-a` s Dwightem, zády k recepci | [SRC-003] [SRC-018] | A |
| Dwight Schrute | `zone:bullpen` | `pod:sales-a` s Jimem | [SRC-018] | B |
| Phyllis Lapin | `zone:bullpen` | `pod:sales-b` se Stanleym | [SRC-018] (shluk „Phyllis and Stanley“) | B |
| Stanley Hudson | `zone:bullpen` | `pod:sales-b` s Phyllis | [SRC-018] | B |
| Angela Martin | `zone:bullpen` | `pod:accounting` | [SRC-010] | B |
| Oscar Martinez | `zone:bullpen` | `pod:accounting` | [SRC-010] | B |
| Kevin Malone | `zone:bullpen` | `pod:accounting` | [SRC-010] | B |
| Creed Bratton | `zone:bullpen` | `pod:creed-devon` (s Devonem) | [SRC-010] [SRC-018] | B |
| Devon White | `zone:bullpen` | `pod:creed-devon`; propuštěn v S02E05 „Halloween“ | [SRC-018] + synopse | B |
| Meredith Palmer | `zone:bullpen` | vlastní stůl v bullpenu (sousedství: k ověření) | [SRC-010] | B |
| Kelly Kapoor | `zone:annex` | stůl v annexu, „sedí vzadu sama“ (S02E14) | [SRC-009] [SRC-019] | A |
| Toby Flenderson | `zone:annex` | stůl v annexu | [SRC-009] | A |
| Ryan Howard (temp) | `zone:annex` | stůl v annexu | [SRC-009] | A pro S2 obecně; přesný stůl C |
| Roy Anderson | `zone:warehouse` | sklad | synopse S2E14, E15 | B |
| Darryl Philbin | `zone:warehouse` | sklad | [SRC-020] | B |
| (volný stůl) | `zone:annex` | prázdný stůl vedle Kelly, Jim tam sedí v S02E14 | [SRC-014] | A |

Poznámka k obsazení: v polovině S2 bylo osm herců povýšeno na hlavní obsazení (Hardin, Denman, Baker, Baumgartner, Flannery, Kinsey, Nuñez, Smith) [SRC-001] {A}. Na rozmístění stolů to podle žádného zdroje vliv nemělo.

## 3. Dočasné změny zasedání v S2

| Epizoda | Změna | Zdroj | Jistota |
|---|---|---|---|
| S02E05 Halloween | Devon propuštěn; jeho stůl v `pod:creed-devon` dál existuje jako fyzický objekt (ve S6 se shluk ruší) | [SRC-018] + synopse | B (osud stolu po S2E05 v rámci S2: C) |
| S02E14 The Carpet | Michael se kvůli zničenému koberci přesouvá k Jimovu stolu, Jim jde k prázdnému stolu vedle Kelly v annexu | [SRC-019] [SRC-014] | A |

## 4. Schéma (topologie, ne půdorys) {D}

Následující schéma je **redakční pomůcka**, ne doložený plán. Zachycuje jen vztahy, které jsou doložené výše. Vzdálenosti, proporce ani světové strany neodpovídají skutečnosti.

```
 [vstup] ──> [RECEPCE: Pam]  (Pam čelem do kanceláře)
                  │
                  ▼  Jim zády k Pam
       [pod:sales-a  Jim | Dwight]        [MICHAEL OFFICE]  [CONFERENCE]
       [pod:sales-b  Phyllis | Stanley]        (prosklené do bullpenu)
       [pod:accounting  Angela | Oscar | Kevin]
       [pod:creed-devon  Creed | Devon]    [Meredith]
                  │
                  ▼  oddělený zadní prostor
       [ANNEX: Kelly | Toby | Ryan | volný stůl]   [kuchyňka?] [break room?]
```

Otazníky = poloha neověřená.

## 5. Úkoly pro snímkovou verifikaci

1. Pro každý stůl: natočení (azimut vůči recepci), počet monitorů, typ židle. Referenční epizody s širokými záběry: S02E01, S02E10 (Christmas Party), S02E14 (The Carpet), S02E21 (Conflict Resolution).
2. Meredith: s kým sdílí shluk v S2.
3. Ryan: přesná poloha jeho stolu v annexu vs. volný stůl ze S02E14.
4. Accounting: pořadí Angela / Oscar / Kevin a směr pohledu.
5. Pozice Toby vs. Kelly v annexu.
