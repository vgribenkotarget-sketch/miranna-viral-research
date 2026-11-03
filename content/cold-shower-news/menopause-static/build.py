"""Сторис-новость «Менопауза — не спуск, а скачок», версия 3: статичные, яркие, с информацией на каждом экране.
Факты: Nature Medicine, 12.10.2026, Институт Вейцмана — >300 млн лабораторных анализов >1 млн женщин (США, Израиль);
в данных США 52 из 90 видов анализов резко меняются около менопаузы (кости, печень, почки, жиры и биохимия крови);
у мужчин сопоставимого возраста такого скачка нет; гормоны начинают меняться почти за 10 лет до последней менструации;
у женщин на МГТ результаты 39 видов анализов отличались. Оговорка: работа не доказывает резкого ухудшения здоровья."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
LIME, PINK, BLUE, INK = "#D4FF3A", "#FF5EDF", "#3D6AE8", "#0A0A0F"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#fff;background:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.abs{{position:absolute}}
.U{{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.045em;line-height:.92}}
.tag{{position:absolute;left:70px;top:230px;display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.16em}}
.tag i{{width:16px;height:16px;border-radius:50%;background:#FF3B30}}
.logo{{position:absolute;right:70px;top:216px;width:56px;height:56px;border-radius:14px}}
h2{{font-weight:800;font-size:64px;line-height:1.06;letter-spacing:-.025em}}
p.s{{font-size:40px;line-height:1.32;font-weight:500}}
.box{{border-radius:36px;padding:38px 42px}}
.src{{position:absolute;left:70px;right:70px;bottom:120px;font-size:24px;line-height:1.4;opacity:.6}}
.row{{display:flex;gap:22px;align-items:flex-start;font-size:38px;line-height:1.25;font-weight:600;margin-top:22px}}
.row b{{flex:none;width:46px;height:46px;border-radius:12px;background:{LIME};color:{INK};display:grid;place-items:center;font-size:28px}}
.dot{{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.14)}}
.dot.on{{background:{LIME}}}
"""
def page(body, bg=INK, color="#fff"):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body style='background:{bg};color:{color}'>{body}</body></html>"
HEAD = '<div class="tag"><i></i>НОВОСТИ НАУКИ · NATURE MEDICINE</div><img class="logo" src="logo.png">'
SRC = '<div class="src">Nature Medicine, 12 октября 2026 · Институт Вейцмана</div>'
S = {}
S[1] = page(HEAD + f"""
<div class="abs" style="left:70px;right:60px;top:380px">
 <div class="U" style="font-size:112px;color:{LIME};white-space:nowrap">300 000 000</div>
 <p class="s" style="margin-top:24px;font-weight:700;font-size:44px">лабораторных анализов больше миллиона женщин из США и Израиля</p>
 <p class="s" style="margin-top:60px;opacity:.85">Учёные хотели понять, что на самом деле происходит с телом в менопаузу.</p>
 <div class="U" style="margin-top:80px;font-size:104px">Это не плавный спуск.<br><span style="color:{PINK}">Это скачок</span></div>
 <p class="s" style="margin-top:56px;font-weight:700">Объясняем, что нашли →</p>
</div>{SRC}""", BLUE)
CHART = f"""<svg width="940" height="560" viewBox="0 0 940 560" style="display:block;margin-top:50px;overflow:visible">
 <line x1="0" y1="470" x2="940" y2="470" stroke="rgba(255,255,255,.4)" stroke-width="3"/>
 <line x1="560" y1="20" x2="560" y2="470" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-dasharray="10 12"/>
 <text x="560" y="525" text-anchor="middle" font-family="Golos Text" font-size="32" font-weight="700" fill="#fff">менопауза</text>
 <text x="0" y="525" font-family="Golos Text" font-size="28" fill="rgba(255,255,255,.6)">годы до</text>
 <text x="940" y="525" text-anchor="end" font-family="Golos Text" font-size="28" fill="rgba(255,255,255,.6)">годы после</text>
 <path d="M0 90 C 300 140, 640 280, 940 380" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="9" stroke-dasharray="4 20" stroke-linecap="round"/>
 <path d="M0 80 L 500 105 C 545 108, 560 120, 572 170 L 600 330 C 612 375, 650 385, 940 392" fill="none" stroke="{PINK}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
S[2] = page(HEAD + f"""
<div class="abs" style="left:70px;right:70px;top:360px">
 <h2>Как думали и как оказалось</h2>
 <div style="margin-top:36px;display:flex;gap:44px;font-size:32px;font-weight:600">
  <span><b style="display:inline-block;width:50px;height:8px;background:rgba(255,255,255,.55);vertical-align:middle;margin-right:14px;border-radius:4px"></b>думали</span>
  <span><b style="display:inline-block;width:50px;height:14px;background:{PINK};vertical-align:middle;margin-right:14px;border-radius:7px"></b>оказалось</span></div>
 {CHART}
 <div class="box" style="margin-top:70px;background:rgba(255,255,255,.08)">
  <p class="s"><b style="color:{LIME}">Думали:</b> тело меняется постепенно, просто с возрастом.</p>
  <p class="s" style="margin-top:20px"><b style="color:{PINK}">Оказалось:</b> многие показатели годами почти стоят на месте, а около менопаузы резко сдвигаются.</p>
 </div>
 <p style="margin-top:22px;font-size:24px;opacity:.55">График — схема по описанию исследования</p>
</div>{SRC}""")
dots = "".join(f'<div class="dot{" on" if k < 52 else ""}"></div>' for k in range(90))
S[3] = page(HEAD + f"""
<div class="abs" style="left:70px;right:70px;top:350px">
 <div style="display:flex;align-items:flex-end;gap:18px"><span class="U" style="font-size:200px;color:{LIME}">52</span><span class="U" style="font-size:80px;padding-bottom:16px;opacity:.55">из 90</span></div>
 <p class="s" style="margin-top:20px;font-weight:800;font-size:46px">видов анализов резко меняются около менопаузы</p>
 <div style="margin-top:40px;display:grid;grid-template-columns:repeat(15,40px);gap:22px">{dots}</div>
 <p class="s" style="margin-top:50px;font-weight:700">Что именно:</p>
 <div class="row"><b>1</b><span>кости</span></div>
 <div class="row"><b>2</b><span>печень и почки</span></div>
 <div class="row"><b>3</b><span>жиры и биохимия крови</span></div>
 <div class="box" style="margin-top:50px;background:{PINK};color:{INK}"><p class="s" style="font-weight:700">У мужчин того же возраста такого скачка нет. Значит, дело в менопаузе, а не просто в возрасте.</p></div>
</div>{SRC}""")
S[4] = page(HEAD.replace('#FF3B30','#FF3B30') + f"""
<div class="abs" style="left:60px;right:70px;top:340px">
 <div style="display:flex;align-items:flex-end;gap:20px"><span class="U" style="font-size:260px">−10</span><span class="U" style="font-size:90px;padding-bottom:26px">лет</span></div>
 <h2 style="margin-top:40px;font-size:62px">Гормоны начинают меняться почти за 10 лет до последних месячных</h2>
 <p class="s" style="margin-top:36px">Авторы говорят: окно для профилактики открывается гораздо раньше, чем принято думать.</p>
 <div class="box" style="margin-top:50px;background:{INK};color:#fff">
  <p class="s"><b style="color:{LIME}">И ещё:</b> у женщин на гормональной терапии часть показателей менялась мягче.</p>
 </div>
 <p class="s" style="margin-top:40px;font-size:32px;opacity:.75">Важно: исследование не говорит, что здоровье после менопаузы «обрушивается». Оно показывает, когда тело меняется быстрее всего.</p>
</div><div class="src" style="color:{INK}">Nature Medicine, 12 октября 2026 · Институт Вейцмана</div>""", LIME, INK)
S[5] = page(f"""<img class="logo" src="logo.png">
<div class="abs" style="left:70px;right:70px;top:340px">
 <div class="U" style="font-size:110px">Что делать в эти 10&nbsp;лет?</div>
 <p class="s" style="margin-top:50px;font-weight:600">Разобрали с врачом-гинекологом Валерией Метальниковой на встрече о перименопаузе:</p>
 <div class="row" style="color:{INK}"><b style="background:{INK};color:#fff">✓</b><span>как отличить перименопаузу от стресса</span></div>
 <div class="row" style="color:{INK}"><b style="background:{INK};color:#fff">✓</b><span>какие анализы нужны, а какие нет</span></div>
 <div class="row" style="color:{INK}"><b style="background:{INK};color:#fff">✓</b><span>что правда, а что мифы про МГТ</span></div>
 <div style="margin-top:60px;display:inline-block;background:{INK};color:#fff;border-radius:999px;padding:24px 40px;font-size:42px;font-weight:800">🎥 Запись уже доступна</div>
 <div style="margin-top:20px;display:inline-block;background:#fff;color:{INK};border-radius:999px;padding:18px 34px;font-size:32px;font-weight:700">+ чек-лист и памятка «Как говорить с врачом»</div>
</div>
<!-- стикер-ссылка «Купить запись» ~top 1580 -->""", PINK, INK)
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
