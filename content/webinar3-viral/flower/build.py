"""Рилс «Моё либидо» (вебинар 03): пион вянет под гасящие фразы, распускается под поддерживающие, финал — анонс.
Видео цветка: Higgsfield kling3_0 (wilt.mp4), распускание — то же видео задом наперёд.
python3 build.py -> оверлеи ov/*.png (node render.mjs) -> FFMPEG=... python3 build.py --video"""
import pathlib, subprocess, sys

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

DOWN = ["«Ну что опять не так?»", "«Ты снова без настроения?»", "«Раньше ты была другая»",
        "«Ты меня вообще хочешь?»", "«От чего ты так устала?»", "«Тебе вечно некогда»",
        "«Сама не знаешь, чего хочешь»"]
UP = ["«Поспи, я побуду с ребёнком»", "«Ужин сегодня на мне»", "«Я забронировал столик»",
      "«Можно просто обниматься»", "«Как прошёл твой день?»", "«Скажи, как тебе приятно»",
      "«Не хочешь? Просто полежим»"]
A0, STEP = 1.0, 1.25          # первая фраза и шаг, с
PART = 10.0                   # длительность каждой половины
FINAL = 3.5

CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
body{font-family:'Golos Text',sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.list{position:absolute;left:70px;right:70px;top:110px;display:flex;flex-direction:column;gap:10px}
.list div{font-size:40px;font-weight:700;line-height:1.15;padding:10px 22px;white-space:nowrap;border-radius:18px;align-self:flex-start}
.down div{background:rgba(20,21,28,.82);color:#fff}
.up div{background:#fff;color:#14151C;box-shadow:0 6px 18px rgba(0,0,0,.10)}
.lbl{position:absolute;right:70px;top:1170px;font-family:'Caveat',cursive;font-weight:600;font-size:88px;line-height:.9;text-align:right;transform:rotate(-6deg)}
.down .lbl,.lbl.d{color:#14151C}.lbl.u{color:#C2187A}
"""

def page(body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS.replace('url(fonts/','url(../fonts/')}{CSS}</style></head><body>{body}</body></html>"

ARROW = '<svg style="position:absolute;right:300px;top:1090px" width="150" height="120" viewBox="0 0 150 120" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"><path d="M140 100C100 100 60 80 30 30"/><path d="M22 62L28 26l36 10" stroke-linejoin="round"/></svg>'

def overlays():
    ov = HERE / "ov"; ov.mkdir(exist_ok=True)
    for kind, items, cls, col in (("d", DOWN, "down", "#14151C"), ("u", UP, "up", "#C2187A")):
        for k in range(len(items) + 1):
            lis = "".join(f"<div>{t}</div>" for t in items[:k])
            body = f'<div class="list {cls}">{lis}</div><div class="lbl {kind}">моё<br>либидо</div>{ARROW.format(c=col)}'
            (ov / f"{kind}{k}.html").write_text(page(body))
    final = """<div style="position:absolute;inset:0;background:#3D6AE8;color:#fff;padding:0 80px;display:flex;flex-direction:column;justify-content:center">
<div style="display:flex;align-items:center;gap:16px;font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.2em"><img src="../logo.png" style="width:60px;height:60px;border-radius:14px">MIRANNA · БИОХАКИНГ-КЛУБ</div>
<div style="margin-top:60px;display:inline-block;align-self:flex-start;background:#D4FF3A;color:#14151C;font-weight:800;font-size:44px;padding:14px 30px;border-radius:999px">12 ноября · онлайн</div>
<div style="margin-top:40px;font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-.03em">Встреча с врачом-сeксологом</div>
<div style="margin-top:36px;font-size:54px;line-height:1.25;font-weight:600">Обсудим желание и оргaзм</div>
<div style="margin-top:80px;font-size:38px;color:#D6E2FC">Ссылка в шапке профиля</div></div>"""
    (ov / "final.html").write_text(page(final))

def video():
    import os
    ff = os.environ["FFMPEG"]
    inputs = ["-i", "wilt.mp4"]
    names = [f"d{k}" for k in range(8)] + [f"u{k}" for k in range(8)] + ["final"]
    for n in names:
        inputs += ["-loop", "1", "-t", str(2 * PART + FINAL), "-i", f"ov/{n}.png"]
    fc = ("[0:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1,split[a][b];"
          f"[a]trim=0:{PART},setpts=PTS-STARTPTS[fw];"
          f"[b]trim=0:{PART},setpts=PTS-STARTPTS,reverse[bl];"
          f"[bl]tpad=stop_mode=clone:stop_duration={FINAL}[blp];"
          "[fw][blp]concat=n=2:v=1[base];")
    cur = "base"
    def t_on(i):
        return A0 + STEP * (i - 1)
    for idx, n in enumerate(names, 1):
        kind = n[0]
        if n == "final":
            a, b = 2 * PART, 2 * PART + FINAL
        else:
            k = int(n[1:]); off = 0 if kind == "d" else PART
            a = off + (0 if k == 0 else t_on(k)); b = off + (t_on(k + 1) if k < 7 else PART)
        fc += f"[{cur}][{idx}:v]overlay=0:0:enable='between(t,{a:.3f},{b - 0.001:.3f})'[v{idx}];"
        cur = f"v{idx}"
    fc = fc.rstrip(";")
    cmd = [ff, "-y", "-loglevel", "error", *inputs, "-filter_complex", fc, "-map", f"[{cur}]",
           "-t", str(2 * PART + FINAL), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", "30", "reel-libido.mp4"]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    video() if "--video" in sys.argv else overlays()
