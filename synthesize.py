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
import catalog

IN = "research_analyzed.csv"
OUT = "content_plan.json"

# Synthesis backend:
#   "claude_cli" — run the `claude` CLI headless, authed by a Claude subscription
#                  (CLAUDE_CODE_OAUTH_TOKEN from `claude setup-token`). No API billing.
#   "api"        — call the Anthropic Messages API with ANTHROPIC_API_KEY (pay-as-you-go).
SYNTH_BACKEND = os.environ.get("SYNTH_BACKEND", "claude_cli")
ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5")
MAX_TOKENS = 8000

N_PRODUCTIONS = int(os.environ.get("N_PRODUCTIONS", "3"))  # how many videos to brief (Kling cost control)
MAX_SUMMARIES_IN_PROMPT = int(os.environ.get("MAX_SUMMARIES_IN_PROMPT", "200"))  # keep the prompt lean

PRODUCT_ONE_LINER = ("Miranna is an app of audio summaries of books and podcasts on women's health, "
                     "wellness and well-being — the smart friend who read everything and hands you the "
                     "10-15 minute version. Content goal: organic reach -> app installs.")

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
- Every pattern MUST be re-fitted to Miranna with a women's-health angle (US 30+) and a
  product tie-in on ONE of two levels:
  (a) SUMMARY-level — attach a specific REAL summary from the catalog when one genuinely
      fits the topic (stronger, concrete). Never invent a title.
  (b) PRODUCT-level — when no summary fits, tie to the app itself: "a whole app that reads
      the best books & podcasts on this and hands you the 12-minute version."
  Prefer (a) when a real summary fits; otherwise use (b). Never force a mismatched summary.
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
      "tie_in_level": "\"summary\" if a real summary fits, else \"product\"",
      "saved_summary": "the EXACT title of a real Miranna summary from the list below when tie_in_level=summary; null when tie_in_level=product (never invent a title)",
      "why": "one sentence on why this should travel"
    }
  ],
  "hooks": [ "15-20 scroll-stopping opening lines, Miranna voice, English, no banned phrases, no medical claims" ],
  "glossary": [ { "term": "audience phrase / pain point", "meaning": "what it signals" } ],
  "productions": [   // exactly %(n)d, the strongest hypotheses turned into shootable briefs
    {
      "id": "p1",
      "hypothesis_id": "h1",
      "character_id": "one id from the CAST below — pick who best fits this topic",
      "caption": "the Instagram caption in Miranna voice (English), with a soft app CTA",
      "shot_script": "second-by-second script: on-screen text + what happens, 5-10s vertical reel. The LAST beat hands off to the app.",
      "first_frame_prompt": "a vivid prompt for the FIRST FRAME: photoreal 9:16 vertical still. Describe the chosen character (they appear here), setting, lighting, mood, and the on-screen hook text",
      "kling_prompt": "the MOTION for image-to-video from that first frame: camera move, subject motion, pacing, ~5s",
      "product_integration": {
        "asset": "the app asset to splice in at the end — a screen id from APP ASSETS below, or \"screencast\"",
        "cta_text": "short on-screen CTA over the app moment, Miranna voice, no medical claims",
        "seconds": 3
      },
      "duration_s": 5
    }
  ]
}

Product tie-in mechanic (use it for EVERY production): the reel delivers ONE concrete
lifestyle idea, then the app is the payoff. If tie_in_level=summary, position the app as
where that specific full summary lives; if tie_in_level=product, position Miranna as the
app that reads the best books & podcasts on women's health and hands you the short version.
Either way the video ends by cutting to the real Miranna app screen (product_integration)
with the CTA. Never make the app a cure/fix — it's "the smart friend's full notes."

Only use character_id values and asset ids that exist in the CAST / APP ASSETS below.
Keep every field concrete and production-ready. Return %(n)d productions.

%(catalog)s
=== ANALYZED VIRAL DATA (priority reels) ==="""


def catalog_block():
    roster = catalog.load_roster()
    assets = catalog.load_app_assets()
    summaries = catalog.load_summaries()
    cast = [{"id": c["id"], "name": c.get("name"), "role": c.get("role"),
             "description": c.get("description")} for c in roster]
    screens = [{"id": s.get("id"), "shows": s.get("shows")} for s in assets.get("screens", [])]
    all_sums = summaries.get("summaries", [])
    sums = [{"title": s.get("title"), "author": s.get("author"), "type": s.get("type"),
             "category": s.get("category"), "blurb": (s.get("blurb") or "")[:140],
             "sensitive": s.get("sensitive", False)}
            for s in all_sums[:MAX_SUMMARIES_IN_PROMPT]]
    trimmed = len(all_sums) - len(sums)
    lines = ["=== PRODUCT ===", PRODUCT_ONE_LINER]
    lines.append("=== CAST (assign one per production) ===")
    lines.append(json.dumps(cast, ensure_ascii=False) if cast
                 else "(no characters defined yet — write first_frame_prompt with a described woman)")
    lines.append("=== REAL MIRANNA SUMMARIES (for tie_in_level=summary, saved_summary MUST be an exact title "
                 "from this list — never invent one; use tie_in_level=product when none fits) ===")
    lines.append(json.dumps(sums, ensure_ascii=False) if sums
                 else "(no summaries catalog yet — tie every production to the PRODUCT level)")
    if trimmed > 0:
        lines.append(f"(+{trimmed} more summaries in the library not shown here)")
    lines.append("For a summary marked sensitive:true, the source is clinical but your VIDEO must stay lifestyle/"
                 "awareness only — no medical claims.")
    lines.append("=== APP ASSETS (pick one to splice in as the product moment) ===")
    lines.append(json.dumps({"screens": screens,
                             "screencast_available": bool(assets.get("screencast")),
                             "cta_default": assets.get("cta_default")}, ensure_ascii=False))
    return "\n".join(lines) + "\n"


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
    if SYNTH_BACKEND == "claude_cli":
        return call_claude_cli(payload_text)
    return call_claude_api(payload_text)


def call_claude_cli(payload_text):
    """Run the `claude` CLI headless (single-shot text gen), authed by the Claude
    subscription via CLAUDE_CODE_OAUTH_TOKEN. Uses the account's default model."""
    import subprocess
    cmd = ["claude", "-p", payload_text,
           "--append-system-prompt", BRAND,
           "--output-format", "json",
           "--max-turns", "1"]
    if os.environ.get("ANTHROPIC_MODEL_CLI"):
        cmd += ["--model", os.environ["ANTHROPIC_MODEL_CLI"]]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError(f"claude CLI failed ({r.returncode}): {r.stderr[-400:]}")
    out = r.stdout.strip()
    try:                                  # --output-format json wraps text in {"result": ...}
        env = json.loads(out)
        return env.get("result", out) if isinstance(env, dict) else out
    except json.JSONDecodeError:
        return out


def call_claude_api(payload_text):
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
        cta = (p.get("product_integration") or {}).get("cta_text")
        ok, why = guardrails.is_brand_safe(
            p.get("caption"), p.get("shot_script"),
            p.get("first_frame_prompt"), p.get("kling_prompt"), cta)
        if ok:
            safe_prod.append(p)
        else:
            print(f"  drop production {p.get('id')}: {why}")
    plan["productions"] = safe_prod
    return plan


def main():
    targets = load_targets()
    print(f"Synthesizing from {len(targets)} priority reels "
          f"(backend={SYNTH_BACKEND}{'' if SYNTH_BACKEND=='claude_cli' else ', model='+MODEL})...")
    if not targets:
        raise SystemExit("no priority reels with analysis in " + IN)

    prompt = (TASK % {"n": N_PRODUCTIONS, "catalog": catalog_block()}) + "\n" + \
        json.dumps(compact(targets), ensure_ascii=False, indent=1)
    raw = call_claude(prompt)
    plan = parse_json(raw)
    plan = scrub(plan)

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=2)
    print(f"hypotheses: {len(plan.get('hypotheses', []))} | hooks: {len(plan.get('hooks', []))} "
          f"| productions: {len(plan.get('productions', []))} -> {OUT}")


if __name__ == "__main__":
    main()
