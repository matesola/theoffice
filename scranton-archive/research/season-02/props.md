# S2 · Rekvizity a osobní předměty

Každá rekvizita má stabilní ID `obj:*`. Výskyt v epizodě je samostatný záznam (`appearance`), aby šlo sledovat, kdy předmět vzniká, mění majitele, mizí a vrací se jako callback.

## 1. Ikonické rekvizity S2

| ID | Předmět | Vrstva | Fakt | Výskyty | Zdroj | Jistota |
|---|---|---|---|---|---|---|
| `obj:dundie` | Dundie (soška) | canon + production | Dundie stojí na Michaelově stole už od S1 a je v úvodních titulcích; S02E01 je první epizoda o předávání | S1 (stůl, titulky), S02E01, dále S7 („Michael's Last Dundies“) | [SRC-011] | A (pro titulky); na stole v epizodách S1: X, samy hostitelky si nebyly jisté |
| `obj:teapot-jim-pam` | Konvice, dárek Jima pro Pam | canon | Secret Santa v S02E10; Pam o ni přijde v Yankee Swap a dostane ji zpět; konvice obsahuje drobnosti a lístek, který Jim vytáhne | S02E10, S09 „A.A.R.M.“ (lístek) | [SRC-037] [SRC-038] | B |
| `obj:teapot-jim-pam.contents` | Obsah konvice | canon | kazeta, Jimova fotografie z ročenky, časovač z Bogglu, sáčky pálivé omáčky (Pam si je spletla s kečupem), minigolfová tužka, lístek | S02E10 | [SRC-037] + agregátory | C (úplnost seznamu k ověření na snímku) |
| `obj:teapot-note` | Lístek v konvici | trivia | Krasinski napsal Fischer osobní vzkaz o jejich společné práci; obsah zná jen Fischer a Krasinski | natočeno S9 | [SRC-039] | A |
| `obj:michael-neon-sign` | Neonový nápis v Michaelově kanceláři | production | Darován scrantonským pivovarem | S2 (předpoklad), dále | [SRC-003] | A (původ); značka a přesná poloha: neověřeno |
| `obj:herrs-chips` | Herr's chipsy v automatu | production | Pensylvánská značka v automatu | S2+ | [SRC-003] | A |
| `obj:froggy-101-stickers` | Samolepky rádia Froggy 101 | production | Dar scrantonského rádia | S2+ | [SRC-003] | A (umístění na setu: neověřeno) |
| `obj:local-notepads` | Bloky místních firem | production | „Prop drops“ ve Scrantonu | S2+ | [SRC-003] [SRC-044] | A |
| `obj:michael-carpet` | Koberec Michaelovy kanceláře | canon + production | Znečištěn v S02E14, Roy a Darryl ho v ději mění; i ve skutečnosti se po epizodě měnil | S02E14 | [SRC-019] [SRC-020] [SRC-013] | A |
| `obj:toby-desk-photo` | Fotografie dítěte na Tobyho stole | production | Set dresser Sean Farrell dal na Tobyho stůl fotku své dcery, která hrála Tobyho dceru | S02E18 (pravděpodobně) | [SRC-017] | A (fakt) / B (epizoda) |
| `obj:crew-names-props` | Jména štábu na rekvizitách | production | Do rekvizit (lístky, dokumenty) se psala jména skutečných členů štábu | celý seriál | [SRC-016] | A (obecně), konkrétní kusy k inventuře |

## 2. Rekvizity vázané na epizody S2 (z děje)

Tyto položky jsou známé z děje epizod. Jsou vedené jako **C**, dokud nebudou ověřené na snímku s časovým kódem (znalost kurátora, ne citovaný zdroj).

| ID | Předmět | Epizoda | Poznámka | Jistota |
|---|---|---|---|---|
| `obj:toaster-oven` | Toustovač v kuchyňce (požár) | S02E04 The Fire | Ryan | C |
| `obj:yogurt-lid-medals` | Medaile z víček od jogurtu | S02E03 Office Olympics | | C |
| `obj:suggestion-box` | Schránka na návrhy | S02E08 Performance Review | | C |
| `obj:threat-level-midnight-script` | Michaelův scénář | S02E07 The Client | čtení v zasedačce | C |
| `obj:video-ipod` | Video iPod | S02E10 Christmas Party | Michaelův drahý dárek | B ([SRC-037]) |
| `obj:oven-mitt` | Podomácku vyrobená chňapka od Phyllis | S02E10 Christmas Party | spouštěč Yankee Swap | B (OfficeTally, viz SRC-037 kontext) |
| `obj:foreman-grill` | Gril George Foreman | S02E12 The Injury | | C |
| `obj:complaint-box` | Tobyho krabice se stížnostmi | S02E21 Conflict Resolution | | C |
| `obj:casino-tables` | Herní stoly ve skladu | S02E22 Casino Night | | C |

## 3. Osobní předměty na stolech: šablona inventury

Ken Kwapis žádal herce, aby si stoly přizpůsobili (zprostředkováno přes Office Ladies Ep. 1) [SRC-048 jen jako agregátor] {C}. Úplná inventura vyžaduje snímky. Šablona:

| Pracoviště | Předmět | Popis | Epizoda / verze / čas | Trvalý / dočasný | Jistota |
|---|---|---|---|---|---|
| reception (Pam) | | | | | |
| pod:sales-a (Jim) | | | | | |
| pod:sales-a (Dwight) | | | | | |
| michael-office | | | | | |
| pod:sales-b (Phyllis) | | | | | |
| pod:sales-b (Stanley) | | | | | |
| pod:accounting (Angela) | | | | | |
| pod:accounting (Oscar) | | | | | |
| pod:accounting (Kevin) | | | | | |
| creed | | | | | |
| meredith | | | | | |
| annex (Kelly) | | | | | |
| annex (Toby) | | | | | |
| annex (Ryan) | | | | | |

## 4. Pozor na kontaminaci pozdějšími řadami

Fanouškovské seznamy (LEGO Ideas návrhy, merch) míchají předměty ze všech řad: Dwightův bobblehead, Kevinova chilli, Andyho hrnek, Erinina rostlina. Do konfigurace `layout:s02` smí jít jen předmět ověřený na snímku z S2. Zvlášť ostražitě:

- `World's Best Boss` hrnek: ikonický, ale výskyt v konkrétních epizodách S2 neověřen.
- Dwightův bobblehead: neověřeno, od kdy je na stole.
- Kevinova sklenice s bonbony / M&M's: neověřeno pro S2.
- Pamina mísa s bonbony na recepci: neověřeno pro S2.
