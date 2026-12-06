"""Vyrenderuje floorplan-s02.svg ze spatial-model-s02.json.
python3 -I visual-reconstruction/tools/render_floorplan.py <koren-archivu>"""
import json, math, os, sys
root = sys.argv[1]
VR = os.path.join(root, "visual-reconstruction")
M = json.load(open(os.path.join(VR, "spatial-model-s02.json"), encoding="utf-8"))
S = 38  # px na metr (odhad)
OX, OY = 40, 110
W = int(M["extent_m"][0] * S + OX * 2 + 300)
H = int(M["extent_m"][1] * S + OY + 60)
FILL = {"office": "#efe6d6", "meeting": "#e6e9e1", "reception": "#f3e3cf", "open": "#f7f2ea", "annex": "#e9e4ef", "service": "#e5e1da", "circulation": "#dcd8d2"}
INK = "#2f2a24"; ACC = "#9a4a2c"; EST = "#8a8378"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="#fbf8f2"/>',
       f'<text x="{OX}" y="40" font-size="22" font-weight="700" fill="{INK}">Dunder Mifflin Scranton · S2 · prostorová rekonstrukce v0.1</text>',
       f'<text x="{OX}" y="64" font-size="13" fill="{ACC}">Toto není doložený plán. Polohy a rozměry jsou odhad (D). Plnou čarou jen prvky, jejichž existence je doložena.</text>',
       f'<text x="{OX}" y="84" font-size="12" fill="{EST}">Zdroj dat: visual-reconstruction/spatial-model-s02.json · měřítko odhadnuté z typických rozměrů nábytku, nejistota ±30 %</text>']
def X(x): return OX + x * S
def Y(y): return OY + y * S
for z in M["zones"]:
    x0, y0, x1, y1 = z["rect"]
    dash = "" if z["existence"] in ("A", "B") else ' stroke-dasharray="6 4"'
    out.append(f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" fill="{FILL.get(z["type"], "#eee")}" stroke="{INK}" stroke-width="1.6"{dash}/>')
    out.append(f'<text x="{X(x0)+6:.1f}" y="{Y(y0)+16:.1f}" font-size="12" font-weight="700" fill="{INK}">{z["label"]}</text>')
    out.append(f'<text x="{X(x0)+6:.1f}" y="{Y(y0)+30:.1f}" font-size="10" fill="{EST}">existence {z["existence"]} · poloha {z["position"]}</text>')
for o in M.get("openings", []):
    x, y = o["at"]; kind = o["kind"]
    col = ACC if kind == "door" else "#5d7f99"
    out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="{col}"/>')
    out.append(f'<text x="{X(x)+6:.1f}" y="{Y(y)-5:.1f}" font-size="9" fill="{col}">{o["label"]}</text>')
for w in M.get("glazing", []):
    (x0, y0), (x1, y1) = w["line"]
    dash = "" if w["existence"] in ("A", "B") else ' stroke-dasharray="4 3"'
    out.append(f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" stroke="#5d7f99" stroke-width="4"{dash} opacity="0.8"/>')
for d in M["workstations"]:
    x, y = d["at"]; r = math.radians(d["facing_deg"])
    w, h = 1.5 * S, 0.75 * S
    out.append(f'<g transform="translate({X(x):.1f},{Y(y):.1f}) rotate({d["facing_deg"]})">'
               f'<rect x="{-w/2:.1f}" y="{-h-6:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="#c9a77c" stroke="{INK}" stroke-width="1"/>'
               f'<circle cx="0" cy="6" r="7" fill="#57493a"/></g>')
    fx, fy = math.sin(r), -math.cos(r)
    dash = "" if d["facing_conf"] in ("A", "B") else ' stroke-dasharray="3 3"'
    col = ACC if d["facing_conf"] in ("A", "B") else EST
    out.append(f'<line x1="{X(x):.1f}" y1="{Y(y):.1f}" x2="{X(x)+fx*1.9*S:.1f}" y2="{Y(y)+fy*1.9*S:.1f}" stroke="{col}" stroke-width="2"{dash} marker-end="url(#a{"s" if d["facing_conf"] in ("A","B") else "e"})"/>')
    out.append(f'<text x="{X(x):.1f}" y="{Y(y)+24:.1f}" font-size="10" text-anchor="middle" fill="{INK}">{d["label"]}</text>')
for p in M.get("partitions", []):
    (x0, y0), (x1, y1) = p["line"]
    out.append(f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" stroke="{INK}" stroke-width="3"/>')
for o in M.get("objects", []):
    x, y = o["at"]
    out.append(f'<rect x="{X(x)-6:.1f}" y="{Y(y)-6:.1f}" width="12" height="12" fill="#fff" stroke="{INK}"/>'
               f'<text x="{X(x)+9:.1f}" y="{Y(y)+4:.1f}" font-size="9" fill="{INK}">{o["label"]}</text>')
out.insert(1, '<defs><marker id="as" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#9a4a2c"/></marker>'
              '<marker id="ae" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#8a8378"/></marker></defs>')
# legenda
lx = X(M["extent_m"][0]) + 30; ly = OY
leg = [("Plná hrana", "existence zóny doložena (A/B)"), ("Čárkovaná hrana", "existence odhadem (C/D)"), ("Červená šipka", "směr pohledu doložen"),
       ("Šedá šipka", "směr pohledu odhad (D)"), ("Modrá linie", "prosklení / okno"), ("Tečka", "dveře nebo průchod")]
out.append(f'<text x="{lx}" y="{ly}" font-size="13" font-weight="700" fill="{INK}">Legenda</text>')
for i, (a, b) in enumerate(leg):
    out.append(f'<text x="{lx}" y="{ly+22+i*30}" font-size="11" font-weight="700" fill="{INK}">{a}</text><text x="{lx}" y="{ly+36+i*30}" font-size="10" fill="{EST}">{b}</text>')
sy = ly + 22 + len(leg) * 30 + 20
out.append(f'<line x1="{lx}" y1="{sy}" x2="{lx+2*S}" y2="{sy}" stroke="{INK}" stroke-width="3"/><text x="{lx}" y="{sy+16}" font-size="10" fill="{INK}">≈ 2 m (odhad)</text>')
out.append(f'<text x="{lx}" y="{sy+48}" font-size="11" font-weight="700" fill="{INK}">Doložené vazby</text>')
for i, t in enumerate(M["constraints"][:14]):
    out.append(f'<text x="{lx}" y="{sy+66+i*15}" font-size="9" fill="{INK}">{t["id"]} {t["short"]} ({t["conf"]})</text>')
out.append("</svg>")
open(os.path.join(VR, "floorplan-s02.svg"), "w", encoding="utf-8").write("\n".join(out))
print("ok", W, H)
