# Obsah balicku v0.3 (WO004). Jen data, zadna logika. Texty cesky, bez dlouhych a strednich pomlcek.
WP = "https://en.wikipedia.org/wiki/"
OLD = "https://docs.google.com/document/d/{}/export?format=pdf"

def S(i, tier, typ, title, url, extraction=None, published=None, note=None):
    r = {"id": i, "tier": tier, "type": typ, "title": title, "url": url, "accessed": "2026-12-06"}
    if extraction: r["extraction"] = extraction
    if published: r["published"] = published
    if note: r["note"] = note
    return r

WPX = "Strojové shrnutí stránky (WebFetch), bez doslovných citací."
OLX = "Strojové čtení plného přepisu podcastu, ukládá se jen fakt a časový kód podcastu."
SOURCES = [
 S("src:084", "T2", "wiki", "Wikipedia: Christmas Party (The Office)", WP + "Christmas_Party_(The_Office)", WPX),
 S("src:085", "T1", "podcast", "Office Ladies Ep 36: Casino Night revisit s Kenem Kwapisem (přepis)", "https://www.earwolf.com/?p=69353", OLX),
 S("src:086", "T2", "wiki", "Wikipedia: Sexual Harassment (The Office)", WP + "Sexual_Harassment_(The_Office)", WPX),
 S("src:087", "T2", "wiki", "Wikipedia: Halloween (The Office)", WP + "Halloween_(The_Office)", WPX),
 S("src:088", "T2", "wiki", "Wikipedia: The Fight (The Office)", WP + "The_Fight_(The_Office)", WPX),
 S("src:089", "T2", "wiki", "Wikipedia: Performance Review", WP + "Performance_Review", WPX, note="Varianta URL se sufixem (The_Office) nevrací stránku."),
 S("src:090", "T2", "wiki", "Wikipedia: Booze Cruise", WP + "Booze_Cruise_(The_Office)", WPX),
 S("src:091", "T2", "wiki", "Wikipedia: The Injury", WP + "The_Injury", WPX, note="Varianta URL se sufixem (The_Office) nevrací stránku."),
 S("src:092", "T2", "wiki", "Wikipedia: The Secret (The Office)", WP + "The_Secret_(The_Office)", WPX),
 S("src:093", "T2", "wiki", "Wikipedia: Boys and Girls (The Office)", WP + "Boys_and_Girls_(The_Office)", WPX),
 S("src:094", "T2", "wiki", "Wikipedia: Valentine's Day (The Office)", WP + "Valentine%27s_Day_(The_Office)", WPX),
 S("src:095", "T2", "wiki", "Wikipedia: Dwight's Speech", WP + "Dwight%27s_Speech", WPX),
 S("src:096", "T2", "wiki", "Wikipedia: Take Your Daughter to Work Day (The Office)", WP + "Take_Your_Daughter_to_Work_Day_(The_Office)", WPX,
   note="URL bez sufixu vede na článek o skutečném svátku."),
 S("src:097", "T2", "wiki", "Wikipedia: Drug Testing (The Office)", WP + "Drug_Testing_(The_Office)", WPX),
 S("src:098", "T2", "wiki", "Wikipedia: Conflict Resolution (The Office)", WP + "Conflict_Resolution_(The_Office)", WPX),
 S("src:099", "T2", "wiki", "Wikipedia: Casino Night", WP + "Casino_Night", WPX),
 S("src:100", "T2", "wiki", "Wikipedia: Michael Scott (The Office)", WP + "Michael_Scott_(The_Office)", WPX),
 S("src:101", "T2", "wiki", "Wikipedia: Dwight Schrute", WP + "Dwight_Schrute", WPX),
 S("src:102", "T2", "wiki", "Wikipedia: Jim Halpert", WP + "Jim_Halpert", WPX),
 S("src:103", "T2", "wiki", "Wikipedia: Pam Beesly", WP + "Pam_Beesly", WPX),
 S("src:104", "T2", "wiki", "Wikipedia: List of The Office (American TV series) characters", WP + "List_of_The_Office_(American_TV_series)_characters", WPX,
   note="Přečtena první část stránky (znaky 0 až 100000)."),
 S("src:105", "T2", "wiki", "Wikipedia: List of The Office (American TV series) episodes", WP + "List_of_The_Office_(American_TV_series)_episodes", WPX,
   note="Číslování v rámci řady a celkové pořadí; dvoudílné epizody mají dvě čísla."),
 S("src:106", "T2", "wiki", "Wikipedia: The Office (American season 1)", WP + "The_Office_(American_season_1)", WPX),
 S("src:107", "T1", "podcast", "Office Ladies Ep 2: Diversity Day (přepis)", OLD.format("1Jf9nJgH_xoyBslIDL2Pl3G9etFvpS5bD"), OLX),
 S("src:108", "T1", "podcast", "Office Ladies Ep 3: Health Care s Rainnem Wilsonem (přepis)", OLD.format("1MSxeYhLtp3KqSiJwsELS8u3BjsHXsDQp"), OLX),
 S("src:109", "T1", "podcast", "Office Ladies Ep 4: The Alliance s Philem Sheou (přepis)", OLD.format("1kUscA2I1Na_JzT7UCfZ-1SUWd3y1zg34"), OLX),
 S("src:110", "T1", "podcast", "Office Ladies Ep 6: Hot Girl (přepis)", OLD.format("16DljcOkb0aJfDsbIHgbb0ql0WZ_BDXhZ"), OLX),
 S("src:111", "T1", "podcast", "Office Ladies Ep 229: Superfan Episode Hot Girl (přepis)", "https://officeladies.com/transcript-ep-229-superfan-episode-hot-girl", OLX),
 S("src:112", "T1", "podcast", "Office Ladies Ep 55: Revisited Season 1 (přepis Happy Scribe)", "https://podcasts.happyscribe.com/office-ladies/revisited-season-1", OLX,
   note="Přepis třetí strany (automatický); obsah je T1, přesnost přepisu nižší."),
 S("src:113", "T2", "article", "TIME: The Office 10th anniversary, top 10 pranks", "https://time.com/3755002/office-10th-anniversary-top-10-pranks", WPX),
 S("src:114", "T3", "wiki", "Dunderpedia: přehled žertů (stránka souboru DwightsGift.jpg)", "https://theoffice.fandom.com/wiki/File:DwightsGift.jpg", WPX),
 S("src:115", "T2", "article", "Cheatsheet: definitive ranking of every Michael Scott character", "https://www.cheatsheet.com/news/the-office-a-definitive-ranking-of-every-michael-scott-character.html", WPX),
 S("src:116", "T2", "article", "MovieWeb: The Office funniest episodes ranked", "https://movieweb.com/the-office-funniest-episodes-ranked/", WPX),
 S("src:117", "T2", "article", "CinemaBlend: 32 hilarious and disastrous pranks from The Office", "https://cinemablend.com/television/hilarious-and-disastrous-pranks-from-the-office", WPX),
 S("src:118", "T3", "article", "Ranker: Hilarious Jim pranks on The Office", "https://www.ranker.com/list/best-jim-pranks-on-the-office/davis-williams", WPX),
 S("src:119", "T2", "article", "Uproxx: The ten best pranks Jim Halpert pulled on Dwight Schrute", "https://uproxx.com/?p=672611", WPX),
 S("src:120", "T3", "article", "IMDb: Threat Level Midnight, postavy a citace", "https://m.imdb.com/title/tt1817007/characters/nm0136797", WPX),
]

OL = {1: "src:052", 2: "src:053", 3: "src:054", 4: "src:055", 5: "src:056", 6: "src:057", 7: "src:058", 8: "src:059", 9: "src:060", 10: "src:061",
      11: "src:062", 12: "src:063", 13: "src:064", 14: "src:065", 15: "src:066", 16: "src:067", 17: "src:068", 18: "src:017", 19: "src:069",
      20: "src:070", 21: "src:071", 22: "src:072"}

# Opravy evidence a doplnky ke stavajicim anotacim: ann_id -> (pridej zdroje [(src, loc)], nahrad zdroj {stary: novy}, novy text nebo None, jistota nebo None)
FIX = {
 "ann:s02e04.009": ([("src:055", "pod 00:39:08")], {}, None, "A"),
 "ann:s02e07.005": ([("src:058", "pod 00:09:07")], {}, None, None),
 "ann:s02e10.012": ([("src:061", None)], {"src:001": "src:084"},
   "Christmas in Hollis (Run DMC) zazní jen ve vystřižené scéně, kde ji Kevin zpívá; Office Ladies o té scéně mluví jako o Kevinově rapu. Ve vysílané verzi skladba není.", "B"),
 "ann:s02e22.003": ([("src:072", "pod 01:23:43")], {}, None, "B"),
 "ann:s02e22.004": ([("src:072", "pod 01:27:58")], {}, None, "B"),
 "ann:s02e22.012": ([("src:072", "pod 01:30:48")], {}, None, "B"),
}

# Nove anotace: (epizoda, kind, text, [(src, loc)], jistota, subjects)
NEW_ANN = [
 # S02E02
 ("s02e02", "production", "Červená Corvette nahradila Mustang, který chtěl B. J. Novak; Novak se s NBC přel o použití slova boner.", [("src:086", None)], "B", []),
 ("s02e02", "culture", "Reference: Friends, William Hung, řetězový e-mail o Michaelu Jacksonovi.", [("src:086", None)], "B", []),
 # S02E03
 ("s02e03", "culture", "Reference: Risky Business, Mr. Bill, olympiáda 1984; vymyšlené hry Dunderball a Hateball.", [("src:076", None)], "B", []),
 ("s02e03", "music", "Michael si brouká olympijskou fanfáru; při vyhlášení zazní americká hymna.", [("src:076", None)], "B", []),
 # S02E04
 ("s02e04", "production", "Exteriéry epizody se natáčely ve Van Nuys.", [("src:077", None)], "B", []),
 ("s02e04", "music", "Parodie na We Didn't Start the Fire.", [("src:077", None)], "B", []),
 ("s02e04", "culture", "Reference ve hře Desert Island a v rozhovorech: Yoda, pan Miyagi, Fozzie Bear, Tři mušketýři.", [("src:077", None)], "B", []),
 # S02E05
 ("s02e05", "costume", "Pamin kočičí kostým pochází z nevyužitých nápadů scenáristy Stupnitskyho.", [("src:087", None)], "B", []),
 ("s02e05", "continuity", "Devon se po této epizodě znovu objeví až ve finále seriálu.", [("src:087", None)], "B", ["chr:devon-white"]),
 # S02E06
 ("s02e06", "production", "Štáb epizodě pracovně říkal Karate nebo The Dojo.", [("src:088", None)], "B", []),
 ("s02e06", "music", "Michaelova parodie na Bang the Drum All Day.", [("src:088", None)], "B", []),
 ("s02e06", "culture", "Reference: Karate Kid (podmet sweep the leg).", [("src:088", None)], "B", []),
 # S02E07
 ("s02e07", "production", "NBC objednala plnou řadu 22 epizod během natáčení této epizody.", [("src:082", None)], "B", []),
 ("s02e07", "production", "Polibek Michaela a Jan se podle Novaka točil mnohokrát; tvrzení o použití prvního záběru tím není vyloučeno.", [("src:082", None)], "B", []),
 ("s02e07", "culture", "Reference: Oklahoma!, parodie na bondovky (Michaelův scénář).", [("src:082", None)], "B", ["gag:threat-level-midnight"]),
 # S02E08
 ("s02e08", "writing", "Epizoda byla původně plánována jako díl o hubnutí.", [("src:089", None)], "B", []),
 ("s02e08", "set", "Replika o tom, že dveře lze zamknout, s dodatkem Unless you're in the annex, potvrzuje zamykatelné dveře annexu.", [("src:059", None)], "A", ["loc:dm-scranton.annex"]),
 ("s02e08", "culture", "Reference: Lex Luthor ze Smallville, The Apprentice.", [("src:089", None)], "B", []),
 # S02E09
 ("s02e09", "music", "Na grilovačce zazní Here I Go Again (zpívá Phyllis), I Will Survive v coveru skupiny Cake (Kevinova kapela) a duet Islands in the Stream (Michael a Jim).", [("src:078", None)], "B", ["gag:scrantonicity"]),
 ("s02e09", "prop", "Na večírku bylo skutečné pivo a tehdy nevydaný Xbox 360.", [("src:078", None)], "B", []),
 ("s02e09", "costume", "Turban Omiho Vaidyi byl uvázán ze šály.", [("src:078", None)], "B", []),
 # S02E10
 ("s02e10", "production", "Studená úvodní scéna se točila čtyřikrát.", [("src:084", None)], "B", []),
 ("s02e10", "costume", "Kate Flannery měla při Meredithině svlékání krycí nálepky.", [("src:084", None)], "B", []),
 # S02E11
 ("s02e11", "casting", "Rob Riggle (kapitán Jack) je veterán námořní pěchoty USA.", [("src:062", "pod 00:05:18")], "B", ["per:rob-riggle", "chr:captain-jack"]),
 ("s02e11", "prop", "Falešné zvratky byly z minestrony.", [("src:062", "pod 00:40:45")], "B", []),
 ("s02e11", "production", "Skutečný kapitán lodi potíral Jenně olejem místa za ušima proti mořské nemoci.", [("src:062", "pod 00:41:36")], "B", []),
 ("s02e11", "production", "Kent Zbornak natáčel celkový záběr lodi z člunu.", [("src:062", "pod 01:01:35")], "B", ["per:kent-zbornak"]),
 ("s02e11", "production", "Jeden z komparzistů během natáčení skočil z lodi.", [("src:062", "pod 01:13:28")], "B", []),
 ("s02e11", "writing", "Greg Daniels chtěl touto epizodou udělat Michaela sympatičtějším.", [("src:062", "pod 01:15:33")], "B", ["per:greg-daniels"]),
 ("s02e11", "production", "Podle Wikipedie se točilo v noci od 18 do 6 hodin; Office Ladies mluví o začátku odpoledne a konci kolem páté ráno.", [("src:090", None), ("src:062", None)], "X", ["cnf:booze-cruise-shoot-hours"]),
 ("s02e11", "production", "Datum natáčení: Greg Daniels uvádí leden, Jenna Fischer prosinec 2005.", [("src:062", "pod 00:27:08"), ("src:062", "pod 00:38:24")], "X", ["cnf:booze-cruise-shoot-date"]),
 ("s02e11", "music", "Michael zpívá baladu o Gilligan's Island.", [("src:090", None)], "B", ["gag:michael-song-parodies"]),
 ("s02e11", "culture", "Reference: Titanic, Hon na ponorku (The Hunt for Red October).", [("src:090", None)], "B", []),
 # S02E12
 ("s02e12", "trivia", "S 10,3 mil. diváků to byla v době premiéry nejsledovanější epizoda seriálu.", [("src:091", None)], "B", []),
 ("s02e12", "culture", "Reference: filmy Toma Hankse, Chuck E. Cheese.", [("src:091", None)], "B", []),
 # S02E13
 ("s02e13", "writing", "Wikipedia uvádí, že scénář vznikl zhruba za 26 hodin; Office Ladies mluví o třech až čtyřech dnech.", [("src:092", None), ("src:064", None)], "X", ["cnf:secret-writing-time"]),
 ("s02e13", "music", "Our Lips Are Sealed od The Go-Go's; Michael ji připisuje The Bangles.", [("src:092", None)], "B", []),
 ("s02e13", "improv", "Carell podle Wikipedie improvizoval většinu scén v Hooters.", [("src:092", None)], "B", ["per:steve-carell", "loc:hooters"]),
 # S02E14
 ("s02e14", "culture", "Reference: Fear Factor, Extreme Makeover: Home Edition, The Blair Witch Project.", [("src:019", None)], "B", []),
 # S02E15
 ("s02e15", "culture", "Reference: David Hasselhoff, Lost, Ally McBeal.", [("src:093", None)], "B", []),
 # S02E16
 ("s02e16", "casting", "Cameo Conana O'Briena se točilo na 15 pokusů.", [("src:094", None)], "B", []),
 ("s02e16", "costume", "Pam tu poprvé mění účes.", [("src:094", None)], "B", ["chr:pam-beesly"]),
 ("s02e16", "culture", "Reference: citace z filmu Airplane!.", [("src:094", None)], "B", []),
 # S02E17
 ("s02e17", "production", "Wikipedia uvádí přes 500 komparzistů; Office Ladies 400 lidí a 100 figurín.", [("src:095", None), ("src:068", "pod 00:03:58")], "X", ["cnf:dwights-speech-extras"]),
 ("s02e17", "culture", "Reference: Good Morning, Vietnam.", [("src:095", None)], "B", []),
 # S02E18
 ("s02e18", "production", "Scénář Mindy Kaling, režie Victor Nelli Jr.; natáčelo se pět dní a kvůli dětem na place se nesmělo klít.", [("src:096", None)], "B", ["per:mindy-kaling"]),
 ("s02e18", "music", "Michael a Dwight zpívají Teach Your Children (Crosby, Stills, Nash & Young).", [("src:096", None)], "B", ["gag:michael-wants-family"]),
 ("s02e18", "culture", "Reference: Perníková chaloupka, Struwwelpeter, stand-up Eddieho Murphyho Raw.", [("src:096", None)], "B", []),
 # S02E19
 ("s02e19", "music", "Dwight hraje For the Longest Time a připisuje ji Williamu Joelovi.", [("src:079", None)], "B", ["chr:dwight-schrute"]),
 ("s02e19", "culture", "Reference: Grey's Anatomy, náramky Livestrong.", [("src:079", None)], "B", []),
 # S02E20
 ("s02e20", "deleted", "Vystřiženo: Brenda volá Jimovi na recepci.", [("src:070", "pod 01:08:49")], "B", ["chr:brenda"]),
 ("s02e20", "trivia", "Přebrept: Angela v mluvící hlavě o plavání.", [("src:070", "pod 01:09:24")], "B", ["chr:angela-martin"]),
 ("s02e20", "trivia", "Přebrept: Dwight s modlitbou k Thorovi.", [("src:070", "pod 01:10:22")], "B", ["chr:dwight-schrute"]),
 ("s02e20", "deleted", "Vystřiženo: Lee a Gene jako Gino a Leo z Vance Refrigeration odklepnou jointa.", [("src:070", "pod 01:10:34")], "B", ["gag:bob-vance-vance-refrigeration"]),
 ("s02e20", "production", "Poslední natočená epizoda S2.", [("src:097", None)], "B", []),
 # S02E21
 ("s02e21", "writing", "Jim zvažuje přeložení do Stamfordu.", [("src:098", None)], "B", ["chr:jim-halpert"]),
 # S02E22
 ("s02e22", "production", "Polibek se točil večer před scénou na parkovišti; noční exteriéry se šetřily na pátek.", [("src:085", "pod 00:50:49")], "B", ["per:ken-kwapis"]),
 ("s02e22", "production", "Kwapis herce záměrně držel v nejistotě.", [("src:085", "pod 00:53:04")], "B", ["per:ken-kwapis"]),
 ("s02e22", "production", "Randall Einhorn byl proti druhé kameře při polibku: kamera má být Pam.", [("src:085", "pod 00:53:47")], "B", ["per:randall-einhorn"]),
 ("s02e22", "production", "Pamina reakce se v létě přetáčela.", [("src:085", "pod 00:55:49")], "B", []),
 ("s02e22", "continuity", "Úvod Gay Witch Hunt (S3) scénu znovu vytvořil.", [("src:085", "pod 00:56:12")], "B", ["ep:s03e01"]),
 ("s02e22", "production", "Jan a Jim opření o auto byli naaranžováni.", [("src:085", "pod 00:45:20")], "B", []),
 ("s02e22", "production", "Melora Hardin zvedla tašku na Kwapisův pokyn.", [("src:085", "pod 00:46:47")], "B", ["per:melora-hardin"]),
 ("s02e22", "improv", "Steve si odchod ze záběru naaranžoval sám.", [("src:085", "pod 00:49:07")], "B", ["per:steve-carell"]),
 ("s02e22", "improv", "Creed měl žetony v rukávu a domluvený signál rukou.", [("src:085", "pod 00:50:22")], "B", ["chr:creed-bratton"]),
 ("s02e22", "production", "Kwapis hercům nedával značky na podlaze.", [("src:085", "pod 00:29:08")], "B", []),
 ("s02e22", "trivia", "Postřeh fanouška: večírek pořádá Scranton Business Park.", [("src:085", "pod 00:03:10")], "B", ["loc:scranton-business-park"]),
 ("s02e22", "production", "Vysílací stopáž 28:20, první prodloužená epizoda seriálu; prodloužení předcházela fanouškovská petice.", [("src:099", None)], "B", []),
 ("s02e22", "music", "Scrantonicity hraje Don't Stand So Close to Me.", [("src:099", None)], "B", ["gag:scrantonicity"]),
 # S02E06 rozpor zasedani
 ("s02e06", "set", "Ryanovo místo v S2 je sporné: v The Fight sedí naproti Meredith, jinde je doložen v annexu.", [("src:057", "pod 00:17:57"), ("src:009", None)], "X", ["cnf:ryan-desk-s2", "chr:ryan-howard"]),
]

# Epizodicky obsah: rozsireni epc (beats, divaci, hudba, reference, otevrene otazky)
VIEW = {1: None, 2: (7.13, "src:086"), 3: (8.3, "src:076"), 4: (7.6, "src:077"), 5: (8.0, "src:087"), 6: (7.9, "src:088"), 7: (7.5, "src:082"),
        8: (8.0, "src:089"), 9: (8.3, "src:078"), 10: (9.7, "src:084"), 11: (8.7, "src:090"), 12: (10.3, "src:091"), 13: (8.7, "src:092"),
        14: (8.6, "src:019"), 15: (9.21, "src:093"), 16: (8.95, "src:094"), 17: (8.4, "src:095"), 18: (8.8, "src:096"), 19: (7.8, "src:079"),
        20: (7.8, "src:097"), 21: (7.4, "src:098"), 22: (7.7, "src:099")}
VIEW_NOTE = {3: "Repríza 4,3 mil.", 4: "Repríza 4,6 mil.", 8: "Wikipedia uvádí přibližně.", 9: "Wikipedia uvádí v úvodu 8,3 a v těle 8,1 mil."}

BEATS = {
 3: [("Michael a Dwight jedou koupit byt; ostatní v kanceláři pořádají olympiádu se hrami Dunderball a Hateball.", "src:076")],
 6: [("Dwight Michaelovi v dojo odmítá ustoupit; Jim a Pam se spojí proti Dwightovi.", "src:088")],
 14: [("Jima po přesunu ke Kevinovu stolu rozveselí sedm hlasových zpráv od Pam.", "src:019")],
 15: [("Jan vede seminář pro ženy, Michael pro muže ve skladu.", "src:093"), ("Pam zvažuje grafický kurz.", "src:093"),
      ("Michael s vysokozdvižným vozíkem ve skladu; debata o odborech.", "src:093"), ("Darryl na konci: tohle ještě neskončilo.", "src:093")],
 17: [("Dwight získá cenu Salesman of the Year a vystoupí na konferenci.", "src:095")],
 18: [("Do kanceláře přijdou čtyři děti; Michael musí krotit své vtipy.", "src:096"), ("Pam se snaží spřátelit s holčičkou; Stanleyho dcera Melissa flirtuje s Ryanem a Stanley zasáhne.", "src:096"),
      ("Michaelova videokazeta z dětství ukáže, že chtěl mít hodně dětí.", "src:096"), ("Michael a Dwight den uzavřou písní.", "src:096")],
 20: [("Dwight je jmenován čestným bezpečnostním poradcem.", "src:097")],
 21: [("Jim zvažuje přeložení do Stamfordu.", "src:098")],
 22: [("Creed na charitativním kasinu vyhraje minibar.", "src:099")],
}
OPENQ = {
 1: ["Hudební nástroj při Mambo No. 5 dokládá jen Wikipedia (zobcová flétna); ověřit na epizodě (T0)."],
 6: ["Kde přesně sedí Ryan v S2 (cnf:ryan-desk-s2)."],
 11: ["Kdy se Booze Cruise natáčela a v kolik hodin (cnf:booze-cruise-shoot-date, cnf:booze-cruise-shoot-hours)."],
 13: ["Kolik času zabral scénář (cnf:secret-writing-time)."],
 17: ["Počet komparzistů na konferenci (cnf:dwights-speech-extras)."],
 18: ["Název Family Portrait Day je jen označení hostitelek podcastu, ne doložený název."],
}

NEW_CONFLICTS = [
 {"id": "cnf:ryan-desk-s2", "topic": "Kde sedí Ryan během S2", "status": "open", "variants": [
   {"source": "src:009", "claim": "v annexu (Baumgartner)"}, {"source": "src:057", "claim": "v The Fight naproti Meredith; Creed tehdy ještě bez vlastního stolu"}]},
 {"id": "cnf:booze-cruise-shoot-date", "topic": "Kdy se natáčela Booze Cruise", "status": "open", "variants": [
   {"source": "src:062", "claim": "leden (Greg Daniels, pod 00:27:08)"}, {"source": "src:062", "claim": "prosinec 2005 (Jenna Fischer, pod 00:38:24)"}]},
 {"id": "cnf:booze-cruise-shoot-hours", "topic": "Rozsah natáčecí noci Booze Cruise", "status": "open", "variants": [
   {"source": "src:090", "claim": "18:00 až 6:00"}, {"source": "src:062", "claim": "od odpoledne do zhruba 5:00"}]},
 {"id": "cnf:secret-writing-time", "topic": "Jak dlouho vznikal scénář The Secret", "status": "open", "variants": [
   {"source": "src:092", "claim": "asi 26 hodin"}, {"source": "src:064", "claim": "tři až čtyři dny"}]},
 {"id": "cnf:dwights-speech-extras", "topic": "Počet komparzistů na konferenci v Dwight's Speech", "status": "open", "variants": [
   {"source": "src:068", "claim": "asi 400 lidí a 100 figurín"}, {"source": "src:095", "claim": "přes 500 komparzistů"}]},
]

# ---------- S1 ----------
S1_META = {1: ("1001", 11.23), 2: ("1002", 5.95), 3: ("1006", 5.83), 4: ("1004", 5.26), 5: ("1005", 5.03), 6: ("1003", 4.83)}
S1_SUMMARY = {
 1: "Dokumentaristé přijíždějí do pobočky Dunder Mifflin ve Scrantonu. Michael Scott se snaží budit dojem veselého pracoviště, i když hrozí propouštění. Nastupuje brigádník Ryan Howard a Jim Halpert dál dělá naschvály Dwightu Schrutovi, k Pamině pobavení.",
 2: "Michaelova nepovedená imitace skeče Chrise Rocka vede k semináři o diverzitě, který vede konzultant Al Brown. Michael pak pořádá vlastní verzi s kartičkami na čele a napětí přeroste v konflikt. Jim mezitím přijde o prodloužení smlouvy, které uzavře Dwight, a nabere naději, když mu Pam usne na rameni.",
 3: "Michael pověří Dwighta výběrem levnějšího zdravotního pojištění a vybraný plán okleští výhody, což kancelář rozzlobí. Michael slíbí překvapení na usmířenou, ale nikdy ho nedodá. Jim a Pam se mezitím baví Dwightovými formuláři s vymyšlenými nemocemi.",
 4: "Fámy o propouštění kancelář znejistí a Dwight uzavře s Jimem spojenectví po vzoru reality show Survivor, ke kterému se později přidá Pam. Michael uspořádá Meredith předčasnou oslavu narozenin a svými pokusy o vtipné přání ji zkazí.",
 5: "Kancelář hraje basketbal proti skladu a v sázce je sobotní práce. Michael vybírá slabší hráče z kanceláře podle rasových a genderových předsudků, po sporném faulu prohlásí vítězství a nakonec musí prohru přiznat. Sobotní práci sice odpustí, kancelář ale pochybuje, že je to ochrání před propouštěním.",
 6: "Návštěva prodavačky kabelek Katy Moore rozpoutá souboj Michaela a Dwighta o její pozornost. Michael utratí odměnu pro nejlepšího prodejce za espresso kávovar, aby na ni udělal dojem, ale Katy odchází s Jimem.",
}
S1_ANN = [
 ("s01e01", "prop", "Kreslený vtip na polici za Jimovou hlavou na konci pilotu: hostitelky neznají původ a tipují, že ho tam přilepil někdo od rekvizit.", [("src:112", "pod 00:03:02")], "B", []),
 ("s01e02", "set", "Pam měla za stolem průmyslovou skartovačku velikosti kopírky; štáb se přel o její přesun a skoro se nepoužívala.", [("src:107", None)], "B", ["chr:pam-beesly"]),
 ("s01e02", "set", "Ve skutečné kanceláři S1 nesměl štáb hýbat zdmi, okny ani nábytkem; přesunout šel jen fíkus.", [("src:107", None)], "B", ["loc:prod.century-studio"]),
 ("s01e02", "set", "Konferenční stůl se pro scény odstraňoval, ale nikdy se neukáže, kam se uklízí; Angela tomu říká velká záhada.", [("src:107", None)], "B", []),
 ("s01e02", "prop", "V úvodním záběru je u Phyllisina stolu panenka Homera Simpsona jako pozdrav Grega Danielse.", [("src:107", None)], "B", ["per:greg-daniels"]),
 ("s01e02", "prop", "Na Kevinově přepážce visí žlutá pozvánka se sypáním, kterou nakreslila Angela.", [("src:107", "ep 6:40")], "B", ["per:angela-kinsey"]),
 ("s01e02", "prop", "Na dveřích Michaelovy kanceláře je přilepený neidentifikovaný kreslený vtip.", [("src:107", "ep 8:30")], "B", []),
 ("s01e02", "set", "Počítače neměly internet až do července 2006 a většina byla plastová maketa; skutečné měly v pilotu Jenna, John a Rainn.", [("src:107", None)], "B", []),
 ("s01e02", "writing", "Kartičky na čele byly ve scénáři, ne improvizace.", [("src:107", None)], "B", []),
 ("s01e02", "deleted", "Vystřiženo: Jim Dwightovi podstrčí kartičku s nápisem Dwight.", [("src:107", None)], "B", ["gag:jim-pranks-dwight"]),
 ("s01e02", "prop", "Rainn strčil do skartovačky falešnou platební kartu a skoro ji rozbil.", [("src:107", None)], "B", ["per:rainn-wilson"]),
 ("s01e02", "deleted", "Vystřižen Pamin vtip se zkratkou incest.", [("src:107", None)], "B", []),
 ("s01e03", "production", "Natočena jako šestá, tedy poslední epizoda S1, i když se vysílala jako třetí.", [("src:108", None)], "B", []),
 ("s01e03", "set", "Cedulka na okně konferenční místnosti odkazuje na Garethovu linku z britské verze.", [("src:108", None)], "B", []),
 ("s01e03", "continuity", "Devon a Creed jsou tu poprvé vidět u svých stolů.", [("src:108", None)], "B", ["chr:devon-white", "chr:creed-bratton"]),
 ("s01e03", "prop", "Na Jimově stole stojí panenka E.T.", [("src:108", "ep ~14:35")], "B", ["chr:jim-halpert"]),
 ("s01e03", "improv", "Rozhovor v účtárně byl improvizovaný; kameraman Matt Sohn navrhl ho zkrátit.", [("src:108", None)], "B", []),
 ("s01e03", "improv", "Nemoc hot dog fingers vymyslel Kevin Isola, Rainnův kamarád na návštěvě; improvizovaná byla i Rainnova replika o vagíně.", [("src:108", None)], "B", ["per:rainn-wilson"]),
 ("s01e03", "casting", "Creedův hlas v telefonu je jeho první mluvená role; první skutečnou repliku improvizoval už v Diversity Day.", [("src:108", None)], "B", ["chr:creed-bratton"]),
 ("s01e04", "production", "V krabici byl při většině záběrů propsový mistr Phil Shea; Rainn do ní vlezl až po nasvícení a kutálení.", [("src:109", "pod 00:37:52")], "B", ["per:phil-shea", "per:rainn-wilson"]),
 ("s01e04", "production", "Na kaskadéra nebyl rozpočet, Phil si koupil vlastní chrániče loktů a kolen.", [("src:109", "pod 00:38:05")], "B", ["per:phil-shea"]),
 ("s01e04", "prop", "Phil objednal asi 100 krabic na míru od výrobce ze San Diega se čtyřdenní lhůtou; grafika se dodělala dva dny před natáčením.", [("src:109", "pod 00:40:08")], "B", ["per:phil-shea"]),
 ("s01e04", "set", "Krabice na regálech skladu měly zajistit, aby ta Dwightova nevypadala nepatřičně.", [("src:109", "pod 00:40:47")], "B", ["loc:dm-warehouse"]),
 ("s01e04", "trivia", "Po posledním záběru nechal štáb Phila v krabici jako žert.", [("src:109", "pod 00:42:37")], "B", ["per:phil-shea"]),
 ("s01e04", "prop", "Na Dwightově stole je šest baseballových bobbleheadů.", [("src:109", "pod 00:17:26")], "B", ["chr:dwight-schrute"]),
 ("s01e04", "deleted", "Vystřižené scény S1 na DVD obsahují Dwightovo heslo Frodo a tuňákový sendvič.", [("src:109", "pod 00:09:06")], "B", []),
 ("s01e04", "continuity", "Angelino oblečení se liší mezi kopírkou a stolem.", [("src:109", "pod 00:19:23")], "B", ["chr:angela-martin"]),
 ("s01e04", "production", "Steve Carell snědl při každém záběru celý kus rekvizitního zmrzlinového dortu.", [("src:109", "pod 00:46:40")], "B", ["per:steve-carell"]),
 ("s01e05", "prop", "Dwightova maska byl Gregův nápad ze scénáře; rekvizitáři koupili několik masek a vybrali tu nejbližší.", [("src:112", "pod 00:41:05")], "B", []),
 ("s01e05", "prop", "Chladicí sáčky štáb nařízl nožem a Rainn si mačkání nacvičil.", [("src:112", "pod 00:42:03")], "B", ["per:rainn-wilson"]),
 ("s01e06", "writing", "První epizoda Mindy Kaling; celkem jich napsala 22.", [("src:110", "pod 00:01:26")], "B", ["per:mindy-kaling"]),
 ("s01e06", "writing", "Pracovní název Purse Girl, první verze měla 39 stran.", [("src:110", "pod 00:03:26")], "B", []),
 ("s01e06", "casting", "Amy Adams točila ještě před premiérou filmu Junebug a později se vrátila ve dvou epizodách.", [("src:110", "pod 00:05:31")], "B", ["per:amy-adams", "chr:katy-moore"]),
 ("s01e06", "casting", "Roli Katy nejdřív celý den hrála jiná herečka, která nesedla; nahradila ji Amy Adams.", [("src:111", "pod ~00:02:26")], "B", ["chr:katy-moore"]),
 ("s01e06", "prop", "Kabelky koupil Phil Shea v centru Los Angeles; Angela věří, že se kvůli rozpočtu vracely.", [("src:110", "pod 00:17:05")], "B", ["per:phil-shea"]),
 ("s01e06", "prop", "Kávovar byl zapůjčen od Starbucks a vrácen.", [("src:110", "pod 00:49:37")], "B", []),
 ("s01e06", "prop", "Panenka E.T. na Jimově stole zůstává nevysvětlená.", [("src:110", "pod 00:34:31")], "B", ["chr:jim-halpert"]),
 ("s01e06", "improv", "Scéna, kdy Jim a Pam komentují dění, byla improvizovaná, nápad Johna Krasinského.", [("src:110", "pod 00:35:00")], "B", ["per:john-krasinski"]),
 ("s01e06", "improv", "Angela improvizovala repliku o šedé, tmavě šedé a antracitové.", [("src:110", "pod 00:41:29")], "B", ["per:angela-kinsey"]),
 ("s01e06", "writing", "Scéna, kdy Ryan myje Michaelovo auto, byla ve scénáři.", [("src:110", "pod 00:42:29")], "B", []),
 ("s01e06", "production", "Prvních šest epizod se točilo v kancelářské budově v Culver City; parkoviště se od S2 liší.", [("src:110", "pod 00:44:34")], "A", ["loc:prod.century-studio"]),
 ("s01e06", "continuity", "V montáži mluvících hlav je jako Meredith jiná herečka (Henriette) ze záběrů pilotu před příchodem Kate Flannery.", [("src:110", "pod 00:48:46")], "B", ["chr:meredith-palmer"]),
 ("s01e06", "superfan", "Superfan verze přidává delší improvizaci Amy Adams na recepci, Dwighta a Kevina zírající na Katy, schůzku na chodbě, Michaelův rýpanec do Tobyho, Dwighta kupujícího kabelku, vyzváněcí tón Mambo No. 5 a Michaelovu mluvící hlavu o mapách.", [("src:111", "pod ~00:20:58")], "B", []),
 ("s01e06", "set", "Za Dwightem visí obraz Mount Rushmore a v Michaelově kanceláři chybí příborník známý z pozdějších řad.", [("src:111", None)], "B", []),
 ("s01e06", "set", "Chodba za konferenční místností byla skutečný prostor budovy.", [("src:111", None)], "B", ["loc:prod.century-studio"]),
]

# ---------- epizodove stuby (src:105) ----------
OFFSET = {1: 0, 2: 6, 3: 28, 4: 53, 5: 72, 6: 100, 7: 126, 8: 152, 9: 176}
STUBS = {
 "s03e08": "The Merger", "s03e09": "The Convict", "s03e14": "The Return", "s03e19": "The Negotiation", "s03e24": "The Job (Part 1)",
 "s04e01": "Fun Run (Part 1)", "s04e18": "Goodbye, Toby (Part 1)", "s05e01": "Weight Loss (Part 1)", "s05e05": "Crime Aid", "s05e08": "Business Trip",
 "s05e11": "Moroccan Christmas", "s05e20": "New Boss", "s05e21": "Two Weeks", "s05e25": "Broke", "s06e02": "The Meeting", "s06e04": "Niagara (Part 1)",
 "s06e16": "The Manager and the Salesman", "s06e17": "The Delivery (Part 1)", "s06e21": "Happy Hour", "s06e24": "The Cover-Up", "s07e02": "Counseling",
 "s07e21": "Michael's Last Dundies", "s07e22": "Goodbye, Michael", "s07e24": "Dwight K. Schrute, (Acting) Manager", "s09e16": "Moving On",
}

# ---------- postavy ----------
NEW_PEOPLE = [("per:ed-helms", "Ed Helms"), ("per:ellie-kemper", "Ellie Kemper"), ("per:amy-ryan", "Amy Ryan"), ("per:zach-woods", "Zach Woods"),
              ("per:james-spader", "James Spader"), ("per:catherine-tate", "Catherine Tate"), ("per:jake-lacy", "Jake Lacy"), ("per:rashida-jones", "Rashida Jones")]
NEW_CHARS = [
 ("chr:andy-bernard", "Andy Bernard", "per:ed-helms"), ("chr:erin-hannon", "Erin Hannon", "per:ellie-kemper"), ("chr:holly-flax", "Holly Flax", "per:amy-ryan"),
 ("chr:gabe-lewis", "Gabe Lewis", "per:zach-woods"), ("chr:robert-california", "Robert California", "per:james-spader"), ("chr:nellie-bertram", "Nellie Bertram", "per:catherine-tate"),
 ("chr:pete-miller", "Pete Miller", "per:jake-lacy"), ("chr:karen-filippelli", "Karen Filippelli", "per:rashida-jones"),
 ("chr:helene-beesly", "Helene Beesly", None), ("chr:donna-newton", "Donna Newton", None), ("chr:esther", "Esther", None), ("chr:isabel", "Isabel", None),
 ("chr:cece-halpert", "Cecelia Marie Halpert (Cece)", None), ("chr:phillip-halpert", "Phillip Halpert", None), ("chr:phillip-schrute", "Phillip Halsted Schrute", None),
 ("chr:dwight-schrute-ii", "Dwight Schrute II", None), ("chr:hedda-schrute", "Hedda Schrute", None), ("chr:dwight-schrute-i", "Dwight Schrute I", None),
 ("chr:jeb-schrute", "Jeb Schrute", None), ("chr:fannie-schrute", "Fannie Schrute", None), ("chr:cameron", "Cameron", None), ("chr:zeke-schrute", "Zeke Schrute", None),
 ("chr:heindl", "Heindl", None), ("chr:gunther", "Gunther", None), ("chr:girt", "Girt", None), ("chr:shirley", "Shirley", None),
]
# profil: (summary, based_on, billing, [zdroje])
PROFILE = {
 "chr:michael-scott": ("Regionální manažer scrantonské pobočky, který chce být hlavně oblíbený. Začínal jako obchodník a v letech 1996 a 1997 byl Top Salesman. V S5 odchází a zakládá Michael Scott Paper Company, kterou Dunder Mifflin odkoupí, a on se vrací. V Goodbye, Michael se zasnoubí s Holly a odjíždí do Colorada; ve finále se vrací jako Dwightův svědek.", "David Brent (Ricky Gervais)", "hlavní role S1 až S7, host ve finále", ["src:100"]),
 "chr:dwight-schrute": ("Asistent regionálního manažera, prodejce a farmář na řepné farmě. V S2 vyhraje Salesman of the Year. Tajný vztah s Angelou se rozpadne ve Fun Run, obnoví se ve Weight Loss a končí svatbou ve finále. V S9 zdědí tetinu farmu.", "Gareth Keenan (Mackenzie Crook)", "hlavní role S1 až S9", ["src:101"]),
 "chr:jim-halpert": ("Prodejce, jehož žerty míří hlavně na Dwighta. Po Casino Night odchází do Stamfordu, po sloučení se vrací, v S6 se stává spolumanažerem a v S9 se podílí na sportovní agentuře Athlead. Pam si bere v Niagara.", "Tim Canterbury", "hlavní role S1 až S9", ["src:102"]),
 "chr:pam-beesly": ("Recepční, která se přes kurz na Pratt Institute, prodej v Michael Scott Paper Company a pozici office administrator dostane k vlastní dráze. Vdává se za Jima, mají dceru Cece a syna Phillipa; ve finále odcházejí do Austinu.", "Dawn Tinsley", "hlavní role S1 až S9", ["src:103"]),
 "chr:ryan-howard": ("Brigádník z pilotu; v seznamu postav hlavní role S1 až S8, v S9 jako Starring. Odchází v premiéře S9.", None, "hlavní role S1 až S8", ["src:104"]),
 "chr:andy-bernard": ("Ředitel prodeje ve Stamfordu, po sloučení ve Scrantonu, v S8 regionální manažer.", None, "Starring od S3, hlavní role S8", ["src:104"]),
 "chr:angela-martin": ("Vedoucí účetní a bezpečnostní referentka. Od S2 tajně chodí s Dwightem, v S9 si ho bere.", None, "vedlejší S1, Starring od S2", ["src:104"]),
 "chr:oscar-martinez": ("Účetní. Michael ho v premiéře S3 vyoutuje.", None, "vedlejší S1, Starring od S2", ["src:104"]),
 "chr:kevin-malone": ("Účetní.", None, "vedlejší S1, Starring od S2", ["src:104"]),
 "chr:stanley-hudson": ("Obchodní zástupce; ve finále odchází do důchodu.", None, "vedlejší S1, Starring od S2", ["src:104"]),
 "chr:phyllis-lapin": ("Obchodní zástupkyně, rozená Lapin, později Vance.", None, "vedlejší S1, Starring od S2", ["src:104"]),
 "chr:kelly-kapoor": ("Zákaznická podpora. V premiéře S9 odchází s manželem Ravim, vrací se ve finále.", None, "vedlejší S1, Starring od S3", ["src:104"]),
 "chr:toby-flenderson": ("Personalista. Odchází do Kostariky a v S5 ho dočasně nahradí Holly; na konci S9 ho Dwight vyhodí.", None, "vedlejší S1, Starring od S3", ["src:104"]),
 "chr:creed-bratton": ("Kontrola kvality; v S7 krátce úřadující manažer.", None, "vedlejší S1, Starring od S4", ["src:104"]),
 "chr:meredith-palmer": ("V S1 vedena jako účetní, později vztahy s dodavateli.", None, "vedlejší S1, Starring od S2", ["src:104"]),
 "chr:darryl-philbin": ("Vedoucí skladu; v poslední řadě odchází k Jimově firmě Athlead.", None, "vedlejší S1, Starring od S4", ["src:104"]),
 "chr:roy-anderson": ("Skladník a Pamin snoubenec; v S3 vyhozen po útoku na Jima, později se s Jimem a Pam usmíří.", None, "vedlejší S1, Starring v S2", ["src:104"]),
 "chr:erin-hannon": ("Recepční; po rozchodu s Andym s ní začne chodit Pete.", None, "vedlejší i Starring (podle tabulky)", ["src:104"]),
 "chr:holly-flax": ("Personalistka, v S5 dočasně nahradí Tobyho; v S7 se k Michaelovi vrací a zasnoubí se s ním.", None, "host S4, vedlejší S5, Starring S7", ["src:104", "src:100"]),
 "chr:gabe-lewis": ("Koordinační ředitel Sabre pro rozvíjející se regiony, po likvidaci Sabre konzultant ve Scrantonu.", None, "vedlejší S6, Starring S7", ["src:104"]),
 "chr:robert-california": ("V S8 generální ředitel Dunder Mifflin; odchází, když firmu koupí David Wallace.", None, "host S7, hlavní role S8", ["src:104"]),
 "chr:nellie-bertram": ("Prezidentka zvláštních projektů Sabre, najatá Jo Bennett v S8.", None, "host S8, Starring S9", ["src:104"]),
 "chr:clark-green": ("Zákaznická podpora, Dwight ho najme jako juniorního prodejce.", None, "Starring S9", ["src:104"]),
 "chr:pete-miller": ("Zákaznická podpora; začne chodit s Erin.", None, "Starring S9", ["src:104"]),
 "chr:karen-filippelli": ("Prodejkyně ve Stamfordu, později regionální manažerka v Utice; Jimova přítelkyně v S3.", None, "vedlejší S3, host S4 a S7", ["src:104", "src:102"]),
 "chr:jan-levinson": ("Michaelova nadřízená z centrály; vztah s Michaelem začíná v The Client a končí po večeři v Dinner Party.", None, "podle tabulky seznamu postav", ["src:100", "src:104"]),
}

ORGS = {"dm": "org:dunder-mifflin", "mspc": "org:michael-scott-paper-company", "athlead": "org:athlead"}
# (id, postava, org, pobocka, role, od, do, jistota, zdroje, poznamka)
EMP = [
 ("emp:michael-scott.01", "chr:michael-scott", "dm", "loc:dm-scranton", "regionální manažer", "ep:s01e01", "ep:s05e20", "B", ["src:100"], "Před S1 prodejce; Top Salesman 1996 a 1997 (Dwight's Speech)."),
 ("emp:michael-scott.02", "chr:michael-scott", "mspc", None, "zakladatel", "ep:s05e20", "ep:s05e25", "B", ["src:100"], None),
 ("emp:michael-scott.03", "chr:michael-scott", "dm", "loc:dm-scranton", "regionální manažer", "ep:s05e25", "ep:s07e22", "B", ["src:100"], None),
 ("emp:dwight-schrute.01", "chr:dwight-schrute", "dm", "loc:dm-scranton", "asistent regionálního manažera (formální titul), prodejce", "ep:s01e01", None, "B", ["src:101"], "Sám si říká Assistant Regional Manager (gag:assistant-regional-manager)."),
 ("emp:dwight-schrute.02", "chr:dwight-schrute", "dm", "loc:dm-scranton", "úřadující manažer", "ep:s07e24", None, "B", ["src:101", "src:105"], "Shrnutí stránky o Dwightovi řadí titul k S9, seznam epizod ho ale vede jako S7E24; konec funkce neověřen."),
 ("emp:jim-halpert.01", "chr:jim-halpert", "dm", "loc:dm-scranton", "obchodní zástupce", "ep:s01e01", "ep:s03e01", "B", ["src:102"], "Přeložení naznačeno v The Fight, odhaleno v Gay Witch Hunt."),
 ("emp:jim-halpert.02", "chr:jim-halpert", "dm", "loc:dm-stamford", "obchodní zástupce", "ep:s03e01", "ep:s03e08", "B", ["src:102", "src:105"], None),
 ("emp:jim-halpert.03", "chr:jim-halpert", "dm", "loc:dm-scranton", "obchodní zástupce, po sloučení číslo dvě", "ep:s03e08", "ep:s06e02", "C", ["src:102"], "Stránka spojuje titul assistant regional manager s érou sloučení bez přesné epizody."),
 ("emp:jim-halpert.04", "chr:jim-halpert", "dm", "loc:dm-scranton", "regionální spolumanažer", "ep:s06e02", None, "B", ["src:102", "src:100"], "Návrat k prodeji po převzetí Sabre bez doložené epizody."),
 ("emp:jim-halpert.05", "chr:jim-halpert", "athlead", None, "spoluzakladatel sportovní marketingové firmy", "ep:s09e01", None, "B", ["src:102", "src:105"], "Shrnutí stránky uvádí S8, epizoda New Guys je podle seznamu S9E1."),
 ("emp:pam-beesly.01", "chr:pam-beesly", "dm", "loc:dm-scranton", "recepční", "ep:s01e01", "ep:s05e21", "B", ["src:103"], "Konec role odvozen z přechodu do Michael Scott Paper Company."),
 ("emp:pam-beesly.02", "chr:pam-beesly", "mspc", None, "obchodnice", "ep:s05e21", "ep:s05e25", "B", ["src:103"], None),
 ("emp:pam-beesly.03", "chr:pam-beesly", "dm", "loc:dm-scranton", "obchodnice", "ep:s05e25", "ep:s07e02", "B", ["src:103"], None),
 ("emp:pam-beesly.04", "chr:pam-beesly", "dm", "loc:dm-scranton", "office administrator", "ep:s07e02", "ep:s09e24", "B", ["src:103"], None),
]

# (id, epizoda, titul, ucastnici, jistota, zdroje, poznamka)
EVT = [
 ("evt:michael-jan-start", "ep:s02e07", "Začátek vztahu Michaela a Jan", ["chr:michael-scott", "chr:jan-levinson"], "B", ["src:100"], None),
 ("evt:dwight-salesman-of-year", "ep:s02e17", "Dwight získá Salesman of the Year 2005", ["chr:dwight-schrute"], "B", ["src:101"], "Stránka naznačuje, že k tomu mohl přispět Jimův klient."),
 ("evt:jim-pam-kiss", "ep:s02e22", "Jimovo vyznání a polibek s Pam", ["chr:jim-halpert", "chr:pam-beesly"], "B", ["src:102", "src:103"], None),
 ("evt:jim-stamford-revealed", "ep:s03e01", "Odhaleno Jimovo přeložení do Stamfordu", ["chr:jim-halpert"], "B", ["src:102"], None),
 ("evt:pam-calls-off-wedding", "ep:s03e01", "Pam zrušila svatbu s Royem (odhaleno v premiéře S3)", ["chr:pam-beesly", "chr:roy-anderson"], "B", ["src:103"], None),
 ("evt:oscar-outed", "ep:s03e01", "Michael vyoutuje Oscara", ["chr:michael-scott", "chr:oscar-martinez"], "B", ["src:104"], None),
 ("evt:stamford-merger", "ep:s03e08", "Sloučení Stamfordu se Scrantonem, Jim se vrací", ["chr:jim-halpert", "chr:andy-bernard", "chr:karen-filippelli"], "B", ["src:102"], None),
 ("evt:roy-fired", "ep:s03e19", "Roy vyhozen po útoku na Jima", ["chr:roy-anderson", "chr:jim-halpert"], "B", ["src:103", "src:104"], None),
 ("evt:jim-pam-dating", "ep:s03e24", "Jim a Pam spolu začnou chodit", ["chr:jim-halpert", "chr:pam-beesly"], "B", ["src:102"], "Stránka: chodí spolu po The Job."),
 ("evt:dwight-angela-breakup", "ep:s04e01", "Rozchod Dwighta a Angely", ["chr:dwight-schrute", "chr:angela-martin"], "B", ["src:101"], None),
 ("evt:michael-jan-end", "ep:s04e13", "Konec vztahu Michaela a Jan po večeři", ["chr:michael-scott", "chr:jan-levinson"], "B", ["src:100"], None),
 ("evt:jim-proposes", "ep:s05e01", "Jim požádá Pam o ruku", ["chr:jim-halpert", "chr:pam-beesly"], "B", ["src:102", "src:103"], None),
 ("evt:pam-pratt", "ep:s05e01", "Pam začíná kurz na Pratt Institute", ["chr:pam-beesly"], "B", ["src:103"], "Vrací se po Business Trip (S5E8), grafický design jí nesedí."),
 ("evt:dwight-angela-resume", "ep:s05e01", "Dwight a Angela obnoví vztah", ["chr:dwight-schrute", "chr:angela-martin"], "B", ["src:101"], None),
 ("evt:michael-quits", "ep:s05e20", "Michael odchází z Dunder Mifflin", ["chr:michael-scott"], "B", ["src:100"], None),
 ("evt:pam-joins-mspc", "ep:s05e21", "Pam odchází s Michaelem jako obchodnice", ["chr:pam-beesly", "chr:michael-scott"], "B", ["src:103"], None),
 ("evt:mspc-bought", "ep:s05e25", "Dunder Mifflin odkoupí Michael Scott Paper Company", ["chr:michael-scott", "chr:pam-beesly", "chr:ryan-howard"], "B", ["src:100"], None),
 ("evt:jim-co-manager", "ep:s06e02", "Jim se stává spolumanažerem", ["chr:jim-halpert", "chr:michael-scott"], "B", ["src:102", "src:100"], "Obě stránky jmenují The Meeting."),
 ("evt:jim-pam-wedding", "ep:s06e04", "Svatba Jima a Pam (tajně u Niagarských vodopádů, pak v kostele)", ["chr:jim-halpert", "chr:pam-beesly"], "B", ["src:102", "src:103"], None),
 ("evt:dwight-depose-jim", "ep:s06e16", "Dwight se snaží sesadit spolumanažera Jima", ["chr:dwight-schrute", "chr:jim-halpert"], "B", ["src:101"], None),
 ("evt:cece-born", "ep:s06e17", "Narození Cecelie Marie Halpert", ["chr:pam-beesly", "chr:jim-halpert", "chr:cece-halpert"], "B", ["src:103"], None),
 ("evt:pam-office-admin", "ep:s07e02", "Pam povýšena na office administrator", ["chr:pam-beesly"], "B", ["src:103"], None),
 ("evt:michael-leaves", "ep:s07e22", "Michael se zasnoubí s Holly a odchází do Colorada", ["chr:michael-scott", "chr:holly-flax"], "B", ["src:100"], None),
 ("evt:dwight-acting-manager", "ep:s07e24", "Dwight úřadujícím manažerem", ["chr:dwight-schrute"], "B", ["src:101", "src:105"], None),
 ("evt:jim-athlead", "ep:s09e01", "Jim vstupuje do Athlead", ["chr:jim-halpert"], "B", ["src:102", "src:105"], None),
 ("evt:kelly-ryan-leave", "ep:s09e01", "Kelly (s Ravim) a Ryan odcházejí", ["chr:kelly-kapoor", "chr:ryan-howard"], "B", ["src:104"], None),
 ("evt:phillip-paternity", "ep:s09e01", "Odhaleno Dwightovo otcovství Phillipa", ["chr:dwight-schrute", "chr:angela-martin", "chr:phillip-schrute"], "C", ["src:101"], "Shrnutí stránky jmenuje New Guys; zařazení je podezřelé a čeká na ověření."),
 ("evt:dwight-inherits-farm", "ep:s09e16", "Dwight zdědí tetinu farmu", ["chr:dwight-schrute"], "B", ["src:101"], None),
 ("evt:dwight-proposes", "ep:s09e22", "Dwight požádá Angelu o ruku", ["chr:dwight-schrute", "chr:angela-martin"], "B", ["src:101"], None),
 ("evt:dwight-angela-wedding", "ep:s09e24", "Svatba Dwighta a Angely, Michael jako svědek", ["chr:dwight-schrute", "chr:angela-martin", "chr:michael-scott"], "B", ["src:101", "src:100"], None),
 ("evt:stanley-retires", "ep:s09e24", "Stanley odchází do důchodu", ["chr:stanley-hudson"], "B", ["src:104"], None),
 ("evt:jim-pam-austin", "ep:s09e24", "Jim a Pam odcházejí do Austinu kvůli Athlead", ["chr:jim-halpert", "chr:pam-beesly"], "B", ["src:103"], None),
]

# (od, do, typ, platnost_od, platnost_do, jistota, zdroje, duvod)
CREL = [
 ("chr:jim-halpert", "chr:pam-beesly", "romance", "ep:s02e22", "ep:s06e04", "B", ["src:102"], "Vyznání v Casino Night, chodí spolu od The Job."),
 ("chr:jim-halpert", "chr:pam-beesly", "engagement", "ep:s05e01", "ep:s06e04", "B", ["src:102", "src:103"], "Žádost ve Weight Loss."),
 ("chr:jim-halpert", "chr:pam-beesly", "marriage", "ep:s06e04", None, "B", ["src:102", "src:103"], "Niagara."),
 ("chr:pam-beesly", "chr:roy-anderson", "engagement", "ep:s01e01", "ep:s03e01", "B", ["src:103"], "Zasnoubení na začátku seriálu, svatba zrušena."),
 ("chr:jim-halpert", "chr:karen-filippelli", "romance", "ep:s03e08", "ep:s03e24", "C", ["src:102"], "Skončilo před The Job; začátek po sloučení je odvozený."),
 ("chr:michael-scott", "chr:jan-levinson", "romance", "ep:s02e07", "ep:s04e13", "B", ["src:100"], None),
 ("chr:michael-scott", "chr:holly-flax", "engagement", "ep:s07e22", None, "B", ["src:100"], "Zasnoubení a odchod do Colorada."),
 ("chr:michael-scott", "chr:carol-stills", "romance", None, None, "B", ["src:100"], "Konec po fotomontáži do jejích rodinných fotek; epizoda neuvedena."),
 ("chr:michael-scott", "chr:helene-beesly", "romance", None, None, "B", ["src:100"], "Po svatbě Jima a Pam, konec v den jejích narozenin."),
 ("chr:michael-scott", "chr:donna-newton", "romance", None, None, "B", ["src:100"], "Ke konci S6."),
 ("chr:dwight-schrute", "chr:angela-martin", "romance", None, "ep:s04e01", "B", ["src:101", "src:104"], "Tajný vztah od S2."),
 ("chr:dwight-schrute", "chr:angela-martin", "engagement", "ep:s09e22", "ep:s09e24", "B", ["src:101"], None),
 ("chr:dwight-schrute", "chr:angela-martin", "marriage", "ep:s09e24", None, "B", ["src:101"], None),
 ("chr:dwight-schrute", "chr:esther", "romance", None, "ep:s09e22", "B", ["src:101"], "S9."),
 ("chr:dwight-schrute", "chr:isabel", "romance", None, None, "B", ["src:101"], "Niagara, Happy Hour."),
 ("chr:pam-beesly", "chr:cece-halpert", "parent_of", "ep:s06e17", None, "B", ["src:103"], None),
 ("chr:jim-halpert", "chr:cece-halpert", "parent_of", "ep:s06e17", None, "B", ["src:102"], None),
 ("chr:pam-beesly", "chr:phillip-halpert", "parent_of", None, None, "B", ["src:103"], "Narozen v S8."),
 ("chr:jim-halpert", "chr:phillip-halpert", "parent_of", None, None, "B", ["src:102"], "Narozen v S8."),
 ("chr:dwight-schrute", "chr:phillip-schrute", "parent_of", None, None, "B", ["src:101"], None),
 ("chr:angela-martin", "chr:phillip-schrute", "parent_of", None, None, "B", ["src:101"], None),
 ("chr:dwight-schrute-ii", "chr:dwight-schrute", "parent_of", None, None, "B", ["src:101"], None),
 ("chr:hedda-schrute", "chr:dwight-schrute", "parent_of", None, None, "B", ["src:101"], None),
 ("chr:dwight-schrute-i", "chr:dwight-schrute-ii", "parent_of", None, None, "C", ["src:101"], "Stránka uvádí dědečka Dwighta Schrute I; linie přes otce je odvozená z pořadí jmen."),
 ("chr:dwight-schrute", "chr:jeb-schrute", "sibling_of", None, None, "B", ["src:101"], None),
 ("chr:dwight-schrute", "chr:fannie-schrute", "sibling_of", None, None, "B", ["src:101"], None),
 ("chr:fannie-schrute", "chr:cameron", "parent_of", None, None, "B", ["src:101"], None),
 ("chr:dwight-schrute", "chr:mose-schrute", "cousin_of", None, None, "B", ["src:101"], None),
 ("chr:dwight-schrute", "chr:zeke-schrute", "cousin_of", None, None, "B", ["src:101"], "Mosův bratr."),
 ("chr:mose-schrute", "chr:zeke-schrute", "sibling_of", None, None, "B", ["src:101"], None),
 ("chr:dwight-schrute", "chr:heindl", "cousin_of", None, None, "B", ["src:101"], None),
]

COLLECTIONS = [
 {"id": "col:dundies", "title": "Dundies", "editorial": "Michaelovo soukromé předávání cen. Ceremonie v Chili's otevírá S2; poslední Michaelovy Dundies přicházejí těsně před jeho odchodem.",
  "items": [{"ref": "ep:s02e01", "order": 1, "text": "The Dundies. Gold standard Atlasu."}, {"ref": "gold:s02e01", "order": 2, "text": "Editorial Gold Standard."},
            {"ref": "ep:s07e21", "order": 3, "text": "Michael's Last Dundies."}, {"ref": "gag:dundies", "order": 4, "text": "Running gag."}],
  "evidence": [{"source": "src:075"}, {"source": "src:052"}, {"source": "src:105"}], "confidence": "B"},
 {"id": "col:jims-pranks", "title": "Jimovy žerty", "editorial": "Výběr doložených žertů, většinou na Dwighta. Žebříčky médií se liší; tady rozhoduje jen doložená epizoda.",
  "items": [{"ref": "ep:s01e01", "order": 1, "text": "Dwightova sešívačka v želé (TIME, Dunderpedia)."},
            {"ref": "ep:s01e03", "order": 2, "text": "Jim s Pam sestavují seznam absurdních nemocí (Dunderpedia)."},
            {"ref": "ep:s02e11", "order": 3, "text": "Dwightovy věci v automatu, pak pytlík niklů na peněženku (TIME, Office Ladies)."},
            {"ref": "ep:s02e21", "order": 4, "text": "Dwightův stůl přestěhovaný na pánské toalety, jak zazní v Dwightově seznamu stížností (Uproxx). Epizoda samotného žertu neověřena."},
            {"ref": "ep:s03e01", "order": 5, "text": "Gaydar ze Stamfordu, ve skutečnosti detektor kovů (TIME)."},
            {"ref": "ep:s03e14", "order": 6, "text": "Žert na Andyho s pomocí Pam (Wikipedia, Jim Halpert)."},
            {"ref": "ep:s05e11", "order": 7, "text": "Zabalený Dwightův stůl se vším na něm (CinemaBlend)."},
            {"ref": "ep:s06e24", "order": 8, "text": "Morseovka před Dwightem (Ranker)."},
            {"ref": "gag:jim-pranks-dwight", "order": 9, "text": "Running gag."}],
  "evidence": [{"source": "src:113"}, {"source": "src:114"}, {"source": "src:062"}, {"source": "src:119"}, {"source": "src:102"}, {"source": "src:117"}, {"source": "src:118"}],
  "confidence": "C", "note": "Výběr z mediálních žebříčků (T2/T3); zařazení do epizod mimo S2 neověřeno na epizodě."},
 {"id": "col:michaels-alter-egos", "title": "Michaelova alter ega", "editorial": "Persony, do kterých Michael utíká, když chce bavit, učit nebo zapůsobit.",
  "items": [{"ref": "ep:s02e01", "order": 1, "text": "Ping, krátce v The Dundies (Cheatsheet)."},
            {"ref": "ep:s03e09", "order": 2, "text": "Prison Mike (MovieWeb)."},
            {"ref": "ep:s05e01", "order": 3, "text": "Michael Klump (Cheatsheet)."},
            {"ref": "ep:s06e21", "order": 4, "text": "Date Mike (Cheatsheet)."},
            {"ref": "ep:s07e17", "order": 5, "text": "Michael Scarn v Threat Level Midnight (IMDb)."},
            {"ref": "chr:michael-scott", "order": 6, "text": "Další přezdívky z infoboxu Wikipedie bez doložené epizody: Michael the Magic, Blind Guy McSqueezy, Caleb Crawdad, Orville Tootenbacher; Cheatsheet zmiňuje i Mykonos a Spirose."}],
  "evidence": [{"source": "src:115"}, {"source": "src:116"}, {"source": "src:120"}, {"source": "src:100"}],
  "confidence": "C", "note": "Text stránky o Michaelovi persony nerozebírá; přiřazení k epizodám je z médií T2/T3."},
 {"id": "col:schrute-family", "title": "Rodina Schrutových", "editorial": "Rodokmen podle stránky o Dwightovi. Na obrazovce se objevují hlavně Mose a Zeke.",
  "items": [{"ref": "chr:dwight-schrute-i", "order": 1, "text": "Dědeček."}, {"ref": "chr:dwight-schrute-ii", "order": 2, "text": "Otec."},
            {"ref": "chr:hedda-schrute", "order": 3, "text": "Matka (Hedda)."}, {"ref": "chr:jeb-schrute", "order": 4, "text": "Bratr."},
            {"ref": "chr:fannie-schrute", "order": 5, "text": "Sestra."}, {"ref": "chr:cameron", "order": 6, "text": "Synovec, Fanniin syn."},
            {"ref": "chr:mose-schrute", "order": 7, "text": "Bratranec, objevuje se v seriálu."}, {"ref": "chr:zeke-schrute", "order": 8, "text": "Bratranec, Mosův bratr, objevuje se v seriálu."},
            {"ref": "chr:heindl", "order": 9, "text": "Bratranec."}, {"ref": "chr:gunther", "order": 10, "text": "Strýc."}, {"ref": "chr:girt", "order": 11, "text": "Strýc."},
            {"ref": "chr:shirley", "order": 12, "text": "Teta."}, {"ref": "chr:phillip-schrute", "order": 13, "text": "Syn Dwighta a Angely."},
            {"ref": "gag:mose", "order": 14, "text": "Running gag."}],
  "evidence": [{"source": "src:101"}], "confidence": "B"},
]
