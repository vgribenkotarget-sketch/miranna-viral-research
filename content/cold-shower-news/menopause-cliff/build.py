"""Сторис-новость (не про вебинар): «Менопауза — не спуск, а скачок». Стиль: редакционная дата-история (бумага, Lora + Golos, один акцент).
Источник: Nature Medicine, 12.10.2026, Институт Вейцмана (команда Ури Алона; первый автор Glen Pridham):
>300 млн лабораторных анализов >1 млн женщин (США, Израиль); в данных США 52 из 90 видов анализов резко меняются около менопаузы
(кости, печень, почки, биохимия крови); у мужчин того же возраста такого скачка нет; гормоны начинают меняться почти за 10 лет до
последней менструации. Оговорка (Марта Хики): работа не доказывает резкого ухудшения здоровья."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, PAPER, BLUE, LIME, PINK = "#14151C", "#F3EFE6", "#3D6AE8", "#D4FF3A", "#FDB8F6"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{PAPER};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(20,21,28,.05) 1px,transparent 1px);background-size:6px 6px;pointer-events:none}}
body.dark{{background:{INK};color:#fff}} body.dark:before{{background-image:radial-gradient(rgba(255,255,255,.05) 1px,transparent 1px)}}
.abs{{position:absolute}}
.mast{{position:absolute;left:80px;right:80px;top:230px;display:flex;justify-content:space-between;align-items:center;border-top:4px solid currentColor;padding-top:20px;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.16em}}
.serif{{font-family:'Lora',serif;font-weight:600}}
.it{{font-style:italic}}
h1{{font-family:'Lora',serif;font-weight:600;font-size:96px;line-height:1.02;letter-spacing:-.02em}}
h2{{font-family:'Lora',serif;font-weight:600;font-size:72px;line-height:1.06;letter-spacing:-.015em}}
p.s{{font-size:40px;line-height:1.34;font-weight:500}}
.mut{{color:#5B5E6B}} .dark .mut{{color:#A9ACBA}}
.huge{{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.05em;line-height:.9}}
.hl{{background:linear-gradient(transparent 60%,{LIME} 60%,{LIME} 92%,transparent 92%);padding:0 6px}}
.src{{position:absolute;left:80px;right:80px;bottom:130px;font-size:24px;line-height:1.4;color:#7A7D89;border-top:2px solid rgba(20,21,28,.15);padding-top:18px}}
.dark .src{{color:#8C8FA0;border-color:rgba(255,255,255,.18)}}
.dots{{display:grid;grid-template-columns:repeat(10,1fr);gap:22px;width:760px}}
.dots i{{width:56px;height:56px;border-radius:50%;background:rgba(20,21,28,.12)}}
.dots i.on{{background:{BLUE}}}
@keyframes draw{{from{{stroke-dashoffset:var(--len)}}to{{stroke-dashoffset:0}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
"""
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
MAST = '<div class="mast"><span>НОВОСТИ НАУКИ</span><span>NATURE MEDICINE · 12.10.2026</span></div>'
SRC = '<div class="src">Nature Medicine, 12 октября 2026 · Институт Вейцмана · 300+ млн анализов, 1+ млн женщин (США и Израиль)</div>'
S = {}
S[1] = page(MAST + f"""
<div class="abs" style="left:80px;right:80px;top:380px">
 <div class="huge" style="font-size:200px">300<br>000<br>000</div>
 <p class="s" style="margin-top:40px;font-size:44px;font-weight:700">лабораторных анализов больше миллиона женщин</p>
 <h1 style="margin-top:90px">Учёные увидели, что происходит с телом <span class="it">в&nbsp;менопаузу</span></h1>
 <p class="s mut" style="margin-top:36px">И это не то, что нам рассказывали →</p>
</div>{SRC}""")
# график: «как думали» (плавный спуск, пунктир) и «как оказалось» (плато → скачок)
CHART = f"""<svg width="920" height="760" viewBox="0 0 920 760" style="position:absolute;left:80px;top:760px;overflow:visible">
 <line x1="0" y1="640" x2="920" y2="640" stroke="{INK}" stroke-width="3"/>
 <line x1="560" y1="40" x2="560" y2="640" stroke="{INK}" stroke-width="2" stroke-dasharray="10 12" opacity=".35"/>
 <text x="560" y="700" text-anchor="middle" font-family="Golos Text" font-size="30" font-weight="700" fill="{INK}">менопауза</text>
 <text x="0" y="700" font-family="Golos Text" font-size="26" fill="#7A7D89">35 лет</text>
 <text x="920" y="700" text-anchor="end" font-family="Golos Text" font-size="26" fill="#7A7D89">65 лет</text>
 <path d="M0 140 C 300 220, 620 380, 920 520" fill="none" stroke="#9A9DAA" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round" style="--len:1200;animation:fade .6s ease-out both"/>
 <path d="M0 150 L 470 175 C 530 180, 545 190, 560 260 L 585 470 C 600 520, 640 530, 920 545" fill="none" stroke="{BLUE}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1300" style="--len:1300;animation:draw 2.4s .5s cubic-bezier(.6,0,.3,1) both"/>
 <circle cx="572" cy="365" r="22" fill="{LIME}" stroke="{INK}" stroke-width="4" style="animation:fade .3s 2.2s both"/>
 <g style="animation:fade .4s 2.4s both"><rect x="610" y="300" width="290" height="70" rx="35" fill="{INK}"/><text x="755" y="346" text-anchor="middle" font-family="Golos Text" font-size="30" font-weight="800" fill="#fff">скачок</text></g>
</svg>"""
S[2] = page(MAST + f"""
<div class="abs" style="left:80px;right:80px;top:360px">
 <h2>Менопаузу считали плавным спуском. Данные показали <span class="hl">скачок</span></h2>
 <div style="margin-top:44px;display:flex;gap:40px;font-size:30px;font-weight:600">
  <span><b style="display:inline-block;width:46px;height:8px;background:#9A9DAA;vertical-align:middle;margin-right:12px;border-radius:4px"></b>как думали</span>
  <span><b style="display:inline-block;width:46px;height:12px;background:{BLUE};vertical-align:middle;margin-right:12px;border-radius:6px"></b>как оказалось</span>
 </div>
</div>{CHART}
<div class="abs mut" style="left:80px;right:80px;top:1560px;font-size:26px">Схема по описанию исследования, не точные данные</div>{SRC}""")
dots = "".join(f'<i class="{"on" if k < 52 else ""}"></i>' for k in range(90))
S[3] = page(MAST + f"""
<div class="abs" style="left:80px;right:80px;top:350px">
 <div style="display:flex;align-items:flex-end;gap:24px"><span class="huge" style="font-size:230px;color:{BLUE}">52</span><span class="serif" style="font-size:64px;padding-bottom:20px">из 90</span></div>
 <p class="s" style="margin-top:30px;font-size:44px;font-weight:700">видов анализов резко меняются около менопаузы</p>
 <p class="s mut" style="margin-top:18px">Кости, печень, почки, жиры и биохимия крови</p>
 <div class="dots" style="margin-top:60px">{dots}</div>
 <p class="s" style="margin-top:60px"><span class="hl">У мужчин того же возраста</span> такого скачка нет</p>
</div>{SRC}""")
S[4] = page(MAST + f"""
<div class="abs" style="left:80px;right:80px;top:360px">
 <div class="huge" style="font-size:210px;color:{LIME}">−10</div>
 <p class="serif" style="font-size:60px;margin-top:10px">лет</p>
 <h2 style="margin-top:60px">Гормоны начинают меняться почти за 10 лет до последних месячных</h2>
 <p class="s mut" style="margin-top:44px">Авторы считают: значит, о профилактике стоит думать заранее, а не когда всё уже началось.</p>
 <p class="s mut" style="margin-top:30px;font-size:32px">Важно: исследование не говорит, что после менопаузы здоровье «обрушивается». Оно показывает, когда тело меняется быстрее всего.</p>
</div>{SRC}""", "dark")
S[5] = page(f"""
<div class="abs" style="left:80px;right:80px;top:300px">
 <div style="display:flex;align-items:center;gap:16px;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.18em"><img src="logo.png" style="width:56px;height:56px;border-radius:14px">MIRANNA · БИОХАКИНГ-КЛУБ</div>
 <h1 style="margin-top:70px">Что делать в эти 10&nbsp;лет заранее?</h1>
 <p class="s" style="margin-top:44px">Разобрали с врачом-гинекологом <b>Валерией Метальниковой</b> на встрече о перименопаузе: как отличить её от стресса, какие анализы нужны и что правда про МГТ.</p>
 <div style="margin-top:50px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">
  <span style="background:{INK};color:#fff;border-radius:999px;padding:16px 30px;font-size:34px;font-weight:700">🎥 Запись уже можно купить</span>
  <span style="background:#fff;border-radius:999px;padding:16px 30px;font-size:32px;font-weight:600;box-shadow:0 10px 24px rgba(20,21,28,.08)">+ чек-лист и памятка «Как говорить с врачом»</span>
 </div>
</div>
<!-- стикер-ссылка «Купить запись» ~top 1450 -->""")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
