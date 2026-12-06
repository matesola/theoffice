"""Build odvozenych (prezentacnich) dat ze zdrojovych JSONL.
Nikdy needituj soubory v data/derived ani almanac/ rucne: generuji se odsud.
python3 -I data-contract/tools/build.py <koren-archivu>"""
import json, os, sys, re
from collections import defaultdict
root = sys.argv[1]
SRC = os.path.join(root, "data", "source")
def load(n): return [json.loads(l) for l in open(os.path.join(SRC, n), encoding="utf-8")]
by = {}
for f in os.listdir(SRC):
    for r in load(f):
        by[r["id"]] = r
eps = {r["id"]: r for r in load("episodes.jsonl")}
vers = defaultdict(list)
for r in load("episode_versions.jsonl"): vers[r["episode"]].append(r)
anns = defaultdict(list)
for r in load("annotations.jsonl"): anns[r["episode"]].append(r)
content = {r["episode"]: r for r in load("episode_content.jsonl")}
rels = defaultdict(list)
for r in load("relations.jsonl"): rels[r["from"]].append(r)
golds = {r["episode"]: r for r in load("gold.jsonl")}
conflicts = load("conflicts.jsonl")
occ = load("occupancy.jsonl")

def name(i):
    r = by.get(i)
    if not r: return i
    return r.get("name") or r.get("title") or i
def srcs(ev):
    return " ".join(f"[{e['source']}{(' · ' + e['locator']) if e.get('locator') else ''}]" for e in ev)
def code(eid): return eid.split(":")[1].upper()

SECTIONS = [("production", "Produkce"), ("set", "Set a kancelář"), ("prop", "Rekvizity (zákulisí)"), ("improv", "Improvizace"),
            ("deleted", "Vystřižené scény"), ("superfan", "Superfan verze"), ("music", "Hudba"), ("culture", "Kulturní reference"),
            ("costume", "Kostýmy a vlasy"), ("casting", "Obsazení a hosté"), ("writing", "Vznik scénáře"), ("continuity", "Kontinuita"), ("trivia", "Trivia")]

def render(eid, out_dir):
    e = eps[eid]; c = content.get(eid); g = golds.get(eid)
    L = [f"# {code(eid)} · {e['title']}", ""]
    if g:
        L += [f"> {g['logline']}", "", "**Editorial Gold Standard.** Tato stránka je vzorem pro všechny epizodické stránky Atlasu.", ""]
    L += ["## Metadata", "", "| Pole | Hodnota |", "|---|---|",
          f"| Řada / díl | {e['season'].split(':')[1].upper()} / {e['number']} |", f"| Celkové pořadí | {e.get('overall_number')} |",
          f"| Produkční kód | {e.get('production_code')} |", f"| Premiéra (NBC) | {e.get('air_date')} |",
          f"| Režie | {', '.join(e.get('directors', []))} |", f"| Scénář | {', '.join(e.get('writers', []))} |",
          f"| Jistota metadat | {e['confidence']} {srcs(e.get('evidence', []))} |"]
    if e.get("part"): L.append(f"| Dvoudílná epizoda | část {e['part']}, druhá část `{e['combined_with']}` |")
    if e.get("viewers_us_m"): L.append(f"| Diváci USA (mil.) | {str(e['viewers_us_m']).replace('.', ',')} |")
    L.append("")
    L += ["## Verze", "", "| ID verze | Typ | Stopáž | Poznámka |", "|---|---|---|---|"]
    for v in sorted(vers[eid], key=lambda v: v["type"]):
        L.append(f"| `{v['id']}` | {v['type']} | {str(v.get('runtime_min')) + ' min' if v.get('runtime_min') else 'neověřeno'} | {v.get('note', '')} {srcs(v.get('evidence', []))} |")
    L.append("")
    if g:
        L += ["### Rozbor verzí", ""] + [f"- **{x['label']}**: {x['detail']} [{x['source']}]" for x in g["versions"]] + [""]
        L += ["## Proč na epizodě záleží", "", g["why_it_matters"], ""]
    if c:
        L += ["## Autorský souhrn", "", c["summary"], "", f"*Vrstva: {c['layer']} · jistota {c['confidence']} · {c.get('note', '')}*", ""]
        if g:
            L += ["## Děj po segmentech", "", f"*{g.get('beats_note', '')}*", "", "| Segment | Co se děje | Kde |", "|---|---|---|"] + [f"| {b['segment']} | {b['text']} | {b['where']} |" for b in g["beats"]] + [""]
        if c.get("viewers_us_m"):
            L += ["## Sledovanost", "", f"Diváci USA při premiéře: {str(c['viewers_us_m']).replace('.', ',')} mil. {c.get('viewers_note', '')}", ""]
        if c.get("beats"):
            L += ["## Děj po bodech (doložený)", ""] + [f"{i}. {b['text']} ({b.get('confidence', 'B')}) [{b['source']}]" for i, b in enumerate(c["beats"], 1)] + [""]
        if c["subplots"]:
            L += ["## Vedlejší linky", ""] + [f"- {s}" for s in c["subplots"]] + [""]
        if c["key_events"]:
            L += ["## Klíčové události", ""] + [f"{i}. {s}" for i, s in enumerate(c["key_events"], 1)] + [""]
        if g:
            L += ["## Udělené ceny", "", "| Kdo | Cena | Zdroj | Jistota |", "|---|---|---|---|"] + [f"| {a['recipient']} | {a['award']} | [{a['source']}] | {a['confidence']} |" for a in g["awards"]] + [""]
        L += ["## Postavy", "", ", ".join(f"{name(x)} (`{x}`)" for x in c["characters"]), ""]
        L += ["## Lokace", ""]
        for x in c["locations"]:
            r = by.get(x, {}); fa = r.get("filmed_at")
            L.append(f"- {name(x)} (`{x}`)" + (f" · natáčeno: {name(fa)} (`{fa}`)" if fa else ""))
        if g:
            L += [""] + [f"- *{m['layer']}*: {m['text']} ({m['confidence']})" for m in g["location_mapping"]]
        if c["props"]:
            L += ["", "## Rekvizity", ""] + [f"- {name(x)} (`{x}`) {srcs(by.get(x, {}).get('evidence', []))}" for x in c["props"]]
        L += [""]
        if c["gags"]:
            L += ["## Running gags", ""] + [f"- {name(x)} (`{x}`)" for x in c["gags"]] + ["", "*Příslušnost gagů je redakční (C), výskyty čekají na ověření na epizodě.*", ""]
    cb = [r for r in rels[eid] if r["type"] == "callback"]; rl = [r for r in rels[eid] if r["type"] != "callback"]
    L += ["## Callbacks", ""] + ([f"- → {code(r['to'])} {name(r['to'])}: {r['reason']} ({r['confidence']})" for r in cb] or ["Nedoloženo."]) + [""]
    L += ["## Související epizody", ""] + ([f"- {code(r['to'])} {name(r['to'])}: {r['reason']} ({r['confidence']})" for r in rl] or ["Nedoloženo."]) + [""]
    o = [x for x in occ if x["valid_from"] == eid and x["valid_to"] == eid]
    if o:
        L += ["## Změny zasedání v této epizodě", ""] + [f"- {name(x['character'])} → `{x['workstation']}` ({x['confidence']}) {srcs(x['evidence'])}" for x in o] + [""]
    groups = defaultdict(list)
    for a in anns[eid]: groups[a["kind"]].append(a)
    for k, title in SECTIONS:
        L += [f"## {title}", ""]
        if groups[k]:
            for a in groups[k]:
                vv = a.get("verification"); vm = f" · ověření {vv['status']}" if vv else ""
                L.append(f"- {a['text']} *({a['layer']}, {a['confidence']}{vm})* {srcs(a['evidence'])}" + (f" · `{', '.join(a['subjects'])}`" if a.get("subjects") else ""))
        else:
            L.append("Nedohledáno. Pole se nevyplňuje odhadem.")
        L.append("")
    cf = [x for x in conflicts if any(x["id"] in a.get("subjects", []) for a in anns[eid])]
    if cf:
        L += ["## Rozpory", ""]
        for x in cf:
            L += [f"**{x['topic']}** (`{x['id']}`, {x['status']})", ""] + [f"- [{v['source']}] {v['claim']}" for v in x["variants"]] + [""]
    oq = (g["open_questions"] if g else []) + ((c or {}).get("open_questions") or [])
    if oq:
        L += ["## Otevřené otázky", ""] + [f"- {q}" for q in oq] + [""]
    used = sorted({e2["source"] for a in anns[eid] for e2 in a["evidence"]} | {e2["source"] for e2 in e.get("evidence", [])} | ({e2["source"] for e2 in c["evidence"]} if c else set()))
    L += ["## Zdroje", ""] + [f"- `{s}` {name(s)} · {by.get(s, {}).get('url', '')}" for s in used] + [""]
    L += ["---", "", "*Vygenerováno nástrojem `data-contract/tools/build.py` ze `data/source`. Needitovat ručně.*", ""]
    slug = re.sub(r"[^a-z0-9]+", "-", e['title'].lower().replace(chr(39), "")).strip("-")
    fn = f"{code(eid).lower()}-{slug}" + (f"-part-{e['part']}" if e.get("part") else "") + ".md"
    open(os.path.join(out_dir, fn), "w", encoding="utf-8").write("\n".join(L))
    derived = {"episode": e, "versions": vers[eid], "content": c, "gold": g, "annotations": anns[eid], "relations": rels[eid]}
    os.makedirs(os.path.join(root, "data", "derived", "episodes"), exist_ok=True)
    json.dump(derived, open(os.path.join(root, "data", "derived", "episodes", f"{eid.split(':')[1]}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return fn, len(anns[eid])

alm1 = os.path.join(root, "almanac", "season-01"); os.makedirs(alm1, exist_ok=True)
rows1 = []
for n in range(1, 7):
    e1 = f"ep:s01e{n:02d}"; fn1, k1 = render(e1, alm1); rows1.append((e1, eps[e1]["title"], fn1, k1))
open(os.path.join(alm1, "README.md"), "w", encoding="utf-8").write("\n".join(["# Season 1 Almanac v0.3", "",
    "Šest epizod natočených ve skutečných kancelářích v Culver City. Historická konfigurace `layout:s01` je evidována bez geometrie.", "",
    "| Kód | Název | Anotací | Stránka |", "|---|---|---|---|"] + [f"| {code(e)} | {t} | {k} | [{f}]({f}) |" for e, t, f, k in rows1]) + "\n")
alm3 = os.path.join(root, "almanac", "season-03"); os.makedirs(alm3, exist_ok=True)
rows3 = []
for n in range(1, 26):
    e3 = f"ep:s03e{n:02d}"
    if e3 in content:
        fn3, k3 = render(e3, alm3); rows3.append((e3, eps[e3]["title"] + (f" (část {eps[e3]['part']})" if eps[e3].get("part") else ""), fn3, k3))
open(os.path.join(alm3, "README.md"), "w", encoding="utf-8").write("\n".join(["# Season 3 Almanac v0.4", "",
    "Řada sloučení: Stamford, příchody a odchody, nové zasedání. Historické konfigurace `layout:s03-stamford-era` a `layout:s03-merged` jsou evidovány bez geometrie.", "",
    "| Kód | Název | Anotací | Stránka |", "|---|---|---|---|"] + [f"| {code(e)} | {t} | {k} | [{f}]({f}) |" for e, t, f, k in rows3]) + "\n")
alm = os.path.join(root, "almanac", "season-02"); os.makedirs(alm, exist_ok=True)
rows = []
for n in range(1, 23):
    eid = f"ep:s02e{n:02d}"
    fn, k = render(eid, alm)
    rows.append((eid, eps[eid]["title"], fn, k))
gold_dir = os.path.join(root, "gold-standard"); os.makedirs(gold_dir, exist_ok=True)
fn, _ = render("ep:s02e01", gold_dir)
os.replace(os.path.join(gold_dir, fn), os.path.join(gold_dir, "the-dundies.md"))
json.dump(json.load(open(os.path.join(root, "data", "derived", "episodes", "s02e01.json"), encoding="utf-8")),
          open(os.path.join(gold_dir, "the-dundies.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
idx = ["# Season 2 Almanac v0.3", "", "22 encyklopedických jednotek generovaných ze zdrojových dat. Gold standard: [S02E01 The Dundies](../../gold-standard/the-dundies.md).", "",
       "| Kód | Název | Anotací | Stránka |", "|---|---|---|---|"] + [f"| {code(e)} | {t} | {k} | [{f}]({f}) |" for e, t, f, k in rows]
open(os.path.join(alm, "README.md"), "w", encoding="utf-8").write("\n".join(idx) + "\n")
print("built", len(rows))

# ---- profily postav (v0.3)
emp = load("employment.jsonl"); evt = load("events.jsonl"); cols = load("collections.jsonl")
crel = [r for r in load("relations.jsonl") if r["id"].startswith("rel:chr.")]
def epl(i): return f"{code(i)} {name(i)}" if i else "?"
chd = os.path.join(root, "characters"); os.makedirs(chd, exist_ok=True)
prof = [c for c in load("characters.jsonl") if c.get("summary") or c.get("career")]
for c in prof:
    L = [f"# {c['name']}", "", f"`{c['id']}` · hraje {name(c['portrayed_by']) if c.get('portrayed_by') else 'neuvedeno'} · {c.get('billing', '')}", ""]
    if c.get("based_on"): L += [f"Předloha z britské verze: {c['based_on']}.", ""]
    L += ["## Profil", "", c["summary"], "", f"*Jistota {c['confidence']} {srcs(c['evidence'])}*", ""]
    for k, lab in (("personality", "Povaha"), ("career", "Kariéra v kostce"), ("relations_text", "Vztahy v kostce")):
        if c.get(k): L += [f"## {lab}", "", c[k], ""]
    for k, lab in (("family", "Rodina"), ("signature", "Charakteristické předměty"), ("hobbies", "Záliby")):
        if c.get(k): L += [f"## {lab}", ""] + [f"- {x}" for x in c[k]] + [""]
    if c.get("gags"): L += ["## Running gags", ""] + [f"- {name(g)} (`{g}`)" for g in c["gags"]] + [""]
    if c.get("key_episodes"): L += ["## Důležité epizody", ""] + [f"- {epl(x)}" for x in sorted(c["key_episodes"], key=lambda x: eps[x]["overall_number"])] + [""]
    E = [x for x in emp if x["character"] == c["id"]]
    if E:
        L += ["## Kariéra", "", "| Od | Do | Role | Organizace | Jistota |", "|---|---|---|---|---|"]
        L += [f"| {epl(x['valid_from'])} | {epl(x.get('valid_to'))} | {x['role']} | `{x['org']}` | {x['confidence']} {srcs(x['evidence'])} |" for x in sorted(E, key=lambda x: eps[x['valid_from']]['overall_number'])] + [""]
        L += [f"- {x['id']}: {x['note']}" for x in E if x.get("note")] + [""]
    R = [r for r in crel if c["id"] in (r["from"], r["to"])]
    if R:
        L += ["## Vztahy", ""] + [f"- {r['type']}: {name(r['to'] if r['from'] == c['id'] else r['from'])} ({epl(r.get('valid_from')) if r.get('valid_from') else 'od ?'} až {epl(r.get('valid_to')) if r.get('valid_to') else '?'}) {r.get('reason', '')} ({r['confidence']}) {srcs(r['evidence'])}" for r in R] + [""]
    V2 = sorted([x for x in evt if c["id"] in x.get("participants", [])], key=lambda x: eps[x["episode"]]["overall_number"])
    if V2:
        def when(x):
            w = epl(x["episode"])
            if x.get("occurred_after") or x.get("occurred_before"):
                w += f" (nastalo mezi {code(x['occurred_after']) if x.get('occurred_after') else '?'} a {code(x['occurred_before']) if x.get('occurred_before') else code(x['episode'])})"
            return w
        L += ["## Události", "", "*Epizoda = kde je událost ukázána nebo odhalena; v závorce období, kdy nastala mimo obraz.*", "", "| Epizoda | Událost | Jistota |", "|---|---|---|"] + [f"| {when(x)} | {x['title']}{(' (' + x['note'] + ')') if x.get('note') else ''} | {x['confidence']} {srcs(x['evidence'])} |" for x in V2] + [""]
    K = [k for k in cols if any(it["ref"] == c["id"] for it in k["items"])]
    if K: L += ["## V kolekcích", ""] + [f"- [{k['title']}](../collections/{k['id'].split(':')[1]}.md)" for k in K] + [""]
    L += ["---", "", "*Vygenerováno nástrojem `data-contract/tools/build.py`. Needitovat ručně.*", ""]
    open(os.path.join(chd, c["id"].split(":")[1] + ".md"), "w", encoding="utf-8").write("\n".join(L))
open(os.path.join(chd, "README.md"), "w", encoding="utf-8").write("\n".join(["# Postavy v0.4", "", "Profily napříč devíti řadami. Kariéra, vztahy a události jsou samostatné entity (`emp:`, `rel:chr.*`, `evt:`).", "",
    "| Postava | Herec | Obsazení |", "|---|---|---|"] + [f"| [{c['name']}]({c['id'].split(':')[1]}.md) | {name(c['portrayed_by']) if c.get('portrayed_by') else ''} | {c.get('billing', '')} |" for c in sorted(prof, key=lambda c: c['name'])]) + "\n")

# ---- kolekce (v0.3)
cod = os.path.join(root, "collections"); os.makedirs(cod, exist_ok=True)
for k in cols:
    L = [f"# {k['title']}", "", k.get("editorial", ""), "", f"*`{k['id']}` · vrstva {k['layer']} · jistota {k.get('confidence', '?')} · {k.get('note', '')}*", "",
         "| # | Odkaz | Poznámka |", "|---|---|---|"]
    for it in sorted(k["items"], key=lambda x: x.get("order", 0)):
        r = it["ref"]; lab = epl(r) if r.startswith("ep:") else (by[r]["text"][:60] + "…" if r.startswith("ann:") else name(r))
        L.append(f"| {it.get('order', '')} | {lab} (`{r}`) | {it.get('text', '')} |")
    L += ["", "## Zdroje", ""] + [f"- `{e['source']}` {name(e['source'])}" for e in k.get("evidence", [])] + [""]
    open(os.path.join(cod, k["id"].split(":")[1] + ".md"), "w", encoding="utf-8").write("\n".join(L))
open(os.path.join(cod, "README.md"), "w", encoding="utf-8").write("\n".join(["# Tematická encyklopedie v0.4", ""] + [f"- [{k['title']}]({k['id'].split(':')[1]}.md) ({len(k['items'])} položek)" for k in cols]) + "\n")
print("profily", len(prof), "kolekce", len(cols))

# ---- katalog a coverage manifest (v0.4)
src_tier = {r["id"]: r["tier"] for r in load("sources.jsonl")}
allann = load("annotations.jsonl")
def ep_cov(e):
    eid = e["id"]; c = content.get(eid); A = anns[eid]
    t1 = [a for a in A if any(src_tier.get(x["source"]) in ("T0", "T1") for x in a["evidence"])]
    ver = [a for a in t1 if a.get("verification")]
    kinds = {a["kind"] for a in A}
    crit = {
     "metadata": all([e.get("title"), e.get("number"), e.get("overall_number"), e.get("air_date"), e.get("directors"), e.get("writers"), e.get("evidence")]),
     "summary": bool(e.get("synopsis") or (c and c.get("summary"))),
     "dossier": bool(c),
     "annotations_8_kinds_4": len(A) >= 8 and len(kinds) >= 4,
     "participant_source": len(t1) >= 1,
     "gold": eid in golds,
     "verified_ratio": round(len(ver) / len(t1), 2) if t1 else 0.0,
    }
    lvl = "stub"
    if crit["metadata"] and crit["summary"]: lvl = "basic"
    if lvl == "basic" and crit["dossier"] and crit["annotations_8_kinds_4"] and crit["participant_source"]: lvl = "developed"
    if lvl == "developed" and crit["gold"]: lvl = "gold_standard"
    verified = lvl in ("developed", "gold_standard") and crit["verified_ratio"] >= 0.9
    return {"id": eid, "code": code(eid), "title": e["title"], "part": e.get("part"), "level": lvl, "verified": verified,
            "frontend_complete": verified, "annotations": len(A), "annotation_kinds": len(kinds), "t1_annotations": len(t1), "criteria": crit}
order_eps = sorted(eps.values(), key=lambda x: x["overall_number"])
cov = [ep_cov(e) for e in order_eps]
def ch_cov(c):
    has_emp = any(x["character"] == c["id"] for x in emp)
    has_rel = any(c["id"] in (r["from"], r["to"]) for r in crel)
    depth = sum(bool(c.get(k)) for k in ("personality", "family", "signature", "hobbies", "gags"))
    crit = {"summary_or_career": bool(c.get("summary") or c.get("career")), "key_episodes": bool(c.get("key_episodes")), "employment": has_emp,
            "relations": has_rel, "depth_fields": depth, "sourced": bool(c.get("evidence"))}
    lvl = "stub"
    if crit["summary_or_career"] and crit["sourced"]: lvl = "basic"
    if lvl == "basic" and crit["key_episodes"] and depth >= 2 and (has_rel or has_emp): lvl = "developed"
    return {"id": c["id"], "name": c["name"], "level": lvl, "criteria": crit}
chcov = [ch_cov(c) for c in load("characters.jsonl")]
from collections import Counter
manifest = {"version": "0.4", "generated_by": "data-contract/tools/build.py",
  "levels": {"stub": "chybí metadata nebo souhrn", "basic": "úplná katalogová metadata a souhrn se zdrojem",
             "developed": "basic + dossier + aspoň 8 anotací ve 4 kategoriích + aspoň jeden zdroj T0/T1",
             "gold_standard": "developed + záznam gold standardu"},
  "verified": "úroveň developed nebo vyšší a aspoň 90 % anotací se zdrojem T0/T1 prošlo ověřením (pole verification)",
  "frontend_complete": "verified; obsah lze prezentovat jako dokončený, ostatní je pracovní archiv",
  "summary": {"episodes": dict(Counter(x["level"] for x in cov)), "episodes_verified": sum(x["verified"] for x in cov),
              "characters": dict(Counter(x["level"] for x in chcov))},
  "episodes": cov, "characters": chcov, "collections": [{"id": k["id"], "title": k["title"], "items": len(k["items"])} for k in cols]}
os.makedirs(os.path.join(root, "data", "derived"), exist_ok=True)
json.dump(manifest, open(os.path.join(root, "data", "derived", "coverage-manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
LV = {"stub": "Stub", "basic": "Basic", "developed": "Developed", "gold_standard": "Gold Standard"}
R = ["# Editorial Coverage Manifest v0.4", "", "Strojová verze: `data/derived/coverage-manifest.json` (generuje `build.py`, needitovat).", "",
     "## Kritéria", "", "| Úroveň | Podmínka |", "|---|---|"] + [f"| {LV[k]} | {v} |" for k, v in manifest["levels"].items()] + \
    [f"| Verified (příznak) | {manifest['verified']} |", "", "Úroveň a příznak Verified jsou nezávislé: gold standard nemusí být plně ověřený a ověřená epizoda nemusí být gold standard.", "",
     "## Souhrn", "", "| Stav | Epizod |", "|---|---|"] + [f"| {LV[k]} | {manifest['summary']['episodes'].get(k, 0)} |" for k in LV] + \
    [f"| Verified | {manifest['summary']['episodes_verified']} |", "", "| Stav postav | Počet |", "|---|---|"] + [f"| {LV[k]} | {manifest['summary']['characters'].get(k, 0)} |" for k in ("stub", "basic", "developed")] + \
    ["", "## Epizody", "", "| Kód | Název | Úroveň | Verified | Anotací | Kategorií | Podíl ověřených T1 |", "|---|---|---|---|---|---|---|"] + \
    [f"| {x['code']} | {x['title']}{(' (' + str(x['part']) + ')') if x['part'] else ''} | {LV[x['level']]} | {'ano' if x['verified'] else ''} | {x['annotations']} | {x['annotation_kinds']} | {x['criteria']['verified_ratio']} |" for x in cov] + \
    ["", "## Postavy (developed a basic)", "", "| Postava | Úroveň |", "|---|---|"] + [f"| {x['name']} | {LV[x['level']]} |" for x in chcov if x["level"] != "stub"] + [""]
open(os.path.join(root, "reports", "editorial-coverage.md"), "w", encoding="utf-8").write("\n".join(R))
covmap = {x["id"]: x for x in cov}
C = ["# Complete Episode Catalog v0.4", "", "Všech 201 epizod v pořadí vysílání NBC; dvoudílné epizody mají dvě ID (konvence archivu). Metadata a souhrny řad 3 až 9 z tabulek řad na Wikipedii (T2, jistota B). "
     "Katalogový záznam není dossier: úroveň Basic znamená jen úplná metadata a souhrn.", ""]
for sn in range(1, 10):
    C += [f"## Řada {sn}", "", "| # | Kód | Název | Premiéra | Režie | Scénář | Prod. kód | Diváci (mil.) | Stav |", "|---|---|---|---|---|---|---|---|---|"]
    for e in order_eps:
        if e["season"] != f"sea:s{sn:02d}": continue
        x = covmap[e["id"]]
        C.append(f"| {e['overall_number']} | {code(e['id'])} | {e['title']}{(' (' + str(e['part']) + ')') if e.get('part') else ''} | {e.get('air_date', '')} | {', '.join(e.get('directors', []))} | {', '.join(e.get('writers', []))} | {e.get('production_code') or ''} | {str(e.get('viewers_us_m', '')).replace('.', ',')} | {LV[x['level']]}{' + Verified' if x['verified'] else ''} |")
    C.append("")
os.makedirs(os.path.join(root, "catalog"), exist_ok=True)
open(os.path.join(root, "catalog", "README.md"), "w", encoding="utf-8").write("\n".join(C) + "\n")
json.dump([dict(e, editorial_level=covmap[e["id"]]["level"], verified=covmap[e["id"]]["verified"]) for e in order_eps],
          open(os.path.join(root, "data", "derived", "catalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("manifest", manifest["summary"])
