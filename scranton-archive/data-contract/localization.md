# Lokalizační kontrakt CS/EN · v0.3

Stav: návrh schválený k používání, data ve stavu `draft`.

## Principy

1. **Zdrojovým jazykem je čeština.** Textová pole v `data/source/*.jsonl` (`summary`, `text`, `editorial`, `title` kolekcí, `reason`, `note`) jsou česká a jsou pravdou archivu. Fakta se mění jen tam.
2. **Překlady žijí v overlayi**, nikdy v základním záznamu: `data/i18n/<jazyk>/<soubor>.jsonl`. Název souboru zrcadlí zdrojový soubor (`characters.jsonl` → `data/i18n/en/characters.jsonl`).
3. **Žádná nová ID, žádná změna existujících.** Překlad se váže dvojicí `ref` + `field`. Starší konzumenti, kteří overlay neznají, fungují beze změny (zpětná kompatibilita).
4. **Vlastní jména, názvy epizod a citace se nepřekládají.** Názvy epizod jsou v datech anglicky (oficiální názvy NBC) a v obou jazycích zůstávají. Citace z epizod se v archivu neukládají vůbec.
5. **Fakta v překladu nevznikají.** Překlad nesmí přidat ani ubrat tvrzení; jistota a zdroje platí ze základního záznamu.

## Záznam překladu

Schéma: `data-contract/schemas/translation.schema.json`.

| Pole | Povinné | Význam |
|---|---|---|
| `ref` | ano | ID přeloženého záznamu (libovolný prefix) |
| `field` | ano | název textového pole; pro položky polí `items[3].text` |
| `lang` | ano | cílový jazyk (`en`, `cs`) |
| `text` | ano | přeložený text |
| `status` | ano | `draft` (koncept), `reviewed` (zkontrolováno redakcí), `approved` (schváleno k publikaci) |
| `source_lang` | ano | jazyk zdroje, dnes vždy `cs` |
| `source_hash` | ano | prvních 12 hex znaků SHA-1 zdrojového textu v UTF-8 v okamžiku překladu |
| `translator`, `note`, `updated` | ne | evidence |

## Zastarání překladu

Validátor přepočítá hash aktuálního českého textu. Nesouhlasí-li se `source_hash`, hlásí varování „překlad je zastaralý“. Frontend má v takovém případě zobrazit český originál nebo překlad označit; rozhodnutí je mimo archiv.

## Výběr jazyka (pravidlo pro konzumenty)

1. Požadovaný jazyk se statusem `approved`.
2. Jinak `reviewed`, pokud to klient výslovně povolí (náhled).
3. Jinak český originál. `draft` se veřejně nezobrazuje.

## Validace

`validate.py` kontroluje: schéma, existenci `ref`, existenci a textovost pole, jedinečnost trojice `lang`+`ref`+`field`, aktuálnost hashe (varování) a typografii (žádné dlouhé ani střední pomlčky).

## Stav v0.3

12 konceptů EN: názvy a úvodníky čtyř kolekcí a profily Michaela, Dwighta, Jima a Pam. Slouží jako vzor; plošný překlad je úkol pro samostatný balík až po redakčním zmrazení CS textů (každá změna CS textu by jinak vyráběla zastaralé překlady).
