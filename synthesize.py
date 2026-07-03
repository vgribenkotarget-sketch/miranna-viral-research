"""
Stage 3 — Patterns + product-fit + production briefs (Claude API).

Reads research_analyzed.csv (priority=1 rows carrying Stage-2 analysis) and asks
Claude to do what a human strategist would: find the repeating viral formulas and,
for each, hand back a Miranna-ready production brief — hook, shot script, a
first-frame image prompt (for Nano Banana), and a Kling image-to-video prompt.

Output -> content_plan.json:
{
  "hypotheses": [ {id, title, formula, miranna_angle, saved_summary, why} , ...],   # 5-8
  "hooks":      [ "...", ... ],                                                       # 15-20
  "glossary":   [ {term, meaning}, ... ],
  "productions":[ {id, hypothesis_id, caption, shot_script,
                   first_frame_prompt, kling_prompt, duration_s} , ... ]
}

Every text field is passed through guardrails.is_brand_safe(); unsafe items are
dropped and logged. No medical claims, no banned phrases — enforced in code, not
just asked for in the prompt.
"""
import os
import csv
import json

import requests

import guardrails

IN = "research_analyzed.csv"
OUT = "content_plan.json"

# Claude API (Anthropic). Model is overridable; default balances quality/cost for
# a weekly batch. Set ANTHROPIC_MODEL to a stronger model for higher-stakes runs.
ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5")
MAX_TOKENS = 8000

N_PRODUCTIONS = int(os.environ.get("N_PRODUCTIONS", "3"))  # how many videos to brief (Kling cost control)

# The brand contract handed to Claude. Mirrors CLAUDE.md so the model writes in
# Miranna's voice and never crosses the medical line.
BRAND = """You are the content strategist for Miranna, an app of audio summaries of books and
podcasts on women's health, wellness, and well-being. Goal of content: organic reach -> app installs.

AUDIENCE: US women 28-45. Educated, busy, health-conscious, no time to read whole books.
They want practical, science-backed answers with zero pseudoscience and zero lecturing.

BRAND VOICE: "the smart friend who read everything for you." Not a teacher, not a doctor,
not a motivational coach. Warm, concrete, respects the reader's time. Hooks work through
curiosity and relief, never through anxiety.

HARD RULES (never break):
- NO MEDICINE. No diagnosis, treatment, dosage, or clinical claims. Only a lifestyle /
  awareness / support angle. Not "how to cure anxiety" but "tools that help with everyday anxiety."
- Every pattern MUST be re-fitted to Miranna: a women's-health angle (US 30+) + a specific,
  plausible Miranna summary (name a real-sounding book/podcast summary topic).
- All output in American English.
- BANNED phrases: "delve into", "it's worth noting", "in conclusion", "as an AI", "tapestry",
  "multifaceted", "comprehensive guide" — and any similar AI cliche.
- Do not invent metrics or facts."""

TASK = """Below is analyzed data on viral short-form videos (the winning FORMAT is worth capturing
even when the source video is off-theme — you re-fit the angle to Miranna).

Find the repeating viral formulas (visual formula, hook, semantic formula, audience language).
Then return ONLY a JSON object (no markdown fences, no preamble) with these keys:

{
  "hypotheses": [   // 5-8 items, each a content bet for women's health (US 30+)
    {
      "id": "h1",
      "title": "short name of the content hypothesis",
      "formula": "the transferable viral formula this is built on",
      "miranna_angle": "the women's-health angle, lifestyle framing (no medicine)",
      "saved_summary": "a specific Miranna summary to attach (book/podcast topic)",
      "why": "one sentence on why this should travel"
    }
  ],
  "hooks": [ "15-20 scroll-stopping opening lines, Miranna voice, English, no banned phrases, no medical claims" ],
  "glossary": [ { "term": "audience phrase / pain point", "meaning": "what it signals" } ],
  "productions": [   // exactly %(n)d, the strongest hypotheses turned into shootable briefs
    {
      "id": "p1",
      "hypothesis_id": "h1",
      "caption": "the Instagram caption in Miranna voice (English), with a soft app CTA",
      "shot_script": "second-by-second script: on-screen text + what happens, 5-10s vertical reel",
      "first_frame_prompt": "a vivid prompt for an image model to generate the FIRST FRAME: a photoreal 9:16 vertical still, describe subject, setting, lighting, mood, on-screen hook text if any",
      "kling_prompt": "a prompt describing the MOTION for image-to-video from that first frame: camera move, subject motion, pacing, 5s",
      "duration_s": 5
    }
  ]
}

Keep every field concrete and production-ready. Return %(n)d productions.

=== ANALYZED VIRAL DATA (priority reels) ==="""


def load_targets():
    with open(IN, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    # priority reels that actually carry Stage-2 analysis
    targets = [r for r in rows if r.get("priority") == "1" and (r.get("hook") or r.get("semantic_formula"))]
    if not targets:  # fall back to any priority reel (captions still inform patterns)
        targets = [r for r in rows if r.get("priority") == "1"]
    return targets


def compact(rows):
    """Trim each reel to the signal fields, so the prompt stays lean."""
    keep = ["account", "views", "breakout_ratio", "format_type", "hook",
            "visual_formula", "semantic_formula", "topic", "audience_language", "caption"]
    out = []
    for r in rows:
        out.append({k: (r.get(k) or "") for k in keep})
    return out


def call_claude(payload_text):
    body = {
        "model": MODEL,
        "max_tokens": MAX_TOKENS,
        "system": BRAND,
        "messages": [{"role": "user", "content": payload_text}],
    }
    headers = {
        "x-api-key": os.environ["ANTHROPIC_API_KEY"],
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    r = requests.post(ANTHROPIC_URL, headers=headers, json=body, timeout=180)
    r.raise_for_status()
    data = r.json()
    return "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")


def parse_json(text):
    t = (text or "").strip()
    t = t.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    # be forgiving: grab the outermost {...}
    if not t.startswith("{"):
        i, j = t.find("{"), t.rfind("}")
        if i != -1 and j != -1:
            t = t[i:j + 1]
    return json.loads(t)


def scrub(plan):
    """Drop any hook / production whose text trips the guardrails. Log every drop."""
    safe_hooks = []
    for h in plan.get("hooks", []):
        ok, why = guardrails.is_brand_safe(h)
        if ok:
            safe_hooks.append(h)
        else:
            print(f"  drop hook: {why} :: {h[:60]}")
    plan["hooks"] = safe_hooks

    safe_prod = []
    for p in plan.get("productions", []):
        ok, why = guardrails.is_brand_safe(
            p.get("caption"), p.get("shot_script"),
            p.get("first_frame_prompt"), p.get("kling_prompt"))
        if ok:
            safe_prod.append(p)
        else:
            print(f"  drop production {p.get('id')}: {why}")
    plan["productions"] = safe_prod
    return plan


def main():
    targets = load_targets()
    print(f"Synthesizing from {len(targets)} priority reels (model={MODEL})...")
    if not targets:
        raise SystemExit("no priority reels with analysis in " + IN)

    prompt = (TASK % {"n": N_PRODUCTIONS}) + "\n" + json.dumps(compact(targets), ensure_ascii=False, indent=1)
    raw = call_claude(prompt)
    plan = parse_json(raw)
    plan = scrub(plan)

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=2)
    print(f"hypotheses: {len(plan.get('hypotheses', []))} | hooks: {len(plan.get('hooks', []))} "
          f"| productions: {len(plan.get('productions', []))} -> {OUT}")


if __name__ == "__main__":
    main()
