"""Рилс-ответ Ангелины Прытковой на «Плохую девочку» (src.mov — её видео, 104,8 с, 1080x1920).
Структура:
  0–13,5 с   реакция: сверху Ангелина (src 26,0–39,5), снизу нарезка фильма ../babygirl-narezka-hint.mp4 со звуком фильма.
  13,5–20,6 с она описывает сцену (src 39,6–46,7): сверху она, снизу кадры фильма без звука (постель → коридор → ноутбук).
  20,6–конец  она в полный экран (src 46,7–104,9), субтитры.
Сверху всё время плашка «Ответ врача-сeксолога». Слова замаскированы в субтитрах, в речи — короткий пик на второй половине слова
(«вульве», «самоудовлетворения»). Запуск: python3 build.py && node shot.mjs && sh render.sh"""
import json, pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
R = 13.5            # длина реакции
A0 = 39.6           # начало ответа в исходнике
SPLIT_END = 46.7    # конец описания сцены в исходнике
END = 104.9
def T(src): return round(R + (src - A0), 3)

SUBS = [
    (39.79, 41.59, "Героиня Николь Кидман"),
    (41.59, 42.85, "идёт после близости с мужем"),
    (42.85, 45.45, "к ноутбуку и доводит себя сама."),
    (45.51, 46.70, "Нормально ли это?"),
    (46.97, 48.90, "На самом деле ответ относительный."),
    (48.97, 50.49, "Для хорошего"),
    (50.49, 52.05, "либидо в отношениях"),
    (52.11, 54.30, "и желания следующей близости"),
    (54.55, 57.23, "мозгу важно выйти из процесса"),
    (57.23, 59.70, "с ощущением «это было кайфово,"),
    (59.83, 62.95, "хочу повторить именно с мужем»."),
    (63.23, 65.85, "Но если героиня не получила удовольствия"),
    (65.85, 68.20, "и идёт к ноутбуку доводить себя сама,"),
    (68.65, 71.47, "в следующий раз она захочет самоудовлетвoрения,"),
    (71.47, 74.20, "а не близости с супругом."),
    (74.39, 76.90, "Это не норма, если это отдаляет пару"),
    (77.05, 78.92, "и вы не хотите следующей близости."),
    (78.97, 80.55, "Тогда это повод задуматься."),
    (80.71, 83.10, "Если это отдаляет вашу пару"),
    (83.10, 85.45, "и не хочется близости с партнёром,"),
    (85.61, 88.19, "я предлагаю технику чувственного фокусирования."),
    (88.23, 90.50, "Возьмите ладонь, согрейте её,"),
    (90.55, 92.47, "приложите к вyльве, закройте глаза"),
    (92.47, 95.93, "и сосредоточьтесь на ощущениях: где приятнее."),
    (95.93, 98.61, "Подробно разберу 12 ноября"),
    (98.61, 101.10, "на онлайн-встрече Биохакинг-клуба Miranna"),
    (101.30, 103.40, "«Я тебя люблю, но сeкса не хочу»"),
    (103.70, 104.90, "Ссылка в описании ↓"),
]
BLEEPS = [(70.62, 71.42), (91.34, 91.52)]   # src-время: вторая половина слова

CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent}
body{font-family:'Golos Text',sans-serif;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.sub{position:absolute;left:70px;right:70px;text-align:center}
.sub span{display:inline;background:#fff;color:#121212;font-weight:700;font-size:54px;line-height:1.42;padding:6px 18px;border-radius:14px;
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
    split = s < SPLIT_END
    style = 'top:960px;transform:translateY(-50%)' if split else 'top:1330px'
    add(f"sub-{i:02d}", f'<div class="sub" style="{style}"><span>{txt}</span></div>')
    overlays.append([f"sub-{i:02d}.png", T(s), T(e)])

(HERE / "jobs.json").write_text(json.dumps(jobs))

# ffmpeg
FILM = "../babygirl-narezka-hint.mp4"
total = T(END)
inputs = ["-ss 26.0 -t 13.5 -i src.mov", f"-i {FILM}", f"-ss {A0} -t {END - A0} -i src.mov",
          "-loop 1 -i ov-plaque.png", "-loop 1 -i ov-hook.png"] + [f"-loop 1 -i {o[0]}" for o in overlays]
fc = []
fc.append("[0:v]crop=1080:960:0:150,fps=30,setsar=1[rt]")
fc.append("[1:v]crop=1080:960:420:60,fps=30,setsar=1,trim=0:13.5,setpts=PTS-STARTPTS[rf]")
fc.append("color=c=black:s=1080x1920:r=30:d=13.5[bg0]")
fc.append("[bg0][rt]overlay=0:0[r1];[r1][rf]overlay=0:960:shortest=1[react]")
d = SPLIT_END - A0
fc.append(f"[2:v]fps=30,setsar=1,split=2[ans0][ans1]")
fc.append(f"[ans0]trim=0:{d},setpts=PTS-STARTPTS,crop=1080:960:0:200[dt]")
fc.append(f"[ans1]trim={d},setpts=PTS-STARTPTS[full]")
fc.append("[1:v]split=3[h1][h2][h3]")
fc.append("[h1]trim=1.0:3.0,setpts=PTS-STARTPTS[g1];[h2]trim=4.0:6.5,setpts=PTS-STARTPTS[g2];[h3]trim=8.7:11.3,setpts=PTS-STARTPTS[g3]")
fc.append("[g1][g2][g3]concat=n=3:v=1:a=0,crop=1080:960:420:60,fps=30,setsar=1[df]")
fc.append(f"color=c=black:s=1080x1920:r=30:d={d}[bg1]")
fc.append("[bg1][dt]overlay=0:0[d1];[d1][df]overlay=0:960:shortest=1[desc]")
fc.append("[react][desc][full]concat=n=3:v=1:a=0[base]")
fc.append(f"[base][3:v]overlay=0:0:shortest=1[p0]")
fc.append(f"[p0][4:v]overlay=0:0:enable='lt(t,{R})':shortest=1[p1]")
last = "p1"
for k, (_, s, e) in enumerate(overlays):
    nxt = f"q{k}"
    fc.append(f"[{last}][{5 + k}:v]overlay=0:0:enable='between(t,{s},{e})':shortest=1[{nxt}]")
    last = nxt
# звук
fc.append("[1:a]atrim=0:13.5,asetpts=PTS-STARTPTS,loudnorm=I=-20:TP=-2:LRA=11,afade=t=out:st=12.6:d=0.9[fa]")
vol = ",".join(f"volume=0:enable='between(t,{s - A0:.2f},{e - A0:.2f})'" for s, e in BLEEPS)
fc.append(f"[2:a]{vol},loudnorm=I=-16:TP=-1.5:LRA=11[va]")
beep = "+".join(f"between(t,{s - A0:.2f},{e - A0:.2f})" for s, e in BLEEPS)
fc.append(f"sine=f=1000:sample_rate=48000:d={END - A0},volume='0.18*({beep})':eval=frame[bp]")
fc.append("[va]aresample=48000[va2];[va2][bp]amix=inputs=2:normalize=0:duration=first[ans]")
fc.append("[fa]aresample=48000[fa2];[fa2][ans]concat=n=2:v=0:a=1[au]")
cmd = ("ffmpeg -loglevel error -y " + " ".join(inputs) + " -filter_complex \"" + ";".join(fc) + f"\" -map \"[{last}]\" -map \"[au]\" -t {total} "
       "-c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart reel-angelina-otvet.mp4")
(HERE / "render.sh").write_text("#!/bin/sh\nset -e\ncd \"$(dirname \"$0\")\"\n" + cmd + "\necho done\n")
print("total", total, "overlays", len(overlays))
