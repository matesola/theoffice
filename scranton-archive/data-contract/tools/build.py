"""Build odvozenych (prezentacnich) dat ze zdrojovych JSONL.
Nikdy needituj soubory v data/derived ani almanac/ rucne: generuji se odsud.
python3 -I data-contract/tools/build.py <koren-archivu>"""
import json, os, sys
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
          f"| Jistota metadat | {e['confidence']} {srcs(e.get('evidence', []))} |", ""]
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
    fn = f"{code(eid).lower()}-{e['title'].lower().replace(' ', '-').replace(chr(39), '')}.md"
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
prof = [c for c in load("characters.jsonl") if c.get("summary")]
for c in prof:
    L = [f"# {c['name']}", "", f"`{c['id']}` · hraje {name(c['portrayed_by']) if c.get('portrayed_by') else 'neuvedeno'} · {c.get('billing', '')}", ""]
    if c.get("based_on"): L += [f"Předloha z britské verze: {c['based_on']}.", ""]
    L += ["## Profil", "", c["summary"], "", f"*Jistota {c['confidence']} {srcs(c['evidence'])}*", ""]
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
        L += ["## Události", "", "| Epizoda | Událost | Jistota |", "|---|---|---|"] + [f"| {epl(x['episode'])} | {x['title']}{(' (' + x['note'] + ')') if x.get('note') else ''} | {x['confidence']} {srcs(x['evidence'])} |" for x in V2] + [""]
    K = [k for k in cols if any(it["ref"] == c["id"] for it in k["items"])]
    if K: L += ["## V kolekcích", ""] + [f"- [{k['title']}](../collections/{k['id'].split(':')[1]}.md)" for k in K] + [""]
    L += ["---", "", "*Vygenerováno nástrojem `data-contract/tools/build.py`. Needitovat ručně.*", ""]
    open(os.path.join(chd, c["id"].split(":")[1] + ".md"), "w", encoding="utf-8").write("\n".join(L))
open(os.path.join(chd, "README.md"), "w", encoding="utf-8").write("\n".join(["# Postavy v0.3", "", "Profily napříč devíti řadami. Kariéra, vztahy a události jsou samostatné entity (`emp:`, `rel:chr.*`, `evt:`).", "",
    "| Postava | Herec | Obsazení |", "|---|---|---|"] + [f"| [{c['name']}]({c['id'].split(':')[1]}.md) | {name(c['portrayed_by']) if c.get('portrayed_by') else ''} | {c.get('billing', '')} |" for c in sorted(prof, key=lambda c: c['name'])]) + "\n")

# ---- kolekce (v0.3)
cod = os.path.join(root, "collections"); os.makedirs(cod, exist_ok=True)
for k in cols:
    L = [f"# {k['title']}", "", k.get("editorial", ""), "", f"*`{k['id']}` · vrstva {k['layer']} · jistota {k.get('confidence', '?')} · {k.get('note', '')}*", "",
         "| # | Odkaz | Poznámka |", "|---|---|---|"]
    for it in sorted(k["items"], key=lambda x: x.get("order", 0)):
        r = it["ref"]; lab = epl(r) if r.startswith("ep:") else name(r)
        L.append(f"| {it.get('order', '')} | {lab} (`{r}`) | {it.get('text', '')} |")
    L += ["", "## Zdroje", ""] + [f"- `{e['source']}` {name(e['source'])}" for e in k.get("evidence", [])] + [""]
    open(os.path.join(cod, k["id"].split(":")[1] + ".md"), "w", encoding="utf-8").write("\n".join(L))
open(os.path.join(cod, "README.md"), "w", encoding="utf-8").write("\n".join(["# Tematické kolekce v0.3", ""] + [f"- [{k['title']}]({k['id'].split(':')[1]}.md) ({len(k['items'])} položek)" for k in cols]) + "\n")
print("profily", len(prof), "kolekce", len(cols))
