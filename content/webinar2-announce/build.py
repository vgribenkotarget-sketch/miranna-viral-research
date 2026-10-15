"""Miranna Biohacking Club — webinar 02 announce carousel (6 cards, 1080x1350). Render with render.sh."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#F7F6F3;--wine:#4A1518;--plum:#2E1F3D}
html,body{width:1080px;height:1350px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.pad{position:absolute;inset:72px 72px 64px 72px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:19px;letter-spacing:.22em;font-weight:500}
.brand .l{display:flex;align-items:center;gap:14px}
.brand img{width:44px;height:44px;border-radius:12px}
.pill{display:inline-flex;align-items:center;gap:12px;border-radius:999px;font-weight:600}
.num{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.95}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:19px}
"""

def page(css, body, cls=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{BASE}{css}</style></head><body class="{cls}">{body}</body></html>"""

def brand(n, color="var(--blue)", sep="var(--ink)"):
    return f"""<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA <b style="color:{sep};font-weight:500">·</b> БИОХАКИНГ-КЛУБ</span></div><span style="opacity:.7">{n}/6</span></div>"""

ICON = {
 "search": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>',
 "steps": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18h5v-5h5V8h6"/><path d="M17 5l3 3-3 3"/></svg>',
 "loop": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 0 1-13.7 5.6"/><path d="M4 12A8 8 0 0 1 17.7 6.4"/><path d="M18 2.5v4.2h-4.2M6 21.5v-4.2h4.2"/></svg>',
 "check": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4.5V3h6v1.5"/><path d="M8.5 12.5l2.3 2.3 4.7-4.8"/></svg>',
 "cal": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "cam": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/></svg>',
 "chat": '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><path d="M4 5.5h16v10H10l-4.5 4v-4H4z"/></svg>',
}

# 1 — cover ---------------------------------------------------------------
C1 = page("""
body{background:linear-gradient(165deg,#E8E3FB 0%,#EEF1FB 48%,#F7F6F3 100%)}
.tag{margin-top:60px;background:var(--blue);color:#fff;font-size:24px;padding:14px 26px}
.tag i{width:12px;height:12px;border-radius:50%;background:var(--lime);display:block}
h1{margin-top:30px;font-weight:800;font-size:92px;line-height:.98;letter-spacing:-.035em;color:var(--ink)}
h1 em{font-style:normal;color:var(--blue)}
.sub{margin-top:24px;font-size:32px;line-height:1.28;font-weight:500;width:470px;color:#2A2C38}
.cap{position:absolute;right:-60px;top:560px;width:540px;height:900px;border-radius:270px;overflow:hidden;background:var(--blue);box-shadow:0 30px 80px rgba(20,21,28,.18)}
.cap img{position:absolute;left:-190px;top:40px;height:920px}
.t1{position:absolute;right:450px;top:640px;width:84px;height:84px;border-radius:24px;background:var(--lime);transform:rotate(12deg)}
.t2{position:absolute;right:40px;top:500px;width:54px;height:54px;border-radius:18px;background:var(--pink);transform:rotate(-10deg)}
.left{position:absolute;left:72px;bottom:72px;width:460px}
.date{display:flex;align-items:center;gap:18px;background:#fff;border-radius:26px;padding:20px 24px;box-shadow:0 10px 30px rgba(61,106,232,.12)}
.date b{display:block;font-size:31px;font-weight:800}
.date span{font-size:21px;color:var(--sub);font-weight:500}
.date .ic{width:60px;height:60px;flex:none;border-radius:18px;background:var(--lime);display:grid;place-items:center}
.who{margin-top:36px}
.who b{display:block;font-size:40px;font-weight:800;letter-spacing:-.015em;line-height:1.05}
.who span{display:block;margin-top:10px;font-size:23px;line-height:1.35;color:var(--sub)}
.who span strong{color:var(--ink);font-weight:700}
""", f"""
<div class="cap"><img src="metalnikova-cut.png"></div><div class="t1"></div><div class="t2"></div>
<div class="pad">
{brand(1)}
<span class="pill tag" style="align-self:flex-start"><i></i>Онлайн-встреча с врачом · Вебинар 02</span>
<h1>Перименопауза:<br><em>что стоит знать<br>уже в 35</em></h1>
<div class="sub">Что делать заранее и когда рассматривать МГТ</div>
</div>
<div class="left">
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>29 октября, 18:30</b><span>по Москве · онлайн</span></div></div>
<div class="who"><b>Валерия<br>Метальникова</b><span><strong>Врач-гинеколог</strong> клиники доказательной медицины «Наше время», Москва</span></div>
</div>
""")

# 2 — facts ---------------------------------------------------------------
C2 = page("""
body{background:#14151C;color:#fff}
h2{margin-top:70px;font-weight:800;font-size:66px;line-height:1.04;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--lime)}
.rows{margin-top:36px;display:flex;flex-direction:column;gap:14px}
.row{display:grid;grid-template-columns:215px 1fr;align-items:center;gap:26px;background:#1F2130;border:1px solid #2C2F42;border-radius:28px;padding:22px 30px}
.tg{margin-top:10px;font-size:20px;font-weight:600;color:var(--lime)}
.row .num{font-size:66px;color:var(--lime);white-space:nowrap}
.row .num small{font-size:40px}
.row p{font-size:23px;line-height:1.36;color:#D9DBE5}
.row p b{color:#fff;font-weight:700}
.end{margin-top:28px;font-size:30px;line-height:1.3;font-weight:700}
.end span{color:var(--peri);font-weight:500}
.src{margin-top:auto;font-size:16px;line-height:1.4;color:#7D8094}
""", f"""
<div class="pad">
{brand(2, "var(--peri)", "#fff")}
<h2 style="font-size:56px">Что важно знать о перименопаузе <em>до того, как она началась</em></h2>
<div class="rows">
<div class="row"><div class="num">7,4<small style="display:block;font-size:24px;margin-top:6px">года</small></div><div><p>Столько в среднем длятся приливы у женщин с частыми симптомами. <b>Не «пара месяцев — перетерпите»,</b> а этап, к которому лучше подойти с планом</p><div class="tg">→ На встрече: что можно делать заранее</div></div></div>
<div class="row"><div class="num">×2<small style="display:block;font-size:24px;margin-top:6px"></small></div><div><p>Почти вдвое чаще <b>впервые появляется депрессия</b> на входе в перименопаузу — даже у тех, у кого её никогда не было. Это не «характер испортился»</p><div class="tg">→ На встрече: что стоит за изменениями самочувствия</div></div></div>
<div class="row"><div class="num">10%<small style="display:block;font-size:24px;margin-top:6px">костной массы</small></div><div><p>До стольких женщина может потерять <b>за первые 5 лет после менопаузы.</b> Заботиться о костях и мышцах проще заранее, а не потом</p><div class="tg">→ На встрече: что делать уже сейчас, в 35+</div></div></div>
<div class="row"><div class="num">10<small style="display:block;font-size:24px;margin-top:6px">лет</small></div><div><p>«Окно» для МГТ: у здоровых женщин до 60 лет или в первые 10 лет после менопаузы <b>польза при симптомах обычно выше рисков.</b> Важно, когда начать разговор с врачом</p><div class="tg">→ На встрече: когда рассматривать МГТ</div></div></div>
</div>
<div class="end">Как с этим быть — разберёт врач-гинеколог<br><span>29 октября на встрече Биохакинг-клуба.</span></div>
<div class="src">Источники: Avis et al., SWAN, JAMA Intern Med 2015; Cohen et al., Harvard Study of Moods and Cycles, Arch Gen Psychiatry 2006 (риск с 9,5% до 16,6%); NIH NIAMS; позиция The Menopause Society по гормональной терапии, 2022.</div>
</div>
""")

# 3 — program -------------------------------------------------------------
C3 = page("""
body{background:linear-gradient(170deg,#EEF2FD 0%,#F7F6F3 60%)}
h2{margin-top:66px;font-weight:800;font-size:72px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--blue)}
.list{margin-top:36px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:70px 1fr;gap:20px;padding:21px 0;border-top:2px solid var(--line)}
.it:last-child{border-bottom:2px solid var(--line)}
.it .n{font-family:'Unbounded',sans-serif;font-weight:700;font-size:28px;color:var(--blue);padding-top:4px}
.it p{font-size:26px;line-height:1.34;color:#2A2C38}
.it p b{color:var(--ink);font-weight:700}
.qa{margin-top:auto;display:flex;align-items:center;gap:22px;background:var(--blue);color:#fff;border-radius:30px;padding:24px 32px}
.qa .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--lime);display:grid;place-items:center}
.qa p{font-size:27px;line-height:1.32;font-weight:600}
""", f"""
<div class="pad">
{brand(3)}
<h2>Что разберёт<br><em>врач на встрече</em></h2>
<div class="list">
 <div class="it"><div class="n">01</div><p><b>Что делать уже сейчас, даже если ничего не беспокоит:</b> мышцы, кости, самочувствие. И правда ли, что после 35 всё неизбежно меняется к худшему</p></div>
 <div class="it"><div class="n">02</div><p><b>Что может стоять за изменениями:</b> нерегулярный цикл, сон, приливы, необычные кровотечения — на конкретных сценариях</p></div>
 <div class="it"><div class="n">03</div><p><b>Какие обследования правда помогают:</b> почему нет универсального списка анализов и что может и чего не может показать АМГ</p></div>
 <div class="it"><div class="n">04</div><p><b>МГТ без мифов:</b> когда её обсуждать с врачом, системная терапия и местное лечение, «гормоны вызывают рак?», «а тромбозы?», альтернативы и ограничения</p></div>
 <div class="it"><div class="n">05</div><p><b>Как подготовиться к приёму:</b> что записать о цикле и самочувствии и какие вопросы задать</p></div>
</div>
<div class="qa"><div class="ic">{ICON['chat']}</div><p>20 минут — на ваши вопросы. Врач ответит в эфире</p></div>
</div>
""")

# 4 — takeaways -----------------------------------------------------------
C4 = page("""
body{background:var(--blue);color:#fff}
h2{margin-top:70px;font-weight:800;font-size:82px;line-height:.98;letter-spacing:-.035em}
h2 em{font-style:normal;color:var(--lime)}
.lead{margin-top:26px;font-size:30px;line-height:1.38;color:#E3E9FF;width:880px}
.lead b{color:var(--lime);font-weight:700}
.grid{margin-top:44px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.c{background:#fff;color:var(--ink);border-radius:30px;padding:30px 30px 32px}
.c .ic{width:62px;height:62px;border-radius:18px;background:var(--lime);display:grid;place-items:center;margin-bottom:20px}
.c b{display:block;font-size:29px;font-weight:800;margin-bottom:10px;letter-spacing:-.01em}
.c p{font-size:23px;line-height:1.38;color:var(--sub)}
.keep{margin-top:auto;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:27px;font-weight:700;padding:20px 32px;border-radius:999px}
""", f"""
<div class="pad">
{brand(4, "#fff", "var(--lime)")}
<h2>С чем<br><em>уйдёте</em></h2>
<div class="lead">Без запугивания и без «после 35 всем нужны гормоны». Вы заберёте <b>понятный план</b> и вопросы, с которыми не страшно идти к врачу.</div>
<div class="grid">
 <div class="c"><div class="ic">{ICON['steps']}</div><b>Шаг на эту неделю</b><p>Одно посильное действие для здоровья, которое можно начать сразу после встречи</p></div>
 <div class="c"><div class="ic">{ICON['chat']}</div><b>Вопросы для врача</b><p>Что обсудить на приёме, какие обследования обоснованы и что уточнить, если думаете о МГТ</p></div>
 <div class="c"><div class="ic">{ICON['search']}</div><b>Когда не откладывать</b><p>Какие изменения требуют оценки врача и что не стоит списывать на возраст или гормоны</p></div>
 <div class="c"><div class="ic">{ICON['check']}</div><b>Дневник цикла и симптомов</b><p>Чтобы заметить изменения и прийти на консультацию подготовленной — без самодиагностики</p></div>
</div>
<div class="keep">★ Всё это остаётся у вас после встречи</div>
</div>
""")

# 5 — speaker -------------------------------------------------------------
C5 = page("""
body{background:var(--plum);color:#fff}
.photo{position:absolute;right:-200px;top:40px;height:600px}
.shade{position:absolute;inset:0 0 auto 0;height:640px;background:linear-gradient(90deg,var(--plum) 38%,rgba(46,31,61,0) 62%),linear-gradient(0deg,var(--plum) 6%,rgba(46,31,61,0) 30%)}
.lbl{margin-top:70px;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:24px;padding:12px 24px}
.name{margin-top:28px;font-weight:800;font-size:66px;line-height:.98;letter-spacing:-.03em}
.role{margin-top:16px;font-size:32px;color:#DCCFF0;font-weight:500}
.card{margin-top:auto;background:#fff;color:var(--ink);border-radius:32px;padding:28px 36px}
.card ul{list-style:none;display:flex;flex-direction:column;gap:11px}
.card li{position:relative;padding-left:28px;font-size:21.5px;line-height:1.32;color:#2A2C38}
.card li:before{content:'';position:absolute;left:0;top:12px;width:12px;height:12px;border-radius:50%;background:var(--blue)}
.card li b{color:var(--ink);font-weight:700}
.quote{margin-top:22px;display:flex;gap:18px;align-items:center;border:2px solid rgba(212,255,58,.6);border-radius:26px;padding:20px 26px;font-size:24px;line-height:1.35;font-weight:600}
.quote i{font-style:normal;font-size:34px}
""", f"""
<img class="photo" src="metalnikova-cut.png"><div class="shade"></div>
<div class="pad">
{brand(5, "#DCCFF0", "#fff")}
<span class="pill lbl">Ведёт встречу</span>
<div class="name">Валерия<br>Метальникова</div>
<div class="role">Врач-гинеколог</div>
<div class="card"><ul>
 <li><b>Врач-гинеколог клиники доказательной медицины</b> «Наше время», Москва</li>
 <li><b>РНИМУ им. Пирогова,</b> ординатура по акушерству и гинекологии и подготовка по УЗИ-диагностике</li>
 <li><b>Клинический опыт:</b> роддом ГКБ № 52 и отделение гинекологии Флагманского центра экстренной помощи Первой градской больницы им. Пирогова</li>
 <li><b>5 лет объясняет женское здоровье простыми словами</b> в блоге «Врач маминой подруги»</li>
 <li><b>Проект «Гинеколог и Я»:</b> открытые лекции и материалы для студентов-медиков и молодых врачей на основе российских и зарубежных научных данных</li>
 <li><b>Подход — доказательная медицина и диалог:</b> учитывает не только рекомендации, но и ваши ценности, образ жизни и предпочтения</li>
</ul></div>
<div class="quote"><i>💡</i>Её цель — сделать гинекологию понятнее, доступнее и бережнее, чтобы о своём здоровье можно было говорить без стыда и страха</div>
</div>
</div>
""")

# 6 — registration --------------------------------------------------------
C6 = page("""
body{background:var(--blue);color:#fff}
.lbl{margin-top:70px;align-self:flex-start;background:#fff;color:var(--blue);font-size:24px;padding:12px 24px}
h2{margin-top:34px;font-weight:800;font-size:80px;line-height:1.02;letter-spacing:-.03em}
.url{margin-top:26px;align-self:flex-start;background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:68px;letter-spacing:-.02em;padding:22px 40px 26px;border-radius:999px;transform:rotate(-2deg)}
.info{margin-top:60px;display:flex;flex-direction:column;gap:16px;width:760px}
.i{display:flex;align-items:center;gap:22px;background:#fff;color:var(--ink);border-radius:26px;padding:18px 26px}
.i .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--pale);display:grid;place-items:center;font-family:'Unbounded',sans-serif;font-weight:800;font-size:28px;color:var(--ink)}
.i b{font-size:30px;font-weight:800}
.i span{display:block;font-size:22px;color:var(--sub);margin-top:2px}
.bottom{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}
.wait{font-weight:800;font-size:64px;letter-spacing:-.02em}
.wait em{font-style:normal;color:var(--lime)}
.lim{font-size:22px;color:#DCE4FF;text-align:right;line-height:1.35}
.deco{position:absolute;right:-90px;top:600px;width:420px;height:420px;border-radius:120px;background:rgba(255,255,255,.08);transform:rotate(18deg)}
""", f"""
<div class="deco"></div>
<div class="pad">
{brand(6, "#fff", "var(--lime)")}
<span class="pill lbl">Как попасть</span>
<h2>Регистрация<br>на сайте</h2>
<div class="url">club.miranna.io</div>
<div class="info">
 <div class="i"><div class="ic">{ICON['cal']}</div><div><b>29 октября, 18:30 по Москве</b><span>Вебинар 02 Биохакинг-клуба Miranna</span></div></div>
 <div class="i"><div class="ic">{ICON['cam']}</div><div><b>Онлайн, 1 час</b><span>40 минут лекции и 20 минут ответов на вопросы</span></div></div>
 <div class="i"><div class="ic">₽</div><div><b>990 ₽</b><span>Запись пришлём всем, кто оплатил</span></div></div>
</div>
<div class="bottom"><div class="wait">Ждём <em>вас!</em></div><div class="lim">Ссылка —<br>в шапке профиля</div></div>
</div>
""")

for i, html in enumerate([C1, C2, C3, C4, C5, C6], 1):
    (HERE / f"card-{i}.html").write_text(html)
print("ok")
