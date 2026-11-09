"""Аниматик v1: карточки кадров на фоне локаций + утверждённые реплики, по реальной длине звука."""
import subprocess, pathlib, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[1]
REP = ROOT / "repliki" / "fast"
LOC = ROOT / "lokatsii"
OUT = ROOT / "animatic"
OUT.mkdir(exist_ok=True)
FR = OUT / "frames"
FR.mkdir(exist_ok=True)
W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def dur(name):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(REP / f"{name}.wav")], capture_output=True, text=True).stdout)

# (кадр, инструмент, локация, описание, реплика на экране, аудио-файл или None, длительность если без аудио)
S = [
 ("1.1", "HF", "1-kuhnya", "Общий план: мама и муж у стола, бабушка у плиты. Вбегает Миша с машинкой.", "", None, 1.8),
 ("1.2", "HF", "1-kuhnya", "Миша со спины дёргает маму за рукав.", "Миша (за кадром): «Мама! Мама! Смотри!»", None, 1.6),
 ("1.3", "HG", "1-kuhnya", "Крупно мама.", "«Секунду, зайчик, папа договорит».", "1.3-mama", None),
 ("1.4", "HF", "1-kuhnya", "Миша в профиль топает ногой.", "Миша (за кадром): «Нет! Сейчас! Ты плохая!»", None, 1.6),
 ("1.5", "HF", "1-kuhnya", "Крупно мама закрывает глаза, вдох.", "", None, 1.0),
 ("2.1", "HG", "1-kuhnya", "Бабушка у плиты.", "«Я двоих вырастила… Ремня ему давно пора».", "2.1-babushka", None),
 ("2.2", "HG", "1-kuhnya", "Мама, устало.", "«Мам, не начинайте».", "2.2-mama", None),
 ("2.3", "HF", "1-kuhnya", "Муж кладёт маме руку на плечо.", "", None, 1.0),
 ("2.4", "HG", "1-kuhnya", "Крупно муж.", "«Мы сами разберёмся».", "2.4-muzh", None),
 ("3.1", "HF", "3-razdevalka", "Раздевалка. Мама входит, воспитательница с Мишей у шкафчиков.", "", None, 1.5),
 ("3.2", "HG", "3-razdevalka", "Воспитательница.", "«Опять отнял машинку у Саши…»", "3.2-vosp", None),
 ("3.3", "HG", "3-razdevalka", "Мама.", "«Я понимаю. Мы стараемся, работаем над этим, правда».", "3.3-mama", None),
 ("3.4", "HF", "4-koridor", "Мама выходит в коридор с опущенными глазами, держит Мишу за руку.", "", None, 1.2),
 ("4.1", "HF", "4-koridor", "Мама видит: Оля говорит с воспитательницей группы Тёмы, Тёма спокойно стоит рядом.", "", None, 1.5),
 ("4.1a", "HG", "4-koridor", "Воспитательница Тёмы, радостно.", "«Тёма сегодня молодец! …даже малышам помог одеться».", "4.1-vosp2", None),
 ("4.1b", "HG", "4-koridor", "Оля.", "«Ой, спасибо!»", "4.2-olya", None),
 ("4.2", "HF", "4-koridor", "Крупно мама: тревога и надежда.", "", None, 1.2),
 ("4.3", "HG", "4-koridor", "Мама подходит к Оле, с тревогой.", "«Простите… Как вы с этим справились?»", "4.3-mama", None),
 ("4.4", "HG", "4-koridor", "Оля.", "«Ещё какой! Мы просто играли… десять минут в день».", "4.4-olya", None),
 ("5.1", "HF", "1-kuhnya", "Вечер. Мама моет посуду, голосовое от Оли. Вставки: PDF «День 1», бумага, ножницы, скотч.", "Оля: «Скинула тебе программу… Игры правда простые».", "5.1-olya-golosovoe", None),
 ("5.2", "HF", "1-kuhnya", "Мама записывает ответ, телефон у рта.", "Мама: «Он у меня никого не слушает… и времени нет».", "5.2-mama-golosovoe", None),
 ("5.3", "HF", "1-kuhnya", "Мама слушает, смотрит на Мишу в соседней комнате.", "Оля: «Мой первые три дня тоже ныл… десять минут, пока ужин греется».", "5.3-olya-golosovoe", None),
 ("5.4", "HF", "1-kuhnya", "Мама снова записывает, со вздохом.", "Мама: «А свекровь говорит, надо построже…»", "5.4-mama-golosovoe", None),
 ("5.5", "HF", "1-kuhnya", "Мама слушает, кивает, начинает вырезать цветные ладошки.", "Оля: «Строгость учит, чего нельзя. А остановиться — это навык…»", "5.5-olya-golosovoe", None),
 ("6.1", "HF", "2-gostinaya", "ДЕНЬ 1. «Кулак — ребро — ладонь», Миша путается.", "Миша: «Не получается!» Мама: «Давай медленнее, вместе».", "6.1-mama-vo", None),
 ("6.3", "HF", "2-gostinaya", "ДЕНЬ 14. «Кричалки — молчалки»: синяя ладошка — тишина.", "", None, 2.2),
 ("6.4", "HF", "2-gostinaya", "ДЕНЬ 28. Миша командует «Голова!», мама путается, смеются.", "", None, 2.2),
 ("7.1", "HF", "2-gostinaya", "Ужин. Мама несёт тарелки, Миша с рисунком (со спины).", "Миша (за кадром): «Мама, смотри!»", None, 1.4),
 ("7.2", "HF", "2-gostinaya", "Мама раскладывает тарелки (в профиль).", "Мама (за кадром): «Сейчас, зайчик, только тарелки разложу».", "7.2-mama-vo", None),
 ("7.3", "HF", "2-gostinaya", "Крупно Миша ждёт, молчит. Бабушка косится.", "", None, 1.5),
 ("7.4", "HF", "2-gostinaya", "Мама садится к Мише, смотрят рисунок.", "Мама (за кадром): «Всё, показывай».", "7.4-mama-vo", None),
 ("7.5", "HG", "2-gostinaya", "Бабушка за столом, довольна.", "«Ну вот. Я же говорила: построже — и всё».", "7.5-babushka", None),
 ("7.6", "HG", "2-gostinaya", "Мама, твёрдо.", "«Нет, мам. Строгость тут ни при чём…»", "7.6-mama", None),
 ("7.7", "HF", "2-gostinaya", "Муж улыбается маме. Бабушка молчит.", "", None, 1.3),
 ("8.1", "MON", None, "ФИНАЛ", "28 дней игр на развитие мозга · 3–10 лет · 10 минут в день", None, 3.5),
]
PAD = 0.15

def bg(loc):
    if loc is None:
        return Image.new("RGB", (W, H), (36, 74, 76))
    im = Image.open(LOC / f"{loc}.png").convert("RGB")
    r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r), int(im.height * r)))
    x = (im.width - W) // 2
    im = im.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(6))
    return Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.45)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

tot = 0.0
segs = []
for i, (shot, tool, loc, desc, line, aud, d0) in enumerate(S):
    d = (dur(aud) + PAD) if aud else d0
    im = bg(loc)
    dr = ImageDraw.Draw(im)
    f1, f2, f3 = ImageFont.truetype(FONTB, 64), ImageFont.truetype(FONT, 46), ImageFont.truetype(FONTB, 50)
    tag = {"HF": "Higgsfield · действие", "HG": "HeyGen · говорит в кадре", "MON": "Монтаж"}[tool]
    y = 260
    dr.text((80, y), f"Кадр {shot}", font=f1, fill=(255, 255, 255)); y += 90
    dr.text((80, y), tag, font=f2, fill=(255, 210, 120)); y += 110
    for l in wrap(dr, desc, f2, W - 160):
        dr.text((80, y), l, font=f2, fill=(235, 235, 235)); y += 62
    if line:
        y = 1250
        for l in wrap(dr, line, f3, W - 160):
            dr.text((80, y), l, font=f3, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0)); y += 70
    dr.text((80, H - 160), f"{tot:5.1f} с", font=f2, fill=(200, 200, 200))
    p = FR / f"{i:02d}.png"; im.save(p)
    segs.append((p, d, aud, tot)); tot += d

# видео
lst = OUT / "list.txt"
with open(lst, "w") as f:
    for p, d, _, _ in segs:
        f.write(f"file '{p}'\nduration {d:.3f}\n")
    f.write(f"file '{segs[-1][0]}'\n")
# аудио: реплики по таймингу
inputs, filt, n = [], [], 0
for p, d, aud, t in segs:
    if aud:
        inputs += ["-i", str(REP / f"{aud}.wav")]
        filt.append(f"[{n+1}:a]adelay={int(t*1000)}|{int(t*1000)}[a{n}]"); n += 1
mix = "".join(f"[a{k}]" for k in range(n)) + f"amix=inputs={n}:normalize=0[aout]"
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst)] + inputs + [
    "-filter_complex", ";".join(filt + [mix]), "-map", "0:v", "-map", "[aout]",
    "-vf", "fps=25,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-c:a", "aac", "-t", f"{tot:.2f}", str(OUT / "animatic-v5.mp4")]
subprocess.run(cmd, check=True)
json.dump([{"shot": s[0], "start": round(seg[3], 2), "dur": round(seg[1], 2)} for s, seg in zip(S, segs)], open(OUT / "timings.json", "w"), ensure_ascii=False, indent=1)
print(f"total {tot:.1f}s")
