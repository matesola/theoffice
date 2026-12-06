"""Authoring krok v0.4 (WO005). Spousti se po author_v02.py a author_v03.py.
python3 -I data-contract/authoring/author_v04.py <koren-archivu>"""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v04_catalog import CAT, SEASON_SRC
from v04_content import SOURCES, V2, S3_ANN, S3_BEATS, S3_OPENQ, NEW_PEOPLE, NEW_CHARS, DEPTH
from v04_chrono import *
from v04_collections import EXPAND, NEW as NEW_COLS
from v03_content import OFFSET, ORGS

ROOT = sys.argv[1]
SRC = os.path.join(ROOT, "data", "source")
TODAY = "2026-12-06"
METHOD = "Druhé čtení plného přepisu s požadavkem na časový kód (WO005); citace se neukládají."

def load(n):
    p = os.path.join(SRC, n)
    return [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
def dump(n, rows):
    rows = sorted(rows, key=lambda r: r.get("id", ""))
    with open(os.path.join(SRC, n), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
def ev(lst): return [{"source": s, **({"locator": l} if l else {})} for s, l in lst]
def addsrc(r, ss):
    have = {e["source"] for e in r.setdefault("evidence", [])}
    for s in ss:
        if s not in have: r["evidence"].append({"source": s}); have.add(s)
LAYER = {"continuity": "canon", "culture": "canon", "music": "canon", "trivia": "trivia"}

# ---- zdroje
src = load("sources.jsonl"); have = {r["id"] for r in src}
for r in SOURCES:
    r = dict(r); note = r.pop("note", None)
    if note: r["license_note"] = note
    if r["id"] not in have: src.append(r)
for r in src:
    if r["id"] == "src:104":
        r["license_note"] = "Přečteny části 0 až 200 000 znaků (v0.4)."
dump("sources.jsonl", src)
tier = {r["id"]: r["tier"] for r in src}

# ---- overeni zbytku S1/S2
anns = load("annotations.jsonl"); byid = {a["id"]: a for a in anns}
stat = {"C": 0, "P": 0, "N": 0, "X": 0}
for aid, (st, loc, txt) in V2.items():
    a = byid[aid]; stat[st] += 1
    t1 = [e for e in a["evidence"] if tier.get(e["source"]) == "T1"]
    against = t1[0]["source"]
    if loc:
        t1[0]["locator"] = loc
    if txt: a["text"] = txt
    if st == "C": a["confidence"] = "A"
    elif a["confidence"] in ("A", "X", "C"): a["confidence"] = "B"
    a["verification"] = {"status": st, "against": against, "method": METHOD, "date": TODAY}
# S3 anotace
nxt = {}
for a in anns:
    nxt[a["episode"]] = max(nxt.get(a["episode"], 0), int(a["id"].rsplit(".", 1)[1]))
for code, kind, text, evl, conf, subj in S3_ANN:
    e = "ep:" + code; nxt[e] = nxt.get(e, 0) + 1
    r = {"id": f"ann:{code}.{nxt[e]:03d}", "episode": e, "kind": kind, "text": text, "layer": LAYER.get(kind, "production"),
         "confidence": conf, "evidence": ev(evl), "added": TODAY}
    if subj: r["subjects"] = subj
    anns.append(r)
dump("annotations.jsonl", anns)

# ---- katalog epizod
eps = load("episodes.jsonl"); eid = {x["id"]: x for x in eps}
for s, rows in CAT.items():
    for nos, title, dirs, wrs, air, codes, viewers, syn in rows:
        ns = [int(x) for x in nos.split("/")]
        cs = codes.split("/")
        ds = [d.strip() for d in dirs.split(";")]; ws = [w.strip() for w in wrs.split(";")]
        for k, n in enumerate(ns):
            i = f"ep:s{s:02d}e{n:02d}"
            r = eid.get(i) or {"id": i}
            r.update({"series": "ser:the-office-us", "season": f"sea:s{s:02d}", "number": n, "overall_number": OFFSET[s] + n, "title": title,
                      "air_date": air, "directors": [ds[min(k, len(ds) - 1)]], "writers": [x.strip() for x in ws[min(k, len(ws) - 1)].split(" & ")],
                      "production_code": cs[k] if k < len(cs) else None, "synopsis": syn, "confidence": "B"})
            if viewers is not None: r["viewers_us_m"] = viewers
            if len(ns) > 1:
                r["part"] = k + 1
                r["combined_with"] = f"ep:s{s:02d}e{ns[1 - k]:02d}"
                if len(ds) > 1 or len(ws) > 1:
                    r["note"] = "Režie a scénář se liší po dílech; přiřazení podle pořadí v tabulce řady."
            r.pop("stub", None)
            addsrc(r, [SEASON_SRC[s]])
            if i not in eid: eps.append(r); eid[i] = r
# S1 a S2: divaci z dossieru na katalogovy zaznam
epc = load("episode_content.jsonl"); cmap = {c["episode"]: c for c in epc}
for x in eps:
    c = cmap.get(x["id"])
    if c and c.get("viewers_us_m") and "viewers_us_m" not in x:
        x["viewers_us_m"] = c["viewers_us_m"]
assert len(eps) == 201, len(eps)
dump("episodes.jsonl", eps)

# ---- S3 dossiery
NAMES = {"Michael": "chr:michael-scott", "Dwight": "chr:dwight-schrute", "Jim": "chr:jim-halpert", "Pam": "chr:pam-beesly", "Andy": "chr:andy-bernard",
         "Karen": "chr:karen-filippelli", "Ryan": "chr:ryan-howard", "Oscar": "chr:oscar-martinez", "Jan": "chr:jan-levinson", "Angela": "chr:angela-martin",
         "Kelly": "chr:kelly-kapoor", "Toby": "chr:toby-flenderson", "Creed": "chr:creed-bratton", "Phyllis": "chr:phyllis-lapin", "Stanley": "chr:stanley-hudson",
         "Kevin": "chr:kevin-malone", "Meredith": "chr:meredith-palmer", "Darryl": "chr:darryl-philbin", "Roy": "chr:roy-anderson", "Josh": "chr:josh-porter",
         "Tony": "chr:tony-gardner", "Martin": "chr:martin-nash", "Carol": "chr:carol-stills", "Wallace": "chr:david-wallace", "Packer": "chr:todd-packer",
         "Bob": "chr:bob-vance", "Ed Truck": "chr:ed-truck"}
for nos, title, dirs, wrs, air, codes, viewers, syn in CAT[3]:
    ns = [int(x) for x in nos.split("/")]
    for n in ns:
        i = f"epc:s03e{n:02d}"
        chars = sorted({v for k, v in NAMES.items() if re.search(r"\b" + k, syn)})
        locs = ["loc:dm-scranton"] + (["loc:dm-stamford"] if "Stamford" in syn else [])
        c = {"id": i, "episode": f"ep:s03e{n:02d}", "layer": "interpretation", "confidence": "B", "evidence": [{"source": "src:121"}],
             "summary": syn, "subplots": [], "key_events": [], "characters": chars, "locations": locs, "props": [], "gags": [],
             "note": "Souhrn přeložen a zkrácen z tabulky řady; postavy odvozeny ze jmen v souhrnu.", "added": TODAY}
        if viewers is not None: c["viewers_us_m"] = viewers
        if n in S3_BEATS:
            c["beats"] = [{"text": t, "source": s_, "confidence": "B"} for t, s_ in S3_BEATS[n]]
            addsrc(c, [s_ for _, s_ in S3_BEATS[n]])
        if n in S3_OPENQ: c["open_questions"] = S3_OPENQ[n]
        cmap[c["episode"]] = c
c11 = cmap.get("ep:s02e11")
if c11 and c11.get("open_questions"):
    c11["open_questions"] = ["Rozsah natáčecí noci: Wikipedia 18 až 6 h, deník Angely 14:30 až 5 h (cnf:booze-cruise-shoot-hours)."]
dump("episode_content.jsonl", list(cmap.values()))

# ---- lide a postavy
ppl = load("people.jsonl"); pid = {p["id"] for p in ppl}
for i, nm in NEW_PEOPLE:
    if i not in pid: ppl.append({"id": i, "name": nm, "roles": [{"role": "herec"}], "confidence": "B", "evidence": [{"source": "src:135"}]})
dump("people.jsonl", ppl)
chars = load("characters.jsonl"); chid = {c["id"]: c for c in chars}
for i, nm, per in NEW_CHARS:
    if i not in chid:
        r = {"id": i, "name": nm}
        if per: r["portrayed_by"] = per
        chars.append(r); chid[i] = r
for i, d in DEPTH.items():
    c = chid[i]
    for k in ("personality", "career", "relations_text"):
        if d.get(k): c[k] = d[k]
    for k in ("family", "signature", "hobbies", "key_episodes", "gags"):
        if d.get(k): c[k] = d[k]
    c["confidence"] = "B"; c["layer"] = "canon"; addsrc(c, d["src"])
chid["chr:michael-scott"]["summary"] = ("Regionální manažer scrantonské pobočky, který chce být hlavně oblíbený. Začínal jako obchodník a v letech 1996 a 1997 byl Top Salesman. "
    "V S5 odchází a zakládá Michael Scott Paper Company, kterou Dunder Mifflin odkoupí, a on se vrací. V Garage Sale se zasnoubí s Holly a v Goodbye, Michael s ní odchází do Colorada; "
    "ve finále se vrací jako Dwightův svědek.")
addsrc(chid["chr:michael-scott"], ["src:125"])
chid["chr:dwight-schrute"]["summary"] = ("Asistent regionálního manažera, prodejce a farmář na řepné farmě. V S2 vyhraje Salesman of the Year, v S7 je krátce úřadujícím manažerem "
    "a v Livin' the Dream se stává regionálním manažerem. Tajný vztah s Angelou se rozpadne ve Fun Run, obnoví se ve Weight Loss; v A.A.R.M. se dozví, že Phillip je jeho syn, "
    "a ve finále si Angelu bere. V S9 umírá teta Shirley a rodina řeší její farmu.")
addsrc(chid["chr:dwight-schrute"], ["src:127", "src:128"])
chid["chr:jim-halpert"]["summary"] = ("Prodejce, jehož žerty míří hlavně na Dwighta. Po Casino Night odchází do Stamfordu a po sloučení se vrací jako číslo dvě. V S6 je spolumanažerem, "
    "v The Manager and the Salesman se vrací k prodeji. V S9 spoluzakládá sportovní firmu (Athlead) a v Livin' the Dream se stává Dwightovým asistentem. Pam si bere v Niagara, "
    "ve finále spolu odcházejí do Austinu.")
addsrc(chid["chr:jim-halpert"], ["src:124", "src:127", "src:129"])
chid["chr:andy-bernard"]["portrayed_by"] = chid["chr:andy-bernard"].get("portrayed_by", "per:ed-helms")
dump("characters.jsonl", chars)

# ---- udalosti
evts = load("events.jsonl"); eby = {e["id"]: e for e in evts}
for i, ch in EVT_FIX.items():
    e = eby[i]
    for k, v in ch.items():
        if k == "add_src": addsrc(e, v)
        else: e[k] = v
for i, ep_, t, p, subj, cf, ss, nt, extra in EVT_NEW:
    if i in eby: continue
    e = {"id": i, "episode": ep_, "title": t, "layer": "canon", "confidence": cf, "evidence": [{"source": s} for s in ss]}
    if p: e["participants"] = p
    if subj: e["subjects"] = subj
    if nt: e["note"] = nt
    e.update(extra)
    evts.append(e); eby[i] = e
dump("events.jsonl", evts)

# ---- zamestnani
emp = load("employment.jsonl"); mby = {e["id"]: e for e in emp}
for i, ch in EMP_FIX.items():
    e = mby[i]
    for k, v in ch.items():
        if k == "add_src": addsrc(e, v)
        else: e[k] = v
for i, ch_, o, br, ro, vf, vt, cf, ss, nt in EMP_NEW:
    if i in mby: continue
    emp.append({k: v for k, v in {"id": i, "character": ch_, "org": ORGS[o], "branch": br, "role": ro, "valid_from": vf, "valid_to": vt,
        "layer": "canon", "confidence": cf, "evidence": [{"source": s} for s in ss], "note": nt}.items() if v is not None})
dump("employment.jsonl", emp)

# ---- vztahy
rels = load("relations.jsonl"); rby = {r["id"]: r for r in rels}
for i, ch in REL_FIX.items():
    r = rby[i]
    for k, v in ch.items():
        if k == "add_src": addsrc(r, v)
        else: r[k] = v
n0 = max(int(r["id"].split(".")[1]) for r in rels if r["id"].startswith("rel:chr."))
for k, (a, b, ty, vf, vt, cf, ss, why) in enumerate(CREL_NEW, n0 + 1):
    r = {"id": f"rel:chr.{k:03d}", "from": a, "to": b, "type": ty, "layer": "canon", "confidence": cf, "evidence": [{"source": s} for s in ss]}
    if vf: r["valid_from"] = vf
    if vt: r["valid_to"] = vt
    if why: r["reason"] = why
    if r["id"] not in rby: rels.append(r)
dump("relations.jsonl", rels)

# ---- rozpory
cnf = load("conflicts.jsonl"); cby = {c["id"]: c for c in cnf}
for i, res in CNF_RESOLVE.items():
    cby[i]["status"] = "resolved"; cby[i]["resolution"] = res
    cby[i]["variants"][0]["claim"] = "leden (Greg Daniels; čas děje, ne natáčení)"
for c in NEW_CONFLICTS:
    if c["id"] not in cby: cnf.append(c)
dump("conflicts.jsonl", cnf)

# ---- tvrzeni o vlastnictvi
cl = load("claims.jsonl"); have = {c["id"] for c in cl}
for k, (sub, pred, obj, vf, vt, cf, ss) in enumerate(OWN_CLAIMS, 901):
    i = f"clm:{k:06d}"
    if i in have: continue
    r = {"id": i, "subject": sub, "predicate": pred, "object": obj, "layer": "canon", "confidence": cf, "evidence": [{"source": s} for s in ss], "added": TODAY}
    if vf: r["valid_from"] = vf
    if vt: r["valid_to"] = vt
    cl.append(r)
dump("claims.jsonl", cl)

# ---- S3 historicke konfigurace (bez geometrie)
lay = load("layouts.jsonl"); lid = {l["id"] for l in lay}
for l in [
 {"id": "layout:s03-stamford-era", "label": "Scranton S3 před sloučením (Jim ve Stamfordu)", "valid_from": "ep:s03e01", "valid_to": "ep:s03e07", "shell": "shell:s02",
  "layer": "production", "confidence": "B", "evidence": [{"source": "src:121"}, {"source": "src:138", "locator": "pod 00:04:51"}],
  "note": "Stejný set jako S2. Ryan sedí na Jimově bývalém místě (doloženo k The Merger, začátek nedoložen). Bez prostorového modelu."},
 {"id": "layout:s03-merged", "label": "Scranton po sloučení se Stamfordem", "valid_from": "ep:s03e08", "valid_to": "ep:s03e25", "shell": "shell:s02",
  "layer": "production", "confidence": "B", "evidence": [{"source": "src:138", "locator": "pod 00:04:51"}],
  "note": "Ostrůvky se rozšiřují ze dvou na tři místa. Geometrie se bez snímkové inventury nemění; prostorový model S3 neexistuje."},
]:
    if l["id"] not in lid: lay.append(l)
dump("layouts.jsonl", lay)
lst = load("location_states.jsonl"); sid = {x["id"] for x in lst}
for x in [
 {"id": "lst:s03.pod-capacity", "location": "loc:dm-scranton.bullpen", "attribute": "pod_capacity", "value": 3, "valid_from": "ep:s03e08", "valid_to": "ep:s03e25",
  "layer": "production", "confidence": "B", "evidence": [{"source": "src:138", "locator": "pod 00:04:51"}], "note": "V S2 dvoumístné ostrůvky."},
 {"id": "lst:s03.stamford-filming", "location": "loc:dm-stamford", "attribute": "filmed_separately", "value": "jiné dny a jiné zvukové scény než Scranton",
  "valid_from": "ep:s03e01", "valid_to": "ep:s03e08", "layer": "production", "confidence": "B", "evidence": [{"source": "src:138", "locator": "pod 00:35:48"}]},
 {"id": "lst:s03.merger-seating", "location": "loc:dm-scranton.bullpen", "attribute": "seating_topology",
  "value": "Jim naproti Dwightovi mezi Karen a Pam; Andy mezi Kevinem a Angelou, později u Karenina stolu; Tony vzadu u Tobyho",
  "valid_from": "ep:s03e08", "valid_to": "ep:s03e08", "layer": "production", "confidence": "B", "evidence": [{"source": "src:138", "locator": "pod 00:04:51"}],
  "note": "Topologie bez souřadnic; nová pracoviště nejsou v prostorovém modelu."},
]:
    if x["id"] not in sid: lst.append(x)
dump("location_states.jsonl", lst)
occ = load("occupancy.jsonl"); oid = {o["id"] for o in occ}
for o in [
 {"id": "occ:ryan-howard.s03e08", "character": "chr:ryan-howard", "workstation": "loc:dm-scranton.bullpen.ws-jim", "valid_from": "ep:s03e08", "valid_to": "ep:s03e08",
  "layer": "canon", "confidence": "B", "evidence": [{"source": "src:138", "locator": "pod 00:04:51"}], "note": "Ryan si vzal Jimův starý stůl; doloženo k této epizodě, začátek nedoložen."},
 {"id": "occ:andy-bernard.s03e08", "character": "chr:andy-bernard", "workstation": "loc:dm-scranton.bullpen.ws-oscar", "valid_from": "ep:s03e08", "valid_to": "ep:s03e08",
  "layer": "canon", "confidence": "B", "evidence": [{"source": "src:138", "locator": "pod 00:07:09"}], "note": "Oscarův stůl byl volný kvůli placené dovolené."},
]:
    if o["id"] not in oid: occ.append(o)
dump("occupancy.jsonl", occ)

# ---- kolekce
cols = load("collections.jsonl"); kby = {c["id"]: c for c in cols}
for i, items in EXPAND.items():
    c = kby[i]; base = max(it.get("order", 0) for it in c["items"])
    refs = {it["ref"] for it in c["items"]}
    for k, it in enumerate(items, 1):
        if it["ref"] not in refs: c["items"].append(dict(it, order=base + k))
    addsrc(c, sorted({s for it in items for s in re.findall(r"src:\d+", it["text"])}))
for c in NEW_COLS:
    if c["id"] in kby: continue
    c = dict(c); c["items"] = [dict(it, order=k) for k, it in enumerate(c["items"], 1)]
    c["evidence"] = [{"source": s} for s in c["evidence"]]
    c["layer"] = "interpretation"; c["added"] = TODAY
    cols.append(c)
dump("collections.jsonl", cols)

print("overeni", stat, "anotaci", len(anns), "epizod", len(eps), "udalosti", len(evts), "kolekci", len(cols))
