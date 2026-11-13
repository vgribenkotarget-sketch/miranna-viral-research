"""HeyGen по картинке: python3 heygen_img.py кадр.png реплика.wav out.mp4 "направление взгляда"
Ключ подставляет прокси (X-Api-Key)."""
import json, subprocess, sys, time
API = "https://api.heygen.com"; H = ["-H", "X-Api-Key: proxy-injected"]
def curl(a): return json.loads(subprocess.run(["curl", "-sS"] + a, capture_output=True, text=True).stdout)
def upload(p):
    d = curl(["-X", "POST", f"{API}/v3/assets"] + H + ["-F", f"file=@{p}"])["data"]; return d.get("asset_id") or d["id"]
def main(img, aud, out, gaze):
    body = {"type": "image", "image": {"type": "asset_id", "asset_id": upload(img)}, "audio_asset_id": upload(aud),
            "aspect_ratio": "9:16", "resolution": "1080p", "expressiveness": "low",
            "motion_prompt": f"Cinematic drama close-up. The person keeps looking {gaze} at the other character, exactly the same gaze direction as in the image, and never looks into the camera lens. Only subtle natural head movement, blinking and facial expression. No hand gestures, hands never appear. The camera does not move. The foreground shoulder stays still."}
    d = curl(["-X", "POST", f"{API}/v3/videos"] + H + ["-H", "Content-Type: application/json", "-d", json.dumps(body)])
    if "data" not in d: print("ERROR", json.dumps(d)[:400]); sys.exit(1)
    vid = d["data"]["video_id"]; print("submitted", vid, flush=True)
    while True:
        time.sleep(15); s = curl(H + [f"{API}/v3/videos/{vid}"])["data"]
        if s["status"] == "completed": subprocess.run(["curl", "-sS", "-o", out, s["video_url"]], check=True); print("done", out); return
        if s["status"] == "failed": print("FAILED", s.get("failure_message") or s.get("failure_code")); sys.exit(1)
if __name__ == "__main__": main(*sys.argv[1:5])
