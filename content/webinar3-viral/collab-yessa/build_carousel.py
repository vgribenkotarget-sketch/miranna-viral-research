"""Коллаб-карусель Miranna × Yessa «Что слушают на Yessa» (1080x1350, Instagram, 8 слайдов).
Данные: открытый каталог yessa.app/stories на 03.11.2026 (yessa-stories-2026-11-03.json): 110 историй, 663 681 прослушивание.
Доли тегов = прослушивания историй с тегом / все прослушивания. «Похвала» → «он говорит ей „умница“ и „ты прекрасна“».
Маскировка Instagram: «сeксолог» — латинская e. Выводы (слайд 7) согласовать с Ангелиной; цифры — с Yessa."""
import json, pathlib, random
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
PLUM, PLUM2, BLUSH, ROSE, CREAM, LIME = "#2A1530", "#4A1D45", "#F6C9DE", "#FF8FC4", "#FBF3EE", "#D4FF3A"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(ellipse at 80% 0%,{PLUM2} 0%,{PLUM} 55%,#170A1B 100%)}}
body.light{{background:radial-gradient(ellipse at 20% 0%,#FFFFFF 0%,{CREAM} 50%,#F6E3EC 100%);color:{PLUM}}}
.abs{{position:absolute}}
.top{{position:absolute;left:80px;right:80px;top:70px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.18em;opacity:.85}}
.top .b{{display:flex;align-items:center;gap:14px}} .top img{{width:44px;height:44px;border-radius:11px}}
.num{{font-family:'Lora',serif;font-style:italic;font-weight:600;letter-spacing:-.03em;line-height:.9;color:{ROSE}}}
.light .num{{color:#C2186B}}
h1{{font-family:'Lora',serif;font-weight:600;font-size:76px;line-height:1.05;letter-spacing:-.01em}}
.t{{font-size:46px;line-height:1.22;font-weight:700;letter-spacing:-.01em}}
.s{{font-size:36px;line-height:1.35;font-weight:500;opacity:.85}}
.q{{font-family:'Lora',serif;font-style:italic;color:{BLUSH}}}
.light .q{{color:#C2186B}}
.pill{{display:inline-block;border:2px solid rgba(246,201,222,.55);border-radius:999px;padding:12px 26px;font-size:28px;font-weight:600;margin:0 10px 12px 0}}
.wave{{position:absolute;left:80px;right:80px;display:flex;align-items:center;gap:7px;height:120px}}
.wave i{{flex:1;border-radius:6px;background:linear-gradient({ROSE},{BLUSH});opacity:.55}}
.foot{{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;font-size:21px;opacity:.6}}
.dots{{display:flex;gap:10px}} .dots i{{width:12px;height:12px;border-radius:50%;background:currentColor;opacity:.25}} .dots i.on{{opacity:1}}
"""
random.seed(7)
def wave(top, n=48, hi=None):
    bars = "".join(f'<i style="height:{random.randint(18,100)}%"></i>' for _ in range(n))
    return f'<div class="wave" style="top:{top}px">{bars}</div>'
TOP = '<div class="top"><div class="b"><img src="logo.png">MIRANNA × YESSA</div><span>🎧 ДАННЫЕ</span></div>'
def foot(n, T=8):
    d = "".join(f'<i class="{"on" if k == n-1 else ""}"></i>' for k in range(T))
    return f'<div class="foot"><span>Данные: открытый каталог Yessa — сервиса чувственных аудиоисторий для женщин · ноябрь 2026</span><div class="dots">{d}</div></div>'
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
def stat(n, num, title, sub="", extra="", cls=""):
    return page(TOP + f"""
<div class="abs" style="left:80px;right:80px;top:250px">
 <div class="num" style="font-size:280px">{num}</div>
 <div class="t" style="margin-top:40px">{title}</div>
 {f'<div class="s" style="margin-top:28px">{sub}</div>' if sub else ''}
 {extra}
</div>{wave(1060)}{foot(n)}{'<div class="abs" style="right:80px;top:990px;font-size:30px;font-weight:700;opacity:.8">дальше →</div>' if n < 7 else ''}""", cls)
S = {}
S[1] = page(TOP + f"""
<div class="abs" style="left:80px;right:80px;top:230px">
 <span class="pill" style="border-color:{ROSE};color:{ROSE};font-size:30px">📊 Данные: 664 000 прослушиваний</span>
 <h1 style="margin-top:40px;font-size:128px;line-height:.98">Что на самом деле <span class="q">заводит женщин?</span></h1>
 <div class="s" style="margin-top:44px;opacity:.95">Разобрали статистику Yessa — сервиса аудиоисторий для женщин</div>
 <div class="t" style="margin-top:56px;font-size:40px;color:{ROSE}">Ответ — листай →</div>
</div>{wave(1110)}{foot(1)}""")
S[2] = stat(2, "62%", "прослушиваний — истории, где он говорит ей <span class='q'>«умница»</span> и&nbsp;<span class='q'>«ты прекрасна»</span>",
            "Самое частое в историях, которые слушают больше всего", cls="light")
S[3] = stat(3, "32%", "прослушиваний — истории с заботой после",
            "Когда он не отворачивается к стене, а остаётся рядом: обнимает, укрывает, спрашивает, как ты")
S[4] = stat(4, "21%", "прослушиваний — истории, где он ведёт и никуда не торопится",
            "Самая слушаемая история каталога — именно такая", cls="light")
S[5] = stat(5, "19%", "прослушиваний — истории вообще без проникновения",
            "Удовольствие не равно одному сценарию")
S[6] = stat(6, "18%", "прослушиваний — истории про любящего мужа",
            "Фантазии бывают и о своём партнёре", cls="light")
S[7] = page(TOP + f"""
<div class="abs" style="left:80px;right:80px;top:260px">
 <div class="s" style="opacity:.7">Что из этого следует</div>
 <h1 style="margin-top:30px;font-size:84px">Желанию нужны <span class="q">восхищение, забота</span> и&nbsp;время</h1>
 <div class="t" style="margin-top:60px;font-weight:600;font-size:44px">Ровно то, что первым пропадает в долгих отношениях</div>
 <div style="margin-top:56px;display:inline-block;background:#C2186B;color:#fff;border-radius:999px;padding:18px 32px;font-size:32px;font-weight:700">📩 Перешли тому, кому стоит это знать</div>
</div>{wave(1060)}{foot(7)}""")
S[8] = page(TOP + f"""
<div class="abs" style="left:80px;right:80px;top:230px">
 <h1 style="font-size:80px">Как вернуть это <span class="q">в реальную жизнь?</span></h1>
 <div class="s" style="margin-top:40px;opacity:.95">Разберём 12 ноября на онлайн-встрече Биохакинг-клуба Miranna «Я тебя люблю, но сeкса не хочу» с врачом-сeксологом Ангелиной Прытковой</div>
 <div style="margin-top:56px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">
  <span style="background:{ROSE};color:{PLUM};border-radius:999px;padding:22px 36px;font-size:36px;font-weight:800">Ссылка — в шапке @miranna.io</span>
  <span style="border:2px solid {BLUSH};border-radius:999px;padding:18px 32px;font-size:32px;font-weight:600">🎧 Сами истории — в @yessa_app</span>
 </div>
</div>{wave(1080)}{foot(8)}""")
jobs = []
for n, h in S.items():
    p = HERE / f"car-{n}.html"; p.write_text(h); jobs.append([str(p), str(HERE / f"yessa-collab-{n:02d}.png")])
(HERE / "jobs.json").write_text(json.dumps(jobs))
