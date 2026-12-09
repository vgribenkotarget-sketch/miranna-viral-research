"""Карусель вебинара 04 для Telegram-«Статьи» (блок «Карусель»): 9 квадратных карточек 1080x1080, крупный текст (от 40px),
одна мысль на карточку. Без маскировки, «Ссылка — в посте». python3 tg_square.py -> tg-square/sq-NN.html -> PNG"""
import pathlib
D = pathlib.Path(__file__).parent
OUT = D / "tg-square"
FONTS = (D / "fonts.css").read_text().replace("url(fonts/", "url(../fonts/")
LIGHT = "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)"
INK, BLUE, LIME, PINK = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6"
TOTAL = 9
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1080px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{LIGHT};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.d{{background:{INK};color:#fff}} body.b{{background:{BLUE};color:#fff}}
.brand{{position:absolute;left:64px;right:64px;top:52px;display:flex;justify-content:space-between;align-items:center;font:500 22px 'JetBrains Mono',monospace;letter-spacing:.18em;color:{BLUE}}}
.d .brand,.b .brand{{color:{LIME}}}
.brand .l{{display:flex;align-items:center;gap:14px}} .brand img{{width:48px;height:48px;border-radius:12px}}
.wrap{{position:absolute;left:64px;right:64px;top:150px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.045em;line-height:1.02}}
.h em{{font-style:normal;color:{BLUE}}} .d .h em,.b .h em{{color:{LIME}}}
.t{{font-size:42px;line-height:1.3;font-weight:500}}
.li{{display:flex;gap:26px;align-items:flex-start;font-size:50px;line-height:1.22;font-weight:600}}
.n{{flex:none;font:800 40px 'Unbounded';color:{BLUE};width:76px;padding-top:2px}}
.ck{{flex:none;width:64px;height:64px;border-radius:20px;background:{LIME};display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;color:{INK};margin-top:-2px}}
.card{{background:#fff;border-radius:36px;padding:36px 40px;box-shadow:0 18px 44px rgba(20,21,28,.08);color:{INK}}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.ph{{position:absolute;filter:brightness(1.13) saturate(1.05);-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 30%),linear-gradient(0deg,#000 80%,transparent 100%);-webkit-mask-composite:source-in}}
.s{{display:inline-flex;align-items:center;gap:10px;border-radius:999px;padding:10px 20px 10px 12px;font-size:26px;font-weight:600;background:rgba(255,255,255,.75);color:#6B6E7E;margin-right:8px}}
.s i{{font:800 22px 'Unbounded';font-style:normal;background:#fff;border-radius:999px;padding:5px 10px;color:#9BA0B5}}
.s.on{{background:{INK};color:#fff}} .s.on i{{background:{LIME};color:{INK}}} .s .c{{color:{BLUE};font-weight:800}}
.hd{{position:absolute;box-shadow:0 14px 30px rgba(20,21,28,.2);border-radius:8px;overflow:hidden;background:#fff}} .hd img{{display:block;width:100%}}
"""


def page(n, body, cls=""):
    brand = (f"<div class='brand'><div class='l'><img src='../logo.png'><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>"
             f"<span style='opacity:.7'>{n}/{TOTAL}</span></div>")
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'>{brand}{body}</body></html>")


S = {}
S[1] = page(1, f"""<img class="ph" src="../polina-4.jpg" style="right:-40px;bottom:40px;height:960px">
<div class="wrap" style="top:140px">
 <div><span class="s"><i>02</i>гинеколог <span class="c">✓</span></span><span class="s"><i>03</i>сексолог <span class="c">✓</span></span></div>
 <div style="margin-top:12px"><span class="s on"><i>04</i>онколог</span></div>
 <div class="h" style="font-size:100px;margin-top:56px">Рак:<br>что<br>правда<br><em>опасно</em></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:210px;background:{INK};color:#fff;display:flex;align-items:flex-start;justify-content:space-between;padding:34px 64px 0">
 <div><div style="font-size:46px;font-weight:800;letter-spacing:-.02em">Полина Шило</div><div style="font-size:30px;color:#C9CCD9;margin-top:4px">врач-онколог</div></div>
 <div style="text-align:right"><div class="h" style="font-size:46px;color:{LIME};font-weight:700">26 ноября</div><div style="font-size:30px;color:#C9CCD9;margin-top:6px">18:30 МСК · онлайн</div></div>
</div>""")

HEADS = [("fox.png", 20, 130, 560, -4), ("nails.png", 500, 160, 540, 3), ("iz.png", 30, 760, 500, 2),
         ("cbs.png", 560, 770, 470, -3), ("upf.png", 40, 900, 560, -2), ("hday.png", 560, 930, 470, 3)]
heads = "".join(f'<div class="hd" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><img src="../heads/{f}"></div>' for f, x, y, w, r in HEADS)
S[2] = page(2, f"""{heads}
<div style="position:absolute;left:44px;right:44px;top:330px;background:{INK};color:#fff;padding:48px 52px;border-radius:40px;transform:rotate(-1.5deg);box-shadow:0 30px 70px rgba(20,21,28,.45);z-index:5">
 <div class="h" style="font-size:66px;line-height:1.08">Каждый день — новость о&nbsp;том, что рак вызывает <em style="color:{LIME}">что-то новое</em></div>
 <div class="t" style="margin-top:24px;color:#D9DBE5;font-size:38px">А всё это свободно продаётся в магазинах</div>
</div>""")

S[3] = page(3, f"""<div class="wrap" style="top:200px">
 <div class="h" style="font-size:80px;line-height:1.08">Выбросить <em>антипригарные сковородки?</em></div>
 <div class="h" style="font-size:80px;line-height:1.08;margin-top:60px">Перестать делать маникюр <em style="white-space:nowrap">с&nbsp;гель-лаком?</em></div>
 <div class="hand" style="font-size:72px;color:{PINK};margin-top:70px">и что из этого правда опасно? →</div>
</div>""", "d")

S[4] = page(4, f"""<div class="wrap" style="top:240px">
 <div class="h" style="font-size:300px;color:{BLUE};line-height:.9">38%</div>
 <div class="h" style="font-size:60px;margin-top:40px;line-height:1.1">случаев рака можно предотвратить</div>
 <div class="t" style="margin-top:30px;color:#545766">по оценке ВОЗ. Разберёмся, что из этого в ваших руках</div>
</div>""")


def prog(n, title, items, start, extra=""):
    rows = "".join(f'<div class="li" style="align-items:baseline"><span class="n" style="padding-top:0">{i:02d}</span><div>{t}</div></div>' for i, t in enumerate(items, start))
    return page(n, f"""<div class="wrap">
 <div class="h" style="font-size:72px">{title}</div>
 <div style="margin-top:70px;display:flex;flex-direction:column;gap:60px">{rows}</div>{extra}
</div>""")


S[5] = prog(5, "Что <em>разберём</em>", ["Сковородки и мембрана: что значит новость о «вечных химикатах»",
                                          "Солнце, солярий и гель-лак: одинаково ли это опасно",
                                          "SPF зимой и родинки, которые стоит показать врачу"], 1)
S[6] = prog(6, "И ещё <em>разберём</em>", ["Сахар, «антираковые» диеты и детоксы",
                                            "Прививка от ВПЧ после 25 и наследственность",
                                            "Какие скрининги обсуждать в 25, 35 и 45"], 4,
            f'<div class="card" style="margin-top:56px;background:{BLUE};color:#fff;font-size:44px;font-weight:700;line-height:1.25">+ 15 минут ваших вопросов онкологу, можно анонимно</div>')

TAKE = ["Схема: к какому врачу и с чем идти", "Семейная карта рисков", "Правила для кожи", "Что в быту можно не менять"]
take = "".join(f'<div class="li"><span class="ck">✓</span><div>{t}</div></div>' for t in TAKE)
S[7] = page(7, f"""<div class="wrap">
 <div class="h" style="font-size:80px">С чем<br><em>уйдёте</em></div>
 <div style="margin-top:76px;display:flex;flex-direction:column;gap:58px">{take}</div>
</div>""")

BIO = ["Автор «Не страшной книги о раке»", "Исполнительный директор Высшей школы онкологии", "Гарвард, Forbes «30 до 30»"]
bio = "".join(f'<div class="li" style="font-size:40px"><span class="ck" style="width:56px;height:56px;font-size:30px">✓</span><div>{t}</div></div>' for t in BIO)
S[8] = page(8, f"""<img class="ph" src="../polina-4.jpg" style="right:-50px;bottom:0;height:960px">
<div class="wrap" style="top:150px">
 <span style="display:inline-block;background:{LIME};border-radius:999px;padding:12px 26px;font-size:30px;font-weight:700">Ведёт встречу</span>
 <div class="h" style="font-size:84px;margin-top:30px">Полина<br>Шило</div>
 <div class="t" style="margin-top:14px;color:{BLUE};font-weight:700">врач-онколог</div>
 <div style="margin-top:50px;display:flex;flex-direction:column;gap:30px;width:540px">{bio}</div>
</div>""")

S[9] = page(9, f"""<div class="wrap">
 <div class="h" style="font-size:96px">26 ноября<br>в 18:30</div>
 <div class="h" style="font-size:46px;color:{LIME};margin-top:26px">Онлайн-встреча с онкологом</div>
 <div style="margin-top:56px;display:flex;flex-direction:column;gap:26px;font-size:44px;font-weight:600">
  <div>💻 Zoom, 45 + 15 минут</div><div>🙊 вопросы — анонимно</div><div>💾 запись останется у вас</div></div>
 <div class="hand" style="font-size:84px;color:{LIME};margin-top:70px;transform:rotate(-3deg)">ссылка — в посте ↓</div>
</div>""", "b").replace("<div>💻", '<div><span style="font-family:Noto Color Emoji">💻</span>').replace("<div>🙊", '<div><span style="font-family:Noto Color Emoji">🙊</span>').replace("<div>💾", '<div><span style="font-family:Noto Color Emoji">💾</span>')

NAMES = ["oblozhka", "zagolovki", "voprosy", "38", "razberem-1", "razberem-2", "s-chem-ujdete", "spiker", "kak-popast"]
for n, h in S.items():
    (OUT / f"sq-{n:02d}.html").write_text(h)
print("ok")
