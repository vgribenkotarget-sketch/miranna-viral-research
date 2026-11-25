"""Сборка рилса про тренажёрку по таймингу референса (../boring-reel/ref.mp4, 18.6 с).
0–2.7 с: фото зала (gen/bg.png, лёгкий наезд) + плашка «Пост:»; дальше 9 комментов на чёрном фоне, обрезаны неровно.
python3.13 build.py -> gym.mp4 (без звука), gym-so-zvukom.mp4 (звук из референса)"""
import subprocess, pathlib
from PIL import Image
D = pathlib.Path(__file__).parent
C, S = D / "cards", D / "slides"
S.mkdir(exist_ok=True)
CUTS = [0, 2.7, 4.17, 5.4, 7.0, 8.63, 10.37, 11.77, 14.7, 16.7, 18.62]
# неаккуратная обрезка: (срез слева, справа, сверху, снизу, ширина на экране, сдвиг по y)
CROP = [(0, 0, 6, 0, 1080, 0), (14, 0, 0, 10, 1080, -14), (0, 22, 0, 0, 1080, 6), (0, 0, 0, 4, 1080, 30),
        (8, 8, 10, 0, 1080, -6), (0, 0, 0, 0, 1080, 12), (0, 0, 14, 0, 1080, -20), (20, 0, 0, 8, 1080, 0), (0, 0, 0, 0, 1080, 10)]
hdr = Image.open(C / "hdr.png").convert("RGBA")
for i in range(9):
    im = Image.open(C / f"k{i + 1}.png").convert("RGBA")
    l, r, t, b, w, dy = CROP[i]
    im = im.crop((l, t, im.width - r, im.height - b))
    im = im.resize((w, round(im.height * w / im.width)))
    fr = Image.new("RGBA", (1080, 1920), (0, 0, 0, 255))
    fr.alpha_composite(hdr, (0, 545))
    fr.alpha_composite(im, ((1080 - w) // 2, 810 + dy))
    fr.convert("RGB").save(S / f"s{i + 1}.png")
post = Image.open(C / "post.png").convert("RGBA")
ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); ov.alpha_composite(post, ((1080 - post.width) // 2, 760))
ov.save(S / "post_ov.png")

args = ["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-t", "3", "-i", str(D / "gen" / "bg.png"), "-i", str(S / "post_ov.png")]
fc = (f"[0:v]scale=2160:3840,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,trim=0:{CUTS[1]},"
      "setpts=PTS-STARTPTS[iv];[iv][1:v]overlay=0:0[v0];")
for i in range(9):
    d = CUTS[i + 2] - CUTS[i + 1]
    args += ["-loop", "1", "-t", f"{d:.3f}", "-i", str(S / f"s{i + 1}.png")]
    fc += f"[{i + 2}:v]fps=30,setsar=1,format=yuv420p[v{i + 1}];"
fc += "".join(f"[v{i}]" for i in range(10)) + "concat=n=10:v=1:a=0,format=yuv420p[out]"
subprocess.run(args + ["-filter_complex", fc, "-map", "[out]", "-c:v", "libx264", "-crf", "18", str(D / "gym.mp4")], check=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(D / "gym.mp4"), "-i", str(D.parent / "boring-reel" / "ref.mp4"), "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(D / "gym-so-zvukom.mp4")], check=True)
print("ok")
