"""Сторис «Чёрная пятница» (18.11): пак из трёх лекций клуба за 1000 ₽ вместо 2530 ₽ (−60%), до 30 ноября 23:59 МСК.
Данные — со страницы http://club.miranna.io/black-friday. 5 сторис 1080x1920, чёрный фон + салатовый акцент Miranna.
Маскировка Instagram: сeксолог, сeкса (лат. e).
Ссылка: https://club.miranna.io/black-friday?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, SUB = "#0F1015", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#A9ACBA"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#fff;background:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(60% 30% at 90% 8%,rgba(212,255,58,.16),transparent 70%),radial-gradient(70% 35% at 0% 100%,rgba(61,106,232,.22),transparent 70%)}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{LIME}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:290px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.02em;word-spacing:.06em;line-height:1.05}}
.h em{{font-style:normal;color:{LIME}}}
.t{{font-size:44px;line-height:1.36;font-weight:500;color:#E6E7EE}}
.t b{{color:#fff;font-weight:800}}
.card{{background:#1B1D26;border:2px solid #2B2E3B;border-radius:36px;padding:34px 40px}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.tape{{position:absolute;left:-60px;right:-60px;height:86px;background:{LIME};color:{INK};display:flex;align-items:center;gap:40px;white-space:nowrap;font:800 34px 'Unbounded';letter-spacing:.02em;overflow:hidden}}
"""
KICK = "<div class='kick'>ЧЁРНАЯ ПЯТНИЦА · ДО 30 НОЯБРЯ</div><img class='logo' src='logo.png'>"
TAPE = "★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60% ★ ДО 30 НОЯБРЯ ★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60%"


def page(body):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{KICK}{body}</body></html>")


S = {}
S[1] = page(f"""<img src="shopping_bags_3d.png" style="position:absolute;right:60px;top:280px;width:260px;transform:rotate(10deg)">
<div class="wrap" style="top:520px">
 <div class="t" style="font-weight:700;color:{LIME};font-size:46px">В клубе — Чёрная пятница</div>
 <div class="h" style="font-size:250px;color:{LIME};line-height:.9;margin-top:30px">−60%</div>
 <div class="h" style="font-size:66px;margin-top:50px">Три лекции с врачами<br>за <em>1000 ₽</em></div>
 <div class="t" style="margin-top:24px;color:{SUB}">вместо 2530 ₽</div>
</div>
<div class="tape" style="top:1500px;transform:rotate(-4deg)">{TAPE}</div>""")

DOCS = [("sokolova.jpg", "01", "Эндокринолог", "Евгения Соколова", "Почему вес встал после 30 — и как его сдвинуть"),
        ("valeria.jpg", "02", "Гинеколог", "Валерия Метальникова", "Перименопауза: что знать уже в 35 и когда обсуждать МГТ"),
        ("angelina.jpg", "03", "Сeксолог", "Ангелина Прыткова", "«Я тебя люблю, но сeкса не хочу»: что выключает желание")]
docs = "".join(f'''<div class="card" style="display:flex;gap:30px;align-items:center">
 <img src="{p}" style="width:150px;height:150px;border-radius:50%;object-fit:cover;flex:none;border:5px solid {LIME}">
 <div><div style="font:800 26px 'Unbounded';color:{LIME};letter-spacing:.02em">{n} · {role.upper()}</div>
 <div style="font-size:38px;font-weight:800;margin-top:6px">{name}</div>
 <div style="font-size:32px;line-height:1.3;color:#C9CCD9;margin-top:6px">{topic}</div></div></div>''' for p, n, role, name, topic in DOCS)
S[2] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:78px">Что <em>в паке</em></div>
 <div class="t" style="margin-top:20px">Три полные встречи с врачами — разбор и ответы на вопросы участниц</div>
 <div style="margin-top:50px;display:flex;flex-direction:column;gap:22px">{docs}</div>
</div>""")

S[3] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:78px">И все <em>материалы</em></div>
 <div class="t" style="margin-top:20px">Всё, что получали участницы живых эфиров</div>
</div>
<img src="mat-deck.png" style="position:absolute;left:60px;top:620px;width:560px;border-radius:16px;border:6px solid #fff;transform:rotate(-5deg);box-shadow:0 30px 60px rgba(0,0,0,.5)">
<img src="mat-w1.png" style="position:absolute;right:70px;top:560px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(6deg);box-shadow:0 30px 60px rgba(0,0,0,.5)">
<img src="mat-w2.png" style="position:absolute;left:120px;top:930px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(3deg);box-shadow:0 30px 60px rgba(0,0,0,.5)">
<img src="mat-w3.png" style="position:absolute;right:120px;top:960px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(-4deg);box-shadow:0 30px 60px rgba(0,0,0,.5)">
<div class="card" style="position:absolute;left:80px;right:80px;top:1420px;display:flex;gap:30px;justify-content:space-between;text-align:center">
 <div><div class="h" style="font-size:72px;color:{LIME}">7</div><div style="font-size:28px;color:#C9CCD9;margin-top:8px">материалов:<br>чек-листы, памятка</div></div>
 <div><div class="h" style="font-size:72px;color:{LIME}">3</div><div style="font-size:28px;color:#C9CCD9;margin-top:8px">часа разборов<br>с врачами</div></div>
 <div><div class="h" style="font-size:72px;color:{LIME}">∞</div><div style="font-size:28px;color:#C9CCD9;margin-top:8px">доступ<br>не сгорает</div></div>
</div>""")

S[4] = page(f"""<img src="fire_3d.png" style="position:absolute;right:90px;top:1380px;width:220px">
<div class="wrap" style="top:300px">
 <div class="h" style="font-size:78px">Считаем <em>выгоду</em></div>
 <div class="card" style="margin-top:60px;display:flex;flex-direction:column;gap:26px;font-size:38px">
  <div style="display:flex;justify-content:space-between"><span>Почему вес встал</span><span style="color:#C9CCD9">750 ₽</span></div>
  <div style="display:flex;justify-content:space-between"><span>Перименопауза после 35</span><span style="color:#C9CCD9">890 ₽</span></div>
  <div style="display:flex;justify-content:space-between"><span>Я тебя люблю, но сeкса не хочу</span><span style="color:#C9CCD9">890 ₽</span></div>
  <div style="height:2px;background:#2B2E3B"></div>
  <div style="display:flex;justify-content:space-between;font-weight:800"><span>По отдельности</span><span style="text-decoration:line-through;text-decoration-color:#E5484D;text-decoration-thickness:5px">2530 ₽</span></div>
 </div>
 <div style="margin-top:40px;background:{LIME};color:{INK};border-radius:36px;padding:40px;display:flex;justify-content:space-between;align-items:center;transform:rotate(-1.5deg)">
  <div><div style="font-size:34px;font-weight:700">Пак на Чёрную пятницу</div><div style="font-size:30px;margin-top:6px">выгода 1530 ₽</div></div>
  <div class="h" style="font-size:88px">1000 ₽</div></div>
</div>""")

S[5] = page(f"""<img src="hourglass_not_done_3d.png" style="position:absolute;right:70px;top:270px;width:210px;transform:rotate(-8deg)">
<div class="wrap" style="top:560px">
 <div class="h" style="font-size:96px">Только до <em>30 ноября</em></div>
 <div class="t" style="margin-top:40px">Предложение действует до 23:59 по Москве. Потом лекции снова продаются по отдельности.</div>
 <div class="t" style="margin-top:30px;font-weight:700;color:#fff">Одна оплата — одно письмо со всеми лекциями и материалами.</div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1360px;font-size:92px;color:{LIME};transform:rotate(-3deg)">забрать три лекции ↓</div>
<div class="tape" style="top:1640px;transform:rotate(3deg)">{TAPE}</div>""")

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
