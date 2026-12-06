"""Validace Scranton Archive: schema, referencni integrita, redakcni pravidla.
Pouziti: python3 -I data-contract/tools/validate.py <koren-archivu> [--report reports/validation-report.md]
Navratovy kod 0 = zadna chyba (varovani nevadi)."""
import json, os, re, sys, glob
from collections import Counter, defaultdict
from jsonschema import Draft202012Validator

root = sys.argv[1]
report = None
if "--report" in sys.argv:
    report = sys.argv[sys.argv.index("--report") + 1]
SCH = os.path.join(root, "data-contract", "schemas")
SRC = os.path.join(root, "data", "source")
files = json.load(open(os.path.join(SCH, "_files.json")))
schemas = {n: json.load(open(os.path.join(SCH, f"{n}.schema.json"))) for n in set(files.values())}

errors, warns, stats = [], [], Counter()
records, ids = {}, {}
for fname, sname in files.items():
    p = os.path.join(SRC, fname)
    if not os.path.exists(p):
        errors.append(f"[soubor] chybí {fname}"); continue
    v = Draft202012Validator(schemas[sname])
    for ln, line in enumerate(open(p, encoding="utf-8"), 1):
        r = json.loads(line)
        for e in v.iter_errors(r):
            errors.append(f"[schema] {fname}:{ln} {r.get('id')} :: {e.message[:160]}")
        if r["id"] in ids:
            errors.append(f"[duplicita] {r['id']} v {fname} i {ids[r['id']]}")
        ids[r["id"]] = fname
        records.setdefault(fname, []).append(r)
        stats[fname] += 1

ID_RE = re.compile(r"^(ser|sea|ep|ver|story|chr|per|org|loc|lst|layout|shell|plc|occ|obj|app|evt|rel|emp|gag|mus|ref|err|ann|epc|gold|thy|col|src|clm|cnf|wsr|web|node):[a-z0-9][a-z0-9.\-]*$")
EXTERNAL_OK = ("org:", "shell:", "node:", "ver:unknown", "story:")  # definovane mimo data nebo sentinel

def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(o, str) and ID_RE.match(o):
        yield path, o

for fname, rs in records.items():
    for r in rs:
        for path, ref in walk(r):
            if path == ".id":
                continue
            if ref.startswith(EXTERNAL_OK):
                continue
            if ref not in ids:
                errors.append(f"[reference] {r['id']}{path} -> {ref} neexistuje")

# scena: vsechna ID ve spatial modelu musi existovat
for sp in glob.glob(os.path.join(root, "visual-reconstruction", "spatial-model-*.json")):
    sm = json.load(open(sp, encoding="utf-8"))
    for path, ref in walk(sm):
        if path == ".id" or ref.startswith(EXTERNAL_OK) or ref.startswith("src:") and ref in ids:
            continue
        if ref not in ids:
            errors.append(f"[scena] {os.path.basename(sp)}{path} -> {ref} neexistuje")
    stats["scene:" + os.path.basename(sp)] += len(sm.get("workstations", []))

# redakcni pravidla
src_tier = {r["id"]: r["tier"] for r in records.get("sources.jsonl", [])}
DASH = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
for fname, rs in records.items():
    for r in rs:
        s = json.dumps(r, ensure_ascii=False)
        if DASH.search(s):
            errors.append(f"[typografie] {r['id']} obsahuje dlouhou/střední pomlčku")
        conf, layer = r.get("confidence"), r.get("layer")
        ev = r.get("evidence", None)
        if layer == "theory" and conf not in ("D",):
            errors.append(f"[pravidlo] {r['id']} teorie s jistotou {conf}")
        if conf == "A" and ev is not None and (layer == "canon" or fname in ("annotations.jsonl", "claims.jsonl")):
            if not any(src_tier.get(e["source"]) in ("T0", "T1") for e in ev):
                warns.append(f"[pravidlo] {r['id']} jistota A bez T0/T1 zdroje")
        if conf in ("A", "B") and ev is not None and len(ev) == 0 and fname not in ("people.jsonl", "locations.jsonl", "episodes.jsonl", "episode_versions.jsonl"):
            warns.append(f"[pravidlo] {r['id']} jistota {conf} bez evidence")
        if conf == "X" and fname in ("annotations.jsonl", "claims.jsonl"):
            if not r.get("contradicts") and "cnf:" not in s and "rozpor" not in s.lower():
                warns.append(f"[pravidlo] {r['id']} X bez vazby na rozpor")

# casova konzistence obsazeni
order = {}
for r in records.get("episodes.jsonl", []):
    if r.get("overall_number"):
        order[r["id"]] = r["overall_number"]
TIMED = ("occupancy.jsonl", "placements.jsonl", "employment.jsonl", "relations.jsonl", "location_states.jsonl", "layouts.jsonl")
for r in [x for f in TIMED for x in records.get(f, [])]:
    a, b = order.get(r.get("valid_from")), order.get(r.get("valid_to"))
    if a and b and a > b:
        errors.append(f"[cas] {r['id']} valid_from po valid_to")

# v0.4: udalosti (nastalo mimo obraz <= odhaleni) a uplnost katalogu
for r in records.get("events.jsonl", []):
    a, b, e = order.get(r.get("occurred_after")), order.get(r.get("occurred_before")), order.get(r["episode"])
    if a and b and a > b: errors.append(f"[cas] {r['id']} occurred_after po occurred_before")
    if a and e and a > e: errors.append(f"[cas] {r['id']} occurred_after po epizode odhaleni")
    if b and e and b > e: errors.append(f"[cas] {r['id']} occurred_before po epizode odhaleni")
ov = sorted(r.get("overall_number") or 0 for r in records.get("episodes.jsonl", []))
if ov != list(range(1, len(ov) + 1)):
    errors.append("[katalog] celkove poradi epizod neni souvisla rada 1..N")
for r in records.get("episodes.jsonl", []):
    if r.get("combined_with") and records and next((x for x in records["episodes.jsonl"] if x["id"] == r["combined_with"]), {}).get("combined_with") != r["id"]:
        errors.append(f"[katalog] {r['id']} combined_with neni oboustranne")

# v0.3: overeni anotaci musi odpovidat jistote
for r in records.get("annotations.jsonl", []):
    v = r.get("verification")
    if v and v["status"] == "C" and r["confidence"] != "A":
        warns.append(f"[overeni] {r['id']} potvrzeno, ale jistota {r['confidence']}")
    if v and v["status"] in ("P", "X") and r["confidence"] == "A":
        errors.append(f"[overeni] {r['id']} castecne nebo v rozporu, ale jistota A")
    if v and not any(e["source"] == v["against"] for e in r["evidence"]):
        errors.append(f"[overeni] {r['id']} overovaci zdroj {v['against']} chybi v evidence")

# v0.3: lokalizacni overlay data/i18n/<jazyk>/*.jsonl
import hashlib
i18n_root = os.path.join(root, "data", "i18n")
tsch = Draft202012Validator(json.load(open(os.path.join(SCH, "translation.schema.json"))))
seen = set()
for fp in sorted(glob.glob(os.path.join(i18n_root, "*", "*.jsonl"))):
    rel = os.path.relpath(fp, root)
    for ln, line in enumerate(open(fp, encoding="utf-8"), 1):
        t = json.loads(line); stats["i18n:" + rel] += 1
        for e in tsch.iter_errors(t):
            errors.append(f"[i18n] {rel}:{ln} :: {e.message[:160]}")
        key = (t.get("lang"), t.get("ref"), t.get("field"))
        if key in seen: errors.append(f"[i18n] duplicitni preklad {key}")
        seen.add(key)
        base = next((x for rs in records.values() for x in rs if x["id"] == t.get("ref")), None)
        if base is None:
            errors.append(f"[i18n] {rel}:{ln} ref {t.get('ref')} neexistuje"); continue
        if t.get("field") not in base or not isinstance(base[t["field"]], str):
            errors.append(f"[i18n] {rel}:{ln} {t['ref']} nema textove pole {t.get('field')}"); continue
        if hashlib.sha1(base[t["field"]].encode("utf-8")).hexdigest()[:12] != t.get("source_hash"):
            warns.append(f"[i18n] {t['ref']}.{t['field']} ({t['lang']}): zdrojovy text se zmenil, preklad je zastaraly")
        if DASH.search(t.get("text", "")):
            errors.append(f"[i18n] {rel}:{ln} obsahuje dlouhou/stredni pomlcku")

# pokryti almanachu
cov = defaultdict(Counter)
for r in records.get("annotations.jsonl", []):
    cov[r["episode"]][r["kind"]] += 1
KINDS = ["production", "set", "prop", "improv", "deleted", "music", "culture", "costume", "casting", "writing", "continuity", "superfan", "trivia"]
conf_dist = Counter(r.get("confidence") for rs in records.values() for r in rs if r.get("confidence"))
layer_dist = Counter(r.get("layer") for rs in records.values() for r in rs if r.get("layer"))

ok = not errors
lines = ["# Validation Report", "", f"Výsledek: **{'PROŠLO' if ok else 'NEPROŠLO'}**  ", f"Chyby: {len(errors)}  ", f"Varování: {len(warns)}", "",
         "## Kontroly", "", "1. Každý záznam proti JSON Schema (draft 2020-12).", "2. Jedinečnost ID napříč všemi soubory.",
         "3. Referenční integrita: každé ID v libovolném poli musí existovat (výjimky: `org:`, `shell:`, `node:` žijí mimo data; `ver:unknown` je sentinel pro časový kód bez známé verze).",
         "4. Typografie: žádné dlouhé ani střední pomlčky.", "5. Teorie smí mít jen jistotu D.", "6. Jistota A (u kánonu, anotací a tvrzení) potřebuje zdroj T0 nebo T1 (varování).",
         "7. Jistota A/B bez evidence (varování).", "8. Časová konzistence `valid_from` ≤ `valid_to` podle vysílacího pořadí (obsazení, umístění, zaměstnání, vztahy, stavy lokací, layouty).",
         "9. Ověření anotací (v0.3): status C vyžaduje jistotu A (varování), P a X nesmí mít A, ověřovací zdroj musí být v evidence.",
         "10. Lokalizační overlay (v0.3): schéma, existence `ref` a textového pole, jedinečnost, aktuálnost `source_hash` (varování), typografie.", "11. Události (v0.4): `occurred_after` ≤ `occurred_before` ≤ epizoda odhalení. Katalog: celkové pořadí 1..N souvislé, `combined_with` oboustranné.",
         "",
         "## Počty záznamů", "", "| Soubor | Záznamů |", "|---|---|"]
lines += [f"| {k} | {v} |" for k, v in sorted(stats.items())]
lines += ["", "## Rozložení jistoty", "", "| Jistota | Počet |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(conf_dist.items())]
lines += ["", "## Rozložení vrstev", "", "| Vrstva | Počet |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(layer_dist.items())]
lines += ["", "## Pokrytí S2 anotacemi", "", "| Epizoda | " + " | ".join(KINDS) + " | celkem |", "|---|" + "---|" * (len(KINDS) + 1)]
for n in range(1, 23):
    e = f"ep:s02e{n:02d}"
    c = cov[e]
    lines.append(f"| {e} | " + " | ".join(str(c[k]) if c[k] else "." for k in KINDS) + f" | {sum(c.values())} |")
ver = Counter((r.get("verification") or {}).get("status", "neověřeno") for r in records.get("annotations.jsonl", []) if r["episode"].startswith("ep:s02"))
lines += ["", "## Ověření S2 anotací proti Office Ladies (v0.3)", "", "| Stav | Počet |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(ver.items())]
lines += ["", "C potvrzeno, P částečně (text opraven), X v rozporu (text opraven), N nenalezeno."]
lines += ["", "## Pokrytí S1 anotacemi (v0.3)", "", "| Epizoda | " + " | ".join(KINDS) + " | celkem |", "|---|" + "---|" * (len(KINDS) + 1)]
for n in range(1, 7):
    e = f"ep:s01e{n:02d}"; c = cov[e]
    lines.append(f"| {e} | " + " | ".join(str(c[k]) if c[k] else "." for k in KINDS) + f" | {sum(c.values())} |")
lines += ["", "Tečka = pro danou kategorii nebyl nalezen doložený údaj. Prázdná pole se nevyplňují odhadem.", ""]
lines += ["## Chyby", ""] + ([f"- {e}" for e in errors] or ["Žádné."])
lines += ["", "## Varování", ""] + ([f"- {w}" for w in warns[:200]] or ["Žádná."])
if len(warns) > 200:
    lines.append(f"- ... a dalších {len(warns) - 200}")
txt = "\n".join(lines) + "\n"
if report:
    os.makedirs(os.path.dirname(os.path.join(root, report)), exist_ok=True)
    open(os.path.join(root, report), "w", encoding="utf-8").write(txt)
print(f"errors={len(errors)} warnings={len(warns)}")
for e in errors[:40]:
    print(e)
sys.exit(0 if ok else 1)
