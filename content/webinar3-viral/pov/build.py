"""Рилс POV «Просто обняла» (вебинар 03), без лиц.
Сцена 1 — видео Higgsfield kling3_0 (hug.mp4, из кадра s1.png), сцены 2–3 — кадры s2/s3.png с медленным наездом.
python3 build.py -> оверлеи ov/*.html -> node render.mjs (PNG) -> FFMPEG=... python3 build.py --video"""
import os, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

# (имя, начало, конец, строки); строки появляются по очереди внутри сцены
SCENES = [
    ("hug", 0.0, 5.0),
    ("pull", 5.0, 9.0),
    ("sofa", 9.0, 14.5),
    ("dark", 14.5, 18.0),
    ("final", 18.0, 21.5),
]
DUR = SCENES[-1][2]

# (появление, исчезновение, файл оверлея)
CAPS = [
    (0.3, 5.0, "c1"),    # POV: ты просто обняла мужа на кухне
    (2.4, 5.0, "c1b"),   # + Просто так. Без продолжения
    (5.2, 9.0, "c2"),    # А он уже: «Пойдём в спальню?»
    (9.2, 14.5, "c3"),   # И ты перестаёшь обнимать первой
    (11.4, 14.5, "c3b"), # + Чтобы потом не пришлось отказывать
    (14.5, 18.0, "dark"),
    (18.0, DUR, "final"),
]

CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
body{font-family:'Golos Text',sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.cap{position:absolute;left:70px;right:70px;top:260px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center}
.cap div{background:#fff;color:#14151C;font-size:56px;font-weight:700;line-height:1.18;padding:14px 28px;border-radius:20px;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.cap .pov{background:#14151C;color:#fff}
.cap .soft{background:rgba(255,255,255,.88);font-weight:600;font-size:48px}
"""

def page(body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS.replace('url(fonts/', 'url(../fonts/')}{CSS}</style></head><body>{body}</body></html>"

def cap(*lines):
    return '<div class="cap">' + "".join(lines) + "</div>"

L1 = '<div class="pov">POV: ты просто обняла мужа на кухне</div>'
L1B = '<div class="soft">Просто так. Без продолжения</div>'
L3 = '<div>И ты перестаёшь обнимать первой</div>'
L3B = '<div class="soft">Чтобы потом не пришлось отказывать</div>'

OV = {
    "c1": cap(L1),
    "c1b": cap(L1, L1B),
    "c2": cap('<div>А он уже:<br>«Пойдём в спальню?» 😏</div>'),
    "c3": cap(L3),
    "c3b": cap(L3, L3B),
    "dark": """<div style="position:absolute;inset:0;background:rgba(20,21,28,.86);color:#fff;padding:0 90px;display:flex;flex-direction:column;justify-content:center">
<div style="font-size:66px;font-weight:800;line-height:1.12;letter-spacing:-.02em">Когда любое прикосновение — <span style="color:#FDB8F6">«приглашение»</span>, хочется прикасаться реже</div>
<div style="margin-top:44px;font-size:46px;line-height:1.3;color:#D6E2FC">Дело не в любви. Желанию нужна близость без обязательного продолжения</div></div>""",
    "final": """<div style="position:absolute;inset:0;background:#3D6AE8;color:#fff;padding:0 80px;display:flex;flex-direction:column;justify-content:center">
<div style="display:flex;align-items:center;gap:16px;font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.2em"><img src="../logo.png" style="width:60px;height:60px;border-radius:14px">MIRANNA · БИОХАКИНГ-КЛУБ</div>
<div style="margin-top:60px;display:inline-block;align-self:flex-start;background:#D4FF3A;color:#14151C;font-weight:800;font-size:44px;padding:14px 30px;border-radius:999px">12 ноября · онлайн</div>
<div style="margin-top:40px;font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-.03em">Встреча с врачом-сeксологом</div>
<div style="margin-top:36px;font-size:54px;line-height:1.25;font-weight:600">Почему уходит желание и как его вернуть</div>
<div style="margin-top:80px;font-size:38px;color:#D6E2FC">Ссылка в шапке профиля</div></div>""",
}

def overlays():
    ov = HERE / "ov"; ov.mkdir(exist_ok=True)
    for k, body in OV.items():
        (ov / f"{k}.html").write_text(page(body))

def video():
    ff = os.environ["FFMPEG"]
    # фон: hug.mp4 5 с, затем s2 и s3 с медленным наездом, затем s3 под затемнением
    def still(src, d):
        return ["-loop", "1", "-t", str(d), "-framerate", "30", "-i", src]
    inp = ["-i", "hug.mp4"] + still("s2.png", 4.0) + still("s3.png", 9.0)
    for _, _, n in CAPS:
        inp += ["-loop", "1", "-t", str(DUR), "-framerate", "30", "-i", f"ov/{n}.png"]
    zoom = lambda i, d, tag: (f"[{i}:v]scale=1242:2218:flags=lanczos,"
                              f"crop=1080:1920:x='(iw-ow)/2*(1-0.6*t/{d})':y='(ih-oh)/2*(1-0.6*t/{d})',"
                              f"scale=1080:1920,setsar=1,fps=30[{tag}];")
    fc = ("[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,trim=0:5,setpts=PTS-STARTPTS[v1];"
          + zoom(1, 4.0, "v2") + zoom(2, 9.0, "v3")
          + "[v1][v2][v3]concat=n=3:v=1[base0];[base0]tpad=stop_mode=clone:stop_duration=4[base];")
    last = "base"
    for k, (a, b, _) in enumerate(CAPS):
        nxt = f"o{k}"
        fc += f"[{last}][{k + 3}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[{nxt}];"
        last = nxt
    fc = fc.rstrip(";")
    subprocess.run([ff, "-y", "-loglevel", "error", *inp, "-filter_complex", fc, "-map", f"[{last}]",
                    "-t", str(DUR), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", "30",
                    str(HERE / "reel-pov.mp4")], check=True, cwd=HERE)

if __name__ == "__main__":
    video() if "--video" in sys.argv else overlays()
