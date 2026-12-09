"""Miranna Biohacking Club — webinar 03 announce carousel (8 cards, 1080x1350). Render with render.sh."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#F7F6F3;--wine:#4A1518;--plum:#2E1F3D}
html,body{width:1080px;height:1350px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.pad{position:absolute;inset:72px 72px 64px 72px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.2em;font-weight:500}
.brand .l{display:flex;align-items:center;gap:14px}
.brand img{width:52px;height:52px;border-radius:12px}
.pill{display:inline-flex;align-items:center;gap:12px;border-radius:999px;font-weight:600}
.num{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.95}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:19px}
"""

def page(css, body, cls=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{BASE}{css}</style></head><body class="{cls}">{body}</body></html>"""

def brand(n, color="var(--blue)", sep="var(--ink)"):
    return f"""<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA <b style="color:{sep};font-weight:500">·</b> БИОХАКИНГ-КЛУБ</span></div><span style="opacity:.7">{n}/8</span></div>"""

ICON = {
 "search": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>',
 "steps": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18h5v-5h5V8h6"/><path d="M17 5l3 3-3 3"/></svg>',
 "loop": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 0 1-13.7 5.6"/><path d="M4 12A8 8 0 0 1 17.7 6.4"/><path d="M18 2.5v4.2h-4.2M6 21.5v-4.2h4.2"/></svg>',
 "check": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4.5V3h6v1.5"/><path d="M8.5 12.5l2.3 2.3 4.7-4.8"/></svg>',
 "cal": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "cam": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/></svg>',
 "chat": '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><path d="M4 5.5h16v10H10l-4.5 4v-4H4z"/></svg>',
}

ICON["heart"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linejoin="round"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'
ICON["map"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linejoin="round"><path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/></svg>'

import os
COVER_PHOTO = os.environ.get("COVER", "photo-shirt-sit.jpg")
COVER_POS = os.environ.get("COVER_POS", "50% 30%")
LAYOUT = os.environ.get("LAYOUT", "arch")
COVER_ZOOM = os.environ.get("COVER_ZOOM", "1.5")
COVER_ORIGIN = os.environ.get("COVER_ORIGIN", "55% 42%")
SPLIT_CSS = """
.arch{right:0 !important;top:0 !important;bottom:0 !important;width:470px !important;height:auto !important;border-radius:0 !important;border:0 !important}
.pad{right:530px !important}
h1{width:520px !important;font-size:88px !important}
.sub{width:500px !important;font-size:34px !important}
.t1{right:430px !important;top:auto !important;bottom:600px !important}
.brand>span:last-child{display:none}
.brand{font-size:17px !important;letter-spacing:.12em !important}
.tag{font-size:25px !important}
""" if LAYOUT == "split" else ""
# 1 — обложка -------------------------------------------------------------
C1 = page("""
body{background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)}
.tag{margin-top:46px;background:var(--blue);color:#fff;font-size:27px;padding:14px 26px}
.tag i{width:12px;height:12px;border-radius:50%;background:var(--lime);display:block}
h1{margin-top:26px;font-weight:800;font-size:98px;line-height:.98;letter-spacing:-.035em;color:var(--ink);width:820px}
h1 em{font-style:normal;color:var(--blue)}
.sub{margin-top:22px;width:600px;font-size:37px;line-height:1.28;font-weight:500;color:#2A2C38}
.arch{position:absolute;right:-40px;bottom:-40px;width:560px;height:760px;border-radius:280px 280px 0 0;overflow:hidden;border:10px solid var(--pink);background:var(--pink)}
.arch img{width:100%;height:100%;object-fit:cover;filter:brightness(1.04) saturate(1.05)}
.ph{position:absolute;right:-190px;bottom:-260px;height:1300px}
.left{position:absolute;left:72px;bottom:72px;width:430px;display:flex;flex-direction:column;gap:22px}
.date{display:flex;align-items:center;gap:16px;background:#fff;border-radius:24px;padding:20px 22px;box-shadow:0 14px 34px rgba(20,21,28,.10)}
.date b{display:block;font-size:35px;font-weight:800;white-space:nowrap}
.date span{font-size:25px;color:var(--sub);font-weight:500}
.date .ic{width:58px;height:58px;flex:none;border-radius:16px;background:var(--lime);display:grid;place-items:center}
.who b{display:block;font-size:50px;font-weight:800;line-height:1.02;letter-spacing:-.02em}
.who span{display:block;margin-top:12px;font-size:28px;line-height:1.35;color:var(--sub)}
.who span strong{color:var(--blue);font-weight:700}
.t1{position:absolute;right:470px;top:600px;width:74px;height:74px;border-radius:22px;background:var(--lime);transform:rotate(14deg)}
""" + SPLIT_CSS, f"""
<div class="arch"><img src="{COVER_PHOTO}" style="object-position:{COVER_POS};transform:scale({COVER_ZOOM});transform-origin:{COVER_ORIGIN}"></div><div class="t1"></div>
<div class="pad">
{brand(1)}
<span class="pill tag" style="align-self:flex-start"><i></i>{"Вебинар 03 · онлайн с врачом" if LAYOUT == "split" else "Онлайн-встреча с врачом · Вебинар 03"}</span>
<h1>Любовь есть,<br><em>а&nbsp;желания нет</em></h1>
<div class="sub">Почему пропадает интерес к&nbsp;сeксу в&nbsp;долгих отношениях и&nbsp;как его вернуть</div>
</div>
<div class="left">
<div class="who"><b>Ангелина<br>Прыткова</b><span><strong>Врач-сeксолог</strong>, специалист по тазовому дну клиники «Наше время»</span></div>
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>12 ноября, 18:30</b><span>по Москве · онлайн</span></div></div>
</div>
""")

# 2 — миф + 1 из 3 -------------------------------------------------------
C2 = page("""
body{background:#14151C;color:#fff}
.myth{margin-top:70px;font-family:'Caveat',cursive;font-weight:600;font-size:96px;line-height:1;color:var(--pink)}
.mlabel{margin-top:18px;display:inline-block;font-size:28px;font-weight:700;color:var(--ink);background:var(--lime);border-radius:999px;padding:10px 22px;align-self:flex-start}
.big{margin-top:auto;font-family:'Unbounded',sans-serif;font-weight:800;font-size:250px;line-height:.9;letter-spacing:-.05em;color:var(--lime)}
.txt{margin-top:26px;font-size:42px;line-height:1.32;color:#D9DBE5;width:936px}
.txt b{color:#fff}
.src{margin-top:auto;font-size:19px;line-height:1.4;color:#7D8094}
""", f"""
<div class="pad">
{brand(2, "var(--peri)", "#fff")}
<div class="myth">«Если любишь —<br>должна хотеть»</div>
<span class="mlabel">Это миф</span>
<div class="big">1 из 3</div>
<div class="txt">женщин хотя бы 3 месяца в году не чувствует интереса к близости. <b>Это частая история, а не поломка.</b></div>
<div class="src">Natsal-3, Великобритания: опрос 15 000 человек 16–74 лет (Mitchell et al., Lancet, 2013).</div>
</div>
""")

# 3 — три факта ----------------------------------------------------------
C3 = page("""
body{background:#14151C;color:#fff}
h2{margin-top:56px;font-weight:800;font-size:62px;line-height:1.04;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--lime)}
.list{flex:1;display:flex;flex-direction:column;justify-content:center;gap:24px;margin:20px 0 30px}
.r{display:grid;grid-template-columns:290px 1fr;align-items:center;gap:26px;background:#1F2130;border:1px solid #2C2F42;border-radius:32px;padding:30px 34px}
.r .num{font-size:60px;color:var(--lime);white-space:nowrap}
.r .num.s{font-size:40px;white-space:normal;line-height:1.05}
.r p{font-size:32px;line-height:1.28;color:#D9DBE5}
.r p b{color:#fff}
.cta{background:var(--lime);color:var(--ink);border-radius:34px;padding:30px 36px;display:flex;align-items:center;gap:26px}
.cta b{display:block;font-size:40px;line-height:1.1;font-weight:800;letter-spacing:-.02em}
.cta span{display:block;margin-top:12px;font-size:29px;font-weight:600}
.cta .arr{flex:none;width:96px;height:96px;border-radius:50%;background:var(--ink);display:grid;place-items:center}
.src{margin-top:22px;font-size:19px;line-height:1.4;color:#7D8094}
""", f"""
<div class="pad">
{brand(3, "var(--peri)", "#fff")}
<h2>Что ещё <em>говорит наука</em></h2>
<div class="list">
 <div class="r"><div class="num s">2<br>сценария</div><p>Желание бывает <b>спонтанным и отвечающим</b> — когда оно появляется уже в процессе. Оба нормальные</p></div>
 <div class="r"><div class="num">быт</div><p>Чем больше быта лежит на женщине, <b>тем ниже её желание</b> к партнёру</p></div>
 <div class="r"><div class="num">55%</div><p>женщин хотели поговорить с партнёром об интимной жизни, <b>но не стали</b></p></div>
</div>
<div class="cta"><div><b>Что выключает желание и как помочь ему включиться — разберёт врач-сeксолог</b><span>12 ноября · листайте дальше</span></div><div class="arr"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#D4FF3A" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div></div>
<div class="src">Источники: Basson, 2000; Harris et al., Archives of Sexual Behavior, 2022; Herbenick et al., Archives of Sexual Behavior, 2019.</div>
</div>
""")

# 4 — программа -----------------------------------------------------------
C4 = page("""
body{background:linear-gradient(170deg,#EEF2FD 0%,#F7F6F3 60%)}
h2{margin-top:60px;font-weight:800;font-size:84px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--blue)}
.list{margin-top:36px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:84px 1fr;gap:20px;padding:26px 0;border-top:2px solid var(--line)}
.it:last-child{border-bottom:2px solid var(--line)}
.it .n{font-family:'Unbounded',sans-serif;font-weight:700;font-size:36px;color:var(--blue);padding-top:4px}
.it p{font-size:34px;line-height:1.28;color:#2A2C38}
.it p b{color:var(--ink);font-weight:700}
.qa{margin-top:auto;display:flex;align-items:center;gap:22px;background:var(--blue);color:#fff;border-radius:30px;padding:24px 32px}
.qa .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--lime);display:grid;place-items:center}
.qa p{font-size:31px;line-height:1.32;font-weight:600}
""", f"""
<div class="pad">
{brand(4)}
<h2>Что разберёт<br><em>врач на встрече</em></h2>
<div class="list">
 <div class="it"><div class="n">01</div><p><b>Как отличить снижение желания</b> от усталости, привычного сценария и напряжения в отношениях</p></div>
 <div class="it"><div class="n">02</div><p><b>Как устроены возбуждение и удовольствие</b> и почему одного проникновения часто недостаточно</p></div>
 <div class="it"><div class="n">03</div><p><b>Как влияют стресс, недосып, лекарства и гормоны</b> — и когда идти к врачу</p></div>
 <div class="it"><div class="n">04</div><p><b>Готовые фразы:</b> попросить о другом, сказать, что приятно, и отказать без оправданий</p></div>
 <div class="it"><div class="n">05</div><p><b>Как убрать давление</b> «обязательной» близости и найти небольшие изменения, которые сделают её приятнее</p></div>
</div>
<div class="qa"><div class="ic">{ICON['chat']}</div><p>15–20 минут — на ваши вопросы. Можно анонимно в чат</p></div>
</div>
""")

# 5 — с чем уйдёте --------------------------------------------------------
C5 = page("""
body{background:var(--blue);color:#fff}
h2{margin-top:60px;font-weight:800;font-size:92px;line-height:.98;letter-spacing:-.035em}
h2 em{font-style:normal;color:var(--lime)}
.lead{margin-top:24px;font-size:35px;line-height:1.34;color:#E3E9FF;width:920px}
.lead b{color:var(--lime);font-weight:700}
.grid{margin-top:36px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.c{background:#fff;color:var(--ink);border-radius:30px;padding:30px 30px 32px}
.c .ic{width:62px;height:62px;border-radius:18px;background:var(--lime);display:grid;place-items:center;margin-bottom:20px}
.c b{display:block;font-size:36px;line-height:1.12;font-weight:800;margin-bottom:10px;letter-spacing:-.01em}
.c p{font-size:29px;line-height:1.3;color:var(--sub)}
.keep{margin-top:auto;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:31px;font-weight:700;padding:20px 32px;border-radius:999px}
""", f"""
<div class="pad">
{brand(5, "#fff", "var(--lime)")}
<h2>С чем<br><em>уйдёте</em></h2>
<div class="lead">Без обязанности хотеть чаще и без советов «просто купите красивое бельё». <b>Только понимание себя.</b></div>
<div class="grid">
 <div class="c"><div class="ic">{ICON['steps']}</div><b>С чего начать</b><p>Одно небольшое изменение вместо попыток всё срочно «починить»</p></div>
 <div class="c"><div class="ic">{ICON['search']}</div><b>Понимание желания</b><p>Чего хочется вам, чего не хватает и что мешает близости</p></div>
 <div class="c"><div class="ic">{ICON['heart']}</div><b>Понимание тела</b><p>Как устроены возбуждение и удовольствие</p></div>
 <div class="c"><div class="ic">{ICON['chat']}</div><b>Фразы для разговора</b><p>Как просить о приятном и отказываться от того, чего не хочется</p></div>
</div>
<div class="keep">★ И бонус — на следующей карточке</div>
</div>
""")

# 6 — бонус ---------------------------------------------------------------
C6 = page("""
body{background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 60%,#EFE6F8 100%)}
.lbl{margin-top:56px;align-self:flex-start;background:var(--ink);color:var(--lime);font-size:30px;padding:14px 28px;font-weight:800;letter-spacing:.06em}
h2{margin-top:26px;font-weight:800;font-size:80px;line-height:1;letter-spacing:-.03em;width:900px}
h2 em{font-style:normal;color:var(--blue)}
.doc{position:absolute;left:150px;top:560px;width:620px;height:690px;background:#fff;border-radius:22px;box-shadow:0 30px 70px rgba(20,21,28,.18);transform:rotate(-4deg);padding:44px 46px}
.doc2{position:absolute;left:250px;top:600px;width:620px;height:660px;background:var(--pale);border-radius:22px;transform:rotate(5deg)}
.doc .h{font-family:'Unbounded',sans-serif;font-weight:800;font-size:34px;line-height:1.1;color:var(--blue)}
.doc .s{margin-top:8px;font-size:22px;color:var(--sub)}
.q{margin-top:26px;display:flex;gap:16px;align-items:flex-start;font-size:29px;font-weight:600;line-height:1.25}
.q i{flex:none;width:30px;height:30px;border:3px solid var(--blue);border-radius:9px;margin-top:3px}
.ln{margin:10px 0 0 46px;height:3px;background:#E7E9F2;border-radius:2px}
.bl{display:block;height:20px;border-radius:10px;background:#E3E7F4;margin-top:6px}
.stamp{position:absolute;right:90px;top:640px;width:230px;height:230px;border-radius:50%;background:var(--lime);display:grid;place-items:center;text-align:center;font-weight:800;font-size:34px;line-height:1.1;transform:rotate(12deg);box-shadow:0 14px 30px rgba(20,21,28,.15)}
""", f"""
<div class="doc2"></div>
<div class="doc">
 <div class="h">Моя карта<br>удовольствия</div><div class="s">Чек-лист Miranna × Ангелина Прыткова</div>
 <div class="q"><i></i><span class="bl" style="width:420px"></span></div><div class="ln"></div>
 <div class="q"><i></i><span class="bl" style="width:330px"></span></div><div class="ln"></div>
 <div class="q"><i></i><span class="bl" style="width:380px"></span></div><div class="ln"></div>
 <div class="q"><i></i><span class="bl" style="width:300px"></span></div><div class="ln"></div>
 <div class="q"><i></i><span class="bl" style="width:360px"></span></div><div class="ln"></div>
</div>
<div class="stamp">остаётся<br>у вас</div>
<div class="pad">
{brand(6)}
<span class="pill lbl">🎁 БОНУС</span>
<h2>Чек-лист <em>«Моя карта удовольствия»</em></h2>
</div>
""")

# 7 — спикер -------------------------------------------------------------
C7 = page("""
body{background:#fff}
.hero{position:absolute;left:0;top:0;width:1080px;height:560px;background:url(photo-pouf.webp) center 38%/cover;filter:brightness(1.04) saturate(1.05)}
.brandw{position:absolute;left:72px;right:72px;top:64px}
.panel{position:absolute;left:0;right:0;top:520px;bottom:0;background:#fff;border-radius:44px 44px 0 0;padding:44px 72px 52px;display:flex;flex-direction:column}
.lbl{position:absolute;left:72px;top:-28px;background:var(--lime);color:var(--ink);font-size:28px;font-weight:700;padding:13px 26px;border-radius:999px}
.name{font-weight:800;font-size:62px;line-height:1;letter-spacing:-.03em}
.role{margin-top:10px;font-size:31px;color:var(--blue);font-weight:600}
.h3{margin-top:24px;font-size:22px;letter-spacing:.14em;font-weight:800;color:var(--sub);text-transform:uppercase}
.chips{margin-top:12px;display:flex;flex-wrap:wrap;gap:10px}
.chips span{background:#FBE3F8;border-radius:999px;padding:10px 20px;font-size:26px;font-weight:600}
.bio{margin-top:12px;list-style:none;display:flex;flex-direction:column;gap:10px}
.bio li{position:relative;padding-left:28px;font-size:26px;line-height:1.27;color:#2A2C38}
.bio li:before{content:'';position:absolute;left:0;top:12px;width:12px;height:12px;border-radius:50%;background:var(--blue)}
.bio li b{font-weight:700;color:var(--ink)}
""", f"""
<div class="hero"></div>
<div class="brandw"><div class="brand" style="color:var(--ink)"><div class="l"><img src="logo.png"><span>MIRANNA</span></div><span style="opacity:.7">7/8</span></div></div>
<div class="panel"><span class="lbl">Ведёт встречу</span>
<div class="name">Ангелина Прыткова</div><div class="role">Врач-сeксолог, специалист по тазовому дну · 6 лет практики</div>
<div class="h3">С чем к ней приходят</div>
<div class="chips"><span>пропало желание</span><span>сложно с возбуждением и удовольствием</span><span>боль при близости</span><span>близость стала обязанностью</span></div>
<div class="h3">Почему ей можно доверять</div>
<ul class="bio">
 <li><b>Медицинское образование:</b> РостГМУ, «Лечебное дело»</li>
 <li><b>Подготовка</b> по КПТ интимных трудностей в паре и терапии трудностей с удовольствием</li>
 <li><b>Член Ассоциации</b> специалистов по хронической тазовой боли · клиника «Наше время», Москва</li>
 <li><b>Автор канала</b> «Сeксолог против сeкса» и книги для «Эксмо» (2027)</li>
</ul>
</div>
""")

# 8 — как попасть ---------------------------------------------------------
C8 = page("""
body{background:var(--blue);color:#fff}
.lbl{margin-top:60px;align-self:flex-start;background:#fff;color:var(--blue);font-size:28px;padding:13px 26px}
h2{margin-top:30px;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.03em}
.url{margin-top:26px;align-self:flex-start;background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:76px;letter-spacing:-.02em;padding:22px 42px 28px;border-radius:999px;transform:rotate(-2deg)}
.info{margin-top:56px;display:flex;flex-direction:column;gap:18px;width:900px}
.i{display:flex;align-items:center;gap:22px;background:#fff;color:var(--ink);border-radius:26px;padding:18px 26px}
.i .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--pale);display:grid;place-items:center}
.i b{font-size:36px;font-weight:800}
.i span{display:block;font-size:27px;color:var(--sub);margin-top:2px}
.bottom{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}
.wait{font-weight:800;font-size:76px;letter-spacing:-.02em}
.wait em{font-style:normal;color:var(--lime)}
.lim{font-size:27px;color:#DCE4FF;text-align:right;line-height:1.35}
.deco{position:absolute;right:-90px;top:600px;width:420px;height:420px;border-radius:120px;background:rgba(255,255,255,.08);transform:rotate(18deg)}
""", f"""
<div class="deco"></div>
<div class="pad">
{brand(8, "#fff", "var(--lime)")}
<span class="pill lbl">Как попасть</span>
<h2>Регистрация<br>на сайте</h2>
<div class="url">club.miranna.io</div>
<div class="info">
 <div class="i"><div class="ic">{ICON['cal']}</div><div><b>12 ноября, 18:30 по Москве</b><span>Вебинар 03 Биохакинг-клуба Miranna</span></div></div>
 <div class="i"><div class="ic">{ICON['cam']}</div><div><b>Онлайн в Zoom</b><span>40 минут разбора + вопросы, можно анонимно · запись остаётся у вас</span></div></div>
</div>
<div class="bottom"><div class="wait">Ждём <em>вас!</em></div><div class="lim">Ссылка —<br>в шапке профиля</div></div>
</div>
""")

for i, html in enumerate([C1, C2, C3, C4, C5, C6, C7, C8], 1):
    (HERE / f"card-{i}.html").write_text(html)
print("ok")
