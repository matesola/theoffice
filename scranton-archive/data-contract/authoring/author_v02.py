"""Authoring krok v0.2: zapise zdrojova data (data/source/*.jsonl) a prostorovy model.
Spousti se jednou; vystupy se pak validuji a renderuji nastroji v data-contract/tools."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from s2_sources import NEW_SOURCES
from s2_content import EPISODES, CONFLICTS
from gold_dundies import GOLD

ROOT = sys.argv[1]
SRC = os.path.join(ROOT, "data", "source")
os.makedirs(SRC, exist_ok=True)
TODAY = "2026-12-06"

def dump(name, rows):
    rows = sorted(rows, key=lambda r: r["id"])
    with open(os.path.join(SRC, name), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(rows)

def load_v01(name):
    p = os.path.join(ROOT, "archive", "v0.1-research", "data", name)
    return [json.loads(l) for l in open(p, encoding="utf-8")]

# ---------- sources ----------
sources = []
for r in load_v01("sources.jsonl"):
    t = r["tier"]
    tnote = None
    if "/" in t:
        tnote = f"původně {t}: smíšený zdroj, zařazeno konzervativně"; t = t.split("/")[-1]
    typ = "podcast" if "Office Ladies" in r["title"] else ("wiki" if r["title"].startswith(("Wikipedia", "Fandom")) else "article")
    sources.append({"id": r["id"], "tier": t, "type": typ, "title": r["title"], "url": r["url"],
                    "accessed": "2026-12-05", "note": (r.get("supports") or "") + (f" ({tnote})" if tnote else "")})
for sid, tier, typ, title, url, date in NEW_SOURCES:
    s = {"id": sid, "tier": tier, "type": typ, "title": title, "url": url, "accessed": TODAY}
    if date: s["published"] = date
    if typ == "podcast":
        s["extraction"] = "strojové shrnutí plného přepisu; časové kódy podle přepisu; doslovné ověření čeká"
    sources.append(s)
SRCIDS = {s["id"] for s in sources}

# ---------- seasons, episodes, versions ----------
seasons = [{"id": f"sea:s{n:02d}", "series": "ser:the-office-us", "number": n} for n in range(1, 10)]
eps, vers = [], []
for r in load_v01("episodes.jsonl"):
    r = dict(r); r.pop("evidence", None)
    r["evidence"] = [{"source": "src:001"}] if r["season"] == "sea:s02" else []
    r["series"] = "ser:the-office-us"
    eps.append(r)
STUBS = [
 ("s03e01","Gay Witch Hunt",None,"C"),("s03e10","A Benihana Christmas",None,"C"),("s04e05","Launch Party (Part 1)",None,"C"),
 ("s04e13","Dinner Party",None,"C"),("s06e03","The Promotion","src:023","A"),("s07e17","Threat Level Midnight",None,"C"),
 ("s09e01","New Guys",None,"C"),("s09e13","Junior Salesman",None,"C"),("s09e22","A.A.R.M. (Part 1)","src:038","C"),("s09e24","Finale (Part 1)","src:033","A"),("s09e25","Finale (Part 2)","src:033","A"),
]
for code, title, src, conf in STUBS:
    sea = int(code[1:3]); num = int(code[4:])
    eps.append({"id": f"ep:{code}", "series": "ser:the-office-us", "season": f"sea:s{sea:02d}", "number": num, "title": title,
                "stub": True, "confidence": conf, "evidence": [{"source": src}] if src else [],
                "note": "Pahýl pro referenční integritu; plný záznam vznikne v pracovním balíčku dané řady."})
SF_RUNTIME = {1:32,2:29,3:34,4:31,6:27,8:32,14:29,19:29,20:33,22:32}
for r in load_v01("episode_versions.jsonl"):
    r = dict(r)
    if r["type"] == "superfan":
        n = int(r["episode"][-2:])
        r["runtime_min"] = SF_RUNTIME.get(n)
        r["evidence"] = [{"source": "src:031"}, {"source": "src:081"}]
        r["release_date"] = None
        r["note"] = "Datum vydání Superfan S2 je rozporné (2021-04-25 vs 2021-07-18), viz rozpor cnf:superfan-s2-release."
        r["assembled_by"] = "per:dave-rogers"
    vers.append(r)
for n in range(1, 23):
    vers.append({"id": f"ver:s02e{n:02d}.dvd", "episode": f"ep:s02e{n:02d}", "type": "dvd", "runtime_min": None,
                 "note": "Universal, Region 1, vydáno 2006-09-12 [src:001]. Strukturu bonusů ověřit."})

# ---------- characters ----------
CH = {
 "michael-scott":("Michael Scott","steve-carell"),"dwight-schrute":("Dwight Schrute","rainn-wilson"),"jim-halpert":("Jim Halpert","john-krasinski"),
 "pam-beesly":("Pam Beesly","jenna-fischer"),"ryan-howard":("Ryan Howard","bj-novak"),"angela-martin":("Angela Martin","angela-kinsey"),
 "oscar-martinez":("Oscar Martinez","oscar-nunez"),"kevin-malone":("Kevin Malone","brian-baumgartner"),"stanley-hudson":("Stanley Hudson","leslie-david-baker"),
 "phyllis-lapin":("Phyllis Lapin","phyllis-smith"),"kelly-kapoor":("Kelly Kapoor","mindy-kaling"),"toby-flenderson":("Toby Flenderson","paul-lieberstein"),
 "creed-bratton":("Creed Bratton","creed-bratton"),"meredith-palmer":("Meredith Palmer","kate-flannery"),"devon-white":("Devon White","devon-abner"),
 "roy-anderson":("Roy Anderson","david-denman"),"darryl-philbin":("Darryl Philbin","craig-robinson"),"jan-levinson":("Jan Levinson","melora-hardin"),
 "todd-packer":("Todd Packer","david-koechner"),"bob-vance":("Bob Vance","robert-r-shafer"),"carol-stills":("Carol Stills","nancy-carell"),
 "katy-moore":("Katy Moore","amy-adams"),"hank-tate":("Hank Tate","hugh-dane"),"david-wallace":("David Wallace","andy-buckley"),
 "christian-client":("Christian","tim-meadows"),"ed-truck":("Ed Truck","ken-howard"),"billy-merchant":("Billy Merchant","marcus-york"),
 "sensei-ira":("Sensei Ira","lance-krall"),"gil":("Gil","tom-chick"),"sadiq":("Sadiq",None),"captain-jack":("Captain Jack","rob-riggle"),
 "brenda":("Brenda","brenda-withers"),"sasha-flenderson":("Sasha Flenderson","delaney-ruth-farrell"),"melissa-hudson":("Melissa Hudson","jazz-raycole"),
 "jake-palmer":("Jake Palmer","spencer-daniels"),"abby":("Abby","hayley-daniels"),"linda-drug-tester":("Linda (drug tester)","marilyn-brett"),
 "mose-schrute":("Mose Schrute","mike-schur"),
 "clark-green":("Clark Green","clark-duke"),
}
chars = []
people = {p["id"]: p for p in load_v01("people.jsonl")}
for slug, (name, actor) in CH.items():
    c = {"id": f"chr:{slug}", "name": name}
    if actor:
        c["portrayed_by"] = f"per:{actor}"
        pid = f"per:{actor}"
        if pid not in people:
            people[pid] = {"id": pid, "name": actor.replace("-", " ").title().replace("Bj ", "B. J. "), "roles": [{"role": "actor"}], "confidence": "B", "evidence": []}
    chars.append(c)
people["per:dave-rogers"] = {"id": "per:dave-rogers", "name": "Dave Rogers", "roles": [{"role": "editor"}, {"role": "director"}, {"role": "superfan_supervising_editor"}], "confidence": "A", "evidence": [{"source": "src:073"}]}
people["per:kent-zbornak"] = {"id": "per:kent-zbornak", "name": "Kent Zbornak", "roles": [{"role": "line_producer"}], "confidence": "A", "evidence": [{"source": "src:068"}]}
people["per:carey-bennett"] = {"id": "per:carey-bennett", "name": "Carey Bennett", "roles": [{"role": "costume_designer"}], "confidence": "A", "evidence": [{"source": "src:070"}]}
people["per:kim-ferry"] = {"id": "per:kim-ferry", "name": "Kim Ferry", "roles": [{"role": "hair_department_head"}], "confidence": "A", "evidence": [{"source": "src:061"}]}
for p in people.values():
    p.setdefault("evidence", []); p.setdefault("confidence", "B")

# ---------- locations ----------
locs = {l["id"]: l for l in load_v01("locations.jsonl")}
EXTRA_LOCS = [
 ("loc:scranton-business-park.lobby","Lobby (Hank's desk)","loc:scranton-business-park","zone","src:056"),
 ("loc:scranton-business-park.elevator","Elevator","loc:scranton-business-park","zone","src:059"),
 ("loc:scranton-business-park.stairwell","Stairwell","loc:scranton-business-park","zone","src:059"),
 ("loc:scranton-business-park.vance-refrigeration","Vance Refrigeration, Suite 210","loc:scranton-business-park","suite","src:059"),
 ("loc:scranton-business-park.hallway","Hallway","loc:scranton-business-park","zone","src:059"),
 ("loc:dm-scranton.roof","Roof","loc:scranton-business-park","exterior",None),
 ("loc:dm-warehouse.stairwell","Warehouse stairwell","loc:dm-warehouse","zone","src:066"),
 ("loc:dm-warehouse.darryl-office","Darryl's warehouse office","loc:dm-warehouse","room","src:066"),
 ("loc:chilis-scranton","Chili's (Scranton, in-universe)",None,"offsite","src:075"),
 ("loc:michael-condo","Michael's condo",None,"offsite","src:054"),
 ("loc:dojo","Dwight's dojo",None,"offsite","src:057"),
 ("loc:jim-house","Jim's house",None,"offsite","src:060"),
 ("loc:improv-class","Michael's improv class",None,"offsite","src:060"),
 ("loc:booze-cruise-boat","Booze cruise boat, Lake Wallenpaupack",None,"offsite","src:062"),
 ("loc:hospital","Hospital",None,"offsite","src:063"),
 ("loc:hooters","Hooters",None,"offsite","src:064"),
 ("loc:oscar-house","Oscar's house",None,"offsite","src:064"),
 ("loc:dm-corporate-nyc","Dunder Mifflin corporate, New York",None,"offsite","src:067"),
 ("loc:nyc-streets","New York streets",None,"offsite","src:067"),
 ("loc:hotel-convention","Hotel convention ballroom",None,"offsite","src:068"),
 ("loc:ice-rink","Ice rink",None,"offsite","src:069"),
 ("loc:rite-aid","Rite Aid",None,"offsite","src:069"),
 ("loc:sheriff-station","Sheriff's station",None,"offsite","src:070"),
 ("loc:prod.former-chilis-panorama-city","Former Chili's, Panorama City (filming)",None,"production_site","src:075"),
 ("loc:prod.pickwick-ice","Pickwick Ice, Burbank (filming)",None,"production_site","src:069"),
 ("loc:prod.long-beach-boat","Boat, Long Beach Harbor (filming)",None,"production_site","src:062"),
 ("loc:prod.hooters-burbank","Hooters Burbank, closed (filming)",None,"production_site","src:064"),
 ("loc:prod.sheraton","Sheraton hotel ballroom (filming)",None,"production_site","src:068"),
 ("loc:prod.van-nuys-courthouse","Van Nuys courthouse exterior (filming)",None,"production_site","src:070"),
 ("loc:prod.chandler-valley.stage-two","Stage Two behind warehouse (sheriff interiors)","loc:prod.chandler-valley","production_site","src:070"),
 ("loc:prod.writers-offices","Writers' offices above stairwell","loc:prod.chandler-valley","production_site","src:059"),
]
for i, n, p, k, s in EXTRA_LOCS:
    rec = {"id": i, "name": n, "parent": p, "kind": k, "layer": "production" if i.startswith("loc:prod") else "canon",
           "confidence": "B" if s else "C", "evidence": [{"source": s}] if s else []}
    locs[i] = rec
for l in locs.values():
    l.setdefault("layer", "production" if l["id"].startswith("loc:prod") else "canon")
    l.setdefault("confidence", "C"); l.setdefault("evidence", [])
    for k in ("valid_from", "valid_to"):
        pass
FILMED_AT = {
 "loc:chilis-scranton":"loc:prod.former-chilis-panorama-city","loc:ice-rink":"loc:prod.pickwick-ice","loc:booze-cruise-boat":"loc:prod.long-beach-boat",
 "loc:hooters":"loc:prod.hooters-burbank","loc:hotel-convention":"loc:prod.sheraton","loc:sheriff-station":"loc:prod.van-nuys-courthouse",
 "loc:dm-scranton":"loc:prod.chandler-valley","loc:dm-warehouse":"loc:prod.chandler-valley",
}
for k, v in FILMED_AT.items():
    locs[k]["filmed_at"] = v

# ---------- objects ----------
OBJ = {}
def obj(i, name, kind="prop", note=None, conf="B", src=None):
    OBJ[i] = {"id": i, "name": name, "kind": kind, "confidence": conf, "evidence": [{"source": src}] if src else []}
    if note: OBJ[i]["note"] = note
for o in ["obj:dundie","obj:teapot-jim-pam","obj:teapot-jim-pam.contents","obj:teapot-note","obj:michael-neon-sign","obj:herrs-chips","obj:froggy-101-stickers",
          "obj:local-notepads","obj:michael-carpet","obj:toby-desk-photo","obj:crew-names-props","obj:bank-desks","obj:toaster-oven","obj:yogurt-lid-medals",
          "obj:suggestion-box","obj:threat-level-midnight-script","obj:video-ipod","obj:oven-mitt","obj:foreman-grill","obj:complaint-box","obj:casino-tables"]:
    obj(o, o.split(":")[1].replace("-", " "))
NAMED = {
 "obj:dundie-bowler-hat":("Dundie: buřinka (Kelly)","src:052"),"obj:dundie-weightlifter":("Dundie: vzpěrač bez činky (Kevin)","src:052"),
 "obj:michael-blowup-doll":("Nafukovací panna s Michaelovou tváří","src:053"),"obj:packer-vanity-plate":("SPZ WLHUNG","src:053"),
 "obj:magic-8-ball-green":("Zelená kouzelná osmička se znakem dolaru","src:055"),"obj:michael-desk-billiards":("Minikulečník na Michaelově stole","src:053"),
 "obj:spencers-giant-pencil":("Obří tužka ze Spencer's","src:053"),"obj:olympiad-sign":("Nápis Games of the First Dunder Mifflin Olympiad","src:054"),
 "obj:michael-sebring":("Michaelův Chrysler Sebring kabriolet (pronajatý)","src:054"),"obj:cheese-pita":("Sýrová pita","src:055"),
 "obj:yellow-duck-jim":("Žlutá kachnička pod Jimovým monitorem","src:055"),"obj:dwight-hollow-book":("Dwightova vydlabaná kniha","src:055"),
 "obj:pdr-book":("Physicians' Desk Reference","src:074"),"obj:michael-two-head-costume":("Kostým se dvěma hlavami","src:056"),
 "obj:pumpkin":("Dýně (Devon)","src:056"),"obj:chilis-coupon":("Kupon do Chili's","src:056"),"obj:karate-rules-poster":("Plakát Desatero karate","src:057"),
 "obj:phyllis-disposable-camera":("Phyllisin jednorázový fotoaparát","src:057"),"obj:threat-level-midnight-poster":("Plakát Threat Level Midnight (kresby Grega Danielse)","src:058"),
 "obj:jim-pam-ipod":("iPod se sdílenými sluchátky","src:058"),"obj:michael-mouth-tie":("Kravata s ústy","src:058"),"obj:fitness-orb":("Fitness míč","src:059"),
 "obj:dwight-raise-binder":("Dwightovy desky k žádosti o přidání","src:059"),"obj:british-flag-michael":("Britská vlajka na Michaelově stole","src:059"),
 "obj:dm-sign-foam":("Cedule Dunder Mifflin z pěnové desky","src:059"),"obj:evite":("Evite pozvánka","src:060"),"obj:jim-bulletin-board":("Jimova nástěnka (voodoo panenka Roye)","src:060"),
 "obj:baby-ruth":("Tyčinky Baby Ruth","src:060"),"obj:christmas-tree-giant":("Obří vánoční stromek","src:061"),"obj:baby-jazz-poster":("Plakát s miminky hrajícími jazz","src:061"),
 "obj:angela-ornaments":("Angeliny ozdoby (plastový kompozit)","src:061"),"obj:captain-hat":("Kapitánská čepice","src:062"),
 "obj:vending-machine-dwight-items":("Dwightovy věci v automatu","src:062"),"obj:nickels-bag":("Pytlík niklů","src:062"),
 "obj:bubble-wrap-cast":("Sádra z bublinkové fólie","src:063"),"obj:durosport-6000":("Prism DuroSport-6000","src:063"),"obj:reception-sofa":("Sedačka na recepci","src:063"),
 "obj:fake-magic-thumb":("Falešný kouzelnický palec","src:064"),"obj:grape-soda":("Hroznová limonáda","src:064"),"obj:feather-duster":("Prachovka na kartotéce u Phyllis","src:064"),
 "obj:petty-cash-postit":("Pamin lísteček na Angelině monitoru","src:065"),"obj:jethro-tull-dvd":("Jethro Tull DVD box (výhra Rock 107)","src:065"),
 "obj:scranton-times":("Scranton Times","src:066"),"obj:packing-peanuts":("Vycpávkový polystyren","src:066"),"obj:forklift":("Vysokozdvižný vozík","src:066"),
 "obj:dwight-bobblehead":("Dwightův bobblehead (BobbleMaker)","src:067"),"obj:phyllis-teddy-bear":("Phyllisin obří medvěd","src:067"),
 "obj:wedding-guest-list":("Pamin seznam svatebních hostů","src:067"),"obj:worlds-best-boss-mug":("Hrnek World's Best Boss","src:064"),
 "obj:thermostat":("Termostat","src:068"),"obj:mussolini-printout":("Výtisk Mussoliniho projevu","src:068"),"obj:love-stamps":("Známky LOVE","src:068"),
 "obj:michael-safe":("Michaelova mini lednice, ve skutečnosti trezor","src:068"),"obj:better-scranton-mug":("Hrnek Together we build a better Scranton","src:068"),
 "obj:fundle-bundle-tape":("Kazeta Fundle Bundle","src:017"),"obj:uncle-sam-doll":("Panenka Strýčka Sama (účetní)","src:017"),
 "obj:corn-husk-doll-kit":("Pomůcky na panenky z kukuřičného šustí","src:017"),"obj:edward-r-meow":("Loutka Edward R. Meow","src:017"),
 "obj:dwight-stock-family-photo":("Dwightova fotobanková rodinná fotka","src:017"),"obj:pam-candy-dish":("Pamina miska s bonbony","src:017"),
 "obj:prepaid-calling-cards":("Předplacené telefonní karty","src:069"),"obj:james-dean-poster":("Plakát James Dean","src:069"),
 "obj:night-swept-cologne":("Kolínská Night Swept (smyšlená)","src:069"),"obj:penguins-jersey":("Dres Wilkes-Barre/Scranton Penguins","src:069"),
 "obj:joint":("Zbytek jointu","src:070"),"obj:coke-can":("Plechovka coly","src:070"),"obj:sheriff-uniform":("Šerifská uniforma","src:070"),
 "obj:brunettis-mug":("Žlutý hrnek Brunetti's","src:070"),"obj:plastic-fruit-vending":("Plastové ovoce na automatu","src:070"),
 "obj:security-badge-prank":("Dwightův prank odznak","src:071"),"obj:photoshopped-group-photo":("Fotomontáž kolektivu","src:071"),
 "obj:communicate-poster":("Tabule Communicate","src:071"),"obj:crew-name-plaques":("Plakety se jmény štábu","src:071"),
 "obj:mini-fridge-prize":("Mini lednice od Vance Refrigeration","src:072"),"obj:dwight-heirloom-tux":("Dwightův zděděný smoking","src:072"),
 "obj:coat-rack-umbrella":("Věšák a deštník (Pamin gag)","src:072"),
}
for i, (n, s) in NAMED.items():
    obj(i, n, src=s)
INV = [
 ("obj:copier","Kopírka","electronics","src:017","Často porouchaná; účetní stáli v Casino Night za ní"),
 ("obj:shredder","Skartovačka","electronics","src:017","Původní nefungovala, použita jiná"),
 ("obj:vending-machine","Automat (Herr's chipsy, plastové ovoce nahoře)","electronics","src:003",None),
 ("obj:refrigerator","Lednice v kuchyňce","electronics","src:064",None),
 ("obj:coat-rack","Věšák u recepce","furniture","src:069","Kabáty a svetry jako sezónní kontinuita"),
 ("obj:desk-standard","Pracovní stůl (bankovní, s credenzou, upravený)","furniture","src:003","Všechny stoly identické [src:065]"),
 ("obj:reception-desk","Recepční pult, zaoblený","furniture","src:018",None),
 ("obj:office-chair","Kancelářská židle","furniture",None,"Typ a barva neověřeny"),
 ("obj:filing-cabinet","Kartotéka","furniture","src:064","U Phyllisina stolu; Stanley u kartotéky [src:057]"),
 ("obj:accounting-partition","Přepážka v účetním shluku","furniture","src:017","Sklo nebo plast neověřeno; papír proti odleskům"),
 ("obj:computer","Počítač s internetem","electronics","src:008","Typ monitorů neověřen"),
 ("obj:desk-phone","Stolní telefon","electronics",None,"Model neověřen"),
 ("obj:mail-cart","Poštovní vozík","furniture","src:058",None),
 ("obj:ceiling-tile","Panel kazetového podhledu","decor","src:061",None),
 ("obj:fluorescent-fixture","Stropní zářivkové svítidlo","electronics","src:022",None),
 ("obj:window-backdrop","Tištěná okenní kulisa (sezónní varianty)","decor","src:062",None),
 ("obj:commitment-poster","Plakát Commitment","decor","src:061",None),
 ("obj:dog-poster","Plakát se psem Will love for food","decor","src:017",None),
 ("obj:reception-plaque","Plaketa za lampou na recepci","decor","src:070",None),
 ("obj:reception-lamp","Lampa na recepci","furniture","src:070",None),
 ("obj:reception-plant","Květina na recepci","decor","src:017","Objevuje se v průběhu řady"),
 ("obj:phyllis-knitting-basket","Košík na pletení u Phyllis","prop","src:061",None),
 ("obj:conference-table","Konferenční stůl (obvykle odstraněn)","furniture","src:070",None),
]
for i, n, k, src, note in INV:
    obj(i, n, kind=k, src=src, conf="B" if src else "C")
    if note: OBJ[i]["note"] = note
V01EV = {"obj:dundie":"src:011","obj:teapot-jim-pam":"src:037","obj:teapot-jim-pam.contents":"src:037","obj:teapot-note":"src:039","obj:michael-neon-sign":"src:003",
 "obj:herrs-chips":"src:003","obj:froggy-101-stickers":"src:003","obj:local-notepads":"src:044","obj:michael-carpet":"src:020","obj:toby-desk-photo":"src:017",
 "obj:crew-names-props":"src:016","obj:bank-desks":"src:003","obj:toaster-oven":"src:077","obj:yogurt-lid-medals":"src:054","obj:suggestion-box":"src:059",
 "obj:threat-level-midnight-script":"src:058","obj:video-ipod":"src:061","obj:oven-mitt":"src:061","obj:foreman-grill":"src:063","obj:complaint-box":"src:071","obj:casino-tables":"src:072"}
for i, sid in V01EV.items():
    OBJ[i]["evidence"] = [{"source": sid}]
for i in OBJ:
    if OBJ[i]["name"] == i.split(":")[1].replace("-", " "):
        OBJ[i]["note"] = "Popis v season-02/props.md (v0.1)"

# ---------- gags ----------
GAGS = {
 "gag:michael-song-parodies":"Michaelovy písňové parodie","gag:worlds-longest-engagement":"World's Longest Engagement (Pam a Roy)","gag:dundies":"Dundies",
 "gag:thats-what-she-said":"That's what she said","gag:todd-packer":"Todd Packer","gag:mose":"Mose Schrute","gag:jim-boredom-games":"Jimovy hry z nudy",
 "gag:dwight-michael-devotion":"Dwightova oddanost Michaelovi","gag:ryan-started-the-fire":"Ryan založil oheň","gag:jim-pranks-dwight":"Jimovy žerty na Dwighta",
 "gag:creed-mystery":"Creedova záhadnost","gag:assistant-regional-manager":"Asistent (regionálního manažera)","gag:dwight-martial-arts":"Dwightova bojová umění",
 "gag:threat-level-midnight":"Threat Level Midnight","gag:michael-jan":"Michael a Jan","gag:dwight-angela-secret":"Tajný vztah Dwight a Angela",
 "gag:scrantonicity":"Scrantonicity","gag:party-planning-committee":"Party Planning Committee","gag:teapot":"Konvice a lístek","gag:yankee-swap":"Yankee Swap",
 "gag:never-give-up":"Nikdy se nevzdávej","gag:michael-needs-attention":"Michael potřebuje pozornost","gag:oscar-gil":"Oscar a Gil","gag:kelly-talks":"Kelly mluví bez přestání",
 "gag:alpha-womb":"Alfa děloha","gag:bob-vance-vance-refrigeration":"Bob Vance, Vance Refrigeration","gag:thermostat-war":"Válka o termostat",
 "gag:michael-wants-family":"Michael chce rodinu","gag:dwight-volunteer-sheriff":"Dwight dobrovolný šerif","gag:jinx":"Jinx","gag:angela-babies-poster":"Angelin plakát s miminky",
}
gags = [{"id": k, "name": v, "layer": "canon", "confidence": "C", "evidence": [],
         "note": "Pojmenování a příslušnost epizod: redakční (interpretation), výskyty k ověření na epizodách."} for k, v in GAGS.items()]

# ---------- annotations, episode content, relations ----------
anns, ep_content, rels, apps = [], [], [], []
def add_anns(code, lst):
    for i, a in enumerate(lst, 1):
        r = {"id": f"ann:{code}.{i:03d}", "episode": f"ep:{code}", "kind": a["kind"], "text": a["text"], "layer": a["layer"],
             "confidence": a["confidence"], "evidence": [{"source": a["source"], **({"locator": a["locator"]} if a["locator"] else {})}]}
        if a["locator"] and a["locator"].startswith("ep "):
            r["timecode"] = {"version": "ver:unknown", "raw": a["locator"], "note": "čas z epizody, jak ho citují hostitelky; verze neurčena"}
        anns.append(r)
for code, e in EPISODES.items():
    lst = e["ann"] if code != "s02e01" else GOLD["ann"]
    add_anns(code, lst)
    ep_content.append({"id": f"epc:{code}", "episode": f"ep:{code}", "layer": "interpretation", "confidence": "B",
        "evidence": [{"source": "src:001"}] + ([{"source": "src:075"}] if code == "s02e01" else []),
        "summary": e["summary"], "subplots": e["subplots"], "key_events": e["events"], "characters": e["chars"], "locations": e["locs"],
        "props": e["props"], "gags": e["gags"],
        "note": "Autorský souhrn redakce Atlasu podle synopsí a podcastů; nutná kontrola proti epizodě (T0)."})
    for j, (tgt, why) in enumerate(e["related"], 1):
        rels.append({"id": f"rel:{code}.{j:02d}", "from": f"ep:{code}", "to": tgt, "type": "related", "reason": why, "layer": "interpretation", "confidence": "C", "evidence": []})
    for j, (tgt, why) in enumerate(e["callbacks"], 1):
        rels.append({"id": f"rel:{code}.cb{j:02d}", "from": f"ep:{code}", "to": tgt, "type": "callback", "reason": why, "layer": "canon", "confidence": "C", "evidence": []})
    for p in e["props"]:
        apps.append({"id": f"app:{code}.{p.split(':')[1]}", "object": p, "episode": f"ep:{code}", "confidence": "B" if OBJ.get(p, {}).get("evidence") else "C", "evidence": OBJ.get(p, {}).get("evidence", [])})

gold = {"id": "gold:s02e01", "episode": "ep:s02e01", "layer": "interpretation", "confidence": "B", "evidence": [{"source": "src:052"}, {"source": "src:075"}],
        "logline": GOLD["logline"], "why_it_matters": GOLD["why_it_matters"], "beats_note": GOLD["beats_note"], "beats": [{"segment": a, "text": b, "where": c} for a, b, c in GOLD["beats"]],
        "awards": [{"recipient": a, "award": b, "source": c, "confidence": d} for a, b, c, d in GOLD["awards"]],
        "versions": [{"version": a, "label": b, "detail": c, "source": d} for a, b, c, d in GOLD["versions"]],
        "location_mapping": [{"layer": a, "text": b, "confidence": c} for a, b, c in GOLD["production_offsite"]], "open_questions": GOLD["open"]}

conflicts = []
for i, (topic, variants) in enumerate(CONFLICTS, 1):
    cid = ["cnf:ensemble-promotion", "cnf:fire-shoot-date", "cnf:superfan-s2-release", "cnf:dundies-mambo-instrument"][i - 1]
    conflicts.append({"id": cid, "topic": topic, "status": "open", "variants": [{"source": s, "claim": c} for s, c in variants]})
conflicts.append({"id": "cnf:chandler-set-placement", "topic": "Kde v budově Chandler Valley stál set kanceláře", "status": "open",
                  "variants": [{"source": "src:007", "claim": "soundstage"}, {"source": "src:002", "claim": "kancelář ve 2. patře (možná S1)"},
                               {"source": "src:061", "claim": "hala bez oken s falešnými okny a kulisami"}]})

# ---------- claims carry over + new spatial claims ----------
claims = load_v01("claims.jsonl")
NEWC = [
 ("loc:dm-scranton","ceiling","drop_ceiling_tiles","production","B","src:061","Stromek shazoval stropní panely"),
 ("loc:dm-scranton","exterior_windows","fake_with_printed_backdrops","production","B","src:061",None),
 ("loc:dm-scranton.conference","talking_head_backdrop","printed_window_backdrop_swapped_by_season","production","B","src:062",None),
 ("loc:dm-scranton.conference","talking_head_orientation_rule","future_outside_face_window","production","B","src:071","Pravidlo Randalla Einhorna"),
 ("loc:dm-scranton.michael-office","window_view","blurry_fake_view","production","B","src:057",None),
 ("loc:dm-scranton.restrooms","side_door","likely_utility_closet","production","C","src:057",None),
 ("loc:dm-scranton.bullpen.pod-accounting","partition",True,"canon","B","src:017","Jediný shluk s přepážkou"),
 ("loc:dm-scranton.bullpen","desks_identical",True,"production","B","src:065",None),
 ("loc:dm-scranton.bullpen.ws-meredith","adjacent_to","chr:creed-bratton","canon","B","src:056","Kulisa s mezerou do greenroomu"),
 ("loc:dm-scranton.kitchen","has","refrigerator","canon","B","src:064",None),
 ("loc:dm-scranton.break-room","has","vending_machine","canon","B","src:053",None),
 ("loc:scranton-business-park.elevator","mechanism","box_with_cable_pulled_door","production","B","src:059",None),
 ("loc:dm-scranton","walls","thin_drywall","production","B","src:059",None),
 ("loc:dm-scranton.annex","has_doors",True,"production","C","src:059",None),
 ("loc:dm-scranton","thermostat_setpoint_f","64-65","production","B","src:068","Kvůli Carellovi v obleku"),
 ("loc:dm-scranton.reception","furniture","sofa","canon","B","src:063",None),
 ("loc:dm-scranton.conference","table_usually_absent",True,"canon","B","src:070","Stůl jen v Performance Review a Drug Testing"),
 ("ser:the-office-us","broadcast_runtime","21:35","production","B","src:073",None),
]
n0 = len(claims)
for i, (s, p, o, layer, conf, src, note) in enumerate(NEWC, 1):
    r = {"id": f"clm:{n0+i:06d}", "subject": s, "predicate": p, "object": o, "layer": layer, "confidence": conf,
         "evidence": [{"source": src}], "added": TODAY}
    if note: r["note"] = note
    claims.append(r)
for c in claims:
    if c["subject"] == "chr:michael-scott" and c["object"] == "loc:dm-scranton.bullpen.pod-sales-a":
        c["object"] = "loc:dm-scranton.bullpen.ws-jim"
    if c["subject"] == "chr:jim-halpert" and c["object"] == "loc:dm-scranton.bullpen.pod-sales-a":
        c["object"] = "loc:dm-scranton.bullpen.ws-jim"
    if c["subject"] == "chr:dwight-schrute" and c["object"] == "loc:dm-scranton.bullpen.pod-sales-a":
        c["object"] = "loc:dm-scranton.bullpen.ws-dwight"
    if c["object"] == "sea:s09":
        pass
# ws for jim/dwight/pam etc.
WS = [("ws-jim","Jim's desk","pod-sales-a"),("ws-dwight","Dwight's desk","pod-sales-a"),("ws-phyllis","Phyllis's desk","pod-sales-b"),("ws-stanley","Stanley's desk","pod-sales-b"),
      ("ws-angela","Angela's desk","pod-accounting"),("ws-oscar","Oscar's desk","pod-accounting"),("ws-kevin","Kevin's desk","pod-accounting"),
      ("ws-creed","Creed's desk","pod-creed-devon"),("ws-devon","Devon's desk","pod-creed-devon")]
for slug, name, pod in WS:
    i = f"loc:dm-scranton.bullpen.{slug}"
    locs[i] = {"id": i, "name": name, "parent": f"loc:dm-scranton.bullpen.{pod}", "kind": "workstation", "layer": "canon", "confidence": "B", "evidence": []}
locs["loc:dm-scranton.reception.ws-pam"] = {"id": "loc:dm-scranton.reception.ws-pam", "name": "Reception desk (Pam)", "parent": "loc:dm-scranton.reception", "kind": "workstation", "layer": "canon", "confidence": "A", "evidence": [{"source": "src:003"}]}
locs["loc:dm-scranton.michael-office.ws-michael"] = {"id": "loc:dm-scranton.michael-office.ws-michael", "name": "Michael's desk", "parent": "loc:dm-scranton.michael-office", "kind": "workstation", "layer": "canon", "confidence": "A", "evidence": [{"source": "src:010"}]}
locs["loc:dm-scranton.hallway-closet"] = {"id": "loc:dm-scranton.hallway-closet", "name": "Hallway closet (later Ryan's office)", "parent": "loc:scranton-business-park", "kind": "room", "layer": "canon", "confidence": "B", "evidence": [{"source": "src:057"}]}

# ---------- occupancy (historical configuration) ----------
OCC = [
 ("pam-beesly","reception.ws-pam","s02e01",None,"A","src:003"),("jim-halpert","bullpen.ws-jim","s02e01",None,"A","src:003"),
 ("dwight-schrute","bullpen.ws-dwight","s02e01",None,"B","src:018"),("phyllis-lapin","bullpen.ws-phyllis","s02e01",None,"B","src:018"),
 ("stanley-hudson","bullpen.ws-stanley","s02e01",None,"B","src:018"),("angela-martin","bullpen.ws-angela","s02e01",None,"B","src:017"),
 ("kevin-malone","bullpen.ws-kevin","s02e01",None,"B","src:017"),("oscar-martinez","bullpen.ws-oscar","s02e01",None,"B","src:054"),
 ("creed-bratton","bullpen.ws-creed","s02e01",None,"B","src:056"),("devon-white","bullpen.ws-devon","s02e01","s02e05","B","src:056"),
 ("meredith-palmer","bullpen.ws-meredith","s02e01",None,"B","src:010"),("kelly-kapoor","annex.ws-kelly","s02e01",None,"A","src:009"),
 ("toby-flenderson","annex.ws-toby","s02e01",None,"A","src:009"),("ryan-howard","annex.ws-ryan","s02e01",None,"C","src:009"),
 ("michael-scott","michael-office.ws-michael","s02e01",None,"A","src:010"),
 ("michael-scott","bullpen.ws-jim","s02e14","s02e14","A","src:019"),("jim-halpert","annex.ws-vacant","s02e14","s02e14","A","src:014"),
]
occ = []
for ch, ws, f, t, conf, src in OCC:
    r = {"id": f"occ:{ch}.{f}", "character": f"chr:{ch}", "workstation": f"loc:dm-scranton.{ws}", "valid_from": f"ep:{f}",
         "valid_to": f"ep:{t}" if t else "ep:s02e22", "confidence": conf, "evidence": [{"source": src}], "layer": "canon"}
    if not t:
        r["note"] = "Platnost uzavřena koncem S2 jen proto, že další řady nejsou zpracovány."
    occ.append(r)

# ---------- layout + placements (scene interface) ----------
layouts = [{"id": "layout:s02", "label": "Dunder Mifflin Scranton, 2. řada", "valid_from": "ep:s02e01", "valid_to": "ep:s02e22",
            "shell": "shell:s02", "scene_file": "visual-reconstruction/spatial-model-s02.json", "confidence": "D",
            "note": "Geometrie je rekonstrukce (D). Topologické vazby mají vlastní tvrzení.", "evidence": [{"source": "src:004"}]}]
placements = []
for slug, *_ in WS + [("ws-pam",), ("ws-michael",)]:
    pass
SCENE_NODES = ["ws-pam","ws-jim","ws-dwight","ws-phyllis","ws-stanley","ws-angela","ws-oscar","ws-kevin","ws-creed","ws-devon","ws-meredith","ws-kelly","ws-toby","ws-ryan","ws-vacant","ws-michael"]
for n in SCENE_NODES:
    loc = [l for l in locs if l.endswith("." + n)][0]
    placements.append({"id": f"plc:s02.{n}", "layout": "layout:s02", "subject": loc, "transform_ref": f"node:{n}",
                       "valid_from": "ep:s02e01", "valid_to": "ep:s02e22", "confidence": "D", "evidence": []})

series=[{"id":"ser:the-office-us","title":"The Office (US)","network":"org:nbc","seasons":9,"episodes_total":201,"confidence":"A","evidence":[{"source":"src:033"}]}]
TIER = {x["id"]: x["tier"] for x in sources}
def demote(rs):
    for r in rs:
        if (r.get("layer") == "canon" or r["id"].startswith(("clm:", "ann:"))) and r.get("confidence") == "A" and not any(TIER.get(e["source"]) in ("T0","T1") for e in r.get("evidence", [])):
            r["confidence"] = "B"; r["note"] = ((r.get("note") or "") + " Sníženo z A na B pravidlem v0.2: chybí zdroj T0/T1.").strip()
demote(claims); demote(occ); demote(list(locs.values())); demote(anns)
XNOTE = {"ann:s02e04.002":"cnf:fire-shoot-date","ann:s02e04.003":"cnf:fire-shoot-date","ann:s02e22.012":"cnf:ensemble-promotion","ann:s02e01.021":"cnf:dundies-mambo-instrument"}
for a in anns:
    if a["id"] in XNOTE:
        a["subjects"] = [XNOTE[a["id"]]]
counts = {"series.jsonl": dump("series.jsonl", series), "sources.jsonl": dump("sources.jsonl", sources), "seasons.jsonl": dump("seasons.jsonl", seasons), "episodes.jsonl": dump("episodes.jsonl", eps),
 "episode_versions.jsonl": dump("episode_versions.jsonl", vers), "characters.jsonl": dump("characters.jsonl", chars),
 "people.jsonl": dump("people.jsonl", list(people.values())), "locations.jsonl": dump("locations.jsonl", list(locs.values())),
 "objects.jsonl": dump("objects.jsonl", list(OBJ.values())), "appearances.jsonl": dump("appearances.jsonl", apps),
 "gags.jsonl": dump("gags.jsonl", gags), "annotations.jsonl": dump("annotations.jsonl", anns), "episode_content.jsonl": dump("episode_content.jsonl", ep_content),
 "relations.jsonl": dump("relations.jsonl", rels), "conflicts.jsonl": dump("conflicts.jsonl", conflicts), "claims.jsonl": dump("claims.jsonl", claims),
 "occupancy.jsonl": dump("occupancy.jsonl", occ), "layouts.jsonl": dump("layouts.jsonl", layouts), "placements.jsonl": dump("placements.jsonl", placements),
 "gold.jsonl": dump("gold.jsonl", [gold]),
}
webs = load_v01("webisodes.jsonl")
counts["webisode_series.jsonl"] = dump("webisode_series.jsonl", webs)
print(json.dumps(counts, indent=1))
