"""Miranna Biohacking Club — webinar 04 announce carousel (7 cards, 1080x1350). Render with render.sh."""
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
    return f"""<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA <b style="color:{sep};font-weight:500">·</b> БИОХАКИНГ-КЛУБ</span></div><span style="opacity:.7">{n}/7</span></div>"""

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

CSS={1: '\nbody{background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)}\n.tag{margin-top:46px;background:var(--blue);color:#fff;font-size:27px;padding:14px 26px}\n.tag i{width:12px;height:12px;border-radius:50%;background:var(--lime);display:block}\nh1{margin-top:26px;font-weight:800;font-size:98px;line-height:.98;letter-spacing:-.035em;color:var(--ink);width:820px}\nh1 em{font-style:normal;color:var(--blue)}\n.sub{margin-top:22px;width:600px;font-size:37px;line-height:1.28;font-weight:500;color:#2A2C38}\n.arch{position:absolute;right:-40px;bottom:-40px;width:560px;height:760px;border-radius:280px 280px 0 0;overflow:hidden;border:10px solid var(--pink);background:var(--pink)}\n.arch img{width:100%;height:100%;object-fit:cover;filter:brightness(1.04) saturate(1.05)}\n.ph{position:absolute;right:-190px;bottom:-260px;height:1300px}\n.left{position:absolute;left:72px;bottom:72px;width:430px;display:flex;flex-direction:column;gap:22px}\n.date{display:flex;align-items:center;gap:16px;background:#fff;border-radius:24px;padding:20px 22px;box-shadow:0 14px 34px rgba(20,21,28,.10)}\n.date b{display:block;font-size:35px;font-weight:800;white-space:nowrap}\n.date span{font-size:25px;color:var(--sub);font-weight:500}\n.date .ic{width:58px;height:58px;flex:none;border-radius:16px;background:var(--lime);display:grid;place-items:center}\n.who b{display:block;font-size:50px;font-weight:800;line-height:1.02;letter-spacing:-.02em}\n.who span{display:block;margin-top:12px;font-size:28px;line-height:1.35;color:var(--sub)}\n.who span strong{color:var(--blue);font-weight:700}\n.t1{position:absolute;right:470px;top:600px;width:74px;height:74px;border-radius:22px;background:var(--lime);transform:rotate(14deg)}\n', 2: "\nbody{background:#14151C;color:#fff}\n.myth{margin-top:70px;font-family:'Caveat',cursive;font-weight:600;font-size:96px;line-height:1;color:var(--pink)}\n.mlabel{margin-top:18px;display:inline-block;font-size:28px;font-weight:700;color:var(--ink);background:var(--lime);border-radius:999px;padding:10px 22px;align-self:flex-start}\n.big{margin-top:auto;font-family:'Unbounded',sans-serif;font-weight:800;font-size:250px;line-height:.9;letter-spacing:-.05em;color:var(--lime)}\n.txt{margin-top:26px;font-size:42px;line-height:1.32;color:#D9DBE5;width:936px}\n.txt b{color:#fff}\n.src{margin-top:auto;font-size:19px;line-height:1.4;color:#7D8094}\n", 3: '\nbody{background:#14151C;color:#fff}\nh2{margin-top:56px;font-weight:800;font-size:62px;line-height:1.04;letter-spacing:-.03em}\nh2 em{font-style:normal;color:var(--lime)}\n.list{flex:1;display:flex;flex-direction:column;justify-content:center;gap:24px;margin:20px 0 30px}\n.r{display:grid;grid-template-columns:290px 1fr;align-items:center;gap:26px;background:#1F2130;border:1px solid #2C2F42;border-radius:32px;padding:30px 34px}\n.r .num{font-size:60px;color:var(--lime);white-space:nowrap}\n.r .num.s{font-size:40px;white-space:normal;line-height:1.05}\n.r p{font-size:32px;line-height:1.28;color:#D9DBE5}\n.r p b{color:#fff}\n.cta{background:var(--lime);color:var(--ink);border-radius:34px;padding:30px 36px;display:flex;align-items:center;gap:26px}\n.cta b{display:block;font-size:40px;line-height:1.1;font-weight:800;letter-spacing:-.02em}\n.cta span{display:block;margin-top:12px;font-size:29px;font-weight:600}\n.cta .arr{flex:none;width:96px;height:96px;border-radius:50%;background:var(--ink);display:grid;place-items:center}\n.src{margin-top:22px;font-size:19px;line-height:1.4;color:#7D8094}\n', 4: "\nbody{background:linear-gradient(170deg,#EEF2FD 0%,#F7F6F3 60%)}\nh2{margin-top:60px;font-weight:800;font-size:84px;line-height:1;letter-spacing:-.03em}\nh2 em{font-style:normal;color:var(--blue)}\n.list{margin-top:36px;display:flex;flex-direction:column}\n.it{display:grid;grid-template-columns:84px 1fr;gap:20px;padding:26px 0;border-top:2px solid var(--line)}\n.it:last-child{border-bottom:2px solid var(--line)}\n.it .n{font-family:'Unbounded',sans-serif;font-weight:700;font-size:36px;color:var(--blue);padding-top:4px}\n.it p{font-size:34px;line-height:1.28;color:#2A2C38}\n.it p b{color:var(--ink);font-weight:700}\n.qa{margin-top:auto;display:flex;align-items:center;gap:22px;background:var(--blue);color:#fff;border-radius:30px;padding:24px 32px}\n.qa .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--lime);display:grid;place-items:center}\n.qa p{font-size:31px;line-height:1.32;font-weight:600}\n", 5: '\nbody{background:var(--blue);color:#fff}\nh2{margin-top:60px;font-weight:800;font-size:92px;line-height:.98;letter-spacing:-.035em}\nh2 em{font-style:normal;color:var(--lime)}\n.lead{margin-top:24px;font-size:35px;line-height:1.34;color:#E3E9FF;width:920px}\n.lead b{color:var(--lime);font-weight:700}\n.grid{margin-top:36px;display:grid;grid-template-columns:1fr 1fr;gap:20px}\n.c{background:#fff;color:var(--ink);border-radius:30px;padding:30px 30px 32px}\n.c .ic{width:62px;height:62px;border-radius:18px;background:var(--lime);display:grid;place-items:center;margin-bottom:20px}\n.c b{display:block;font-size:36px;line-height:1.12;font-weight:800;margin-bottom:10px;letter-spacing:-.01em}\n.c p{font-size:29px;line-height:1.3;color:var(--sub)}\n.keep{margin-top:auto;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:31px;font-weight:700;padding:20px 32px;border-radius:999px}\n', 6: "\nbody{background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 60%,#EFE6F8 100%)}\n.lbl{margin-top:56px;align-self:flex-start;background:var(--ink);color:var(--lime);font-size:30px;padding:14px 28px;font-weight:800;letter-spacing:.06em}\nh2{margin-top:26px;font-weight:800;font-size:80px;line-height:1;letter-spacing:-.03em;width:900px}\nh2 em{font-style:normal;color:var(--blue)}\n.doc{position:absolute;left:150px;top:560px;width:620px;height:690px;background:#fff;border-radius:22px;box-shadow:0 30px 70px rgba(20,21,28,.18);transform:rotate(-4deg);padding:44px 46px}\n.doc2{position:absolute;left:250px;top:600px;width:620px;height:660px;background:var(--pale);border-radius:22px;transform:rotate(5deg)}\n.doc .h{font-family:'Unbounded',sans-serif;font-weight:800;font-size:34px;line-height:1.1;color:var(--blue)}\n.doc .s{margin-top:8px;font-size:22px;color:var(--sub)}\n.q{margin-top:26px;display:flex;gap:16px;align-items:flex-start;font-size:29px;font-weight:600;line-height:1.25}\n.q i{flex:none;width:30px;height:30px;border:3px solid var(--blue);border-radius:9px;margin-top:3px}\n.ln{margin:10px 0 0 46px;height:3px;background:#E7E9F2;border-radius:2px}\n.bl{display:block;height:20px;border-radius:10px;background:#E3E7F4;margin-top:6px}\n.stamp{position:absolute;right:90px;top:640px;width:230px;height:230px;border-radius:50%;background:var(--lime);display:grid;place-items:center;text-align:center;font-weight:800;font-size:34px;line-height:1.1;transform:rotate(12deg);box-shadow:0 14px 30px rgba(20,21,28,.15)}\n", 7: "\nbody{background:#fff}\n.hero{position:absolute;left:0;top:0;width:1080px;height:560px;background:url(photo-pouf.webp) center 38%/cover;filter:brightness(1.04) saturate(1.05)}\n.brandw{position:absolute;left:72px;right:72px;top:64px}\n.panel{position:absolute;left:0;right:0;top:520px;bottom:0;background:#fff;border-radius:44px 44px 0 0;padding:44px 72px 52px;display:flex;flex-direction:column}\n.lbl{position:absolute;left:72px;top:-28px;background:var(--lime);color:var(--ink);font-size:28px;font-weight:700;padding:13px 26px;border-radius:999px}\n.name{font-weight:800;font-size:62px;line-height:1;letter-spacing:-.03em}\n.role{margin-top:10px;font-size:31px;color:var(--blue);font-weight:600}\n.h3{margin-top:24px;font-size:22px;letter-spacing:.14em;font-weight:800;color:var(--sub);text-transform:uppercase}\n.chips{margin-top:12px;display:flex;flex-wrap:wrap;gap:10px}\n.chips span{background:#FBE3F8;border-radius:999px;padding:10px 20px;font-size:26px;font-weight:600}\n.bio{margin-top:12px;list-style:none;display:flex;flex-direction:column;gap:10px}\n.bio li{position:relative;padding-left:28px;font-size:26px;line-height:1.27;color:#2A2C38}\n.bio li:before{content:'';position:absolute;left:0;top:12px;width:12px;height:12px;border-radius:50%;background:var(--blue)}\n.bio li b{font-weight:700;color:var(--ink)}\n", 8: "\nbody{background:var(--blue);color:#fff}\n.lbl{margin-top:60px;align-self:flex-start;background:#fff;color:var(--blue);font-size:28px;padding:13px 26px}\nh2{margin-top:30px;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.03em}\n.url{margin-top:26px;align-self:flex-start;background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:76px;letter-spacing:-.02em;padding:22px 42px 28px;border-radius:999px;transform:rotate(-2deg)}\n.info{margin-top:56px;display:flex;flex-direction:column;gap:18px;width:900px}\n.i{display:flex;align-items:center;gap:22px;background:#fff;color:var(--ink);border-radius:26px;padding:18px 26px}\n.i .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--pale);display:grid;place-items:center}\n.i b{font-size:36px;font-weight:800}\n.i span{display:block;font-size:27px;color:var(--sub);margin-top:2px}\n.bottom{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}\n.wait{font-weight:800;font-size:76px;letter-spacing:-.02em}\n.wait em{font-style:normal;color:var(--lime)}\n.lim{font-size:27px;color:#DCE4FF;text-align:right;line-height:1.35}\n.deco{position:absolute;right:-90px;top:600px;width:420px;height:420px;border-radius:120px;background:rgba(255,255,255,.08);transform:rotate(18deg)}\n"}

# ---- вебинар 04: «Рак: что правда опасно» · Полина Шило · 26 ноября 18:30 ----
# Факт на обложке: ВОЗ, фактшит «Рак» (03.07.2026): «около 38% случаев рака можно предотвратить,
# избегая факторов риска и применяя научно обоснованные меры профилактики» — https://www.who.int/news-room/fact-sheets/detail/cancer
# Карточка 2: реальные заголовки СМИ (heads/*.png, скриншоты страниц; источники — heads/SOURCES.md).
ICON["sun"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/></svg>'
ICON["tree"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="2.5"/><circle cx="5.5" cy="18" r="2.5"/><circle cx="18.5" cy="18" r="2.5"/><path d="M12 7.5v4M5.5 15.5v-2h13v2"/></svg>'

C1 = page(CSS[1] + ".who38{margin-top:34px;width:560px;display:flex;gap:20px;align-items:center;background:#fff;border-radius:26px;padding:18px 24px;box-shadow:0 14px 34px rgba(20,21,28,.10)}.who38 b{font-family:Unbounded;font-weight:800;font-size:58px;color:var(--blue);letter-spacing:-.03em}.who38 span{font-size:25px;line-height:1.3;font-weight:600}.t1{display:none}", f"""
<div class="arch"><img src="polina-4.jpg" style="object-position:50% 20%;transform:translateY(-120px) scale(1.4);transform-origin:50% 22%"></div><div class="t1"></div>
<div class="pad">
{brand(1)}
<span class="pill tag" style="align-self:flex-start"><i></i>Онлайн-встреча с врачом · Вебинар 04</span>
<h1>Рак: что<br><em>правда опасно</em></h1>
<div class="sub">Сковородки, гель-лак, родинки, ВПЧ и&nbsp;наследственность — что требует внимания, а&nbsp;что нет</div>
<div class="who38"><b>38%</b><span>случаев рака можно предотвратить — по&nbsp;оценке ВОЗ. Как именно — листайте&nbsp;→</span></div>
</div>
<div class="left">
<div class="who"><b>Полина<br>Шило</b><span><strong>Врач-онколог</strong>, автор «Не&nbsp;страшной книги о&nbsp;раке»</span></div>
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>26 ноября, 18:30</b><span>по Москве · онлайн</span></div></div>
</div>
""")

HEADS = [("fox.png", 30, 170, 620, -4), ("nails.png", 440, 230, 600, 3), ("iz.png", 70, 380, 540, 2),
         ("cbs.png", 590, 420, 440, -3), ("upf.png", 40, 920, 600, -2), ("asp.png", 500, 990, 540, 4),
         ("black.png", 80, 1140, 520, 3), ("hday.png", 560, 1170, 470, -2)]
C2 = page(CSS[2] + """body{background:#ECEDF2 !important}
.hd{position:absolute;box-shadow:0 18px 40px rgba(20,21,28,.22);border-radius:10px;overflow:hidden;background:#fff}
.hd img{display:block;width:100%}
.bot{position:absolute;left:56px;right:56px;top:560px;background:#14151C;color:#fff;padding:46px 54px 50px;border-radius:36px;transform:rotate(-1.5deg);box-shadow:0 30px 70px rgba(20,21,28,.45);z-index:5}
.bot b{display:block;font-size:68px;line-height:1.06;font-weight:800;letter-spacing:-.03em}
.bot b em{font-style:normal;color:var(--lime)}
.bot span{display:block;margin-top:22px;font-size:36px;line-height:1.3;color:#D9DBE5;font-weight:600}
""", f"""
{''.join(f'<div class="hd" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><img src="heads/{f}"></div>' for f, x, y, w, r in HEADS)}
<div class="pad" style="bottom:auto">{brand(2)}</div>
<div class="bot"><b>Каждый день — новость о&nbsp;том, что рак вызывает <em>что-то новое</em></b><span>А всё это по-прежнему свободно продаётся в магазинах</span></div>
""")

C3 = page(CSS[2] + """.q{margin-top:auto;font-weight:800;font-size:84px;line-height:1.04;letter-spacing:-.03em}
.q em{font-style:normal;color:var(--lime)}
.chips{margin-top:46px;display:flex;flex-wrap:wrap;gap:14px}
.chips span{border:2px solid #3A3D52;border-radius:999px;padding:14px 26px;font-size:30px;font-weight:600;color:#D9DBE5}
.nx{margin-top:auto;font-family:'Caveat',cursive;font-weight:600;font-size:64px;color:var(--pink)}
""", f"""
<div class="pad">
{brand(3, "var(--peri)", "#fff")}
<div class="q">Выбросить <em>антипригарные сковородки?</em><br><br>Перестать делать маникюр <em style="white-space:nowrap">с&nbsp;гель-лаком?</em></div>
<div class="chips"><span>мембранная куртка</span><span>солярий</span><span>SPF зимой</span><span>сахар</span><span>родинки</span><span>«у мамы был рак»</span></div>
<div class="nx">и что из этого правда опасно? →</div>
</div>
""")

PROG = [("Если ничего не болит —", "с чего вообще начинается профилактика"),
        ("Сковородки и мембрана:", "что значит новость о PFAS и нужно ли срочно менять посуду и куртку"),
        ("Солнце, солярий и лампа для гель-лака", "— что реально влияет на риск. SPF без фанатизма"),
        ("Родинки:", "какие изменения — повод к врачу и нужно ли удалять крупные"),
        ("Сахар, «антираковые» диеты, витамины и детоксы:", "профилактика или маркетинг"),
        ("Прививка от ВПЧ после 25 и наследственность:", "что важно знать и какие сведения о родственниках собрать"),
        ("Как проверяться, чтобы не проверять всё:", "какие скрининги обсуждают в 25, 35 и 45 лет")]
C4 = page(CSS[4] + "h2{font-size:76px !important;margin-top:50px !important}.list{margin-top:26px !important}.it{padding:17px 0 !important;grid-template-columns:76px 1fr !important}.it p{font-size:30px !important}.it .n{font-size:32px !important}", f"""
<div class="pad">
{brand(4)}
<h2>Всё это разберём<br><em>с онкологом</em></h2>
<div class="list">{''.join(f'<div class="it"><div class="n">{i:02d}</div><p><b>{a}</b> {b}</p></div>' for i, (a, b) in enumerate(PROG, 1))}</div>
<div class="qa"><div class="ic">{ICON['chat']}</div><p>15 минут — на ваши вопросы онкологу. Можно анонимно</p></div>
</div>
""")

C5 = page(CSS[5] + ".grid{margin-top:28px !important}.c{padding:24px 28px 26px !important}.c .ic{margin-bottom:14px !important}.c p{font-size:27px !important}", f"""
<div class="pad">
{brand(5)}
<h2>С чем<br><em>уйдёте</em></h2>
<div class="lead">Без списка анализов «на всякий случай», без рекламы чекапов и без запугивания. <b>Только понятный план.</b></div>
<div class="grid">
 <div class="c"><div class="ic">{ICON['map']}</div><b>Схема маршрута</b><p>Нет жалоб — одно, изменилась родинка — другое, необычный результат — третье</p></div>
 <div class="c"><div class="ic">{ICON['tree']}</div><b>Семейная карта</b><p>Кто из родственников болел, чем и в каком возрасте — и с каким вопросом идти к врачу</p></div>
 <div class="c"><div class="ic">{ICON['sun']}</div><b>Правила для кожи</b><p>Когда SPF правда нужен и какие изменения родинок нельзя откладывать</p></div>
 <div class="c"><div class="ic">{ICON['check']}</div><b>Список для врача</b><p>Что уточнить про прививки и последнее обследование</p></div>
</div>
<div class="keep">★ И что в быту можно спокойно оставить</div>
</div>
""")

C6 = page(CSS[7].replace("photo-pouf.webp", "polina-1.jpg").replace("center 38%/cover", "center 12%/cover") + ".bio li{font-size:31px !important;line-height:1.3 !important;padding-left:32px !important}.bio li:before{top:14px !important}.q{margin-top:auto;border-left:6px solid var(--lime);padding:6px 0 6px 26px;font-size:30px;line-height:1.35;font-style:italic;color:#2A2C38}", f"""
<div class="hero"></div>
<div class="brandw"><div class="brand" style="color:var(--ink)"><div class="l"><img src="logo.png"><span>MIRANNA</span></div><span style="opacity:.7">6/7</span></div></div>
<div class="panel"><span class="lbl">Ведёт встречу</span>
<div class="name">Полина Шило</div><div class="role">Врач-онколог, Санкт-Петербург · исполнительный директор Высшей школы онкологии</div>
<ul class="bio" style="margin-top:34px;gap:24px">
 <li><b>Автор «Не страшной книги о раке»</b> — о том, как разбираться в медицинской информации и не терять голову от новостей</li>
 <li><b>Гарвардская медицинская школа</b> (программа GCSRT), магистратура ИТМО Public Health Sciences, экзамен ESMO</li>
 <li><b>Учит врачей читать исследования:</b> Высшая школа онкологии выпустила более 140 врачей</li>
 <li><b>Forbes «30 до 30»</b>, Merit Award ASCO, премия Bold by Veuve Clicquot</li>
</ul>
<div class="q">«Моя задача — помочь разобраться в сложной информации простым языком: без запугивания и без потери смысла»</div>
</div>
""")

C7 = page(CSS[8], f"""
<div class="deco"></div>
<div class="pad">
{brand(7)}
<span class="pill lbl">Как попасть</span>
<h2>Регистрация<br>на сайте</h2>
<div class="url">club.miranna.io</div>
<div class="info">
 <div class="i"><div class="ic">{ICON['cal']}</div><div><b>26 ноября, 18:30 по Москве</b><span>Вебинар 04 Биохакинг-клуба Miranna</span></div></div>
 <div class="i"><div class="ic">{ICON['cam']}</div><div><b>Онлайн в Zoom</b><span>45 минут разбора + 15 минут вопросов, можно анонимно · запись остаётся у вас</span></div></div>
</div>
<div class="bottom"><div class="wait">Ждём <em>вас!</em></div><div class="lim">Ссылка —<br>в шапке профиля</div></div>
</div>
""")


# ---- стиль v2 «серия»: светлый фон как у обложки, заголовки Unbounded, тёмная полоса снизу (№04 · спикер · дата) ----
LIGHT = "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)"
V2 = f"""<style>
h2,.name,.wait{{font-family:'Unbounded',sans-serif !important;letter-spacing:-.045em !important}}
.strip{{position:absolute;left:0;right:0;bottom:0;height:110px;background:#14151C;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px;z-index:20}}
.strip .l{{display:flex;align-items:center;gap:16px;font-size:28px;font-weight:700}}
.strip .l i{{font:800 24px 'Unbounded';font-style:normal;background:#D4FF3A;color:#14151C;border-radius:999px;padding:6px 12px}}
.strip .l span{{font-weight:500;color:#C9CCD9}}
.strip .r{{font-family:'Unbounded';font-weight:700;font-size:28px;color:#D4FF3A;white-space:nowrap}}
</style>"""
STRIP = '<div class="strip"><div class="l"><i>04</i>Полина Шило <span>· онколог</span></div><div class="r">26 ноября · 18:30</div></div>'
EXTRA = {
 2: f"<style>body{{background:{LIGHT} !important}}</style>",
 3: "<style>.q{font-family:'Unbounded';font-size:70px !important;letter-spacing:-.045em}</style>",
 4: f"<style>body{{background:{LIGHT} !important}}h2{{font-size:64px !important}}.it p{{font-size:31px !important}}.it{{padding:19px 0 !important}}</style>",
 5: f"""<style>body{{background:{LIGHT} !important;color:var(--ink) !important}}h2{{font-size:68px !important;margin-top:44px !important}}h2 em{{color:var(--blue) !important}}.lead{{font-size:33px !important;margin-top:22px !important}}.grid{{margin-top:40px !important;gap:22px !important}}.c{{padding:34px 32px 38px !important}}.c .ic{{margin-bottom:20px !important}}.c p{{font-size:29px !important}}.c b{{font-size:36px !important}}
   .lead{{color:#2A2C38 !important}}.lead b{{color:var(--blue) !important}}.c{{box-shadow:0 14px 34px rgba(20,21,28,.08)}}.c .ic{{background:var(--lime)}}.keep{{background:var(--ink) !important;color:var(--lime) !important}}</style>""",
 6: f"<style>body{{background:{LIGHT} !important}}.panel{{bottom:24px !important;border-radius:44px !important;left:24px !important;right:24px !important;padding-bottom:40px !important}}.name{{font-size:50px !important}}.hero{{height:540px !important;background-position:center 10% !important}}.panel{{top:500px !important;padding-top:44px !important}}.bio{{gap:22px !important;margin-top:30px !important}}.bio li{{font-size:31px !important}}.q{{font-size:27px !important}}</style>",
 7: f"""<style>body{{background:{LIGHT} !important;color:var(--ink) !important}}h2{{font-size:78px !important}}.lbl{{background:var(--ink) !important;color:var(--lime) !important}}
   .wait{{font-size:64px !important}}.info{{margin-top:80px !important;gap:22px !important}}.i{{padding:24px 28px !important}}.url{{margin-top:34px !important}}.wait em{{color:var(--blue) !important}}.lim{{color:var(--sub) !important}}.deco{{background:rgba(61,106,232,.07) !important}}.i{{box-shadow:0 14px 34px rgba(20,21,28,.08)}}</style>""",
}
CARDS = [C1, C2, C3, C4, C5, C6, C7]
for i in range(2, 8):
    CARDS[i - 1] = CARDS[i - 1].replace("</head>", V2 + EXTRA.get(i, "") + "</head>")
C1, C2, C3, C4, C5, C6, C7 = CARDS
for i, html in enumerate([C1, C2, C3, C4, C5, C6, C7], 1):
    (HERE / f"card-{i}.html").write_text(html)
print("ok")
