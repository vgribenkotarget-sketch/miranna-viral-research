"""
Stage 4 — Generate media. First frame in Nano Banana (Gemini Image), then
image-to-video in Kling.

For each production in content_plan.json:
  1. Nano Banana (gemini-2.5-flash-image) renders the first frame (9:16 still).
  2. Kling image-to-video animates that frame with the motion prompt.
Outputs land in output/<production_id>/ (frame.png, video.mp4) and the paths are
written back into content_plan.json.

Auth notes (verify against docs if a call 4xx's):
- Gemini: GEMINI_API_KEY, google-genai SDK, response_modalities=["IMAGE"].
- Kling: KLING_ACCESS_KEY + KLING_SECRET_KEY. Requests are signed with a short-lived
  HS256 JWT (iss=ak, exp=now+1800, nbf=now-5) sent as `Authorization: Bearer <jwt>`.
  Create: POST /v1/videos/image2video ; poll: GET /v1/videos/image2video/{task_id}.
"""
import os
import json
import time
import hmac
import base64
import hashlib
import mimetypes

import requests

import catalog
import assemble

IN = "content_plan.json"
OUTDIR = "output"

# --- Nano Banana (Gemini Image) ---------------------------------------------
IMAGE_MODEL = os.environ.get("IMAGE_MODEL", "gemini-2.5-flash-image")

# --- Kling ------------------------------------------------------------------
# Auth mode:
#   "bearer" — official single API key (KLING_API_KEY) sent as Authorization: Bearer <key> (default;
#              this is what kling.ai/dev/api-key issues — one key, shown once).
#   "jwt"    — legacy Open-Platform pair: KLING_ACCESS_KEY + KLING_SECRET_KEY -> signed JWT.
KLING_AUTH = os.environ.get("KLING_AUTH", "bearer")
KLING_BASE = os.environ.get("KLING_BASE", "https://api.klingai.com")   # confirm for your provider
KLING_MODEL = os.environ.get("KLING_MODEL", "kling-v2")       # verify current model name
KLING_MODE = os.environ.get("KLING_MODE", "std")              # std | pro
KLING_ASPECT = os.environ.get("KLING_ASPECT", "9:16")
POLL_EVERY = 10
POLL_MAX = 60  # * POLL_EVERY = up to 10 min per clip


# ---------- Nano Banana ------------------------------------------------------
def gen_first_frame(prompt, out_path, ref_images=None):
    """Render the first frame. If ref_images (a character's photos) are given, pass
    them to Nano Banana so the SAME face is kept across every video."""
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    full = (prompt or "").strip() + \
        "\n\nRender as a photorealistic 9:16 vertical still, social-media quality, natural lighting."
    contents = []
    for rp in (ref_images or []):
        mime = mimetypes.guess_type(rp)[0] or "image/jpeg"
        with open(rp, "rb") as fh:
            contents.append(types.Part.from_bytes(data=fh.read(), mime_type=mime))
    if ref_images:
        full = "Keep the SAME person shown in the reference image(s) — same face, hair, and look.\n" + full
    contents.append(full)
    resp = client.models.generate_content(
        model=IMAGE_MODEL,
        contents=contents,
        config=types.GenerateContentConfig(response_modalities=["IMAGE"]),
    )
    for cand in (resp.candidates or []):
        for part in (cand.content.parts or []):
            inline = getattr(part, "inline_data", None)
            if inline and inline.data:
                with open(out_path, "wb") as f:
                    f.write(inline.data)
                return out_path
    raise RuntimeError("Nano Banana returned no image")


# ---------- Kling ------------------------------------------------------------
def _b64url(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def kling_jwt():
    # HS256 JWT, signed inline so we depend only on the stdlib (no PyJWT /
    # cryptography). Kling wants iss=access-key, exp=+30min, nbf=-5s.
    ak = os.environ["KLING_ACCESS_KEY"]
    sk = os.environ["KLING_SECRET_KEY"]
    now = int(time.time())
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {"iss": ak, "exp": now + 1800, "nbf": now - 5}
    signing_input = _b64url(json.dumps(header, separators=(",", ":")).encode()) + "." + \
        _b64url(json.dumps(payload, separators=(",", ":")).encode())
    sig = hmac.new(sk.encode(), signing_input.encode(), hashlib.sha256).digest()
    return signing_input + "." + _b64url(sig)


def kling_headers():
    token = kling_jwt() if KLING_AUTH == "jwt" else os.environ["KLING_API_KEY"]
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


def _b64_image(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode(), mime


def kling_create(image_path, motion_prompt, duration):
    b64, _mime = _b64_image(image_path)
    body = {
        "model_name": KLING_MODEL,
        "mode": KLING_MODE,
        "duration": str(duration or 5),
        "image": b64,                 # base64 (no data: prefix) or a public URL
        "prompt": motion_prompt or "",
        "aspect_ratio": KLING_ASPECT,
        "cfg_scale": 0.5,
    }
    r = requests.post(f"{KLING_BASE}/v1/videos/image2video",
                      headers=kling_headers(), json=body, timeout=60)
    r.raise_for_status()
    data = r.json().get("data", {})
    task_id = data.get("task_id") or data.get("id")
    if not task_id:
        raise RuntimeError(f"Kling create: no task_id in {r.text[:200]}")
    return task_id


def kling_poll(task_id):
    url = f"{KLING_BASE}/v1/videos/image2video/{task_id}"
    for _ in range(POLL_MAX):
        r = requests.get(url, headers=kling_headers(), timeout=60)
        r.raise_for_status()
        data = r.json().get("data", {})
        status = (data.get("task_status") or "").lower()
        if status in ("succeed", "success", "completed"):
            vids = (data.get("task_result") or {}).get("videos") or []
            if vids and vids[0].get("url"):
                return vids[0]["url"]
            raise RuntimeError(f"Kling done but no video url: {json.dumps(data)[:200]}")
        if status in ("failed", "error"):
            raise RuntimeError(f"Kling failed: {data.get('task_status_msg') or json.dumps(data)[:200]}")
        time.sleep(POLL_EVERY)
    raise TimeoutError(f"Kling task {task_id} did not finish in time")


def download(url, out_path):
    r = requests.get(url, timeout=180)
    r.raise_for_status()
    with open(out_path, "wb") as f:
        f.write(r.content)
    return out_path


# ---------- Orchestration ----------------------------------------------------
def main():
    with open(IN, encoding="utf-8") as f:
        plan = json.load(f)
    prods = plan.get("productions", [])
    if not prods:
        raise SystemExit("no productions in " + IN)
    os.makedirs(OUTDIR, exist_ok=True)
    roster = catalog.load_roster()
    assets = catalog.load_app_assets()
    print(f"Generating media for {len(prods)} productions "
          f"(cast: {[c['id'] for c in roster] or 'none'})...")

    for p in prods:
        pid = p.get("id", "p")
        d = os.path.join(OUTDIR, pid)
        os.makedirs(d, exist_ok=True)
        frame = os.path.join(d, "frame.png")
        clip = os.path.join(d, "clip.mp4")
        final = os.path.join(d, "final.mp4")
        try:
            char = catalog.character_by_id(p.get("character_id"), roster)
            refs = char.get("refs") if char else None
            print(f"[{pid}] first frame (Nano Banana){' + char ' + p.get('character_id') if refs else ''}...")
            gen_first_frame(p.get("first_frame_prompt"), frame, ref_images=refs)
            p["first_frame_path"] = frame

            print(f"[{pid}] image->video (Kling)...")
            task = kling_create(frame, p.get("kling_prompt"), p.get("duration_s"))
            url = kling_poll(task)
            download(url, clip)
            p["clip_path"] = clip
            p["clip_url"] = url

            print(f"[{pid}] assemble product end-card (ffmpeg)...")
            integ = dict(p.get("product_integration") or {})
            integ["_asset_path"] = catalog.asset_path(integ.get("asset"), assets)
            path, note = assemble.build_final(clip, integ, assets, final)
            p["video_path"] = path
            p["assembly_note"] = note
            print(f"[{pid}] done -> {path} ({note})")
        except Exception as e:  # one failure must not sink the batch
            p["error"] = f"{type(e).__name__}: {e}"
            print(f"[{pid}] ERROR: {p['error']}")

    with open(IN, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=2)
    ok = sum(1 for p in prods if p.get("video_path"))
    print(f"\nGenerated {ok}/{len(prods)} videos -> {OUTDIR}/ (paths written to {IN})")


if __name__ == "__main__":
    main()
