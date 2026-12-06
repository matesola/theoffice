# Knowledge Schema v0.1

Normalizovaný znalostní graf pro The Office Atlas. Navrženo tak, aby z jednoho datového jádra šlo bez změny architektury stavět: encyklopedii, 3D scénu, tematické kolekce, časové osy a vyhledávání (Bible kap. 05 a 10, Addendum 001).

## 1. Základní principy

1. **Entity jsou holé, pravda je v tvrzeních.** Entita (postava, předmět, místnost) nese jen identitu a název. Vše, co o ní víme, je samostatné tvrzení (`claim`) se zdrojem, vrstvou a jistotou. Díky tomu lze oddělit kánon, produkci, trivia, teorie a interpretace bez duplikace entit.
2. **Čas je vždy explicitní.** Cokoli, co se mění (kdo sedí kde, kdo s kým chodí, jaký je koberec), má platnost `valid_from` a `valid_to` jako odkazy na epizody.
3. **Verze epizody je první třídy občan.** Časový kód bez verze je neplatný údaj.
4. **3D scéna data jen čte.** Scéna odkazuje na ID lokací a stavů; encyklopedie nikdy nezávisí na 3D (Bible kap. 10).
5. **Append-only ID.** ID se nikdy nerecyklují ani nepřejmenovávají. Změna názvu = nová hodnota atributu, ne nové ID.

## 2. Konvence ID

Formát: `typ:slug` (malá písmena, ASCII, pomlčka-minus jako oddělovač slov, tečka pro hierarchii).

| Prefix | Entita | Příklad |
|---|---|---|
| `ser:` | Seriál | `ser:the-office-us` |
| `sea:` | Řada | `sea:s02` |
| `ep:` | Epizoda (kanonická jednotka) | `ep:s02e14` |
| `ver:` | Verze epizody | `ver:s02e14.nbc`, `ver:s02e14.superfan` |
| `scn:` | Scéna / beat | `scn:s02e14.012` |
| `web:` | Webizoda | `web:accountants.01` |
| `chr:` | Postava | `chr:jim-halpert` |
| `per:` | Reálná osoba (herec, štáb) | `per:john-krasinski` |
| `org:` | Organizace (fiktivní i reálná) | `org:dunder-mifflin`, `org:sabre`, `org:nbc` |
| `loc:` | Lokace (hierarchická) | `loc:dm-scranton.annex.ws-kelly` |
| `lst:` | Stav lokace v čase | `lst:dm-scranton.michael-office.carpet.002` |
| `layout:` | 3D konfigurace | `layout:s02`, `layout:s06e03-plus` |
| `obj:` | Předmět / rekvizita (typ nebo unikát) | `obj:teapot-jim-pam` |
| `evt:` | Událost v ději | `evt:s02e14.carpet-incident` |
| `rel:` | Vztah mezi postavami | `rel:jim-halpert.pam-beesly.romance` |
| `emp:` | Pracovní zařazení | `emp:pam-beesly.dm-scranton.receptionist` |
| `gag:` | Running gag | `gag:jim-dwight-pranks` |
| `mus:` | Hudba / skladba | `mus:christmas-in-hollis` |
| `ref:` | Kulturní reference | `ref:fear-factor` |
| `err:` | Chyba kontinuity | `err:s06e03.briefcase-chair` |
| `trv:` | Trivia položka | `trv:teapot-note-written-by-krasinski` |
| `thy:` | Fanouškovská teorie | `thy:...` |
| `col:` | Tematická kolekce | `col:jims-pranks` |
| `src:` | Zdroj | `src:001` (v dokumentech `SRC-001`) |
| `clm:` | Tvrzení | `clm:000123` |

## 3. Konvence číslování epizod (P2)

### Problém
Různé platformy číslují různě:
- **Wikipedia / NBC epizodní průvodce** počítá dvojdílné hodinovky jako dvě epizody (např. Finale = S09E24 a S09E25) [SRC-033] {A}.
- **Peacock Superfan** není ani sám se sebou konzistentní: S4 uvádí Fun Run Pt. 1 a Pt. 2 zvlášť (E1, E2), S9 slučuje Finale Part 1 and Part 2 do jedné položky E23 [SRC-031] {A}.
- **Produkční kódy** udávají pořadí natáčení, ne vysílání (S2: The Fire 2001, The Dundies 2003) [SRC-001] {A}.
- **Celkové pořadí**: seriál má 201 epizod podle počítání po dílech.

### Rozhodnutí (výchozí konvence Atlasu)

1. **Kanonická jednotka = díl podle původního vysílacího pořadí NBC, dvojdíly počítané zvlášť** (konvence Wikipedia / NBC průvodce). `ep:s09e24` a `ep:s09e25` jsou dvě entity.
2. Dvojdílné celky spojuje entita **`story`** (`story:finale`), která sdružuje díly a nese společný název. Uživatelské rozhraní může zobrazovat buď díly, nebo story.
3. Každá epizoda nese i `overall_number` (1 až 201) a `production_code` (jak ho uvádí NBC).
4. Platformní čísla jsou jen **aliasy** v tabulce `episode_alias` (`platform`, `season`, `number`, `label`) a nikdy neslouží jako klíč.
5. **Prodloužené verze** nejsou nové epizody, ale verze (`ver:*.superfan`) téže epizody. Je-li Superfan verze sloučeného dvojdílu jeden soubor, mapuje se na oba díly a časové kódy uvnitř se přepočítávají přes `segment_map`.

### Verze epizody (`episode_version`)

| Kód verze | Popis |
|---|---|
| `nbc` | Původní vysílání NBC (referenční pro časové kódy kánonu) |
| `dvd` | DVD/Blu-ray vydání regionu 1 |
| `stream` | Standardní streamovaná verze (Peacock, Netflix; může se lišit hudbou) |
| `superfan` | Prodloužená verze Peacock (od 2021) |
| `deleted` | Vystřižená scéna z DVD (vazba na epizodu, bez vlastního časového kódu v epizodě) |

Pravidlo: časový kód se ukládá jako `{version_id, start_ms, end_ms}`. Bez `version_id` se neuloží.

## 4. Datový model

### 4.1 Jádro obsahu

```
series 1─n season 1─n episode n─1 story
episode 1─n episode_version 1─n scene (časové kódy per verze)
episode 1─n episode_alias
episode n─n person   přes credit (role: director, writer, guest_star, ...)
webisode_series 1─n webisode (stejná struktura jako episode)
```

### 4.2 Svět

```
character n─n person      přes portrayal (od, do)
character 1─n employment  (org, pobočka, role, valid_from, valid_to)
character n─n character   přes relationship (typ, valid_from, valid_to)
location   strom: building > floor > zone > room > workstation
location 1─n location_state (atribut, hodnota, valid_from, valid_to)
workstation 1─n occupancy (character, valid_from, valid_to)
object 1─n appearance (episode/scene, location, owner, state)
event   (episode, scene, participants[], location, objects[])
```

### 4.3 Vrstva redakce a kurátorství

```
gag 1─n gag_occurrence (scene)          callback: occurrence → origin occurrence
music_cue (scene, mus:, typ: source / score / sung)
cultural_reference (scene, ref:, typ)
continuity_error (scene_a, scene_b, popis)
trivia (vazba na libovolnou entitu)
theory (vazba na entity; vždy layer=theory)
collection n─n libovolná entita (pořadí, redakční text)
```

### 4.4 Tvrzení (claim): srdce databáze

| Pole | Typ | Popis |
|---|---|---|
| `id` | string | `clm:000123` |
| `subject` | ID | entita, o které tvrzení je |
| `predicate` | string | řízený slovník, např. `located_in`, `sits_at`, `material`, `color_hex`, `built_by`, `appears_in` |
| `object` | ID nebo literál | hodnota |
| `layer` | enum | `canon` · `production` · `trivia` · `theory` · `interpretation` |
| `confidence` | enum | `A` · `B` · `C` · `D` · `X` |
| `valid_from` / `valid_to` | ep ID | časová platnost ve světě seriálu (pro `canon`) nebo produkce |
| `evidence` | list | `{source, locator}`; locator = časový kód s verzí, stránka knihy, čas v podcastu |
| `contradicts` | list clm ID | explicitní vazba na rozporné tvrzení |
| `note` | string | redakční poznámka |
| `added` | datum | kdy zapsáno |

Pravidla:
- `layer=theory` nikdy nemá vyšší jistotu než D.
- `layer=canon` s jistotou A vyžaduje evidence typu T0 (epizoda s časovým kódem) nebo T1.
- Rozpor (X) vzniká jen jako dvojice tvrzení propojených `contradicts`. Nikdy se nemaže, rozhodnutí se zapisuje jako nové tvrzení.

### 4.5 Zdroj

`id, tier (T0 až T4), type (episode, podcast, book, article, wiki, interview, dvd_commentary, official), title, author, publisher, date, url, accessed, license_note, derived_from (src ID, když jde o agregátor)`.

## 5. Vazba na 3D (oddělení scény od dat)

```
layout:s02
  shell: shell:s02
  states: [lst:* platné k danému epizodnímu bodu]
  placements: [{object, location, transform_ref, valid_from, valid_to, confidence}]
```

- `transform_ref` odkazuje do souboru 3D scény (glTF node name). Encyklopedická data nikdy neobsahují souřadnice; souřadnice žijí ve scéně a odkazují zpět na ID.
- Scéna se skládá dotazem „stav světa v epizodě X“: všechny `location_state`, `occupancy` a `appearance` s `valid_from ≤ X ≤ valid_to`.
- Placement s jistotou C nebo D se ve scéně renderuje, ale v UI je označen (např. lehké razítko „unverified“ v souladu s editorial identitou), nebo se skryje podle režimu.

## 6. Úložiště a build

| Vrstva | Formát | Proč |
|---|---|---|
| Zdrojová pravda | JSON Lines po typech v gitu (`data/*.jsonl`) | Diffovatelné, recenzovatelné, jeden záznam na řádek |
| Validace | JSON Schema per typ + kontrola referenční integrity v CI | Žádné osiřelé ID |
| Build | SQLite (+ FTS5 pro fulltext) | Jediný soubor, rychlé dotazy, offline, funguje i na mobilu |
| Distribuce do webu | Předpočítané JSON balíčky per epizoda / per entita | Encyklopedie se načte bez 3D a bez celé DB |

Rozšiřitelnost: nový typ obsahu = nový prefix + nový JSONL + schéma. Jádro (`claim`, `source`, `episode`, `episode_version`) se nemění.

## 7. Autorská práva a citace

- Neukládat přepisy epizod ani podcastů. Ukládat lokátor (čas, stránka) a vlastní parafrázi.
- Krátké citace jen tam, kde přesné znění nese význam, a s atribucí.
- Obrazové reference jen jako odkazy s licenční poznámkou (`references/README.md`). Snímky z epizod slouží interně jako pracovní reference.
- Texty písní neukládat, jen metadata skladby (`mus:`) a scénu.

## 8. Příklad: jedna epizoda napříč vrstvami

```json
{"id":"ep:s02e14","season":"sea:s02","number":14,"overall_number":20,"production_code":"2012","title":"The Carpet","air_date":"2006-01-26"}
{"id":"ver:s02e14.superfan","episode":"ep:s02e14","platform":"peacock","runtime_min":29}
{"id":"clm:000040","subject":"chr:jim-halpert","predicate":"sits_at","object":"loc:dm-scranton.annex.ws-vacant","layer":"canon","confidence":"A","valid_from":"ep:s02e14","valid_to":"ep:s02e14","evidence":[{"source":"src:014"},{"source":"src:019"}]}
{"id":"clm:000041","subject":"loc:dm-scranton.michael-office","predicate":"floor_replaced_in_production","object":true,"layer":"production","confidence":"A","valid_from":"ep:s02e14","evidence":[{"source":"src:013","locator":"podcast 01:14:06"}]}
```
