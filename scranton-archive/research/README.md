> **v0.2:** data z `research/data/` se přesunula do `/data/source/` (originál v `/archive/v0.1-research/`). Aktuální vstup je `/README.md`.

# THE OFFICE ATLAS · Scranton Archive

Work Order 001 + Director's Addendum 001 (Obsessive Depth)
Stav: Archive v0.1, pre-production
Datum sběru: 2026-12-05 (viz `sources.md`, sloupec `accessed`)

## Co tento balík je

Produkční a znalostní podklad pro autorský almanach The Office Atlas. Neobsahuje kód ani finální grafiku. Obsahuje:

1. Dokumentaci kanceláře Dunder Mifflin Scranton ve 2. řadě (P0), oddělenou na fyzický natáčecí prostor a seriálovou geografii.
2. Mapu proměn kanceláře S1 až S9 (P1) s důrazem na to, co znamená pro modulární 3D.
3. Normalizované schéma znalostní databáze (P2) rozšířené podle Addenda 001 na celý seriálový vesmír: epizody, verze epizod, scény s časovými kódy, postavy, lidé, lokace v čase, rekvizity, události, gagy, hudba, kulturní reference, chyby kontinuity, trivia, teorie.
4. Strojově čitelné seedy (`data/*.jsonl`), které schéma reálně používají.
5. Katalog obrazových referencí s původem a licenčním stavem (`../references/`).

## Struktura

```
research/
  README.md                  tento soubor
  sources.md                 registr zdrojů (SRC-xxx), typ, úroveň spolehlivosti
  open-questions.md          backlog neověřených bodů a pracovní metodika
  season-02/
    architecture.md          natáčecí prostor vs. seriálová geografie, místnosti
    seating.md               zasedací pořádek a orientace stolů
    materials.md             materiály, barevnost, světlo, elektronika
    props.md                 rekvizity a osobní předměty
    episode-changes.md       změny epizodu po epizodě (S2E01 až S2E22)
  season-evolution.md        proměny S1 až S9
  knowledge-schema.md        datový model, ID konvence, číslování epizod
  data/
    sources.jsonl
    episodes.jsonl           S1 a S2 kompletně, další řady jako backlog
    episode_versions.jsonl
    claims.jsonl             atomická tvrzení s vrstvou, jistotou a zdroji
    locations.jsonl
    people.jsonl
    webisodes.jsonl
references/
  README.md                  katalog obrazových a modelových referencí
```

## Dvě osy, které se nikdy nemíchají

**Vrstva (layer)** říká, o jaký druh pravdy jde:

| Vrstva | Význam | Příklad |
|---|---|---|
| `canon` | Co je vidět nebo řečeno v epizodě | Kancelář sídlí na 1725 Slough Avenue, Suite 200 |
| `production` | Fyzická realita natáčení | Set S2 až S9 stál v Chandler Valley Center Studios |
| `trivia` | Zákulisní zajímavost doložená účastníkem | Lístek v konvici napsal Krasinski osobně Fischer |
| `theory` | Fanouškovská teorie, nikdy ne fakt | (zatím nezaneseno) |
| `interpretation` | Výklad redakce Atlasu | Rozestavení Jim/Pam jako vizuální metafora |

**Jistota (confidence)**:

| Kód | Význam |
|---|---|
| A | Potvrzeno: přímá výpověď tvůrce nebo účastníka (podcast, rozhovor, komentář DVD), případně ověřeno přímo na snímku epizody s časovým kódem |
| B | Pravděpodobné: seriózní sekundární zdroj nebo shoda dvou nezávislých zdrojů |
| C | Neověřeno: jediný fanouškovský zdroj, nebo znalost kurátora bez citace. Nutno ověřit na epizodě |
| D | Hypotéza nebo odvození. Nesmí se prezentovat jako kánon |
| X | Zdroje si odporují. Rozpor je popsán, není rozhodnut |

Pravidlo z Bible, kapitola 07: v uživatelském rozhraní se jako fakt zobrazuje jen A a B. C a D jen s viditelným označením. X vůbec, dokud není rozhodnuto.

## Stav pokrytí (poctivě)

| Oblast | Stav | Poznámka |
|---|---|---|
| S2 natáčecí prostor | Solidní | Hlavní zdroje: AD, Variety, Office Ladies, LAist |
| S2 seriálová geografie | Částečné | Topologie ano, rozměry ne. Půdorys bez snímkové verifikace neexistuje |
| S2 zasedací pořádek | Částečné | Shluky doloženy, přesná orientace každého stolu čeká na snímky |
| S2 materiály a barevnost | Slabé | Žádný zdroj neuvádí barvu koberce, typ stropu ani modely techniky. Vše je k ověření na snímcích |
| S2 rekvizity | Střední | Klíčové ikonické rekvizity doloženy, osobní předměty na stolech čekají na inventuru snímků |
| S2 epizody | Kompletní metadata | 22 epizod: data, režie, scénář, produkční kódy |
| S1 až S9 evoluce | Kostra | Hlavní zlomy doloženy, detailní konfigurace ne |
| Schéma znalostního grafu | Hotové v0.1 | Pokrývá celý rozsah Addenda |
| Ostatní řady, postavy, hudba, gagy... | Nezačato | Schéma je připravené, data ne |

Rozsah Addenda (kompletní rozbory 201 epizod, hudba, statistiky, chyby kontinuity) nelze poctivě naplnit v jednom průchodu: každý fakt potřebuje zdroj a ideálně časový kód. Tento balík proto dodává architekturu, která to unese, a plně naplněný vzorek (S2). Další řady jsou pracovní balíky stejného typu (viz `open-questions.md`, sekce Plán).

## Klíčová zjištění pro 3D

1. **S2 je replika S1.** První řada se točila ve skutečné kanceláři v Culver City, od S2 v postaveném setu, který kopíroval originál. Michaelova kancelář je na setu větší než v S1. Pro 3D: S1 a S2 nejsou stejná geometrie, i když vypadají podobně.
2. **Kde přesně v budově Chandler Valley set stál, je rozpor (X).** Producent pro LAist mluví o soundstage s kanceláří i skladem, Variety popisuje stavbu ve druhopatrové kancelářské místnosti. Viz `season-02/architecture.md`.
3. **Exteriér S2+ je skutečná budova studia** (fasáda, vchod, parkoviště). Exteriér S1 je jiná budova. Pro modulární svět: dvě různé exteriérové konfigurace.
4. **Světlo je zářivkové a od S2 jasnější** než v S1. Tonální změna doložená komentářem k DVD.
5. **Annex je zákulisně „pokoj scenáristů“**: Kelly, Toby a Ryan seděli vzadu, protože jejich herci zároveň psali a museli odbíhat.
6. **Kancelář není zamrzlá.** Koberec se měnil několikrát, v S6 se staví nová kancelář na místě stolového shluku, v S9 se odhaluje dřevěná podlaha v annexu.

## Konvence souborů

- Jazyk dokumentace čeština, názvy entit a epizod anglicky (původní).
- Každé tvrzení v dokumentaci má odkaz `[SRC-xxx]` a jistotu `{A}` až `{X}`.
- Kódy epizod: `S02E14`. Kanonická konvence číslování je v `knowledge-schema.md`.
- Žádné texty scénářů, žádné dlouhé citace. Citace z rozhovorů jen krátké a jen tam, kde přesné znění nese význam.
- Typografie: v souborech nejsou dlouhé ani střední pomlčky (pravidlo redakce).
