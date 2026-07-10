"""
Character roster + Miranna app assets — the material the pipeline draws on.

- characters/roster.json : the small cast (2-4). Each character has reference
  photos so Nano Banana keeps the same face across every weekly video.
- assets/miranna/manifest.json : the real Miranna logo + app screenshots (and an
  optional screencast) that Stage 4 splices INTO the video as the product moment.

Both loaders resolve file paths and quietly skip anything not present yet, so the
pipeline runs (with graceful fallbacks) before every asset has been uploaded.
"""
import os
import json

ROSTER_FILE = os.environ.get("ROSTER_FILE", "characters/roster.json")
ASSETS_FILE = os.environ.get("ASSETS_FILE", "assets/miranna/manifest.json")
SUMMARIES_FILE = os.environ.get("SUMMARIES_FILE", "assets/miranna/summaries.json")


def _exists(p):
    return bool(p) and os.path.isfile(p)


def load_roster():
    """Return the cast as a list of dicts. `refs` is filtered to files that exist."""
    if not _exists(ROSTER_FILE):
        return []
    with open(ROSTER_FILE, encoding="utf-8") as f:
        data = json.load(f)
    chars = data.get("characters", data) if isinstance(data, dict) else data
    for c in chars:
        c["refs"] = [r for r in c.get("refs", []) if _exists(r)]
        c["has_refs"] = bool(c["refs"])
    return chars


def character_by_id(cid, roster=None):
    for c in (roster or load_roster()):
        if c.get("id") == cid:
            return c
    return None


def load_app_assets():
    """Return the Miranna asset manifest with only the files that actually exist."""
    if not _exists(ASSETS_FILE):
        return {"logo": None, "screencast": None, "screens": [], "cta_default": "Full summary on Miranna"}
    with open(ASSETS_FILE, encoding="utf-8") as f:
        m = json.load(f)
    m["logo"] = m.get("logo") if _exists(m.get("logo")) else None
    m["screencast"] = m.get("screencast") if _exists(m.get("screencast")) else None
    m["screens"] = [s for s in m.get("screens", []) if _exists(s.get("file"))]
    m.setdefault("cta_default", "Full summary on Miranna")
    return m


def load_summaries():
    """Return the real Miranna summary catalog (title/author/type/category/blurb)."""
    if not _exists(SUMMARIES_FILE):
        return {"categories": [], "summaries": []}
    with open(SUMMARIES_FILE, encoding="utf-8") as f:
        return json.load(f)


def asset_path(name, assets=None):
    """Resolve a product_integration `asset` value to a real file path (or None)."""
    a = assets or load_app_assets()
    if not name:
        return None
    if name == "screencast":
        return a.get("screencast")
    for s in a.get("screens", []):
        if s.get("file", "").endswith(name) or s.get("id") == name:
            return s["file"]
    return name if _exists(name) else None


if __name__ == "__main__":
    print("roster:", [(c["id"], len(c["refs"])) for c in load_roster()])
    print("assets:", json.dumps(load_app_assets(), indent=1))
