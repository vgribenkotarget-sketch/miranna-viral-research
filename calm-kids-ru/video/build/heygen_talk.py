"""Говорящие крупные планы через HeyGen API: кадр (картинка) + утверждённая реплика -> видео 9:16 с губами в такт.
Ключ подставляет прокси среды (заголовок X-Api-Key), в коде его нет.
Запуск: python3 heygen_talk.py [номер_кадра ...]  (без аргументов — все)."""
import json, subprocess, sys, time, pathlib

V = pathlib.Path(__file__).resolve().parents[1]
OUT = V / "klipy" / "heygen"
OUT.mkdir(parents=True, exist_ok=True)
K, R = V / "kadry", V / "repliki" / "fast"

SHOTS = {
    "1.3": ("scena-1/1.3-mama-krupno.png", "1.3-mama"),
    "2.2": ("scena-1/1.3-mama-krupno.png", "2.2-mama"),
    "2.1": ("scena-1/2.1-babushka-krupno.png", "2.1-babushka"),
    "2.4": ("scena-1/2.4-papa-krupno.png", "2.4-muzh"),
    "3.2": ("scena-3-4/3.2-vosp-krupno.png", "3.2-vosp"),
    "3.3": ("scena-3-4/3.3-mama-krupno.png", "3.3-mama"),
    "4.1a": ("scena-3-4/4.1a-vosp2-krupno.png", "4.1-vosp2"),
    "4.1b": ("scena-3-4/4.1b-olya-krupno.png", "4.2-olya"),
    "4.3": ("scena-3-4/4.2-mama-krupno.png", "4.3-mama"),
    "4.4": ("scena-3-4/4.1b-olya-krupno.png", "4.4-olya"),
    "7.5": ("scena-5-7/7.5-babushka-krupno.png", "7.5-babushka"),
    "7.6": ("scena-5-7/7.6-mama-krupno.png", "7.6-mama"),
}
API = "https://api.heygen.com"
GAZE = {
    "1.3": "looks down to the right at a small child standing next to her, never looks into the camera lens, subtle head movement and blinking, hands stay still and out of frame, no gestures",
}

def curl(args):
    r = subprocess.run(["curl", "-sS"] + args, capture_output=True, text=True)
    return json.loads(r.stdout)

def upload(path):
    d = curl(["-X", "POST", f"{API}/v3/assets", "-H", "X-Api-Key: proxy-injected", "-F", f"file=@{path}"])
    return d["data"].get("asset_id") or d["data"]["id"]

def main(keys):
    jobs = {}
    for k in keys:
        img, aud = SHOTS[k]
        ia, aa = upload(K / img), upload(R / f"{aud}.wav")
        body = {"type": "image", "image": {"type": "asset_id", "asset_id": ia}, "audio_asset_id": aa,
                "aspect_ratio": "9:16", "resolution": "1080p", "expressiveness": "low",
                "motion_prompt": GAZE.get(k, "speaks to a person off-camera, never looks into the camera lens, keeps the same gaze direction as in the image, subtle natural head movement and blinking, hands stay still and out of frame, no gestures")}
        d = curl(["-X", "POST", f"{API}/v3/videos", "-H", "X-Api-Key: proxy-injected", "-H", "Content-Type: application/json", "-d", json.dumps(body)])
        if "data" not in d:
            print(k, "ERROR", json.dumps(d)[:400]); continue
        jobs[k] = d["data"]["video_id"]; print(k, "submitted", jobs[k], flush=True)
    while jobs:
        time.sleep(15)
        for k, vid in list(jobs.items()):
            d = curl(["-H", "X-Api-Key: proxy-injected", f"{API}/v3/videos/{vid}"])["data"]
            if d["status"] == "completed":
                subprocess.run(["curl", "-sS", "-o", str(OUT / f"{k}.mp4"), d["video_url"]])
                print(k, "done", flush=True); del jobs[k]
            elif d["status"] == "failed":
                print(k, "FAILED", d.get("failure_message") or d.get("failure_code"), flush=True); del jobs[k]

if __name__ == "__main__":
    main(sys.argv[1:] or list(SHOTS))
