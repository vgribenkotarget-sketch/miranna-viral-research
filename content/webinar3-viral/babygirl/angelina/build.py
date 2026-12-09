"""Рилс-ответ Ангелины Прытковой на «Плохую девочку» (src.mov — её видео, 104,8 с, 1080x1920).
Структура:
  0–13,5 с   реакция: сверху Ангелина (src 26,0–39,5), снизу нарезка фильма ../babygirl-narezka-hint.mp4 со звуком фильма.
  13,5–20,6 с она описывает сцену (src 39,6–46,7): сверху она, снизу кадры фильма без звука (постель → коридор → ноутбук).
  20,6–конец  она в полный экран (src 46,7–104,9), субтитры.
Сверху всё время плашка «Ответ врача-сeксолога». Слова замаскированы в субтитрах, в речи — короткий пик на второй половине слова
(«вульве», «самоудовлетворения»). Вариант 2: фильм только в реакции, повтор вырезан, субтитры дословные и уже. Запуск: python3 build.py && node shot.mjs && sh render.sh"""
import json, pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
R = 13.5            # длина реакции
A0 = 39.4           # начало ответа в исходнике
CUT = (80.40, 85.22)  # вырезан повтор «И если это отдаляет вашу пару… с партнёром»
END = 104.9
ZOOM = 1.06         # лёгкий наезд после склейки, чтобы скрыть прыжок
def T(src):
    if src <= CUT[0]: return round(R + src - A0, 3)
    return round(R + (CUT[0] - A0) + (src - CUT[1]), 3)

W = [w for seg in json.load(open(HERE / "tr-large.json")) for w in seg]
CHUNKS = [  # (число слов, текст на экране: дословно, с маскировкой); None — вырезано
    (4, "Героиня Николь Кидман идёт"), (4, "после близости с мужем"), (6, "к ноутбуку и доводит себя сама"),
    (5, "до этого. Нормально ли это?"), (5, "На самом деле ответ относительный,"), (5, "потому что для нашего хорошего"),
    (3, "либидо внутри отношений,"), (5, "чтобы вы хотели последующей близости,"), (4, "для мозга важно выходить"),
    (4, "после процесса с ощущением"), (4, "«вот это было кайфово,"), (4, "я хочу это повторить"),
    (4, "именно со своим мужем»."), (6, "Но если героиня не получила удовольствия"), (8, "и идёт к ноутбуку и доводит себя сама,"),
    (3, "соответственно, она захочет"), (4, "самоудовлетв*рения в последующие разы,"), (5, "а не близость с супругом."),
    (5, "И, конечно, это не норма,"), (4, "если это отдаляет пару,"), (7, "вы не хотите идти в последующую близость,"),
    (4, "тогда это повод задуматься."), (17, None), (4, "Я предлагаю сделать технику"), (2, "чувственного фокусирования."),
    (5, "Возьмите вашу ладонь, согрейте её,"), (3, "приложите к в*льве,"), (4, "закройте глаза и сконцентрируйтесь"),
    (5, "на ощущениях, где более приятно."), (6, "Подробно разберу эту тему 12 ноября"), (6, "на онлайн-встрече Биохакинг Miranna."),
    (6, "«Я тебя люблю, но не хочу»."), (3, "Ссылка — в шапке профиля"),
]
assert sum(c[0] for c in CHUNKS) == len(W), (sum(c[0] for c in CHUNKS), len(W))
SUBS, i = [], 0
for n, txt in CHUNKS:
    ws = W[i:i + n]; i += n
    if txt: SUBS.append((ws[0][0], ws[-1][1], txt))
for k in range(len(SUBS) - 1):   # держим субтитр до следующего, если пауза короткая
    s, e, t = SUBS[k]
    if SUBS[k + 1][0] - e < 1.2: SUBS[k] = (s, SUBS[k + 1][0], t)
SUBS[-1] = (SUBS[-1][0], END, SUBS[-1][2])
BLEEPS = [(70.50, 71.00), (91.18, 91.42)]   # src-время: вторая половина слова

CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent}
body{font-family:'Golos Text',sans-serif;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.sub{position:absolute;left:170px;right:170px;text-align:center}
.sub span{display:inline;background:#fff;color:#121212;font-weight:700;font-size:48px;line-height:1.45;padding:6px 16px;border-radius:14px;
 -webkit-box-decoration-break:clone;box-decoration-break:clone}
.pl{position:absolute;left:0;right:0;top:230px;text-align:center}
.pl span{display:inline-block;background:#E8336D;color:#fff;font-family:'Unbounded';font-weight:700;font-size:40px;padding:18px 34px;border-radius:999px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.seam{position:absolute;left:60px;right:60px;top:960px;transform:translateY(-50%);text-align:center}
.seam span{display:inline;background:#121212;color:#fff;font-family:'Golos Text','Noto Color Emoji',sans-serif;font-weight:800;font-size:52px;line-height:1.4;padding:8px 20px;border-radius:14px;
 -webkit-box-decoration-break:clone;box-decoration-break:clone}
"""
def page(body):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}</body></html>"

jobs = []
def add(name, body):
    p = HERE / f"{name}.html"; p.write_text(page(body)); jobs.append([str(p), str(HERE / f"{name}.png")])

add("ov-plaque", '<div class="pl"><span>Ответ врача-сeксолога</span></div>')
add("ov-hook", '<div class="seam"><span>Норм или стрём? Смотрю сцену из «Плохой девочки» 👀</span></div>')
overlays = []
for i, (s, e, txt) in enumerate(SUBS):
    if CUT[0] < s < CUT[1]: continue
    add(f"sub-{i:02d}", f'<div class="sub" style="top:1300px"><span>{txt}</span></div>')
    overlays.append([f"sub-{i:02d}.png", T(s), T(min(e, CUT[0]) if s < CUT[0] else e)])
for k in range(len(overlays) - 1):   # закрываем короткие паузы и в итоговой шкале (в том числе на склейке)
    if overlays[k + 1][1] - overlays[k][2] < 1.2: overlays[k][2] = overlays[k + 1][1]
(HERE / "jobs.json").write_text(json.dumps(jobs))

FILM = "../babygirl-narezka-hint.mp4"
total = T(END)
d1, d2 = CUT[0] - A0, END - CUT[1]
inputs = ["-ss 26.0 -t 13.5 -i src.mov", f"-i {FILM}", f"-ss {A0} -t {d1} -i src.mov", f"-ss {CUT[1]} -t {d2} -i src.mov",
          "-loop 1 -i ov-plaque.png", "-loop 1 -i ov-hook.png"] + [f"-loop 1 -i {o[0]}" for o in overlays]
zw, zh = int(1080 * ZOOM) // 2 * 2, int(1920 * ZOOM) // 2 * 2
fc = [
    "[0:v]crop=1080:960:0:150,fps=30,setsar=1[rt]",
    "[1:v]crop=1080:960:420:60,fps=30,setsar=1,trim=0:13.5,setpts=PTS-STARTPTS[rf]",
    "color=c=black:s=1080x1920:r=30:d=13.5[bg0]",
    "[bg0][rt]overlay=0:0[r1];[r1][rf]overlay=0:960:shortest=1[react]",
    "[2:v]fps=30,setsar=1[a1]",
    f"[3:v]fps=30,scale={zw}:{zh},crop=1080:1920:{(zw - 1080) // 2}:{(zh - 1920) // 3},setsar=1[a2]",
    "[react][a1][a2]concat=n=3:v=1:a=0[base]",
    "[base][4:v]overlay=0:0:shortest=1[p0]",
    f"[p0][5:v]overlay=0:0:enable='lt(t,{R})':shortest=1[p1]",
]
last = "p1"
for k, (_, s, e) in enumerate(overlays):
    fs, fe = round(s * 30), round(e * 30)   # кадры; полуинтервал по t с границей посередине между кадрами: соседние субтитры не накладываются и не мигают
    fc.append(f"[{last}][{6 + k}:v]overlay=0:0:enable='gte(t,{(fs - 0.5) / 30:.4f})*lt(t,{(fe - 0.5) / 30:.4f})':shortest=1[q{k}]"); last = f"q{k}"
fc.append("[1:a]atrim=0:13.5,asetpts=PTS-STARTPTS,loudnorm=I=-20:TP=-2:LRA=11,afade=t=out:st=12.6:d=0.9,aresample=48000[fa]")
fc.append(f"[2:a]afade=t=out:st={d1 - 0.04}:d=0.04[x1];[3:a]afade=t=in:d=0.04[x2];[x1][x2]concat=n=2:v=0:a=1[va0]")
vol = ",".join(f"volume=0:enable='between(t,{T(s) - R:.2f},{T(e) - R:.2f})'" for s, e in BLEEPS)
fc.append(f"[va0]{vol},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[va]")
beep = "+".join(f"between(t,{T(s) - R:.2f},{T(e) - R:.2f})" for s, e in BLEEPS)
fc.append(f"sine=f=1000:sample_rate=48000:d={d1 + d2},volume='0.18*({beep})':eval=frame[bp]")
fc.append("[va][bp]amix=inputs=2:normalize=0:duration=first[ans]")
fc.append("[fa][ans]concat=n=2:v=0:a=1[au]")
cmd = ("ffmpeg -loglevel error -y " + " ".join(inputs) + " -filter_complex \"" + ";".join(fc) + f"\" -map \"[{last}]\" -map \"[au]\" -t {total} "
       "-c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart reel-angelina-otvet.mp4")
(HERE / "render.sh").write_text("#!/bin/sh\nset -e\ncd \"$(dirname \"$0\")\"\n" + cmd + "\necho done\n")
print("total", total, "overlays", len(overlays))
for s, e, t in SUBS: print(f"{T(s):6.2f}-{T(e):6.2f} {t}")
