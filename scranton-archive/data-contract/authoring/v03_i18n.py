"""Lokalizacni overlay EN (P3, WO004). Pocita source_hash z aktualniho ceskeho textu.
python3 -I data-contract/authoring/v03_i18n.py <koren-archivu>"""
import json, os, sys, hashlib
ROOT = sys.argv[1]
SRC = os.path.join(ROOT, "data", "source")
by = {}
for f in os.listdir(SRC):
    for l in open(os.path.join(SRC, f), encoding="utf-8"):
        r = json.loads(l); by[r["id"]] = r
def h(s): return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]
EN = {
 "collections.jsonl": [
  ("col:dundies", "title", "The Dundies"),
  ("col:dundies", "editorial", "Michael's private awards show. The ceremony at Chili's opens Season 2; Michael's last Dundies arrive just before he leaves."),
  ("col:jims-pranks", "title", "Jim's Pranks"),
  ("col:jims-pranks", "editorial", "A selection of documented pranks, mostly on Dwight. Media rankings disagree; only a documented episode counts here."),
  ("col:michaels-alter-egos", "title", "Michael's Alter Egos"),
  ("col:michaels-alter-egos", "editorial", "The personas Michael escapes into when he wants to entertain, teach or impress."),
  ("col:schrute-family", "title", "The Schrute Family"),
  ("col:schrute-family", "editorial", "Family tree as given on the Dwight article. Mose and Zeke are the ones seen on screen."),
 ],
 "characters.jsonl": [
  ("chr:michael-scott", "summary", "Regional manager of the Scranton branch who mostly wants to be liked. He started as a salesman and was Top Salesman in 1996 and 1997. In Season 5 he quits and founds the Michael Scott Paper Company, which Dunder Mifflin buys, and he returns. In Goodbye, Michael he gets engaged to Holly and leaves for Colorado; he comes back in the finale as Dwight's best man."),
  ("chr:dwight-schrute", "summary", "Assistant to the regional manager, salesman and beet farmer. In Season 2 he wins Salesman of the Year. His secret relationship with Angela ends in Fun Run, resumes in Weight Loss and ends in marriage in the finale. In Season 9 he inherits his aunt's farm."),
  ("chr:jim-halpert", "summary", "Salesman whose pranks mostly target Dwight. After Casino Night he moves to Stamford, returns after the merger, becomes co-manager in Season 6 and in Season 9 joins the sports agency Athlead. He marries Pam in Niagara."),
  ("chr:pam-beesly", "summary", "Receptionist who builds her own career through a Pratt Institute course, sales at the Michael Scott Paper Company and the office administrator job. She marries Jim; they have a daughter, Cece, and a son, Phillip, and leave for Austin in the finale."),
 ],
}
out = os.path.join(ROOT, "data", "i18n", "en"); os.makedirs(out, exist_ok=True)
for fn, rows in EN.items():
    with open(os.path.join(out, fn), "w", encoding="utf-8") as f:
        for ref, field, text in rows:
            f.write(json.dumps({"ref": ref, "field": field, "lang": "en", "text": text, "status": "draft", "source_lang": "cs",
                                "source_hash": h(by[ref][field]), "translator": "Claude (koncept, čeká na redakci)", "updated": "2026-12-06"}, ensure_ascii=False) + "\n")
print("i18n en", sum(len(v) for v in EN.values()))
