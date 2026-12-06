# Audit chronologie postav a firmy (WO005 P0). Data pro author_v04.py.
# Udalost: episode = epizoda, ve ktere je udalost ukazana nebo odhalena (zpetne kompatibilni s v0.3).
# Nove: occurred_after / occurred_before (udalost nastala mimo obraz mezi temito epizodami), revealed_in.

# Opravy existujicich udalosti v0.3: id -> zmeny
EVT_FIX = {
 "evt:pam-calls-off-wedding": {"episode": "ep:s03e01", "revealed_in": "ep:s03e01", "occurred_after": "ep:s02e22", "occurred_before": "ep:s03e01",
    "title": "Pam zruší svatbu s Royem (mimo obraz mezi S2 a S3, odhaleno v premiéře S3)", "add_src": ["src:121", "src:135"]},
 "evt:jim-stamford-revealed": {"occurred_after": "ep:s02e22", "occurred_before": "ep:s03e01", "revealed_in": "ep:s03e01",
    "title": "Jim přeložen do Stamfordu (mimo obraz, odhaleno v premiéře S3)", "add_src": ["src:121"]},
 "evt:jim-pam-dating": {"episode": "ep:s04e01", "revealed_in": "ep:s04e01", "occurred_after": "ep:s03e25", "occurred_before": "ep:s04e01",
    "title": "Jim a Pam spolu chodí (začátek po pozvání v The Job, odhaleno ve Fun Run)", "confidence": "B", "add_src": ["src:122", "src:137"],
    "note": "Opraveno ve v0.4: v0.3 vedlo jako epizodu The Job; pozvání na večeři je The Job, vztah prozradí Pam ve Fun Run."},
 "evt:jim-pam-wedding": {"episode": "ep:s06e05", "title": "Svatba Jima a Pam: tajný sňatek na lodi Maid of the Mist a obřad (Niagara, 2. část)", "add_src": ["src:124"],
    "note": "Opraveno ve v0.4: v0.3 uvádělo 1. část; sňatek na lodi je podle tabulky řady v 2. části."},
 "evt:cece-born": {"episode": "ep:s06e18", "add_src": ["src:124"], "note": "Opraveno ve v0.4: porod začíná v 1. části, Cecelia se narodí ve 2. části."},
 "evt:michael-leaves": {"title": "Michael odchází s Holly do Colorada", "add_src": ["src:125"],
    "note": "Opraveno ve v0.4: zasnoubení proběhlo už v Garage Sale (evt:michael-holly-engaged)."},
 "evt:dwight-acting-manager": {"add_src": ["src:125"]},
 "evt:phillip-paternity": {"episode": "ep:s09e22", "revealed_in": "ep:s09e22", "occurred_after": "ep:s08e13", "confidence": "B",
    "title": "Angela přizná Dwightovi, že Phillip je jeho syn (lhala, aby otestovala jeho city)", "add_src": ["src:128"],
    "note": "Opraveno ve v0.4: v0.3 kladlo odhalení do New Guys (C). Narození Jury Duty, test DNA Free Family Portrait Studio, přiznání A.A.R.M."},
 "evt:jim-athlead": {"add_src": ["src:133", "src:143"], "title": "Jim vstoupí jako zakládající člen do sportovní marketingové firmy (Athlead)",
    "note": "Stránka New Guys název firmy neuvádí; Athlead jmenují Suit Warehouse, Promos a A.A.R.M., Finale píše Athleap (cnf:athlead-name)."},
 "evt:jim-co-manager": {"add_src": ["src:124"]},
 "evt:jim-pam-austin": {"add_src": ["src:129"], "title": "Jim a Pam prodávají dům a odcházejí do Austinu; Dwight je vyhodí, aby dostali odstupné"},
 "evt:dwight-angela-wedding": {"add_src": ["src:129"]},
 "evt:stanley-retires": {"add_src": ["src:129"], "note": "Ve finále je Stanley v důchodu na Floridě; kdy přesně odešel, nedoloženo.",
    "title": "Stanley je v důchodu na Floridě"},
 "evt:dwight-proposes": {"add_src": ["src:128"]},
 "evt:kelly-ryan-leave": {"add_src": ["src:133"], "title": "Kelly s Ravim odchází do Ohia, Ryan ji následuje"},
}

# Nove udalosti: (id, epizoda, titul, ucastnici, subjects, jistota, zdroje, poznamka, extra)
EVT_NEW = [
 # Michael a Holly
 ("evt:holly-arrives", "ep:s04e18", "Holly nastupuje jako nová personalistka", ["chr:holly-flax", "chr:dwight-schrute"], [], "B", ["src:122"], None, {}),
 ("evt:michael-holly-dating", "ep:s05e04", "Michael a Holly se rozhodnou spolu chodit", ["chr:michael-scott", "chr:holly-flax"], [], "B", ["src:123"], None, {}),
 ("evt:holly-transferred", "ep:s05e06", "Holly přeložena do Nashuy, rozchod", ["chr:michael-scott", "chr:holly-flax"], [], "B", ["src:123"], None, {}),
 ("evt:michael-holly-picnic", "ep:s05e28", "Michael a Holly se setkají na pikniku, city si Michael nechá pro sebe", ["chr:michael-scott", "chr:holly-flax"], [], "B", ["src:123"], None, {}),
 ("evt:holly-returns", "ep:s07e11", "Holly se vrací do Scrantonu jako zástup za Tobyho", ["chr:holly-flax", "chr:michael-scott"], [], "B", ["src:125"], None, {}),
 ("evt:michael-holly-reunite", "ep:s07e16", "Michael a Holly opět spolu (veřejné projevy lásky v PDA)", ["chr:michael-scott", "chr:holly-flax"], [], "B", ["src:125", "src:104"], "Seznam postav: Holly končí s A. J. v Ultimatum a pak chodí s Michaelem; The Search ukazuje její city.", {"occurred_after": "ep:s07e13"}),
 ("evt:michael-holly-engaged", "ep:s07e19", "Michael požádá Holly o ruku, zasnoubení a plán odejít do Colorada", ["chr:michael-scott", "chr:holly-flax"], [], "B", ["src:125"],
  "Stránka o Michaelovi (src:100) klade zasnoubení do Goodbye, Michael; tabulka řady jednoznačně do Garage Sale (cnf:michael-holly-engagement).", {}),
 # Dwight
 ("evt:dwight-coup", "ep:s03e03", "Michael naoko jmenuje Dwighta regionálním manažerem, pak ho konfrontuje", ["chr:dwight-schrute", "chr:michael-scott", "chr:angela-martin"], [], "B", ["src:121"], None, {}),
 ("evt:dwight-resigns", "ep:s03e13", "Dwight dá výpověď, aby nemusel prozradit vztah s Angelou", ["chr:dwight-schrute"], [], "B", ["src:121"], None, {}),
 ("evt:dwight-returns", "ep:s03e14", "Michael přivede Dwighta zpět ze Staples", ["chr:dwight-schrute", "chr:michael-scott"], [], "B", ["src:121"], None, {}),
 ("evt:dwight-named-successor", "ep:s03e24", "Michael jmenuje Dwighta nástupcem, Dwight dělá z Andyho číslo dvě", ["chr:dwight-schrute", "chr:andy-bernard"], [], "B", ["src:137"],
  "Jmenování nenabylo účinnosti, protože Michael místo v New Yorku nedostal.", {}),
 ("evt:dwight-asks-rm", "ep:s08e11", "Dwight žádá Roberta o místo regionálního manažera a je odmítnut", ["chr:dwight-schrute", "chr:robert-california"], [], "B", ["src:126"], None, {}),
 ("evt:dwight-rm", "ep:s09e21", "Dwight získá černý pás a je povýšen na regionálního manažera; Jim se stává jeho asistentem", ["chr:dwight-schrute", "chr:jim-halpert"], [], "B", ["src:127"], None, {}),
 # Phillip
 ("evt:phillip-born", "ep:s08e13", "Angela porodí syna, o kterém si Dwight myslí, že je jeho", ["chr:angela-martin", "chr:dwight-schrute", "chr:phillip-schrute"], [], "B", ["src:126"], None, {}),
 ("evt:dwight-dna-scheme", "ep:s08e24", "Dwight provozuje portrétní ateliér, aby získal DNA Angelina dítěte", ["chr:dwight-schrute", "chr:angela-martin"], [], "B", ["src:126"], None, {}),
 # Jim
 ("evt:jim-offered-number-two", "ep:s03e07", "Jan nabídne Jimovi místo čísla dvě ve Scrantonu", ["chr:jim-halpert", "chr:jan-levinson", "chr:karen-filippelli"], [], "B", ["src:136", "src:139"], None, {}),
 ("evt:jim-back-to-sales", "ep:s06e16", "Jim se vzdá spolumanažerské funkce a vrací se k prodeji", ["chr:jim-halpert"], [], "B", ["src:124"], None, {}),
 ("evt:jim-part-time", "ep:s09e13", "David Wallace žádá Dwighta, aby našel Jimovi náhradu na částečný úvazek", ["chr:jim-halpert", "chr:dwight-schrute", "chr:david-wallace"], [], "B", ["src:127"], None, {}),
 ("evt:darryl-athlead", "ep:s09e11", "Darryl dostane práci v Jimově firmě ve Philadelphii", ["chr:darryl-philbin", "chr:jim-halpert"], [], "B", ["src:127", "src:141"], None, {}),
 ("evt:jim-picks-scranton", "ep:s09e21", "Jim volí Scranton místo Philadelphie", ["chr:jim-halpert", "chr:pam-beesly"], [], "B", ["src:127"], None, {}),
 # Jim a Pam
 ("evt:jim-pam-reason", "ep:s03e23", "Pam řekne Jimovi, že kvůli němu zrušila svatbu", ["chr:pam-beesly", "chr:jim-halpert"], [], "B", ["src:121"], None, {}),
 ("evt:jim-asks-pam-out", "ep:s03e25", "Jim se vrátí z pohovoru a pozve Pam na večeři", ["chr:jim-halpert", "chr:pam-beesly"], [], "B", ["src:137", "src:121"], "Dvoudílná epizoda The Job; zařazeno ke 2. části podle závěru.", {}),
 ("evt:pam-pregnant", "ep:s05e28", "Pam se po rentgenu kotníku dozví, že je těhotná", ["chr:pam-beesly", "chr:jim-halpert"], [], "B", ["src:123"], None, {}),
 ("evt:pam-pregnancy-revealed", "ep:s06e04", "Jimův svatební proslov prozradí Panino těhotenství", ["chr:pam-beesly", "chr:jim-halpert"], [], "B", ["src:124"], None, {"occurred_after": "ep:s05e28"}),
 ("evt:phillip-halpert-born", "ep:s08e13", "Jim a Pam doma s novorozencem (syn Phillip)", ["chr:jim-halpert", "chr:pam-beesly", "chr:phillip-halpert"], [], "C", ["src:126", "src:103"],
  "Narození mimo obraz; Pam je na mateřské od Pam's Replacement, novorozenec zmíněn v Jury Duty. Přesná epizoda narození nedoložena.", {"occurred_before": "ep:s08e13"}),
 ("evt:jim-pam-fight-job", "ep:s09e05", "Jim a Pam se hádají kvůli jeho práci", ["chr:jim-halpert", "chr:pam-beesly"], [], "B", ["src:127"], None, {}),
 ("evt:jim-pam-recital", "ep:s09e12", "Jim zmešká Ceceino vystoupení, hádka; zvukař Brian utěšuje Pam", ["chr:jim-halpert", "chr:pam-beesly", "chr:brian-boom"], [], "B", ["src:127"], None, {}),
 ("evt:jim-pam-counseling", "ep:s09e19", "Jim a Pam řeší poradnu pro páry", ["chr:jim-halpert", "chr:pam-beesly"], [], "B", ["src:127"], None, {}),
 ("evt:jim-pam-dvd", "ep:s09e22", "Jim dá Pam DVD jejich společných chvil zakončené kartou z Christmas Party", ["chr:jim-halpert", "chr:pam-beesly"], ["ep:s02e10"], "B", ["src:128"], None, {}),
 # Andy
 ("evt:andy-anger-management", "ep:s03e14", "Andy prorazí zeď a odchází na kurz zvládání hněvu", ["chr:andy-bernard"], [], "B", ["src:131", "src:121"], "Vrací se v The Negotiation.", {}),
 ("evt:andy-engaged-angela", "ep:s04e18", "Andy požádá Angelu o ruku", ["chr:andy-bernard", "chr:angela-martin"], [], "B", ["src:122", "src:131"], None, {}),
 ("evt:andy-angela-duel", "ep:s05e12", "Andy a Dwight po souboji opustí Angelu", ["chr:andy-bernard", "chr:dwight-schrute", "chr:angela-martin"], [], "B", ["src:123"], None, {}),
 ("evt:andy-rm", "ep:s08e01", "Robert California jmenuje Andyho regionálním manažerem", ["chr:andy-bernard", "chr:robert-california"], [], "B", ["src:126", "src:131"], None, {}),
 ("evt:nellie-takes-seat", "ep:s08e19", "Nellie se usadí na místě regionální manažerky, zatímco Andy jede na Floridu za Erin", ["chr:nellie-bertram", "chr:andy-bernard", "chr:erin-hannon"], [], "B", ["src:126", "src:131"], None, {}),
 ("evt:andy-fired", "ep:s08e21", "Andy prorazí zeď a je vyhozen", ["chr:andy-bernard"], [], "B", ["src:126"], None, {}),
 ("evt:andy-rehired", "ep:s08e24", "David Wallace koupí firmu a znovu najme Andyho", ["chr:andy-bernard", "chr:david-wallace"], [], "B", ["src:126", "src:131"], None, {}),
 ("evt:andy-boat", "ep:s09e06", "Andy odplouvá s bratrem Walterem na Bahamy", ["chr:andy-bernard"], [], "B", ["src:131"], "Vrací se v Couples Discount.", {}),
 ("evt:andy-leaves", "ep:s09e21", "Andy odchází ze Dunder Mifflin za herectvím", ["chr:andy-bernard"], [], "B", ["src:127"], "Stránka o Andym píše o vyhazovu (cnf:andy-exit).", {}),
 # Ryan a Jan
 ("evt:jan-fired", "ep:s03e24", "Jan propuštěna z centrály", ["chr:jan-levinson"], [], "B", ["src:121", "src:137"], None, {}),
 ("evt:ryan-vp", "ep:s03e24", "Ryan získá místo v centrále (viceprezident pro severovýchod)", ["chr:ryan-howard"], [], "B", ["src:137", "src:132"], None, {}),
 ("evt:ryan-removed", "ep:s04e19", "Ryan odvolán z New Yorku kvůli podvodu s webem", ["chr:ryan-howard"], [], "B", ["src:122", "src:132"], None, {}),
 # Firma
 ("evt:stamford-closed", "ep:s03e07", "Stamford se zavírá a Scranton přebírá část zaměstnanců", [], ["org:dunder-mifflin", "loc:dm-stamford"], "B", ["src:136", "src:121"], None, {}),
 ("evt:ed-truck-dies", "ep:s03e04", "Umírá bývalý šéf Ed Truck", ["chr:ed-truck"], [], "B", ["src:121"], None, {}),
 ("evt:dm-infinity", "ep:s04e03", "Ryan představuje technologický plán Dunder Mifflin Infinity", ["chr:ryan-howard"], ["org:dunder-mifflin"], "B", ["src:122", "src:130"], None, {}),
 ("evt:charles-miner", "ep:s05e20", "Nový regionální viceprezident Charles Miner", ["chr:charles-miner", "chr:michael-scott"], ["org:dunder-mifflin"], "B", ["src:123"], None, {}),
 ("evt:dm-insolvency", "ep:s06e10", "Zvěsti o insolvenci Dunder Mifflin", [], ["org:dunder-mifflin"], "B", ["src:124"], None, {}),
 ("evt:dm-shareholders", "ep:s06e11", "Valná hromada v New Yorku, cena akcií klesá", ["chr:michael-scott"], ["org:dunder-mifflin"], "B", ["src:124"], None, {}),
 ("evt:dm-buyer", "ep:s06e13", "David Wallace oznámí kupce pro Dunder Mifflin", ["chr:david-wallace"], ["org:dunder-mifflin"], "B", ["src:124"], None, {}),
 ("evt:sabre-takeover", "ep:s06e15", "Dunder Mifflin patří Sabre, ředitelkou je Jo Bennett; David Wallace je bez práce", ["chr:jo-bennett", "chr:david-wallace"], ["org:dunder-mifflin", "org:sabre"], "B", ["src:124", "src:130"], None, {}),
 ("evt:sabre-printers", "ep:s06e26", "Zprávy o hořících tiskárnách Sabre", ["chr:jo-bennett"], ["org:sabre"], "B", ["src:124"], None, {}),
 ("evt:robert-ceo", "ep:s08e01", "Robert California se stává šéfem firmy", ["chr:robert-california"], ["org:dunder-mifflin", "org:sabre"], "B", ["src:126"], None, {}),
 ("evt:sabre-store", "ep:s08e17", "Otevření prodejny Sabre na Floridě", ["chr:dwight-schrute", "chr:jim-halpert", "chr:nellie-bertram"], ["org:sabre"], "B", ["src:126"], None, {}),
 ("evt:binghamton-closed", "ep:s08e23", "Robert zavře pobočku v Binghamtonu", ["chr:robert-california"], ["org:dunder-mifflin"], "B", ["src:126", "src:130"], None, {}),
 ("evt:wallace-buys-dm", "ep:s08e24", "David Wallace koupí Dunder Mifflin zpět, Robert California odchází", ["chr:david-wallace", "chr:robert-california"], ["org:dunder-mifflin", "org:sabre"], "B", ["src:126", "src:130"], None, {}),
 ("evt:documentary-airs", "ep:s09e22", "Kancelář sleduje odvysílaný dokument v Poor Richard's", ["chr:andy-bernard"], [], "B", ["src:128"], None, {}),
 ("evt:finale-reunion", "ep:s09e24", "Rok po odvysílání dokumentu se štáb vrací kvůli bonusům na DVD", [], [], "B", ["src:129"], None, {}),
 ("evt:creed-arrested", "ep:s09e24", "Creed, nalezený ukrytý v kanceláři, je zatčen", ["chr:creed-bratton"], [], "B", ["src:129", "src:104"], None, {}),
 ("evt:brian-revealed", "ep:s09e12", "Zvukař Brian z dokumentárního štábu vstoupí do děje", ["chr:brian-boom", "chr:pam-beesly"], [], "B", ["src:127"], None, {}),
 ("evt:promos", "ep:s09e18", "Upoutávky na dokument odhalí, kolik se natáčelo skrytě", [], [], "B", ["src:127", "src:142"], None, {}),
 # S3 prichody a odchody
 ("evt:stamford-arrivals", "ep:s03e08", "Ze Stamfordu přichází šest lidí včetně Jima, Karen a Andyho", ["chr:jim-halpert", "chr:karen-filippelli", "chr:andy-bernard", "chr:tony-gardner", "chr:hannah", "chr:martin-nash"], ["loc:dm-stamford"], "B", ["src:121", "src:134", "src:138"],
  "Jména Tony, Hannah a Martin z přepisu a tabulky; šestý zaměstnanec nejmenován.", {}),
 ("evt:tony-fired", "ep:s03e08", "Michael vyhodí Tonyho, který chtěl dát výpověď", ["chr:tony-gardner", "chr:michael-scott"], [], "B", ["src:134"], None, {}),
 ("evt:martin-quits", "ep:s03e09", "Martin odchází po Michaelově vězeňské přednášce", ["chr:martin-nash", "chr:michael-scott"], [], "B", ["src:121"], None, {}),
 ("evt:oscar-paid-leave", "ep:s03e01", "Oscar dostává placenou dovolenou", ["chr:oscar-martinez", "chr:jan-levinson"], [], "B", ["src:121", "src:104"], "Vrací se v The Return.", {}),
 ("evt:oscar-returns", "ep:s03e14", "Oscar se vrací", ["chr:oscar-martinez"], [], "B", ["src:121"], None, {}),
 ("evt:josh-leaves", "ep:s03e07", "Josh Porter odchází ke Staples", ["chr:josh-porter"], [], "B", ["src:136"], None, {}),
 ("evt:toby-costa-rica", "ep:s04e15", "Toby oznámí odchod do Kostariky", ["chr:toby-flenderson"], [], "B", ["src:122"], None, {}),
 ("evt:toby-returns", "ep:s05e09", "Toby se vrací z Kostariky", ["chr:toby-flenderson"], [], "B", ["src:123"], None, {}),
 ("evt:erin-arrives", "ep:s05e23", "Nová recepční Erin", ["chr:erin-hannon"], [], "B", ["src:123"], None, {}),
 ("evt:michael-carol-proposal", "ep:s03e06", "Michael požádá Carol o ruku a je odmítnut", ["chr:michael-scott", "chr:carol-stills"], [], "B", ["src:121"], None, {}),
 ("evt:michael-carol-end", "ep:s03e10", "Carol se s Michaelem rozejde", ["chr:michael-scott", "chr:carol-stills"], [], "B", ["src:121"], None, {}),
 ("evt:phyllis-wedding", "ep:s03e16", "Svatba Phyllis a Boba Vance", ["chr:phyllis-lapin", "chr:bob-vance"], [], "B", ["src:121"], None, {}),
 ("evt:oscar-lipton", "ep:s09e08", "Angela zjistí, že Robert Lipton má poměr s Oscarem", ["chr:angela-martin", "chr:oscar-martinez", "chr:robert-lipton"], [], "B", ["src:127"], None, {}),
]

# Zamestnani: opravy a nove zaznamy
EMP_FIX = {
 "emp:dwight-schrute.02": {"valid_to": "ep:s07e24", "confidence": "C", "add_src": ["src:125", "src:104"],
   "note": "Úřadující manažer v S7E24; podle seznamu postav ho po výstřelu ze zbraně krátce nahradí Creed. Epizoda konce funkce odvozena."},
 "emp:jim-halpert.03": {"confidence": "B", "add_src": ["src:136", "src:139"], "role": "obchodní zástupce a číslo dvě po sloučení",
   "note": "Místo čísla dvě nabízí Jan v Branch Closing (src:136)."},
 "emp:jim-halpert.04": {"valid_to": "ep:s06e16", "add_src": ["src:124"], "note": "Funkce končí v The Manager and the Salesman."},
 "emp:jim-halpert.05": {"add_src": ["src:133", "src:143", "src:141"], "note": "Zakládající člen od New Guys (src:143); název Athlead vs. Athleap viz cnf:athlead-name. Současně dál ve Scrantonu."},
 "emp:michael-scott.03": {"add_src": ["src:125"]},
 "emp:pam-beesly.04": {"add_src": ["src:125"]},
}
EMP_NEW = [
 ("emp:dwight-schrute.03", "chr:dwight-schrute", "dm", "loc:dm-scranton", "regionální manažer", "ep:s09e21", "ep:s09e25", "B", ["src:127", "src:129"], None),
 ("emp:jim-halpert.06", "chr:jim-halpert", "dm", "loc:dm-scranton", "obchodní zástupce", "ep:s06e16", "ep:s09e21", "B", ["src:124", "src:127"], "Od S9 souběžně s Athlead, v S9E13 na částečný úvazek."),
 ("emp:jim-halpert.07", "chr:jim-halpert", "dm", "loc:dm-scranton", "asistent regionálního manažera (pod Dwightem)", "ep:s09e21", "ep:s09e24", "B", ["src:127", "src:129"], "Ve finále odchází do Austinu."),
 ("emp:andy-bernard.01", "chr:andy-bernard", "dm", "loc:dm-stamford", "ředitel prodeje", "ep:s03e01", "ep:s03e08", "B", ["src:104", "src:131"], None),
 ("emp:andy-bernard.02", "chr:andy-bernard", "dm", "loc:dm-scranton", "obchodník", "ep:s03e08", "ep:s08e01", "B", ["src:131", "src:121"], None),
 ("emp:andy-bernard.03", "chr:andy-bernard", "dm", "loc:dm-scranton", "regionální manažer", "ep:s08e01", "ep:s08e21", "B", ["src:126", "src:131"], "Od Get the Girl sedí na jeho místě Nellie, vyhozen v Angry Andy."),
 ("emp:andy-bernard.04", "chr:andy-bernard", "dm", "loc:dm-scranton", "regionální manažer", "ep:s08e24", "ep:s09e21", "B", ["src:126", "src:127", "src:131"], "Nepřítomen od The Boat do Couples Discount."),
 ("emp:ryan-howard.01", "chr:ryan-howard", "dm", "loc:dm-scranton", "brigádník, později obchodník", "ep:s01e01", "ep:s03e24", "B", ["src:132"], None),
 ("emp:ryan-howard.02", "chr:ryan-howard", "dm", None, "viceprezident pro severovýchod", "ep:s03e24", "ep:s04e19", "B", ["src:132", "src:137", "src:122"], None),
 ("emp:darryl-philbin.01", "chr:darryl-philbin", "dm", "loc:dm-warehouse", "vedoucí skladu", "ep:s01e01", None, "C", ["src:104"], "Začátek odvozen z výskytu v S1 (vedlejší role); přesun do Jimovy bývalé kanceláře za Jo Bennett bez doložené epizody."),
 ("emp:darryl-philbin.02", "chr:darryl-philbin", "athlead", None, "zaměstnanec Athlead", "ep:s09e11", None, "B", ["src:127", "src:141"], "A.A.R.M.: týden předtím tiše odešel na plný úvazek."),
 ("emp:nellie-bertram.01", "chr:nellie-bertram", "dm", "loc:dm-scranton", "regionální manažerka (obsadí místo)", "ep:s08e19", "ep:s08e24", "C", ["src:126"], "Konec odvozen z návratu Andyho; v S9 působí dál ve Scrantonu."),
]

# Vztahy: opravy v0.3 (podle ID) a nove
REL_FIX = {
 "rel:chr.007": {"valid_from": "ep:s07e19", "add_src": ["src:125"], "reason": "Zasnoubení v Garage Sale, odchod do Colorada v Goodbye, Michael. Opraveno ve v0.4 (v0.3 uvádělo Goodbye, Michael)."},
 "rel:chr.002": {"valid_to": "ep:s06e05"},
 "rel:chr.003": {"valid_from": "ep:s06e05", "add_src": ["src:124"], "reason": "Sňatek na lodi Maid of the Mist, Niagara 2. část."},
 "rel:chr.016": {"valid_from": "ep:s06e18", "add_src": ["src:124"]},
 "rel:chr.017": {"valid_from": "ep:s06e18", "add_src": ["src:124"]},
 "rel:chr.020": {"valid_from": "ep:s08e13", "add_src": ["src:126", "src:128"], "reason": "Narozen v Jury Duty, otcovství přiznáno v A.A.R.M."},
 "rel:chr.021": {"valid_from": "ep:s08e13", "add_src": ["src:126"]},
 "rel:chr.004": {"add_src": ["src:121"], "reason": "Svatba zrušena mimo obraz mezi S2 a S3."},
}
CREL_NEW = [
 ("chr:michael-scott", "chr:holly-flax", "romance", "ep:s05e04", "ep:s05e06", "B", ["src:123"], "Chodí spolu od Baby Shower, rozchod po přeložení do Nashuy."),
 ("chr:michael-scott", "chr:holly-flax", "romance", "ep:s07e16", "ep:s07e19", "B", ["src:125", "src:104"], "Znovu spolu nejpozději od PDA, zasnoubení v Garage Sale."),
 ("chr:andy-bernard", "chr:angela-martin", "engagement", "ep:s04e18", "ep:s05e12", "B", ["src:122", "src:123", "src:131"], None),
 ("chr:andy-bernard", "chr:erin-hannon", "romance", "ep:s06e18", "ep:s06e22", "B", ["src:131"], "Pozvání v The Delivery, rozchod v Secretary's Day; znovu spolu od Get the Girl."),
 ("chr:andy-bernard", "chr:erin-hannon", "romance", "ep:s08e19", "ep:s09e15", "C", ["src:126", "src:127"], "Konec odvozen z Couples Discount, kde se Erin chystá rozejít kvůli Petovi."),
 ("chr:andy-bernard", "chr:jessica", "romance", "ep:s08e10", "ep:s08e20", "C", ["src:131", "src:126"], "Konec: tabulka řady Welcome Party, stránka o Andym Last Day in Florida."),
 ("chr:erin-hannon", "chr:pete-miller", "romance", "ep:s09e15", None, "C", ["src:127", "src:104"], None),
 ("chr:kelly-kapoor", "chr:ryan-howard", "romance", None, None, "B", ["src:104", "src:132"], "Opakovaně po celý seriál; ve finále spolu odejdou."),
 ("chr:kelly-kapoor", "chr:ravi", "engagement", "ep:s08e21", "ep:s09e01", "B", ["src:104", "src:133"], "Seznámí je Pam v Angry Andy; zasnoubení a odchod do Ohia v New Guys."),
 ("chr:angela-martin", "chr:robert-lipton", "marriage", None, None, "B", ["src:104", "src:126"], "Seznámí se ve WUPHF.com; v S8 je Lipton Angelin manžel."),
 ("chr:oscar-martinez", "chr:robert-lipton", "romance", None, "ep:s09e08", "B", ["src:127"], "Poměr odhalen v The Target."),
 ("chr:phyllis-lapin", "chr:bob-vance", "marriage", "ep:s03e16", None, "B", ["src:121"], None),
 ("chr:darryl-philbin", "chr:val-johnson", "romance", None, None, "B", ["src:104"], "Free Family Portrait Studio."),
 ("chr:oscar-martinez", "chr:matt", "romance", None, None, "C", ["src:104", "src:124"], "Oscarův zájem o Matta (Secret Santa, Happy Hour), vzájemnost nedoložena."),
]

NEW_CONFLICTS = [
 {"id": "cnf:michael-holly-engagement", "topic": "Ve které epizodě se Michael zasnoubí s Holly", "status": "resolved",
  "resolution": "Garage Sale (S7E19) podle tabulky řady, která zasnoubení výslovně uvádí; stránka o Michaelovi spojuje zasnoubení i odchod s Goodbye, Michael.",
  "variants": [{"source": "src:100", "claim": "Goodbye, Michael"}, {"source": "src:125", "claim": "Garage Sale"}]},
 {"id": "cnf:athlead-name", "topic": "Název Jimovy firmy", "status": "open",
  "variants": [{"source": "src:141", "claim": "Athlead (Suit Warehouse)"}, {"source": "src:128", "claim": "Athlead (A.A.R.M.)"}, {"source": "src:129", "claim": "Athleap (Finale)"}]},
 {"id": "cnf:andy-exit", "topic": "Jak Andy v S9 opouští Dunder Mifflin", "status": "open",
  "variants": [{"source": "src:127", "claim": "odchází za herectvím (Livin' the Dream)"}, {"source": "src:131", "claim": "je vyhozen (Livin' the Dream)"}]},
 {"id": "cnf:toby-exit", "topic": "Toby na konci S9", "status": "open",
  "variants": [{"source": "src:104", "claim": "vyhozen Dwightem"}, {"source": "src:129", "claim": "vyhozen nebyl, odešel psát do New Yorku"}]},
 {"id": "cnf:jessica-breakup", "topic": "Kdy se Andy rozejde s Jessicou", "status": "open",
  "variants": [{"source": "src:126", "claim": "Welcome Party (S8E20)"}, {"source": "src:131", "claim": "Last Day in Florida (S8E18)"}]},
]
CNF_RESOLVE = {
 "cnf:booze-cruise-shoot-date": "Vyřešeno ve v0.4 druhým čtením přepisu: leden u Grega Danielse je čas děje epizody, natáčení proběhlo v prosinci 2005 (Jenna Fischer, pod 00:38:24).",
}

# Vlastnictvi firmy jako tvrzeni
OWN_CLAIMS = [
 ("org:dunder-mifflin", "founded", "1949, Robert Dunder a Robert Mifflin, původně prodej stavebních konzol (podle Dunder Mifflin Infinity)", None, None, "B", ["src:130"]),
 ("org:dunder-mifflin", "owned_by", "veřejně obchodovaná na NYSE", "ep:s01e01", "ep:s06e14", "B", ["src:130", "src:124"]),
 ("org:dunder-mifflin", "owned_by", "org:sabre", "ep:s06e15", "ep:s08e23", "B", ["src:130", "src:124", "src:126"]),
 ("org:dunder-mifflin", "owned_by", "chr:david-wallace", "ep:s08e24", "ep:s09e25", "B", ["src:130", "src:126"]),
 ("org:dunder-mifflin", "headquarters", "New York", None, None, "B", ["src:130"]),
]

EMP_NEW += [
 ("emp:kevin-malone.01", "chr:kevin-malone", "dm", "loc:dm-scranton", "účetní", "ep:s01e01", "ep:s09e24", "C", ["src:104", "src:129"], "Začátek z výskytu v S1 (vedlejší role); ve finále vlastní bar."),
 ("emp:stanley-hudson.01", "chr:stanley-hudson", "dm", "loc:dm-scranton", "obchodní zástupce", "ep:s01e01", None, "C", ["src:104", "src:129"], "Ve finále v důchodu; epizoda odchodu nedoložena."),
 ("emp:meredith-palmer.01", "chr:meredith-palmer", "dm", "loc:dm-scranton", "účetní, později vztahy s dodavateli", "ep:s01e01", None, "C", ["src:104"], "Epizoda změny role nedoložena."),
 ("emp:creed-bratton.01", "chr:creed-bratton", "dm", "loc:dm-scranton", "kontrola kvality", "ep:s01e01", None, "C", ["src:104", "src:129"], "V S7 krátce úřadující manažer (epizoda nedoložena); ve finále zatčen."),
 ("emp:toby-flenderson.01", "chr:toby-flenderson", "dm", "loc:dm-scranton", "personalista", "ep:s01e01", "ep:s04e19", "B", ["src:104", "src:122"], "Odchod do Kostariky v Goodbye, Toby."),
 ("emp:toby-flenderson.02", "chr:toby-flenderson", "dm", "loc:dm-scranton", "personalista", "ep:s05e09", None, "B", ["src:123", "src:104"], "Konec viz cnf:toby-exit."),
 ("emp:erin-hannon.01", "chr:erin-hannon", "dm", "loc:dm-scranton", "recepční", "ep:s05e23", None, "B", ["src:123", "src:104"], "V S8 dočasně na Floridě."),
]
