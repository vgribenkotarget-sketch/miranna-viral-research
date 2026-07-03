"""
Final-cut assembly (ffmpeg) — splice the real Miranna app moment onto the clip.

Stage 4 generates the main beat with Kling; this module cuts to the actual app
screen (screencast or screenshot) with the on-screen CTA and logo, producing the
final vertical reel. ffmpeg ships on the GitHub runner.

build_final(clip, integ, assets, out) is defensive: if ffmpeg or the assets are
missing it falls back to the raw clip and returns (out, note) so the pipeline
never dies on the edit step.
"""
import os
import re
import shutil
import subprocess

W = int(os.environ.get("VIDEO_W", "720"))
H = int(os.environ.get("VIDEO_H", "1280"))
FPS = int(os.environ.get("VIDEO_FPS", "30"))
FONT = os.environ.get("CTA_FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")

NORM = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
        f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,fps={FPS},format=yuv420p")


def _have_ffmpeg():
    return shutil.which("ffmpeg") is not None


def _esc(text):
    """Make a CTA string safe for ffmpeg drawtext."""
    t = re.sub(r"[^\w \-\.,!?'&+/]", "", text or "")[:80]
    return t.replace("\\", "").replace("'", "").replace(":", "\\:").replace("%", "")


def _is_video(path):
    return path and os.path.splitext(path)[1].lower() in (".mp4", ".mov", ".webm", ".m4v")


def build_final(clip, integ, assets, out):
    """Concat `clip` + a product end-card built from the app asset. Returns (path, note)."""
    integ = integ or {}
    asset = integ.get("_asset_path")           # resolved by caller (catalog.asset_path)
    logo = assets.get("logo") if assets else None
    cta = _esc(integ.get("cta_text") or (assets or {}).get("cta_default") or "Full summary on Miranna")
    sec = int(integ.get("seconds") or 3)

    if not _have_ffmpeg():
        shutil.copyfile(clip, out)
        return out, "ffmpeg missing — returned raw clip"
    if not asset and not logo:
        shutil.copyfile(clip, out)
        return out, "no app asset/logo — returned raw clip (add assets/miranna/*)"

    # end-card visual source: the app screen if we have one, else the logo on black
    endcard_src = asset or logo
    inputs = ["-i", clip]
    if _is_video(endcard_src):
        inputs += ["-t", str(sec), "-i", endcard_src]
    else:
        inputs += ["-loop", "1", "-t", str(sec), "-i", endcard_src]
    idx_logo = None
    if logo and asset:                          # overlay logo only when the screen is the bg
        inputs += ["-i", logo]
        idx_logo = 2
    idx_audio = (3 if idx_logo else 2)
    inputs += ["-f", "lavfi", "-t", "1", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]

    draw = (f"drawtext=fontfile={FONT}:text='{cta}':fontcolor=white:fontsize=46:"
            f"box=1:boxcolor=black@0.55:boxborderw=22:line_spacing=8:"
            f"x=(w-text_w)/2:y=h-h/4")
    fc = [f"[0:v]{NORM}[v0]", f"[1:v]{NORM},{draw}[e0]"]
    if idx_logo:
        fc.append(f"[{idx_logo}:v]scale=200:-1[lg]")
        fc.append("[e0][lg]overlay=(W-w)/2:H*0.10[v1]")
        last = "[v1]"
    else:
        fc.append("[e0]null[v1]")
        last = "[v1]"
    fc.append(f"[v0]{last}concat=n=2:v=1:a=0[v]")

    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[v]", "-map", f"{idx_audio}:a", "-shortest",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        return out, "assembled with product end-card"
    except subprocess.CalledProcessError as e:
        shutil.copyfile(clip, out)
        return out, f"ffmpeg failed ({e.stderr[-200:] if e.stderr else e}); returned raw clip"


if __name__ == "__main__":
    # print the command that WOULD run, for inspection without ffmpeg/assets
    print("NORM:", NORM)
    print("esc test:", _esc("Full summary on Miranna: 12 min 100% free!"))
