"""Черновой монтаж из того, что уже есть: сцены 1-4 + финал сцены 7.
Готовые говорящие клипы -> как есть; кадры без видео -> медленный наезд на ключевой кадр.
Субтитры по предложениям (тайминг пропорционально длине), дисклеймер внизу."""
import subprocess, pathlib, json, tempfile, re
from PIL import Image, ImageDraw, ImageFont

V = pathlib.Path(__file__).resolve().parents[1]
FIN, K, R = V / "klipy" / "final", V / "kadry", V / "repliki" / "fast"
OUT = V / "montazh"; OUT.mkdir(exist_ok=True)
TMP = pathlib.Path(tempfile.mkdtemp())
W, H, FPS = 720, 1280, 24
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
LEAD = 0.6  # реплика в клипах HeyGen начинается с 0.6 с

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)

# ("clip", файл, реплика.wav, текст) | ("still", картинка, сек, текст_или_None) | ("misha", файл, конец, текст) | ("title", текст, сек)
S = [
 ("still", "scena-1/1.1-obshiy-v2.png", 1.6, None),
 ("still", "scena-1/1.2-misha-tyanet.png", 1.4, "Миша: Мама! Мама! Смотри!"),
 ("clip", "1.3", "1.3-mama", "Секунду, зайчик, папа договорит."),
 ("misha", "../../test-misha/2-ru-dubbing.mp4", 3.85, "Нет! Сейчас! Ты хуже всех!"),
 ("still", "scena-1/1.3-mama-krupno.png", 1.0, None),
 ("clip", "2.1", "2.1-babushka", "Я двоих вырастила, и ни один так не орал. Ремня ему давно пора."),
 ("clip", "2.2", "2.2-mama", "Мам, не начинайте."),
 ("still", "scena-1/2.3-papa-ruka.png", 1.0, None),
 ("clip", "2.4", "2.4-muzh", "Мы сами разберёмся."),
 ("still", "scena-3-4/3.1-obshiy.png", 1.4, None),
 ("clip", "3.2", "3.2-vosp", "Опять отнял машинку у Саши. Слово «нет» он вообще не слышит. Сразу толкается. Надо что-то делать."),
 ("clip", "3.3", "3.3-mama", "Я понимаю. Мы стараемся, работаем над этим, правда."),
 ("still", "scena-3-4/3.4-mama-vyhodit.png", 1.2, None),
 ("still", "scena-3-4/4.1-obshiy.png", 1.4, None),
 ("clip", "4.1a", "4.1-vosp2", "Тёма сегодня молодец! Спокойно занимался, всех дождался, даже малышам помог одеться."),
 ("clip", "4.1b", "4.2-olya", "Ой, спасибо!"),
 ("still", "scena-3-4/4.2-mama-krupno.png", 1.1, None),
 ("clip", "4.3", "4.3-mama", "Простите… Я помню, ваш тоже был непростой. Как вы с этим справились?"),
 ("clip", "4.4", "4.4-olya", "Ещё какой! Мы просто играли — в игры на самоконтроль и саморегуляцию. Всё очень просто, десять минут в день. Нам и самим нравилось."),
 ("title", "…через месяц", 1.5),
 ("still", "scena-5-7/7.4-vmeste-risunok.png", 1.4, None),
 ("clip", "7.5", "7.5-babushka", "Ну вот. Я же говорила: построже — и всё."),
 ("clip", "7.6", "7.6-mama", "Нет, мам. Строгость тут ни при чём. И ремень тоже. Мы справились сами."),
 ("still", "scena-5-7/7.7-papa-babushka.png", 1.4, None),
 ("title", "Дело не в характере.\nМозг ребёнка учится тормозить —\nи это можно тренировать.\n\n28 дней игр на развитие мозга\n3–10 лет · 10 минут в день", 3.5),
]

def wrap(d, t, f, mw):
    out, cur = [], ""
    for w in t.split():
        s = (cur + " " + w).strip()
        if d.textlength(s, font=f) <= mw: cur = s
        else: out.append(cur); cur = w
    return out + [cur]

def overlay(text, path, title=False):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fd = ImageFont.truetype(FM, 17)
    d.text((W // 2, H - 60), "Иллюстративная история. Создано с помощью ИИ.", font=fd, fill=(255, 255, 255, 170), anchor="mm")
    d.text((W // 2, H - 38), "Программа не заменяет консультацию специалиста.", font=fd, fill=(255, 255, 255, 170), anchor="mm")
    if text:
        f = ImageFont.truetype(FB, 44 if title else 38)
        lines = []
        for para in text.split("\n"):
            lines += wrap(d, para, f, W - 120) if para else [""]
        lh = 56 if title else 50
        y = (H // 2 - len(lines) * lh // 2) if title else int(H * 0.66)
        for ln in lines:
            d.text((W // 2, y), ln, font=f, fill="white", anchor="mm", stroke_width=4, stroke_fill="black"); y += lh
    im.save(path)

def chunks(text, total):
    parts = [p.strip() for p in re.split(r"(?<=[.!?…])\s+", text) if p.strip()]
    # склеиваем слишком короткие куски
    m = []
    for p in parts:
        if m and len(m[-1]) < 22: m[-1] += " " + p
        else: m.append(p)
    n = sum(len(p) for p in m); t, out = 0.0, []
    for p in m:
        dd = total * len(p) / n; out.append((p, t, dd)); t += dd
    return out

segs = []
for i, s in enumerate(S):
    out = TMP / f"s{i:02d}.mp4"
    base = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-ar", "48000", "-ac", "2"]
    if s[0] in ("clip", "misha"):
        if s[0] == "clip":
            src = FIN / f"{s[1]}.mp4"; ld = dur(R / f"{s[2]}.wav"); t0 = LEAD - 0.3; L = ld + 0.55
            subs = chunks(s[3], ld); sub_off = 0.3
        else:
            src = (FIN / s[1]).resolve(); t0 = 0.0; L = s[2]; subs = [(s[3], 0.0, L)]; sub_off = 0.0
        ins, filt = ["-ss", f"{t0:.3f}", "-t", f"{L:.3f}", "-i", str(src)], f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[v0]"
        overlay(None, TMP / f"o{i}_d.png"); ins += ["-loop", "1", "-i", str(TMP / f"o{i}_d.png")]
        filt += f";[v0][1:v]overlay=0:0:shortest=1[v1]"; last = "v1"
        for j, (txt, a, dd) in enumerate(subs):
            p = TMP / f"o{i}_{j}.png"; overlay(txt, p); ins += ["-loop", "1", "-i", str(p)]
            filt += f";[{last}][{j+2}:v]overlay=0:0:shortest=1:enable='between(t,{a+sub_off:.2f},{a+sub_off+dd:.2f})'[w{j}]"; last = f"w{j}"
        cmd = ["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", filt, "-map", f"[{last}]", "-map", "0:a", "-t", f"{L:.3f}"] + base + [str(out)]
    else:
        if s[0] == "still":
            img, L, txt = K / s[1], s[2], s[3]
            p = TMP / f"o{i}.png"; overlay(txt, p)
            n = int(L * FPS)
            vf = (f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                  f"zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},setsar=1[v0];[v0][1:v]overlay=0:0[v]")
            ins = ["-loop", "1", "-i", str(img), "-loop", "1", "-i", str(p)]
        else:
            L = s[2]; p = TMP / f"o{i}.png"; overlay(s[1], p, title=True)
            ins = ["-f", "lavfi", "-i", f"color=c=0x244a4c:s={W}x{H}:r={FPS}", "-loop", "1", "-i", str(p)]
            vf = "[0:v][1:v]overlay=0:0,setsar=1[v]"
        cmd = ["ffmpeg", "-v", "error", "-y"] + ins + ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", vf,
               "-map", "[v]", "-map", "2:a", "-t", f"{L:.3f}"] + base + [str(out)]
    subprocess.run(cmd, check=True); segs.append(out)

lst = TMP / "list.txt"; lst.write_text("".join(f"file '{p}'\n" for p in segs))
final = OUT / "chernovik-scena-1-4-i-final.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-af", "loudnorm=I=-16:TP=-1.5",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(final)], check=True)
print(final, round(dur(final), 1))
