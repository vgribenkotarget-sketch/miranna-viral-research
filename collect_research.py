"""
Stage 1 — Collect (broad viral discovery for the women's-health umbrella).

Two sources feed one CSV:
  A) SEED ACCOUNTS  — pull each seed account's recent reels, compute the account's
     own median, and judge each reel by:
        viral    = views >= MIN_VIEWS               (absolute reach — "many millions")
        breakout = views >= BREAKOUT_X * acct_median (beat the account's OWN baseline)
        priority = viral AND breakout
  B) DISCOVERY      — the parser finds viral reels itself via hashtag / keyword
     search + trending, across accounts we did NOT seed. We can't cheaply compute
     each author's baseline here, so for discovery priority = viral (absolute) only.

We do NOT hard-filter by a narrow topic. A winning FORMAT/HOOK is worth capturing
even if the source video is off-theme — the Miranna product angle is applied later,
at synthesis (Stage 3). Keep MIN_VIEWS high enough that only true hits survive.

Endpoint paths follow ScrapeCreators' documented pattern; confirm exact paths/fields
via the ScrapeCreators Claude Code skill or docs.scrapecreators.com and adjust.
"""
import os
import csv
import time
import statistics
from datetime import datetime, timezone, timedelta

import requests

API_KEY = os.environ["SCRAPECREATORS_API_KEY"]
BASE = "https://api.scrapecreators.com"
HEADERS = {"x-api-key": API_KEY}

# --- Endpoints (verify via the ScrapeCreators skill / docs) -----------------
EP_POST = f"{BASE}/v1/instagram/post"                 # ?url=   -> single post + author
EP_USER_REELS = f"{BASE}/v1/instagram/user/reels"     # ?handle= -> recent reels
EP_SEARCH_REELS = f"{BASE}/v1/instagram/search/reels" # ?query= -> reels by keyword (CLI: instagram reels-search)
EP_HASHTAG = f"{BASE}/v1/instagram/hashtag"           # ?hashtag= -> hashtag posts/reels
EP_TRENDING = f"{BASE}/v1/instagram/reels/trending"   # trending reels (optional)

# === TEST CONFIG — women's-health umbrella ==================================
UMBRELLA = "women's health"
# Discovery seeds — how the parser finds viral videos on its own:
SEARCH_QUERIES = ["women's health", "hormone balance", "women wellness", "cycle syncing"]
SEARCH_HASHTAGS = ["womenshealth", "hormonehealth", "womenwellness", "cortisol", "perimenopause"]

MIN_VIEWS = 1_000_000    # absolute viral floor ("many millions")
BREAKOUT_X = 3.0         # seed reel must beat its account's median by this multiple
DISCOVERY = True         # let the parser find viral reels beyond the seed accounts
MAX_PER_QUERY = 40       # cap results per search query/hashtag (credit control)
# ============================================================================

DAYS_BACK = 90
SEEDS_FILE = "seeds.txt"
OUT = "research.csv"
SLEEP = 0.4


def get(url, params):
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, params=params, timeout=40)
            r.raise_for_status()
            return r.json()
        except requests.RequestException as e:
            print(f"  ! {e} (retry {attempt+1})")
            time.sleep(1.5 * (attempt + 1))
    return {}


def pick(obj, *paths, default=None):
    for path in paths:
        cur, ok = obj, True
        for key in path.split("."):
            if isinstance(cur, dict) and key in cur:
                cur = cur[key]
            else:
                ok = False
                break
        if ok and cur not in (None, "", []):
            return cur
    return default


def to_ts(v):
    if v is None:
        return None
    try:
        return datetime.fromtimestamp(int(v), tz=timezone.utc)
    except (ValueError, TypeError, OSError):
        pass
    try:
        return datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None


def author_of(post_json):
    node = post_json.get("data", post_json)
    return pick(node, "user.username", "owner.username", "author.username", "username")


def parse_reel(node):
    return {
        "account": pick(node, "user.username", "owner.username", "username", default=""),
        "post_url": pick(node, "url", "permalink", "link", default=""),
        "shortcode": pick(node, "shortcode", "code", "pk", default=""),
        "caption": (pick(node, "caption.text", "caption",
                         "edge_media_to_caption.edges.0.node.text", default="") or ""
                    ).replace("\n", " ").strip(),
        "views": int(pick(node, "play_count", "video_view_count", "view_count", "views", default=0) or 0),
        "likes": int(pick(node, "like_count", "likes", "edge_liked_by.count", default=0) or 0),
        "comments": int(pick(node, "comment_count", "comments", "edge_media_to_comment.count", default=0) or 0),
        "posted": to_ts(pick(node, "taken_at", "taken_at_timestamp", "timestamp", "created_at")),
        "duration_s": pick(node, "video_duration", "duration", default=""),
        "video_url": pick(node, "video_url", "video_versions.0.url", "media_url", default=""),
        "thumbnail": pick(node, "thumbnail_url", "display_url", "image_versions.0.url", default=""),
    }


def items_of(j):
    return pick(j, "reels", "items", "data", "data.items", "results", default=[]) or []


def recent(rows, cutoff):
    out = []
    for r in rows:
        if r["posted"] and r["posted"] < cutoff:
            continue
        out.append(r)
    return out


def collect_seed_accounts(cutoff):
    with open(SEEDS_FILE) as f:
        seeds = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    handles = set()
    for url in seeds:
        print(f"seed: {url}")
        h = author_of(get(EP_POST, {"url": url}))
        if h:
            handles.add(h)
        time.sleep(SLEEP)
    print(f"seed accounts: {sorted(handles)}\n")

    rows = []
    for h in sorted(handles):
        print(f"account: @{h}")
        acct = recent([{**parse_reel(it.get('node', it)), 'account': h}
                       for it in items_of(get(EP_USER_REELS, {"handle": h}))], cutoff)
        views = [r["views"] for r in acct] or [0]
        median = statistics.median(views) or 1
        for r in acct:
            ratio = round(r["views"] / median, 1)
            r.update(source="seed", acct_median_views=int(median), breakout_ratio=ratio,
                     viral=int(r["views"] >= MIN_VIEWS), breakout=int(ratio >= BREAKOUT_X))
            r["priority"] = int(r["viral"] and r["breakout"])
            rows.append(r)
        time.sleep(SLEEP)
    return rows


def discover(cutoff):
    rows = []
    for q in SEARCH_QUERIES:
        print(f"search: {q}")
        for r in recent([parse_reel(it.get('node', it))
                         for it in items_of(get(EP_SEARCH_REELS, {"query": q}))[:MAX_PER_QUERY]], cutoff):
            r.update(source="discovery", acct_median_views="", breakout_ratio="", breakout="")
            r["viral"] = int(r["views"] >= MIN_VIEWS)
            r["priority"] = r["viral"]  # no cheap baseline for discovery -> absolute reach decides
            rows.append(r)
        time.sleep(SLEEP)
    for tag in SEARCH_HASHTAGS:
        print(f"hashtag: #{tag}")
        for r in recent([parse_reel(it.get('node', it))
                         for it in items_of(get(EP_HASHTAG, {"hashtag": tag}))[:MAX_PER_QUERY]], cutoff):
            r.update(source="discovery", acct_median_views="", breakout_ratio="", breakout="")
            r["viral"] = int(r["views"] >= MIN_VIEWS)
            r["priority"] = r["viral"]
            rows.append(r)
        time.sleep(SLEEP)
    return rows


def main():
    cutoff = datetime.now(timezone.utc) - timedelta(days=DAYS_BACK)
    rows = collect_seed_accounts(cutoff)
    if DISCOVERY:
        rows += discover(cutoff)

    # dedupe by shortcode/url, keep the richer (seed) copy if duplicated
    seen, deduped = {}, []
    for r in sorted(rows, key=lambda x: x["source"] != "seed"):  # seed first
        key = r["shortcode"] or r["post_url"]
        if key and key in seen:
            continue
        seen[key] = True
        deduped.append(r)

    for r in deduped:
        r["posted"] = r["posted"].date().isoformat() if r["posted"] else ""

    deduped.sort(key=lambda r: (r["priority"], r["viral"], r["views"]), reverse=True)
    cols = ["source", "account", "post_url", "shortcode", "posted", "views", "likes",
            "comments", "duration_s", "acct_median_views", "breakout_ratio", "viral",
            "breakout", "priority", "caption", "video_url", "thumbnail"]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(deduped)

    pr = sum(int(r["priority"]) for r in deduped)
    vr = sum(int(r["viral"]) for r in deduped)
    print(f"\nUmbrella: {UMBRELLA} | reels: {len(deduped)} "
          f"({sum(r['source']=='seed' for r in deduped)} seed, "
          f"{sum(r['source']=='discovery' for r in deduped)} discovery)")
    print(f"viral (>= {MIN_VIEWS:,}): {vr} | priority: {pr} -> {OUT}")


if __name__ == "__main__":
    main()
