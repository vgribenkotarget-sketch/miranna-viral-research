"""Instagram-карусель «одна цифра» (не про продукт): 3 из 5 женщин 30–49 лет ни разу не проходили скрининг рака шейки матки.
7 карточек 1080x1350, светлый стиль серии (Unbounded + Golos, синий/салатовый).
Источники:
- ВОЗ, новость 17.11.2026 «Countries expand cervical cancer screening and treatment, bringing elimination closer»
  https://www.who.int/news/item/17-11-2026-countries-expand-cervical-cancer-screening-and-treatment--bringing-elimination-closer
  («Three in five women aged 30–49 have never been screened»; цели 90-70-90; Новая Зеландия — бесплатно с марта 2027;
  Бразилия — тест на ВПЧ в 26 из 27 регионов).
- ВОЗ, фактшит «Cervical cancer», 10.11.2026 https://www.who.int/news-room/fact-sheets/detail/cervical-cancer
  (5-й по частоте рак у женщин; ~604 000 случаев и ~280 000 смертей в 2024; почти все случаи — ВПЧ;
  15–20 лет до рака; тест с 30 лет раз в 5–10 лет, минимум к 35 и к 45; самозабор так же надёжен;
  лечение предрака — простая и эффективная процедура).
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, GREY = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#C9CCD8"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)}}
body.d{{background:{INK};color:#fff}}
.brand{{position:absolute;left:80px;right:80px;top:70px;display:flex;justify-content:space-between;align-items:center;
 font:500 24px 'JetBrains Mono',monospace;letter-spacing:.16em;color:{BLUE}}}
.d .brand{{color:{LIME}}}
.brand .l{{display:flex;align-items:center;gap:16px}} .brand img{{width:52px;height:52px;border-radius:14px}}
.wrap{{position:absolute;left:80px;right:80px;top:190px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.04em;line-height:1.04}}
.h em{{font-style:normal;color:{BLUE}}} .d .h em{{color:{LIME}}}
.t{{font-size:42px;line-height:1.36;font-weight:500}}
.t b{{font-weight:800}}
.card{{background:#fff;border-radius:36px;padding:36px 42px;box-shadow:0 18px 44px rgba(20,21,28,.08);color:{INK}}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.src{{position:absolute;left:80px;right:80px;bottom:60px;font:500 22px 'JetBrains Mono',monospace;line-height:1.5;opacity:.55}}
.big{{font-family:'Unbounded';font-weight:800;letter-spacing:-.05em;line-height:.9;color:{BLUE}}}
.li{{display:flex;gap:24px;align-items:flex-start;font-size:40px;line-height:1.3;font-weight:500}}
.li b{{font-weight:800}}
.dot{{flex:none;width:20px;height:20px;border-radius:50%;background:{BLUE};margin-top:16px}}
"""


def page(body, cls=""):
    brand = "<div class='brand'><div class='l'><img src='logo.png'><span>MIRANNA</span></div><span>ЖЕНСКОЕ ЗДОРОВЬЕ · ЦИФРА</span></div>"
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body class='{cls}'>{brand}{body}</body></html>")


def person(color):
    return (f'<svg width="150" height="240" viewBox="0 0 150 240"><circle cx="75" cy="46" r="40" fill="{color}"/>'
            f'<path d="M10 240 V150 a65 65 0 0 1 130 0 V240 Z" fill="{color}"/></svg>')


S = {}
people = "".join(person(LIME if i < 3 else "#3A3C48") for i in range(5))
S[1] = page(f"""<div class="wrap" style="top:250px">
 <div class="big" style="font-size:250px;color:{LIME};white-space:nowrap">3&nbsp;из&nbsp;5</div>
 <div class="h" style="font-size:60px;margin-top:50px">женщин 30–49 лет <em>ни разу</em> не&nbsp;проверялись на&nbsp;рак шейки матки</div>
 <div style="display:flex;gap:40px;margin-top:90px">{people}</div>
</div>
<div class="src" style="color:#fff">Новые оценки ВОЗ, 17 ноября 2026</div>""", "d")

S[2] = page(f"""<img src="microscope_3d.png" style="position:absolute;right:70px;top:170px;width:200px">
<div class="wrap">
 <div class="h" style="font-size:68px;max-width:700px">И это обидно вдвойне</div>
 <div class="t" style="margin-top:40px">Рак шейки матки — один из немногих видов рака, который можно почти полностью <b>предотвратить</b>.</div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:30px">
  <div class="li"><span class="dot"></span><div><b>5-й</b> по частоте рак у женщин в мире</div></div>
  <div class="li"><span class="dot"></span><div><b>~604 000</b> новых случаев за 2024 год</div></div>
  <div class="li"><span class="dot"></span><div><b>Почти все</b> случаи вызывает вирус папилломы человека (ВПЧ)</div></div>
 </div>
</div>
<div class="src">ВОЗ, «Рак шейки матки», ноябрь 2026</div>""")

S[3] = page(f"""<img src="hourglass_done_3d.png" style="position:absolute;right:90px;top:560px;width:200px">
<div class="wrap">
 <div class="t" style="font-weight:700;color:{BLUE}">Обычно проходит</div>
 <div class="big" style="font-size:220px;margin-top:10px;white-space:nowrap">15–20</div>
 <div class="h" style="font-size:72px;margin-top:10px">лет</div>
 <div class="t" style="margin-top:50px">прежде чем изменённые клетки превращаются в рак.</div>
 <div class="card" style="margin-top:50px">
  <div class="t">За это время скрининг успевает найти <b>предраковые изменения</b> — а их лечение ВОЗ называет простой и эффективной процедурой.</div>
 </div>
</div>
<div class="src">ВОЗ, «Рак шейки матки», ноябрь 2026</div>""")

S[4] = page(f"""<img src="test_tube_3d.png" style="position:absolute;right:80px;top:180px;width:180px;transform:rotate(12deg)">
<div class="wrap">
 <div class="h" style="font-size:68px;max-width:720px">Как часто проверяться <em>по&nbsp;ВОЗ</em></div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:34px">
  <div class="li"><span class="dot"></span><div><b>С 30 лет</b> — тест на ВПЧ</div></div>
  <div class="li"><span class="dot"></span><div><b>Раз в 5–10 лет</b>, если результат в порядке</div></div>
  <div class="li"><span class="dot"></span><div>Минимум <b>два раза в жизни</b>: к 35 и к 45 годам</div></div>
  <div class="li"><span class="dot"></span><div>Мазок можно взять <b>самой</b> — ВОЗ считает его таким же надёжным</div></div>
 </div>
 <div class="t" style="margin-top:44px;font-size:36px;opacity:.75">В разных странах свои схемы. Какая подходит вам, лучше обсудить с гинекологом.</div>
</div>""")

S[5] = page(f"""<img src="globe_3d.png" style="position:absolute;right:80px;top:180px;width:190px">
<div class="wrap">
 <div class="h" style="font-size:68px;max-width:700px">Страны уже меняют правила</div>
 <div class="card" style="margin-top:50px;display:flex;flex-direction:column;gap:34px">
  <div class="li"><span class="dot"></span><div><b>Новая Зеландия:</b> с марта 2027 скрининг станет бесплатным для всех, кому он показан</div></div>
  <div class="li"><span class="dot"></span><div><b>Бразилия:</b> тест на ВПЧ по госпрограмме доступен в 26 из 27 регионов</div></div>
 </div>
 <div class="card" style="margin-top:30px;background:{INK};color:#fff">
  <div class="t" style="color:#fff">Цель ВОЗ к 2030 году: <b style="color:{LIME}">70%</b> женщин проверены к 35 и к 45 годам</div>
 </div>
</div>
<div class="src">ВОЗ, 17 ноября 2026</div>""")

S[6] = page(f"""<img src="spiral_calendar_3d.png" style="position:absolute;right:80px;top:180px;width:190px">
<div class="wrap" style="top:260px">
 <div class="h" style="font-size:84px;max-width:720px">А когда вы проверялись <em>последний раз?</em></div>
 <div class="t" style="margin-top:60px">Если не помните — это хороший повод записаться к гинекологу и спросить про тест на ВПЧ.</div>
 <div class="hand" style="font-size:84px;color:{BLUE};margin-top:90px;transform:rotate(-3deg)">отправьте подруге,<br>которая давно откладывает →</div>
</div>""")

S[7] = page(f"""<img src="bookmark_3d.png" style="position:absolute;right:90px;top:900px;width:200px;transform:rotate(-8deg)">
<div class="wrap" style="top:300px">
 <div class="h" style="font-size:80px">Сохраните, <em>чтобы не забыть</em></div>
 <div class="t" style="margin-top:50px">Каждую неделю разбираем исследования о женском здоровье — понятно, без запугивания и без воды.</div>
 <div style="margin-top:70px;display:inline-block;background:{LIME};color:{INK};border-radius:30px;padding:26px 34px;transform:rotate(-2deg)">
  <div class="h" style="font-size:46px;white-space:nowrap">Подпишитесь на @miranna.io</div></div>
</div>""")

for f in D.glob("card-*.html"):
    f.unlink()
for n, h in S.items():
    (D / f"card-{n}.html").write_text(h)
print("ok")
