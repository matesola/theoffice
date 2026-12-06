"""Authoring krok v0.3 (WO004). Spousti se po author_v02.py nad data/source a dopisuje zmeny v0.3.
python3 -I data-contract/authoring/author_v03.py <koren-archivu>"""
import json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v03_verify import V
from v03_content import *

ROOT = sys.argv[1]
SRC = os.path.join(ROOT, "data", "source")
TODAY = "2026-12-06"
METHOD = "Druhé čtení plného přepisu Office Ladies s požadavkem na časový kód (WO004); citace se neukládají."

def load(n):
    p = os.path.join(SRC, n)
    return [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
def dump(n, rows):
    rows = sorted(rows, key=lambda r: r.get("id", ""))
    with open(os.path.join(SRC, n), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
def ev(lst): return [{"source": s, **({"locator": l} if l else {})} for s, l in lst]
LAYER = {"continuity": "canon", "culture": "canon", "music": "canon", "trivia": "trivia"}

# ---- sources
src = load("sources.jsonl"); have = {r["id"] for r in src}
for r in SOURCES:
    r = dict(r); note = r.pop("note", None)
    if note: r["license_note"] = note
    if r["id"] not in have: src.append(r)
dump("sources.jsonl", src)

# ---- annotations: overeni
anns = load("annotations.jsonl"); byid = {a["id"]: a for a in anns}
stat = {"C": 0, "P": 0, "N": 0, "X": 0}
for aid, (st, loc, txt) in V.items():
    a = byid.get(aid)
    if not a:
        print("WARN chybi", aid); continue
    stat[st] += 1
    n = int(aid.split(".")[0][-2:]); ol = OL[n]
    if loc: loc = loc.replace("tx ", "pod ")
    e = next((x for x in a["evidence"] if x["source"] == ol), None)
    if e is None:
        a["evidence"].append({"source": ol, **({"locator": loc} if loc else {})})
    elif loc:
        e["locator"] = loc
    if txt: a["text"] = txt
    if st == "C":
        a["confidence"] = "A"
    elif a.get("confidence") == "A":
        a["confidence"] = "B"
    if st in ("P", "X") and a.get("confidence") in (None, "A", "X"):
        a["confidence"] = "B"
    a["verification"] = {"status": st, "against": ol, "method": METHOD, "date": TODAY}
    if a.get("note", "").startswith("Sníženo z A na B") and st == "C":
        a.pop("note")
for aid, (add, repl, txt, conf) in FIX.items():
    a = byid[aid]
    for e in a["evidence"]:
        if e["source"] in repl: e["source"] = repl[e["source"]]
    for s, l in add:
        e = next((x for x in a["evidence"] if x["source"] == s), None)
        if e is None: a["evidence"].append({"source": s, **({"locator": l} if l else {})})
        elif l: e["locator"] = l
    if txt: a["text"] = txt
    if conf: a["confidence"] = conf
nxt = {}
for a in anns:
    ep = a["episode"]; nxt[ep] = max(nxt.get(ep, 0), int(a["id"].rsplit(".", 1)[1]))
for code, kind, text, evl, conf, subj in NEW_ANN + S1_ANN:
    ep = "ep:" + code; nxt[ep] = nxt.get(ep, 0) + 1
    r = {"id": f"ann:{code}.{nxt[ep]:03d}", "episode": ep, "kind": kind, "text": text, "layer": LAYER.get(kind, "production"),
         "confidence": conf, "evidence": ev(evl), "added": TODAY}
    if subj: r["subjects"] = subj
    for s, l in evl:
        if l and l.startswith("ep "):
            r["timecode"] = {"version": "ver:unknown", "raw": l[3:], "note": "Časový kód z podcastu, verze epizody neurčena."}
    anns.append(r)
dump("annotations.jsonl", anns)

# ---- konflikty
cnf = load("conflicts.jsonl"); cid = {c["id"]: c for c in cnf}
m = cid["cnf:dundies-mambo-instrument"]
m["status"] = "resolved"
m["resolution"] = ("Varianta src:052 stažena: přepis Office Ladies nástroj nejmenuje, klávesy vznikly záměnou se zvukovými efekty (ann:s02e01.014). "
                   "Platí jen Wikipedia (zobcová flétna), jistota B do ověření na epizodě.")
m["variants"][1]["claim"] = "nástroj nejmenuje (dřívější varianta klávesy byla chyba extrakce)"
e = cid["cnf:ensemble-promotion"]
for v in e["variants"]:
    if v["source"] == "src:056": v["claim"] = "od Booze Cruise (Halloween, pod 00:08:46)"
for c in NEW_CONFLICTS:
    if c["id"] not in cid: cnf.append(c)
dump("conflicts.jsonl", cnf)

# ---- epizody: stuby, celkove poradi, S1 overeni
eps = load("episodes.jsonl"); eid = {x["id"]: x for x in eps}
for x in eps:
    s, n = int(x["id"][4:6]), int(x["id"][7:9])
    if x.get("overall_number") is None:
        x["overall_number"] = OFFSET[s] + n
        x["evidence"] = x.get("evidence", []) + [{"source": "src:105"}]
    if s == 1:
        code_, _v = S1_META[n]
        x["production_code"] = code_; x["confidence"] = "B"; x.pop("note", None)
        x["evidence"] = [{"source": "src:106"}, {"source": "src:105"}]
for k, t in STUBS.items():
    i = "ep:" + k
    if i in eid: continue
    s, n = int(k[1:3]), int(k[4:6])
    eps.append({"id": i, "series": "ser:the-office-us", "season": f"sea:s{s:02d}", "number": n, "overall_number": OFFSET[s] + n, "title": t,
                "stub": True, "confidence": "B", "evidence": [{"source": "src:105"}]})
dump("episodes.jsonl", eps)

# ---- epizodicky obsah
epc = load("episode_content.jsonl"); cmap = {c["episode"]: c for c in epc}
for n in range(1, 23):
    c = cmap["ep:s02e%02d" % n]
    srcs = {e["source"] for e in c["evidence"]}
    if VIEW.get(n):
        val, s = VIEW[n]; c["viewers_us_m"] = val
        if n in VIEW_NOTE: c["viewers_note"] = VIEW_NOTE[n]
        if s not in srcs: c["evidence"].append({"source": s}); srcs.add(s)
    if n in BEATS:
        c["beats"] = [{"text": t, "source": s, "confidence": "B"} for t, s in BEATS[n]]
        for _, s in BEATS[n]:
            if s not in srcs: c["evidence"].append({"source": s}); srcs.add(s)
    if n in OPENQ: c["open_questions"] = OPENQ[n]
S1_CHARS = {1: ["chr:michael-scott", "chr:dwight-schrute", "chr:jim-halpert", "chr:pam-beesly", "chr:ryan-howard"],
            2: ["chr:michael-scott", "chr:dwight-schrute", "chr:jim-halpert", "chr:pam-beesly"],
            3: ["chr:michael-scott", "chr:dwight-schrute", "chr:jim-halpert", "chr:pam-beesly"],
            4: ["chr:michael-scott", "chr:dwight-schrute", "chr:jim-halpert", "chr:pam-beesly", "chr:meredith-palmer"],
            5: ["chr:michael-scott", "chr:dwight-schrute", "chr:jim-halpert", "chr:pam-beesly"],
            6: ["chr:michael-scott", "chr:dwight-schrute", "chr:jim-halpert", "chr:pam-beesly", "chr:katy-moore"]}
for n, sm in S1_SUMMARY.items():
    i = "epc:s01e%02d" % n
    if any(c["id"] == i for c in epc): continue
    epc.append({"id": i, "episode": "ep:s01e%02d" % n, "layer": "interpretation", "confidence": "B", "evidence": [{"source": "src:106"}],
                "summary": sm, "subplots": [], "key_events": [], "characters": S1_CHARS[n], "locations": ["loc:dm-scranton"], "props": [], "gags": [],
                "viewers_us_m": S1_META[n][1], "note": "Souhrn přeložen a zkrácen z tabulky epizod Wikipedie.", "added": TODAY})
dump("episode_content.jsonl", epc)

# ---- lide a postavy
ppl = load("people.jsonl"); pid = {p["id"] for p in ppl}
for i, nm in NEW_PEOPLE:
    if i not in pid: ppl.append({"id": i, "name": nm, "roles": [{"role": "herec"}], "confidence": "B", "evidence": [{"source": "src:104"}]})
dump("people.jsonl", ppl)
chars = load("characters.jsonl"); chid = {c["id"]: c for c in chars}
for i, nm, per in NEW_CHARS:
    if i not in chid:
        r = {"id": i, "name": nm}
        if per: r["portrayed_by"] = per
        chars.append(r); chid[i] = r
for i, (sm, base, bill, ss) in PROFILE.items():
    c = chid[i]; c["summary"] = sm; c["billing"] = bill
    if base: c["based_on"] = base
    c["confidence"] = "B"; c["evidence"] = [{"source": s} for s in ss]; c["layer"] = "canon"
dump("characters.jsonl", chars)

# ---- lokace: Stamford
locs = load("locations.jsonl")
if not any(l["id"] == "loc:dm-stamford" for l in locs):
    locs.append({"id": "loc:dm-stamford", "name": "Dunder Mifflin Stamford", "parent": None, "kind": "suite", "layer": "canon", "confidence": "B",
                 "evidence": [{"source": "src:102"}], "valid_to": "ep:s03e08", "note": "Pobočka zaniká sloučením se Scrantonem."})
dump("locations.jsonl", locs)

# ---- zamestnani, udalosti, vztahy postav
dump("employment.jsonl", [{k: v for k, v in {"id": i, "character": ch, "org": ORGS[o], "branch": br, "role": ro, "valid_from": vf, "valid_to": vt,
      "layer": "canon", "confidence": cf, "evidence": [{"source": s} for s in ss], "note": nt}.items() if v is not None}
     for i, ch, o, br, ro, vf, vt, cf, ss, nt in EMP])
dump("events.jsonl", [{k: v for k, v in {"id": i, "episode": e_, "title": t, "participants": p, "layer": "canon", "confidence": cf,
      "evidence": [{"source": s} for s in ss], "note": nt}.items() if v is not None} for i, e_, t, p, cf, ss, nt in EVT])
rels = [r for r in load("relations.jsonl") if not r["id"].startswith("rel:chr.")]
for k, (a, b, ty, vf, vt, cf, ss, why) in enumerate(CREL, 1):
    r = {"id": f"rel:chr.{k:03d}", "from": a, "to": b, "type": ty, "layer": "canon", "confidence": cf, "evidence": [{"source": s} for s in ss]}
    if vf: r["valid_from"] = vf
    if vt: r["valid_to"] = vt
    if why: r["reason"] = why
    rels.append(r)
dump("relations.jsonl", rels)

# ---- S1 historicka konfigurace (bez geometrie)
lay = load("layouts.jsonl")
if not any(l["id"] == "layout:s01" for l in lay):
    lay.append({"id": "layout:s01", "label": "Kancelář S1, skutečné kanceláře Century Studio v Culver City", "valid_from": "ep:s01e01", "valid_to": "ep:s01e06",
                "shell": "shell:s01", "layer": "production", "confidence": "B", "evidence": [{"source": "src:002"}, {"source": "src:004"}, {"source": "src:110", "locator": "pod 00:44:34"}],
                "note": "Bez prostorového modelu: geometrie S1 se bez nových důkazů nekreslí. S2 set je replika, ale ne stejná geometrie (Michaelova kancelář je od S2 větší)."})
dump("layouts.jsonl", lay)
LST = [
 ("lst:s01.filmed-at", "loc:dm-scranton", "filmed_at", "loc:prod.century-studio", "ep:s01e01", "ep:s01e06", "A", [("src:110", "pod 00:44:34"), ("src:002", None)], None),
 ("lst:s01.movable", "loc:dm-scranton", "movable_in_production", "jen fíkus; zdi, okna a nábytek se nesměly hýbat", "ep:s01e01", "ep:s01e06", "B", [("src:107", None)], None),
 ("lst:s01.hallway", "loc:dm-scranton", "hallway_behind_conference_room", "skutečný prostor budovy", "ep:s01e01", "ep:s01e06", "B", [("src:111", None)], None),
 ("lst:s01.michael-credenza", "loc:dm-scranton.michael-office", "credenza_present", False, "ep:s01e01", "ep:s01e06", "B", [("src:111", None)], "Pozorováno v Hot Girl; platnost pro celou S1 odvozena."),
 ("lst:s01.parking", "loc:scranton-business-park.parking", "differs_from_s2", True, "ep:s01e01", "ep:s01e06", "A", [("src:110", "pod 00:44:34")], None),
]
locids = {l["id"] for l in locs}
out = []
for i, l_, at, val, vf, vt, cf, evl, nt in LST:
    if l_ not in locids:
        print("WARN lokace", l_); continue
    r = {"id": i, "location": l_, "attribute": at, "value": val, "valid_from": vf, "valid_to": vt, "layer": "production", "confidence": cf, "evidence": ev(evl)}
    if nt: r["note"] = nt
    out.append(r)
dump("location_states.jsonl", out)
cl = load("claims.jsonl")
for c in cl:
    if c["id"] == "clm:000001" and not any(e["source"] == "src:110" for e in c["evidence"]):
        c["evidence"].append({"source": "src:110", "locator": "pod 00:44:34"}); c["confidence"] = "A"; c.pop("note", None)
dump("claims.jsonl", cl)

# ---- kolekce
dump("collections.jsonl", [dict(c, layer="interpretation", added=TODAY) for c in COLLECTIONS])

print("overeni", stat, "anotaci", len(anns), "epizod", len(eps), "postav", len(chars))
