"""Рилс-тренд «летающие машины» с Верой (25.11.2026). Структура как у референса (ref.mp4, 9.1 с):
0–5.1 с крупное селфи, 5.1–9.1 с проход; текст весь ролик; звук ABBA из референса (в версии со звуком).
python3.13 build.py -> flying.mp4 (без звука), flying-so-zvukom.mp4"""
import subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
TXT = ["Блин. Не верится, что у нас", "появились летающие машины", "раньше, чем женщин начали", "полноценно включать", "в клинические исследования"]
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 1130
for ln in TXT:
    w = d.textlength(ln, font=f); x = (1080 - w) / 2
    for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (2, 2)]: d.text((x + dx, y + dy), ln, font=f, fill=(0, 0, 0, 150))
    d.text((x, y), ln, font=f, fill=(255, 255, 255, 255)); y += 54
im.save(D / "clips" / "text.png")
c1, c2 = D / "clips" / "c1.mp4", D / "clips" / "c2.mp4"
fc = ("[0:v]scale=1080:1920,setsar=1,trim=0:5.1,setpts=PTS-STARTPTS,fps=30[a];"
      "[1:v]scale=1080:1920,setsar=1,trim=0:4.0,setpts=PTS-STARTPTS,fps=30[b];"
      "[a][b]concat=n=2:v=1:a=0[v];[v][2:v]overlay=0:0,format=yuv420p[out]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(c1), "-i", str(c2), "-i", str(D / "clips" / "text.png"),
                "-filter_complex", fc, "-map", "[out]", "-c:v", "libx264", "-crf", "17", str(D / "flying.mp4")], check=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(D / "flying.mp4"), "-i", str(D / "ref.mp4"), "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(D / "flying-so-zvukom.mp4")], check=True)
print("ok")
