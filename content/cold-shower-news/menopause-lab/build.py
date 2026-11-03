"""Сторис-новость «Менопауза — не спуск, а скачок», версия 4: стиль «бланк анализов» — распечатка лаборатории,
моноширинная таблица, пометки маркером от руки (Caveat), жёлтые стикеры. Факты — см. ../menopause-static/texts.md."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, RED, BLUE, PINK, YEL = "#1B1C22", "#E5484D", "#3D6AE8", "#FF4FD8", "#FFE45C"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:#D9D4CB}}
.sheet{{position:absolute;left:54px;right:54px;top:200px;bottom:110px;background:#FDFCF8;box-shadow:0 30px 60px rgba(0,0,0,.18);transform:rotate(-.6deg);padding:60px 58px}}
.sheet:before{{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent 0 63px,rgba(61,106,232,.07) 63px 64px)}}
.mono{{font-family:'JetBrains Mono',monospace}}
.hd{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:3px solid {INK};padding-bottom:22px}}
.hd .t{{font-family:'JetBrains Mono',monospace;font-size:24px;line-height:1.5;letter-spacing:.06em}}
.hd img{{width:58px;height:58px;border-radius:14px}}
.title{{font-family:'JetBrains Mono',monospace;font-weight:500;font-size:34px;letter-spacing:.14em;margin-top:30px}}
table{{width:100%;border-collapse:collapse;margin-top:26px;font-family:'JetBrains Mono',monospace;font-size:30px}}
td{{padding:18px 6px;border-bottom:2px dashed #C9C4B8}}
td.v{{text-align:right;font-weight:500}}
.hand{{font-family:'Caveat',cursive;font-weight:600;color:{PINK};line-height:1.0}}
.hand.blue{{color:{BLUE}}}
.circle{{position:absolute;border:6px solid {PINK};border-radius:50%;transform:rotate(-6deg)}}
.mark{{background:linear-gradient(transparent 52%,rgba(255,79,216,.35) 52%,rgba(255,79,216,.35) 92%,transparent 92%);padding:0 4px}}
.ymark{{background:linear-gradient(transparent 40%,{YEL} 40%,{YEL} 95%,transparent 95%);padding:0 6px}}
.note{{position:absolute;background:{YEL};box-shadow:0 18px 30px rgba(0,0,0,.18);padding:40px 42px;font-size:38px;line-height:1.3;font-weight:600}}
.note:before{{content:'';position:absolute;left:50%;top:-22px;width:170px;height:44px;margin-left:-85px;background:rgba(255,255,255,.55);transform:rotate(-3deg)}}
.big{{font-family:'Golos Text';font-weight:800;letter-spacing:-.03em;line-height:1}}
.foot{{position:absolute;left:58px;right:58px;bottom:44px;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8A867C}}
"""
def page(body):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}</body></html>"
HD = '<div class="hd"><div class="t">ЛАБОРАТОРИЯ: ИНСТИТУТ ВЕЙЦМАНА<br>ОПУБЛИКОВАНО: NATURE MEDICINE<br>ДАТА: 12.10.2026</div><img src="logo.png"></div>'
FOOT = '<div class="foot">Источник: Nature Medicine, 12.10.2026 · пересказ Miranna</div>'
S = {}
S[1] = page(f"""<div class="sheet">{HD}
 <div class="title">РЕЗУЛЬТАТЫ ИССЛЕДОВАНИЯ</div>
 <table>
  <tr><td>Участницы</td><td class="v">1 000 000+</td></tr>
  <tr><td>Анализов изучено</td><td class="v">300 000 000+</td></tr>
  <tr><td>Страны</td><td class="v">США, Израиль</td></tr>
  <tr><td>Вопрос</td><td class="v">что с телом<br>в менопаузу?</td></tr>
 </table>
 <div class="title" style="margin-top:56px">ЗАКЛЮЧЕНИЕ:</div>
 <div class="big" style="font-size:92px;margin-top:22px">Это не плавный спуск.</div>
 <div class="big" style="font-size:92px;margin-top:10px"><span class="ymark">Это скачок.</span></div>
 <div class="hand" style="font-size:64px;margin-top:60px;transform:rotate(-3deg)">листай, объясняю →</div>
 {FOOT}</div>
<div class="circle" style="left:610px;top:540px;width:400px;height:130px"></div>""")
CHART = f"""<svg width="860" height="520" viewBox="0 0 860 520" style="display:block;margin-top:24px;overflow:visible">
 <defs><pattern id="mm" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="rgba(61,106,232,.18)" stroke-width="1.2"/></pattern></defs>
 <rect x="0" y="0" width="860" height="440" fill="url(#mm)"/>
 <line x1="0" y1="440" x2="860" y2="440" stroke="{INK}" stroke-width="3"/>
 <line x1="520" y1="0" x2="520" y2="440" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 10"/>
 <text x="520" y="490" text-anchor="middle" font-family="JetBrains Mono" font-size="26" fill="{INK}">МЕНОПАУЗА</text>
 <text x="0" y="490" font-family="JetBrains Mono" font-size="22" fill="#8A867C">годы до</text>
 <text x="860" y="490" text-anchor="end" font-family="JetBrains Mono" font-size="22" fill="#8A867C">годы после</text>
 <path d="M5 70 C 260 120, 600 250, 855 340" fill="none" stroke="#8A867C" stroke-width="7" stroke-dasharray="3 16" stroke-linecap="round"/>
 <path d="M5 62 L 300 70 L 470 80 C 500 82, 512 95, 522 140 L 548 300 C 560 340, 600 352, 855 360" fill="none" stroke="{PINK}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
 <text x="40" y="165" font-family="Caveat" font-weight="600" font-size="46" fill="#8A867C">думали</text>
 <text x="610" y="418" font-family="Caveat" font-weight="600" font-size="52" fill="{PINK}">на самом деле!</text>
</svg>"""
S[2] = page(f"""<div class="sheet">{HD}
 <div class="title">ГРАФИК (СХЕМА)</div>
 {CHART}
 <div style="margin-top:60px;font-size:40px;line-height:1.35;font-weight:500"><b>Думали:</b> тело меняется постепенно, просто с возрастом.</div>
 <div style="margin-top:26px;font-size:40px;line-height:1.35;font-weight:500"><b class="mark">На самом деле:</b> многие показатели годами почти стоят на месте, а около менопаузы <b>резко сдвигаются</b>.</div>
 {FOOT}</div>""")
S[3] = page(f"""<div class="sheet">{HD}
 <div class="title">ЧТО МЕНЯЕТСЯ РЕЗКО</div>
 <div class="big" style="font-size:150px;margin-top:30px">52 <span style="font-size:70px;color:#8A867C">из 90</span></div>
 <div style="font-size:40px;font-weight:700;margin-top:10px">видов анализов</div>
 <table style="margin-top:36px">
  <tr><td>Кости</td><td class="v" style="color:{RED}">⚡ скачок</td></tr>
  <tr><td>Печень</td><td class="v" style="color:{RED}">⚡ скачок</td></tr>
  <tr><td>Почки</td><td class="v" style="color:{RED}">⚡ скачок</td></tr>
  <tr><td>Жиры в крови</td><td class="v" style="color:{RED}">⚡ скачок</td></tr>
  <tr><td>Биохимия крови</td><td class="v" style="color:{RED}">⚡ скачок</td></tr>
 </table>
 {FOOT}</div>
<div class="circle" style="left:80px;top:470px;width:420px;height:210px"></div>
<div class="note" style="left:470px;top:1390px;width:500px;transform:rotate(3deg)">У мужчин того же возраста — <u>без скачка</u>. Значит, дело в менопаузе, а не просто в возрасте</div>""")
S[4] = page(f"""<div class="sheet">{HD}
 <div class="title">ВАЖНОЕ</div>
 <div class="big" style="font-size:230px;margin-top:30px;color:{PINK}">−10</div>
 <div class="big" style="font-size:70px">лет</div>
 <div style="margin-top:40px;font-size:44px;line-height:1.3;font-weight:700">Гормоны начинают меняться <span class="ymark">почти за 10 лет</span> до последних месячных.</div>
 <div style="margin-top:28px;font-size:38px;line-height:1.35;font-weight:500">Авторы говорят: окно для профилактики открывается гораздо раньше, чем принято думать.</div>
 <div style="margin-top:28px;font-size:38px;line-height:1.35;font-weight:500">У женщин на гормональной терапии часть показателей менялась мягче.</div>
 {FOOT}</div>
<div class="note" style="left:110px;top:1430px;width:860px;transform:rotate(-1.5deg);font-size:34px">Это не значит, что здоровье «обрушивается». Это показывает, когда тело меняется быстрее всего.</div>""")
S[5] = page(f"""<div class="sheet">{HD}
 <div class="title">РЕКОМЕНДАЦИЯ</div>
 <div class="big" style="font-size:96px;margin-top:36px">Что делать в эти 10&nbsp;лет?</div>
 <div style="margin-top:40px;font-size:40px;line-height:1.35;font-weight:500">Разобрали с врачом-гинекологом <b>Валерией Метальниковой</b> на встрече о перименопаузе:</div>
 <table style="margin-top:20px;font-size:32px">
  <tr><td>☑ как отличить перименопаузу от стресса</td></tr>
  <tr><td>☑ какие анализы нужны, а какие нет</td></tr>
  <tr><td>☑ что правда, а что мифы про МГТ</td></tr>
 </table>
 <div class="hand" style="font-size:72px;margin-top:50px;transform:rotate(-2deg)">запись уже доступна!</div>
 <div style="margin-top:40px;font-size:32px;font-weight:600">+ чек-лист и памятка «Как говорить с врачом»</div>
 {FOOT}</div>
<!-- стикер-ссылка «Купить запись» ~top 1560 -->""")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
