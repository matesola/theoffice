# Proměny kanceláře S1 až S9

Cíl: identifikovat změny, které vyžadují samostatnou 3D konfiguraci (`layout:*`) nebo přepínatelný modul. Každý řádek je kandidát na `location_state` záznam s platností od epizody do epizody.

Typy změn:
- **ARCH** stavební zásah (nová místnost, zeď, podlaha)
- **SEAT** přesun stolů nebo lidí
- **DECOR** výzdoba, branding, sezónní vrstva
- **TECH** technika a vybavení
- **WORLD** nová lokace mimo kancelář

## Přehled podle řad

### S1 (2005, 6 epizod)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| ARCH | Skutečná kancelář v Culver City, 2. patro; Michaelova kancelář menší než od S2 | [SRC-002] [SRC-004] | A |
| WORLD | Jiný exteriér (Century Studio), sklad v Stage 2 | [SRC-004] | B |
| DECOR | Tmavší, chladnější světlo; bez vánoční výzdoby | [SRC-008] [SRC-003] | A |
| DECOR | Dundie na Michaelově stole a v úvodních titulcích | [SRC-011] | A (titulky) |

### S2 (2005 až 2006)
Viz `season-02/`. Klíčové: nový set jako replika, jasnější světlo, Devon odchází (S02E05), dočasný přesun Jima do annexu (S02E14), sklad jako kasino (S02E22).

### S3 (2006 až 2007)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| WORLD | Pobočka Stamford, set postaven ve skladovém stage | [SRC-047] | C |
| SEAT | „The Merger“: shluky stolů se mění ze dvou na tři; Ryan seděl na Jimově starém místě, Jim nově naproti Dwightovi; Andy mezi Kevinem a Angelou, později na Karenině místě; Tony vzadu u Tobyho | [SRC-012] | A |
| SEAT | Dva nové stoly: jeden ke shluku Jim/Dwight, druhý ke shluku Phyllis/Stanley (postupně Karen, Andy, Cathy, Nellie) | [SRC-018] | C |
| DECOR | Pamin akvarel budovy (koupí ho Michael v „Business School“) | [SRC-051] | B |

### S4 (2007 až 2008)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| SEAT | „Fun Run“: přidaný stůl u Jima odstraněn po Ryanově povýšení | [SRC-018] | C |
| DECOR | Jediná řada (vedle S1) bez vánoční výzdoby setu | [SRC-003] | A |
| WORLD | Ryanova kancelář v korporátu (New York) | znalost kurátora | C |

### S5 (2008 až 2009)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| WORLD | Michael Scott Paper Company: kancelář ve stejné fiktivní budově; nová úvodní sekvence od S05E23 | [SRC-002] [SRC-025] | A |
| WORLD | Prince Family Paper: set postaven v pronajatém prázdném strip mallu | [SRC-046] | B |
| SEAT | „Casual Friday“: stůl obnoven, sedá k němu Pam (přechod do prodeje) | [SRC-018] | C |
| SEAT | Nová recepční (Erin) | znalost kurátora | C |

### S6 (2009 až 2010)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| ARCH | „The Promotion“ (S06E03): nově postavená kancelář v hlavní části pro Jima | [SRC-023] | A |
| ARCH + SEAT | Kancelář stojí na místě shluku Creed/Devon; Creed se přesouvá na Ryanovo staré místo naproti Meredith; místnost později užívá Darryl | [SRC-018] | C |
| DECOR + TECH | „Sabre“ (S06E15): převzetí firmou Sabre, nové politiky, blokování webů | [SRC-024] | A (děj); vizuální branding: k ověření |
| ARCH | Ryanova „kancelář“ v bývalém přístěnku na košťata | [SRC-029] | C (epizoda vzniku k ověření) |

### S7 (2010 až 2011)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| ARCH | Po scéně se spuštěnými sprinklery (Michaelova žádost o ruku) se měnil celý koberec | [SRC-013] | A (fakt) / C (epizoda: „Garage Sale“) |
| SEAT | Michael odchází, vedení se mění (Deangelo, poté Andy) | znalost kurátora | C |

### S8 (2011 až 2012)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| ARCH | Po rozlitém Kevinově chilli se měnil čtverec koberce | [SRC-013] | A (fakt); epizoda chilli je S5 „Casual Friday“: k ověření, zda výměna proběhla tehdy |
| WORLD | Sabre store, Tallahassee | znalost kurátora | C |

### S9 (2012 až 2013)
| Typ | Změna | Zdroj | Jistota |
|---|---|---|---|
| SEAT | Clark a Pete přicházejí; Clark sedí ve shluku s Dwightem a Pam | [SRC-026] | A |
| ARCH | Kopírka přestěhována do annexu, odhalena dřevěná podlaha pod kobercem | [SRC-013] | A |
| WORLD | Athlead: set postaven ve skladovém setu, vědomý protiklad DM (vysoké stropy, okna, režné cihly) | [SRC-013] | A |
| DECOR | Ke konci jsou na stolech vidět manželství a rodiny postav | [SRC-003] | A |
| ARCH | Po finále set rozebrán, budova se vrací studiu | [SRC-003] [SRC-050] | A |

## Doporučená modulární struktura pro 3D

Na základě výše uvedeného (vrstva interpretation):

1. **Shell** (stěny, okna, podhled): `shell:s01` a `shell:s02` (S2 až S9). Od S6E03 aditivní modul `room:jim-office` (později Darryl).
2. **Floor layer**: koberec jako vyměnitelná textura s historií; v S9 maska dřevěné podlahy v annexu.
3. **Workstations**: každý stůl je entita s historií obsazení (`occupancy` od, do). Shluky se v S3 mění ze dvou na tři.
4. **Dressing**: osobní předměty jako instance s platností od, do.
5. **Seasonal / event layers**: Halloween, Vánoce (bez S1 a S4), narozeniny, kasino.
6. **World modules**: sklad, Stamford, MSPC, PFP, Athlead, New York, exteriér S1 a S2+.

## Otevřené body P1

- Přesná epizoda vzniku Ryanova přístěnku.
- Vizuální branding Sabre na setu (loga, tiskárny) a kdy zmizel.
- Kdy přesně přibyl a zmizel každý stůl (fandom uvádí jen epizody bez řad).
- Pozice MSPC v rámci budovy (Variety ji zmiňuje jen jako nájemce parku).
