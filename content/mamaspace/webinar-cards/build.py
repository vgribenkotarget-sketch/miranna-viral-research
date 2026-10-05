"""Mama Space x Miranna webinar carousel (6 cards, 1080x1350). Render with render.sh."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#F7F6F3;--wine:#4A1518}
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
    return f"""<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA <b style="color:{sep};font-weight:500">×</b> MAMA SPACE</span></div><span style="opacity:.7">{n}/6</span></div>"""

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
body{background:linear-gradient(160deg,#E4EBFD 0%,#EEF1FB 50%,#F7F6F3 100%)}
.tag{margin-top:64px;background:var(--blue);color:#fff;font-size:24px;padding:14px 26px}
.tag i{width:12px;height:12px;border-radius:50%;background:var(--lime);display:block}
h1{margin-top:30px;font-weight:800;font-size:104px;line-height:.98;letter-spacing:-.035em;color:var(--ink)}
h1 em{font-style:normal;color:var(--blue)}
.sub{margin-top:26px;font-size:34px;line-height:1.28;font-weight:500;width:430px;color:#2A2C38}
.cap{position:absolute;right:-70px;top:330px;width:600px;height:1100px;border-radius:300px;overflow:hidden;background:#5a1418;box-shadow:0 30px 80px rgba(20,21,28,.18)}
.cap img{position:absolute;left:-250px;top:-30px;height:1110px}
.t1{position:absolute;right:470px;top:300px;width:92px;height:92px;border-radius:26px;background:var(--lime);transform:rotate(12deg)}
.t2{position:absolute;right:60px;top:250px;width:56px;height:56px;border-radius:18px;background:var(--pink);transform:rotate(-10deg)}
.left{position:absolute;left:72px;bottom:72px;width:440px}
.date{display:flex;align-items:center;gap:18px;background:#fff;border-radius:26px;padding:20px 24px;box-shadow:0 10px 30px rgba(61,106,232,.12)}
.date b{display:block;font-size:31px;font-weight:800}
.date span{font-size:21px;color:var(--sub);font-weight:500}
.date .ic{width:60px;height:60px;flex:none;border-radius:18px;background:var(--lime);display:grid;place-items:center}
.who{margin-top:40px}
.who b{display:block;font-size:42px;font-weight:800;letter-spacing:-.015em}
.who span{display:block;margin-top:10px;font-size:23px;line-height:1.35;color:var(--sub)}
.who span strong{color:var(--ink);font-weight:700}
""", f"""
<div class="cap"><img src="sokolova-src.png"></div>
<div class="pad">
{brand(1)}
<span class="pill tag" style="align-self:flex-start"><i></i>Онлайн-встреча с врачом</span>
<h1>Почему<br><em>вес встал</em></h1>
<div class="sub">Что реально держит килограммы после 30 — и как их сдвинуть</div>
</div>
<div class="left">
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>8 октября, 21:00</b><span>по Бишкеку · 18:00 МСК</span></div></div>
<div class="who"><b>Евгения Соколова</b><span><strong>Врач-эндокринолог</strong>, главный врач «Клиники Фомина» в Санкт-Петербурге</span></div>
</div>
""")

# 2 — numbers -------------------------------------------------------------
C2 = page("""
body{background:#14151C;color:#fff}
h2{margin-top:70px;font-weight:800;font-size:66px;line-height:1.04;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--lime)}
.rows{margin-top:56px;display:flex;flex-direction:column;gap:22px}
.row{display:grid;grid-template-columns:330px 1fr;align-items:center;gap:30px;background:#1F2130;border:1px solid #2C2F42;border-radius:32px;padding:30px 36px}
.row .num{font-size:84px;color:var(--lime);white-space:nowrap}
.row .num small{font-size:46px}
.row p{font-size:27px;line-height:1.38;color:#D9DBE5}
.row p b{color:#fff;font-weight:700}
.end{margin-top:40px;font-size:34px;line-height:1.3;font-weight:700}
.end span{color:var(--peri);font-weight:500}
.src{margin-top:auto;font-size:16px;line-height:1.4;color:#7D8094}
""", f"""
<div class="pad">
{brand(2, "var(--peri)", "#fff")}
<h2>Вес после родов:<br><em>что говорят исследования</em></h2>
<div class="rows">
 <div class="row"><div class="num">1 из 5</div><p>У <b>каждой пятой</b> женщины через год после родов остаются <b>5 кг и больше</b></p></div>
 <div class="row"><div class="num">×3</div><p>Мамы, которые спят <b>5 часов и меньше</b>, примерно <b>в 3 раза чаще</b> сохраняют эти килограммы через год</p></div>
 <div class="row"><div class="num">5–10<small>%</small></div><p>У женщин после родов <b>меняется работа щитовидной железы</b>. Усталость и набор веса легко принять за «обычную жизнь мамы»</p></div>
</div>
<div class="end">Это не про силу воли.<br><span>Важно понять, что мешает именно вам.</span></div>
<div class="src">Источники: Gunderson et al., Project Viva, Am J Epidemiol 2008 (940 женщин); когортные исследования удержания веса после родов (14–25%); American Thyroid Association — послеродовой тиреоидит.</div>
</div>
""")

# 3 — program -------------------------------------------------------------
C3 = page("""
body{background:linear-gradient(170deg,#EEF2FD 0%,#F7F6F3 60%)}
h2{margin-top:70px;font-weight:800;font-size:76px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--blue)}
.list{margin-top:46px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:76px 1fr;gap:22px;padding:26px 0;border-top:2px solid var(--line)}
.it:last-child{border-bottom:2px solid var(--line)}
.it .n{font-family:'Unbounded',sans-serif;font-weight:700;font-size:30px;color:var(--blue);padding-top:4px}
.it p{font-size:29px;line-height:1.36;color:#2A2C38}
.it p b{color:var(--ink);font-weight:700}
.qa{margin-top:auto;display:flex;align-items:center;gap:22px;background:var(--blue);color:#fff;border-radius:30px;padding:26px 32px}
.qa .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--lime);display:grid;place-items:center}
.qa p{font-size:27px;line-height:1.32;font-weight:600}
""", f"""
<div class="pad">
{brand(3)}
<h2>Что разберём<br><em>на встрече</em></h2>
<div class="list">
 <div class="it"><div class="n">01</div><p><b>Почему вес может не снижаться,</b> даже если кажется, что вы едите немного</p></div>
 <div class="it"><div class="n">02</div><p><b>Отёки, стресс, нарушения насыщения, «сахарные качели»</b> — что из этого влияет на вес и как именно</p></div>
 <div class="it"><div class="n">03</div><p><b>Что делает врач, когда вес встал:</b> что проверять и корректировать сначала, а что не имеет смысла</p></div>
 <div class="it"><div class="n">04</div><p><b>Силовые тренировки:</b> почему они нужны, сколько тренироваться и как начинать после 30</p></div>
 <div class="it"><div class="n">05</div><p><b>Два реальных клинических кейса,</b> женщины 28 и 35+: что изменили, за какой срок и какой получили результат</p></div>
</div>
<div class="qa"><div class="ic">{ICON['chat']}</div><p>В конце задайте доктору свой вопрос в эфире и разберите свою ситуацию</p></div>
</div>
""")

# 4 — system instead of discipline -----------------------------------------
C4 = page("""
body{background:var(--blue);color:#fff}
h2{margin-top:70px;font-weight:800;font-size:82px;line-height:.98;letter-spacing:-.035em}
h2 em{font-style:normal;color:var(--lime)}
.lead{margin-top:26px;font-size:30px;line-height:1.38;color:#E3E9FF;width:860px}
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
<h2><em>Схема</em><br>вместо дисциплины</h2>
<div class="lead">Про дисциплину и мотивацию говорить не будем. Вы заберёте <b>систему</b>, которая держится на навыках, а не на силе воли.</div>
<div class="grid">
 <div class="c"><div class="ic">{ICON['search']}</div><b>Схема застоя веса</b><p>Три типичных сценария по симптомам и простым маркерам: что может держать вес и что проверить у себя</p></div>
 <div class="c"><div class="ic">{ICON['steps']}</div><b>Пошаговый алгоритм</b><p>Что корректировать первым, что правда может сдвинуть вес и на какие мифы не тратить силы</p></div>
 <div class="c"><div class="ic">{ICON['loop']}</div><b>Автоматизация привычек</b><p>Как привязать новое действие к уже существующей привычке, чтобы оно держалось само</p></div>
 <div class="c"><div class="ic">{ICON['check']}</div><b>Чек-лист</b><p>Когда точно идти к врачу, к какому именно и что не нужно делать самостоятельно</p></div>
</div>
<div class="keep">★ Всё это остаётся у вас после встречи</div>
</div>
""")

# 5 — speaker -------------------------------------------------------------
C5 = page("""
body{background:var(--wine);color:#fff}
.photo{position:absolute;right:-90px;top:-14px;height:790px}
.shade{position:absolute;inset:0 0 auto 0;height:790px;background:linear-gradient(90deg,var(--wine) 40%,rgba(74,21,24,0) 64%),linear-gradient(0deg,var(--wine) 6%,rgba(74,21,24,0) 34%)}
.lbl{margin-top:70px;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:24px;padding:12px 24px}
.name{margin-top:28px;font-weight:800;font-size:84px;line-height:.98;letter-spacing:-.03em}
.role{margin-top:16px;font-size:32px;color:#F3D6D8;font-weight:500}
.card{margin-top:auto;background:#fff;color:var(--ink);border-radius:34px;padding:36px 40px}
.card ul{list-style:none;display:flex;flex-direction:column;gap:16px}
.card li{position:relative;padding-left:30px;font-size:25px;line-height:1.36;color:#2A2C38}
.card li:before{content:'';position:absolute;left:0;top:12px;width:12px;height:12px;border-radius:50%;background:var(--blue)}
.card li b{color:var(--ink);font-weight:700}
.quote{margin-top:22px;display:flex;gap:18px;align-items:center;border:2px solid rgba(212,255,58,.6);border-radius:26px;padding:20px 26px;font-size:24px;line-height:1.35;font-weight:600}
.quote i{font-style:normal;font-size:34px}
""", f"""
<img class="photo" src="sokolova-src.png"><div class="shade"></div>
<div class="pad">
{brand(5, "#F3D6D8", "#fff")}
<span class="pill lbl">Ведёт встречу</span>
<div class="name">Евгения<br>Соколова</div>
<div class="role">Врач-эндокринолог</div>
<div class="card"><ul>
 <li><b>Главный врач «Клиники Фомина»</b> в Санкт-Петербурге: команда 100+ врачей, больше 35 000 пациентов в год</li>
 <li><b>Международный эксперт EASD</b>, разрабатывает образовательные программы для эндокринологов в 20+ странах</li>
 <li><b>Член совета экспертов</b> Арабской ассоциации по изучению диабета</li>
 <li><b>Руководит первой в России магистратурой</b> Public Health Sciences в ИТМО</li>
 <li><b>Авторка книг</b> по эндокринологии, основательница проекта «Правило 15» и канала «Врач-не-палач»</li>
</ul></div>
<div class="quote"><i>💡</i>Соединяет мировую науку, тысячи сложных пациентов и умение объяснять биохимию простым языком — без запугивания и осуждения</div>
</div>
""")

# 6 — registration --------------------------------------------------------
C6 = page("""
body{background:var(--blue);color:#fff}
.lbl{margin-top:70px;align-self:flex-start;background:#fff;color:var(--blue);font-size:24px;padding:12px 24px}
h2{margin-top:34px;font-weight:800;font-size:80px;line-height:1.02;letter-spacing:-.03em}
.url{margin-top:26px;align-self:flex-start;background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:68px;letter-spacing:-.02em;padding:22px 40px 26px;border-radius:999px;transform:rotate(-2deg)}
.info{margin-top:70px;display:flex;flex-direction:column;gap:18px;width:720px}
.i{display:flex;align-items:center;gap:22px;background:#fff;color:var(--ink);border-radius:26px;padding:20px 26px}
.i .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--pale);display:grid;place-items:center}
.i b{font-size:31px;font-weight:800}
.i span{display:block;font-size:22px;color:var(--sub);margin-top:2px}
.bottom{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}
.wait{font-weight:800;font-size:64px;letter-spacing:-.02em}
.wait em{font-style:normal;color:var(--lime)}
.lim{font-size:22px;color:#DCE4FF;text-align:right;line-height:1.35}
.deco{position:absolute;right:-90px;top:560px;width:420px;height:420px;border-radius:120px;background:rgba(255,255,255,.08);transform:rotate(18deg)}
""", f"""
<div class="deco"></div>
<div class="pad">
{brand(6, "#fff", "var(--lime)")}
<span class="pill lbl">Как попасть</span>
<h2>Регистрация<br>на сайте</h2>
<div class="url">club.miranna.io</div>
<div class="info">
 <div class="i"><div class="ic">{ICON['cal']}</div><div><b>8 октября, 21:00 по Бишкеку</b><span>18:00 по Москве</span></div></div>
 <div class="i"><div class="ic">{ICON['cam']}</div><div><b>Онлайн в Zoom, 45 минут</b><span>30 минут разбора и 15 минут ответов на вопросы</span></div></div>
</div>
<div class="bottom"><div class="wait">Ждём <em>вас!</em></div><div class="lim">Количество мест<br>ограничено</div></div>
</div>
""")

for i, html in enumerate([C1, C2, C3, C4, C5, C6], 1):
    (HERE / f"card-{i}.html").write_text(html)
print("ok")
