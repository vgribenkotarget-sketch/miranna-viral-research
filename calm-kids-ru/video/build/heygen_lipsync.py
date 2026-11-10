"""Подгонка губ HeyGen (precision) на готовый клип: python3 heygen_lipsync.py video.mp4 audio.wav out.mp4 [задержка_сек]
Аудио дополняется тишиной до длины видео, реплика начинается с задержкой (по умолчанию 0.4 с)."""
import json, subprocess, sys, time, pathlib, tempfile

API = "https://api.heygen.com"
H = ["-H", "X-Api-Key: proxy-injected"]

def curl(args):
    return json.loads(subprocess.run(["curl", "-sS"] + args, capture_output=True, text=True).stdout)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)

def upload(p):
    d = curl(["-X", "POST", f"{API}/v3/assets"] + H + ["-F", f"file=@{p}"])["data"]
    return d.get("asset_id") or d["id"]

def main(video, audio, out, delay=0.4):
    vd = dur(video)
    tmp = pathlib.Path(tempfile.mkdtemp()) / "a.wav"
    ms = int(delay * 1000)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", audio, "-af", f"adelay={ms}:all=1,apad", "-t", f"{vd:.3f}", str(tmp)], check=True)
    va, aa = upload(video), upload(tmp)
    body = {"video": {"type": "asset_id", "asset_id": va}, "audio": {"type": "asset_id", "asset_id": aa},
            "mode": "precision", "enable_dynamic_duration": False, "keep_the_same_format": True}
    d = curl(["-X", "POST", f"{API}/v3/lipsyncs"] + H + ["-H", "Content-Type: application/json", "-d", json.dumps(body)])
    if "data" not in d:
        print("ERROR", json.dumps(d)[:500]); sys.exit(1)
    lid = d["data"].get("lipsync_id") or d["data"].get("id"); print("submitted", lid, flush=True)
    while True:
        time.sleep(15)
        s = curl(H + [f"{API}/v3/lipsyncs/{lid}"])["data"]
        if s["status"] == "completed":
            subprocess.run(["curl", "-sS", "-o", out, s["video_url"]], check=True); print("done", out); return
        if s["status"] == "failed":
            print("FAILED", s.get("failure_message")); sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 0.4)
