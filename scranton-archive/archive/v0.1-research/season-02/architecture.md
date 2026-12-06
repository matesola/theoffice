# S2 · Architektura

Rozsah: 2. řada (S02E01 až S02E22, září 2005 až květen 2006).
Dokument je rozdělen na dvě nezávislé roviny, které se v datech nikdy nesmějí slít:

- **Rovina P (production)**: fyzický natáčecí prostor, skutečné budovy a adresy.
- **Rovina C (canon)**: kancelář tak, jak ji seriál předkládá divákovi.

Značení: `[SRC-xxx]` zdroj, `{A..X}` jistota (viz README).

---

## Rovina P: fyzický natáčecí prostor

### P1. Chronologie budov

| Období | Budova | Adresa | Role | Zdroj |
|---|---|---|---|---|
| S1 (6 epizod, 2005) | Century Studio Corporation, Stage 1 a 2 | 3322 La Cienega Place, Culver City (dnes zaniklé studio) | Interiér kanceláře ve skutečných kancelářích ve 2. patře; exteriér S1; spodní soundstage jako sklad | [SRC-002] [SRC-004] {B} |
| S2 až S9 (2005 až 2013) | Chandler Valley Center Studios | 13927 Saticoy Street, Van Nuys / Panorama City, Los Angeles | Postavený set kanceláře, skladu a dalších interiérů; exteriér a parkoviště DM | [SRC-001] [SRC-005] [SRC-006] [SRC-007] {A} |
| dnes | Quixote Chandler Studios (přejmenováno) | tatáž | V roce 2025 se k exteriéru vrací spin-off The Paper | [SRC-049] {A} |

Poznámka k místopisu: zdroje se střídají mezi „Van Nuys“ a „Panorama City“. Jde o tutéž adresu na hranici čtvrtí, nikoli o dvě místa {B}. V datech: `place: Los Angeles (San Fernando Valley)`, čtvrť jako alias.

### P2. Proč se set stěhoval

- Greg Daniels nechtěl, aby se seriál točil na velkém studiovém pozemku vedle jiných sitkomů [SRC-003] {A} (výpověď Matta Flynna pro AD).
- Skutečná okna do skutečné ulice komplikovala světlo a počasí; soundstage dal kontrolu [SRC-004] (citace Jenny Fischer, TV Guide 2006) {A}.
- Skutečné zdi, dveře a okna bránily některým záběrům [SRC-042] (Office Ladies přes Looper) {B}.

### P3. Set S2 jako replika S1

- Kancelář byla na setu znovu vytvořena „do posledního detailu“ podle místa S1 [SRC-004] {A} (Fischer).
- **Michaelova kancelář je na setu o něco větší** než v S1, aby se do ní vešel štáb [SRC-004] [SRC-008] {A}.
- **Východové dveře** setu se liší od dveří v S1 [SRC-004] {B}.
- Set byl postaven „od nuly“ a znovu vybaven kancelářskými zásobami [SRC-006] [SRC-008] {B}.

Důsledek pro 3D: S1 a S2 jsou dvě různé geometrie téže seriálové kanceláře. Atlas má mít konfiguraci `layout:s01` a `layout:s02` jako samostatné záznamy, ne jednu sdílenou.

### P4. Kde přesně v budově Chandler Valley set stál {X}

Rozpor, který zatím není rozhodnut:

| Varianta | Zdroj | Text |
|---|---|---|
| Soundstage | [SRC-007] producent pro LAist | budova i sklad jsou na soundstage, „actual soundstage where we built an entire office and warehouse“ |
| Kancelářská místnost ve 2. patře | [SRC-002] Variety | „neobvykle“ postaveno ne v soundstage, ale v jedné z kanceláří ve 2. patře; místnost dříve využíval J. J. Abrams pro Felicity a Alias |

Pravděpodobný výklad (D): popis Variety se týká Century Studio v Culver City (S1), kde byla skutečně využita kancelář ve 2. patře, a k Chandler Valley se vztahuje až pasáž o studiovém pozemku. Formulace článku je ale nejednoznačná. **Rozhodnout četbou Greeneovy knihy** (Kessler, Harris).

### P5. Konstrukce a vybavení (doložené)

| Prvek | Fakt | Zdroj | Jistota |
|---|---|---|---|
| Rozvržení | Otevřený prostor, aby kamera zachytila reakci kohokoli kdykoli | [SRC-003] | A |
| Michaelova kancelář a zasedačka | V S1 postaveny podél jedné stěny z hliníkových okenních profilů (aluminum sash), uprostřed bullpen | [SRC-002] | B (platí pro S1, pro S2 se předpokládá převzetí: D) |
| Zasedací místnost | Bez odnímatelných stěn | [SRC-003] | A |
| Toalety | Vypadají funkčně, ale nefungují; návštěvy se je občas pokoušely použít | [SRC-003] | A |
| Okno s žaluziemi | Nejméně jedno okno „nikam nevede“ (Angela Kinsey) | [SRC-013] | A (které okno: neověřeno) |
| Podlaha annexu | Pod kobercem dřevěná podlaha, položená jen tam, kde se měla v jedné epizodě S9 ukázat | [SRC-013] | A (vznik: S9, ne S2) |
| Sklad | Ve stejném studiu jako kancelář, postavený set | [SRC-007] | B |
| Další interiéry | Stamford (S3) postaven ve skladovém stage; Athlead (S9) také ve skladovém setu | [SRC-047] [SRC-013] | C / A |
| Osvětlení | Stropní zářivky jako skutečné osvětlení, doplněné filmovou technikou | [SRC-022] | A |
| Počítače | Funkční, s internetem | [SRC-008] [SRC-048] | B |
| Zánik | Set byl po finále rozebrán | [SRC-003] [SRC-027] | B |

### P6. Lidé za prostorem

| Role | Jméno | Období | Zdroj | Jistota |
|---|---|---|---|---|
| Production designer S1 | Donald Lee Harris | S1 | [SRC-002] | B |
| Production designer | Michael Gallenberg | S2 a dále, do S9 | [SRC-021] [SRC-040] [SRC-013] | A |
| Production designer (převzal po Gallenbergovi) | Matt Flynn | S9 | [SRC-013] | A |
| Art director / production designer | Matt Flynn | dříve art director | [SRC-003] | B |
| Set decorator | Steve Rostine | od S1 | [SRC-003] | A |
| Property master | Phil (Philip D.) Shea | | [SRC-003] [SRC-040] | A |
| On-set dresser | Sean Farrell | | [SRC-040] [SRC-017] | A |
| Set designer (údajní autor originálních plánů) | Jeff Beck | | [SRC-028] | C |
| Kameraman, režisér | Randall Einhorn | od S1 | [SRC-022] | A |

---

## Rovina C: seriálová geografie

### C1. Adresa a budova

- Dunder Mifflin Paper Company, pobočka Scranton, 1725 Slough Avenue, Suite 200, Scranton Business Park [SRC-018] {B pro kánon, ověřit na snímku}.
- Budova sdílí prostor s Vance Refrigeration a později s Michael Scott Paper Company [SRC-002] {A}.
- Od S2 je exteriér budovy (fasáda, vchod, parkoviště) skutečná budova Chandler Valley [SRC-006] [SRC-045] {A}.
- Úvodní titulky ukazují skutečný Scranton, záběry natočil John Krasinski [SRC-006] {A}.
- Sklad: sedmiletý pronájem od Beekman Properties, v „Casino Night“ ve čtvrtém roce [SRC-018] {C}.

### C2. Zóny kanceláře (topologie, ne rozměry)

| ID zóny | Název | Co víme | Zdroj | Jistota |
|---|---|---|---|---|
| `zone:reception` | Recepce | Pamin zaoblený / kulatý stůl, první bod pro příchozí; Pam vidí do kanceláře | [SRC-018] [SRC-029] [SRC-003] | B |
| `zone:bullpen` | Hlavní bullpen | Účetní a obchodní stoly, recepce, Creed, Meredith, Michaelova kancelář („main bullpen“) | [SRC-010] | A |
| `zone:michael-office` | Michaelova kancelář | Prosklená do bullpenu, roh, okna na parkoviště; na setu S2 větší než v S1 | [SRC-004] [SRC-029] | B / C (okna na parkoviště: C) |
| `zone:conference` | Zasedací místnost | Pevné stěny; dlouhý stůl, tabule | [SRC-003] [SRC-029] | A / C |
| `zone:annex` | Annex | Oddělený zadní prostor; Kelly, Toby, Ryan; volný stůl vedle Kelly (S2E14) | [SRC-009] [SRC-014] [SRC-019] | A |
| `zone:kitchen` | Kuchyňka | V S2E04 „The Fire“ požár toustovače (Ryan) | znalost kurátora | C |
| `zone:break-room` | Break room | Automaty, kávovar; Herr's chipsy v automatu | [SRC-029] [SRC-003] | C / A |
| `zone:restrooms` | Toalety | Existují v setu, nefunkční | [SRC-003] | A |
| `zone:warehouse` | Sklad | Dolní podlaží, Darryl, Roy; v S2E22 kasino | [SRC-001] synopse | B |
| `zone:parking` | Parkoviště | Exteriér studia; v S2E04 evakuace při požáru | [SRC-006] | A (lokace) / C (epizoda) |

### C3. Co zatím nevíme (a nesmí se domýšlet)

- Rozměry místností a celková plocha. Žádný zdroj je neuvádí. Fan rekonstrukce (Archilogic, RoomSketcher, Lizarralde, Drawbotics) rozměry interpretují.
- Přesná poloha kuchyňky vůči annexu a break roomu.
- Kudy vede cesta ke schodům / výtahu a kde je vstup do skladu (v S2 viditelné hlavně v „Boys and Girls“ a „Casino Night“).
- Počet a umístění oken s žaluziemi a které z nich jsou „falešná“.
- Výška podhledu, rastr stropních panelů, typ svítidel.

Metodika doplnění: `../open-questions.md`, sekce „Snímková inventura“.
