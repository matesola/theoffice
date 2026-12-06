"""Zdroj pravdy pro JSON Schema (draft 2020-12). `python3 schemas_src.py` zapise ../schemas/*.schema.json."""
import json, os

BASE = "https://matesola.com/toa/schema/"
PREFIXES = ["ser","sea","ep","ver","story","chr","per","org","loc","lst","layout","shell","plc","occ","obj","app","evt","rel","emp",
            "gag","mus","ref","err","ann","epc","gold","thy","col","src","clm","cnf","wsr","web","node"]

def idp(prefix):
    return {"type": "string", "pattern": f"^{prefix}:[a-z0-9][a-z0-9.\\-]*$"}

ANY_ID = {"type": "string", "pattern": "^(" + "|".join(PREFIXES) + "):[a-z0-9][a-z0-9.\\-]*$"}
CONF = {"enum": ["A", "B", "C", "D", "X"]}
LAYER = {"enum": ["canon", "production", "trivia", "theory", "interpretation"]}
EVID = {"type": "array", "items": {"type": "object", "required": ["source"], "additionalProperties": False,
        "properties": {"source": idp("src"), "locator": {"type": "string"}}}}
TIME = {"type": "object", "required": ["version"], "additionalProperties": False,
        "properties": {"version": {"type": "string", "pattern": "^ver:([a-z0-9.\\-]+|unknown)$"}, "start_ms": {"type": "integer", "minimum": 0},
                       "end_ms": {"type": "integer", "minimum": 0}, "raw": {"type": "string"}, "note": {"type": "string"}}}
COMMON = {"confidence": CONF, "layer": LAYER, "evidence": EVID, "note": {"type": "string"}, "added": {"type": "string", "format": "date"}}

def schema(name, prefix, required, props, extra_required_common=("confidence", "evidence")):
    p = {"id": idp(prefix)}
    p.update(props)
    for k, v in COMMON.items():
        p.setdefault(k, v)
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": BASE + name + ".schema.json", "title": name,
            "type": "object", "required": ["id"] + list(required) + [r for r in extra_required_common if r not in required],
            "additionalProperties": False, "properties": p}

S = "string"; I = "integer"
def t(x): return {"type": x}
def nullable(x): return {"type": [x, "null"]}
def arr(x): return {"type": "array", "items": x}

SCHEMAS = {
 "series": schema("series", "ser", ["title"], {"title": t(S), "network": idp("org"), "seasons": t(I), "episodes_total": t(I)}),
 "season": schema("season", "sea", ["series", "number"], {"series": idp("ser"), "number": t(I)}, ()),
 "source": schema("source", "src", ["tier", "type", "title", "url", "accessed"], {
     "tier": {"enum": ["T0", "T1", "T2", "T3", "T4"]}, "type": {"enum": ["episode", "podcast", "book", "article", "wiki", "interview", "dvd_commentary", "official"]},
     "title": t(S), "url": t(S), "accessed": t(S), "published": t(S), "extraction": t(S), "derived_from": idp("src"), "license_note": t(S)}, ()),
 "episode": schema("episode", "ep", ["series", "season", "number", "title"], {
     "series": idp("ser"), "season": idp("sea"), "number": t(I), "overall_number": nullable(I), "production_code": nullable(S), "title": t(S),
     "air_date": t(S), "directors": arr(t(S)), "writers": arr(t(S)), "story": idp("story"), "stub": t("boolean"),
     # v0.4: katalog (doplnkove); redakcni stav se nepise sem, pocita ho build do coverage manifestu
     "synopsis": {"type": "string", "minLength": 40}, "viewers_us_m": {"type": "number", "minimum": 0}, "part": {"enum": [1, 2]}, "combined_with": idp("ep")}),
 "episode_version": schema("episode_version", "ver", ["episode", "type"], {
     "episode": idp("ep"), "type": {"enum": ["nbc", "dvd", "stream", "superfan", "deleted"]}, "platform": t(S), "runtime_min": nullable(I),
     "release_date": nullable(S), "assembled_by": idp("per"), "segment_map": arr({"type": "object"})}, ()),
 "character": schema("character", "chr", ["name"], {"name": t(S), "portrayed_by": idp("per"), "aliases": arr(t(S)),
     "summary": t(S), "based_on": t(S), "billing": t(S),
     # v0.4: hloubka postavy
     "personality": t(S), "career": t(S), "relations_text": t(S), "family": arr(t(S)), "signature": arr(t(S)), "hobbies": arr(t(S)),
     "key_episodes": arr(idp("ep")), "gags": arr(idp("gag"))}, ()),
 "person": schema("person", "per", ["name"], {"name": t(S), "roles": arr({"type": "object"})}),
 "location": schema("location", "loc", ["name", "kind", "layer"], {
     "name": t(S), "parent": {"anyOf": [idp("loc"), {"type": "null"}]}, "kind": {"enum": ["building", "suite", "zone", "room", "pod", "workstation", "exterior", "offsite", "production_site"]},
     "address": t(S), "aliases": arr(t(S)), "filmed_at": idp("loc"), "valid_from": idp("ep"), "valid_to": idp("ep")}),
 "object": schema("object", "obj", ["name", "kind"], {"name": t(S), "kind": {"enum": ["prop", "furniture", "electronics", "decor", "vehicle", "costume"]}}),
 "appearance": schema("appearance", "app", ["object", "episode"], {"object": idp("obj"), "episode": idp("ep"), "location": idp("loc"), "owner": idp("chr"), "timecode": TIME}),
 "gag": schema("gag", "gag", ["name", "layer"], {"name": t(S)}),
 "annotation": schema("annotation", "ann", ["episode", "kind", "text", "layer"], {
     "episode": idp("ep"), "kind": {"enum": ["production", "set", "prop", "improv", "deleted", "music", "culture", "costume", "casting", "writing", "continuity", "superfan", "trivia"]},
     "text": {"type": "string", "minLength": 10}, "timecode": TIME, "subjects": arr(ANY_ID),
     # v0.3: vysledek overeni proti zdroji T1 (doplnkove pole)
     "verification": {"type": "object", "required": ["status", "against", "date"], "additionalProperties": False, "properties": {
         "status": {"enum": ["C", "P", "N", "X"]}, "against": idp("src"), "method": t(S), "date": t(S)}}}),
 "episode_content": schema("episode_content", "epc", ["episode", "summary", "layer"], {
     "episode": idp("ep"), "summary": {"type": "string", "minLength": 80}, "subplots": arr(t(S)), "key_events": arr(t(S)),
     "characters": arr(idp("chr")), "locations": arr(idp("loc")), "props": arr(idp("obj")), "gags": arr(idp("gag")),
     # v0.3 (doplnkove): dej po bodech se zdrojem, sledovanost, otevrene otazky
     "beats": arr({"type": "object", "required": ["text", "source"], "additionalProperties": False, "properties": {"text": t(S), "source": idp("src"), "confidence": CONF}}),
     "viewers_us_m": {"type": "number", "minimum": 0}, "viewers_note": t(S), "open_questions": arr(t(S))}),
 "relation": schema("relation", "rel", ["from", "to", "type", "layer"], {
     "from": ANY_ID, "to": ANY_ID, "type": {"enum": ["related", "callback", "continuation", "contradicts", "same_location", "same_prop",
              "romance", "engagement", "marriage", "parent_of", "sibling_of", "cousin_of"]}, "reason": t(S),
     "valid_from": idp("ep"), "valid_to": idp("ep")}),
 "conflict": schema("conflict", "cnf", ["topic", "status", "variants"], {
     "topic": t(S), "status": {"enum": ["open", "resolved"]}, "resolution": t(S),
     "variants": arr({"type": "object", "required": ["source", "claim"], "properties": {"source": idp("src"), "claim": t(S)}, "additionalProperties": False})}, ()),
 "claim": schema("claim", "clm", ["subject", "predicate", "object", "layer"], {
     "subject": ANY_ID, "predicate": {"type": "string", "pattern": "^[a-z][a-z0-9_]*$"}, "object": {}, "valid_from": idp("ep"), "valid_to": idp("ep"),
     "contradicts": arr(idp("clm"))}),
 "occupancy": schema("occupancy", "occ", ["character", "workstation", "valid_from", "valid_to"], {
     "character": idp("chr"), "workstation": idp("loc"), "valid_from": idp("ep"), "valid_to": idp("ep")}),
 "layout": schema("layout", "layout", ["label", "valid_from", "valid_to", "shell"], {
     "label": t(S), "valid_from": idp("ep"), "valid_to": idp("ep"), "shell": idp("shell"), "scene_file": t(S)}),
 "placement": schema("placement", "plc", ["layout", "subject", "transform_ref", "valid_from", "valid_to"], {
     "layout": idp("layout"), "subject": ANY_ID, "transform_ref": idp("node"), "valid_from": idp("ep"), "valid_to": idp("ep")}),
 "gold": schema("gold", "gold", ["episode", "logline"], {
     "episode": idp("ep"), "logline": t(S), "why_it_matters": t(S), "beats_note": t(S), "beats": arr({"type": "object"}), "awards": arr({"type": "object"}),
     "versions": arr({"type": "object"}), "location_mapping": arr({"type": "object"}), "open_questions": arr(t(S))}),
 "webisode_series": schema("webisode_series", "wsr", ["title"], {
     "title": t(S), "episodes": nullable(I), "released_from": nullable(S), "released_to": t(S), "between": arr(idp("sea")), "during": idp("sea"), "credits": {"type": "object"}}),
 # Typy pripravene pro dalsi balicky (bez dat ve v0.2):
 "theory": schema("theory", "thy", ["title", "statement", "origin_url", "layer"], {
     "title": t(S), "statement": t(S), "origin_url": t(S), "subjects": arr(ANY_ID), "layer": {"const": "theory"}, "confidence": {"const": "D"}}),
 "collection": schema("collection", "col", ["title", "items"], {"title": t(S), "editorial": t(S), "items": arr({"type": "object", "required": ["ref"], "additionalProperties": False, "properties": {"ref": ANY_ID, "order": t(I), "text": t(S)}})}, ()),
 "music_track": schema("music_track", "mus", ["title"], {"title": t(S), "artist": t(S), "licensed": t("boolean")}),
 "cultural_reference": schema("cultural_reference", "ref", ["title"], {"title": t(S), "domain": t(S), "url": t(S)}),
 "event": schema("event", "evt", ["episode", "title", "layer"], {"episode": idp("ep"), "title": t(S), "participants": arr(idp("chr")), "location": idp("loc"), "objects": arr(idp("obj")), "timecode": TIME,
     # v0.4: episode = kde je udalost ukazana nebo odhalena; occurred_* = kdy nastala mimo obraz
     "occurred_after": idp("ep"), "occurred_before": idp("ep"), "revealed_in": idp("ep"), "subjects": arr(ANY_ID)}),
 "employment": schema("employment", "emp", ["character", "org", "role", "valid_from"], {"character": idp("chr"), "org": idp("org"), "branch": idp("loc"), "role": t(S), "valid_from": idp("ep"), "valid_to": idp("ep")}),
 "location_state": schema("location_state", "lst", ["location", "attribute", "value", "valid_from"], {"location": idp("loc"), "attribute": t(S), "value": {}, "valid_from": idp("ep"), "valid_to": idp("ep")}),
}

FILES = {  # soubor -> schema
 "series.jsonl": "series", "seasons.jsonl": "season", "sources.jsonl": "source", "episodes.jsonl": "episode", "episode_versions.jsonl": "episode_version",
 "characters.jsonl": "character", "people.jsonl": "person", "locations.jsonl": "location", "objects.jsonl": "object", "appearances.jsonl": "appearance",
 "gags.jsonl": "gag", "annotations.jsonl": "annotation", "episode_content.jsonl": "episode_content", "relations.jsonl": "relation",
 "conflicts.jsonl": "conflict", "claims.jsonl": "claim", "occupancy.jsonl": "occupancy", "layouts.jsonl": "layout", "placements.jsonl": "placement",
 "gold.jsonl": "gold", "webisode_series.jsonl": "webisode_series",
 # v0.3
 "employment.jsonl": "employment", "events.jsonl": "event", "collections.jsonl": "collection", "location_states.jsonl": "location_state",
}

# v0.3: lokalizacni overlay (data/i18n/<jazyk>/*.jsonl). Zaznam nema vlastni ID, klicem je dvojice ref + field.
SCHEMAS["translation"] = {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": BASE + "translation.schema.json", "title": "translation",
  "type": "object", "required": ["ref", "field", "lang", "text", "status", "source_lang", "source_hash"], "additionalProperties": False, "properties": {
   "ref": ANY_ID, "field": {"type": "string", "pattern": "^[a-z_]+(\\[[0-9]+\\](\\.[a-z_]+)?)?$"}, "lang": {"enum": ["en", "cs"]}, "text": {"type": "string", "minLength": 1},
   "status": {"enum": ["draft", "reviewed", "approved"]}, "source_lang": {"enum": ["cs", "en"]},
   "source_hash": {"type": "string", "pattern": "^[0-9a-f]{12}$"}, "translator": t(S), "note": t(S), "updated": t(S)}}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "schemas")
    os.makedirs(out, exist_ok=True)
    for n, s in SCHEMAS.items():
        with open(os.path.join(out, n + ".schema.json"), "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=2)
    with open(os.path.join(out, "_files.json"), "w") as f:
        json.dump(FILES, f, indent=2)
    print(len(SCHEMAS), "schemas")
