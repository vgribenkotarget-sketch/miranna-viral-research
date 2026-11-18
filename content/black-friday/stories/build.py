"""Сторис «Чёрная пятница» (18.11): пак из трёх лекций клуба за 1000 ₽ вместо 2530 ₽ (−60%), до 30 ноября 23:59 МСК.
Данные — со страницы http://club.miranna.io/black-friday. 6 сторис (ценность лекций, цена — в конце) 1080x1920, чёрный фон + салатовый акцент Miranna.
Маскировка Instagram: сeксолог, сeкса (лат. e).
Ссылка: https://club.miranna.io/black-friday?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, SUB = "#0F1015", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#A9ACBA"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#14151C;background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.kick{{position:absolute;left:80px;top:140px;background:#14151C;color:#fff;border-radius:999px;padding:12px 26px;font:600 26px 'Golos Text'}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:290px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.02em;word-spacing:.06em;line-height:1.08}}
.h em{{font-style:normal;color:#3D6AE8}}
.t{{font-size:44px;line-height:1.38;font-weight:500;color:#2A2C38}}
.t b{{color:#14151C;font-weight:800}}
.card{{background:#fff;border-radius:36px;padding:34px 40px;box-shadow:0 20px 50px rgba(20,21,28,.08)}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.tape{{display:none}}
"""
KICK = "<div class='kick'>🖤 Чёрная пятница · до 30 ноября</div><img class='logo' src='logo.png'>"
TAPE = "★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60% ★ ДО 30 НОЯБРЯ ★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60%"


def page(body):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{KICK}{body}</body></html>")


S = {}
S[1] = page(f"""<img src="shopping_bags_3d.png" style="position:absolute;right:70px;top:1360px;width:260px;transform:rotate(10deg)">
<div class="wrap" style="top:380px">
 <div class="h" style="font-size:88px">Подготовили для вас предложение на <em>Чёрную пятницу</em></div>
 <div class="t" style="margin-top:50px">Три лекции нашего клуба с врачами — <b>за 1000 ₽</b> вместо 2530 ₽.</div>
 <div class="t" style="margin-top:30px">Вес после 30, перименопауза и желание в отношениях. Рассказываем, что внутри.</div>
 <div class="hand" style="font-size:84px;color:{BLUE};margin-top:60px;transform:rotate(-3deg)">листайте →</div>
</div>
<div class="tape" style="top:1560px;transform:rotate(-4deg)">{TAPE}</div>""")

LECT = [
    ("sokolova.jpg", "01 · ЭНДОКРИНОЛОГ", "Евгения Соколова", "Почему вес встал после 30 — и как его сдвинуть",
     ["почему вес не уходит, даже если вы едите немного", "как отличить отёки, стресс и нарушения насыщения от «переедаю»",
      "что проверять и корректировать в первую очередь", "сколько силовых нужно после 30 и почему без них вес не держится"]),
    ("valeria.jpg", "02 · ГИНЕКОЛОГ", "Валерия Метальникова", "Перименопауза: что знать уже в 35",
     ["что можно делать уже сейчас, даже если ничего не беспокоит", "нерегулярный цикл, бессонница, приливы — что за этим стоит",
      "какие обследования помогают, а какие покупают зря", "МГТ без мифов: про рак и тромбозы"]),
    ("angelina.jpg", "03 · СEКСОЛОГ", "Ангелина Прыткова", "«Я тебя люблю, но сeкса не хочу»",
     ["как отличить снижение желания от усталости и напряжения в паре", "как устроены возбуждение и удовольствие",
      "стресс, недосып, лекарства, гормоны — и когда к врачу", "фразы, чтобы попросить о своём и отказать без вины"]),
]
for i, (ph, role, name, topic, items) in enumerate(LECT, 2):
    li = "".join(f'<div style="display:flex;gap:22px;align-items:flex-start;font-size:40px;line-height:1.3;font-weight:600"><span style="flex:none;width:56px;height:56px;border-radius:18px;background:#D4FF3A;color:#14151C;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:800">✓</span><div>{t}</div></div>' for t in items)
    S[i] = page(f"""<div class="wrap" style="top:270px">
 <div style="display:flex;gap:30px;align-items:center">
  <img src="{ph}" style="width:170px;height:170px;border-radius:50%;object-fit:cover;border:6px solid #fff;box-shadow:0 10px 30px rgba(20,21,28,.15);flex:none">
  <div><div style="font:800 26px 'Unbounded';color:{BLUE};letter-spacing:.02em">{role}</div><div style="font-size:42px;font-weight:800;margin-top:8px;color:#14151C">{name}</div></div>
 </div>
 <div class="h" style="font-size:62px;margin-top:44px">{topic}</div>
 <div class="t" style="margin-top:36px;font-size:40px">Вы узнаете:</div>
 <div class="card" style="margin-top:22px;display:flex;flex-direction:column;gap:30px;padding:40px">{li}</div>
</div>""")

S[5] = page(f"""<div class="wrap" style="top:280px">
 <div class="h" style="font-size:78px">А ещё — <em>все материалы</em></div>
 <div class="t" style="margin-top:20px">С ними можно прийти к своему врачу и говорить предметно</div>
</div>
<img src="mat-deck.png" style="position:absolute;left:60px;top:620px;width:560px;border-radius:16px;border:6px solid #fff;transform:rotate(-5deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<img src="mat-w1.png" style="position:absolute;right:70px;top:560px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(6deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<img src="mat-w2.png" style="position:absolute;left:120px;top:930px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(3deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<img src="mat-w3.png" style="position:absolute;right:120px;top:960px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(-4deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<div class="card" style="position:absolute;left:80px;right:80px;top:1420px;display:flex;flex-direction:column;gap:16px;font-size:36px;line-height:1.3">
 <div>✓ чек-листы и дневник цикла</div><div>✓ памятка «Как говорить с врачом, чтобы быть услышанной»</div><div>✓ презентации всех трёх врачей</div>
</div>""")

S[6] = page(f"""<img src="hourglass_not_done_3d.png" style="position:absolute;right:80px;top:1330px;width:200px;transform:rotate(-8deg)">
<div class="wrap" style="top:330px">
 <div class="h" style="font-size:84px">Все три лекцииВсе три лекции — <em>за 1000 ₽</em>nbsp;— <em>за 1000 ₽</em></div>
 <div class="t" style="margin-top:30px">Вместо 2530 ₽. Предложение действует до 30 ноября.</div>
 <div class="t" style="margin-top:30px">Лекции остаются у вас: смотрите в удобный вечер и возвращайтесь к ним, когда нужно.</div>
 <div class="hand" style="font-size:92px;color:{BLUE};margin-top:60px;transform:rotate(-3deg)">забрать лекции ↓</div>
</div>
<div class="tape" style="top:1660px;transform:rotate(3deg)">{TAPE}</div>""")

for f in D.glob("story-*.html"):
    f.unlink()
for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
