"""
Stage 2 — Watch video.
Takes top-performer reels from research.csv, downloads each clip, and has
Gemini Flash Lite *watch* it (not just read a transcript) to extract the hook,
visual formula, semantic formula, format type, and audience language.
Writes research_analyzed.csv.

Notes:
- MODEL string and the google-genai call pattern can shift between SDK versions;
  if generate_content errors, confirm the current model id and file-upload flow
  in the Gemini API docs and adjust below.
- We only EXTRACT what is observable in the video. We never invent medical
  claims; if the reel itself makes a medical claim, we flag it.
"""
import os
import csv
import json
import tempfile

import requests
from google import genai  # pip install google-genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-2.5-flash-lite"  # verify current model id

IN = "research.csv"
OUT = "research_analyzed.csv"
ONLY_TOP = True  # analyze only priority reels (viral AND breakout) to save credits

PROMPT = """You are analyzing a short-form wellness video (Instagram Reel) to help a
women's-wellness brand understand what makes it work. Watch the video and return
ONLY a JSON object (no markdown, no preamble) with these keys, all in English:

{
  "hook": "the first 1-3 seconds — the exact on-screen text or spoken opener that stops the scroll",
  "visual_formula": "how it looks: shot type, setting, on-screen captions, editing rhythm, AI-creator or real person",
  "semantic_formula": "the underlying content pattern, e.g. 'before/after', 'day N of challenge', 'myth vs reality', 'list of N signs'",
  "format_type": "one short tag: talking_head | before_after | listicle | challenge | skit | text_overlay | other",
  "topic": "what it is actually about, in a few words",
  "audience_language": ["3-6 exact phrases or pain-points in the audience's own words"],
  "makes_medical_claim": true or false
}

Extract only what is observable. Do not invent. Keep each field concise."""


def rows_in():
    with open(IN, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def download(url):
    if not url:
        return None
    try:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tmp.write(r.content)
        tmp.close()
        return tmp.name
    except requests.RequestException as e:
        print(f"  ! download failed: {e}")
        return None


def analyze(path):
    up = client.files.upload(file=path)
    resp = client.models.generate_content(model=MODEL, contents=[up, PROMPT])
    text = (resp.text or "").strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"raw": text}


def main():
    rows = rows_in()
    targets = [r for r in rows if (r.get("priority") == "1")] if ONLY_TOP else rows
    print(f"Analyzing {len(targets)} reels...")

    extra_cols = ["hook", "visual_formula", "semantic_formula", "format_type",
                  "topic", "audience_language", "makes_medical_claim"]

    for i, r in enumerate(targets, 1):
        print(f"[{i}/{len(targets)}] @{r['account']} {r['post_url']}")
        path = download(r.get("video_url"))
        result = analyze(path) if path else {}
        if path and os.path.exists(path):
            os.remove(path)
        for c in extra_cols:
            v = result.get(c, "")
            r[c] = "; ".join(v) if isinstance(v, list) else v

    # merge analyzed fields back; non-analyzed rows keep empty extra cols
    cols = list(rows[0].keys()) + [c for c in extra_cols if c not in rows[0]]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"\nDone -> {OUT}")


if __name__ == "__main__":
    main()
