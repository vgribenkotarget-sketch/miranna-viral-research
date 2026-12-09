"""Сторис «Чёрная пятница» (18.11): пак из трёх лекций клуба за 1000 ₽ вместо 2530 ₽ (−60%), до 30 ноября 23:59 МСК.
Данные — со страницы http://club.miranna.io/black-friday. 6 сторис (ценность лекций, цена — в конце) 1080x1920, чёрный фон + салатовый акцент Miranna.
Маскировка Instagram: сeксолог, сeкса (лат. e).
Ссылка: https://club.miranna.io/black-friday?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, SUB = "#0F1015", "#1A1416", "#D4FF3A", "#FDB8F6", "#A9ACBA"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#14151C;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(60% 40% at 0% 0%,#E6DEFF 0%,transparent 70%),radial-gradient(60% 40% at 100% 20%,#DDF1FF 0%,transparent 70%),radial-gradient(70% 45% at 10% 100%,#FFE6D8 0%,transparent 70%),radial-gradient(60% 40% at 100% 90%,#F1E2FF 0%,transparent 70%),#F6F3FB}}
.kick{{position:absolute;left:80px;top:140px;background:#14151C;color:#fff;border-radius:999px;padding:12px 26px;font:600 26px 'Golos Text'}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.rib{{display:none}}
.wrap{{position:absolute;left:80px;right:80px;top:290px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.02em;word-spacing:.06em;line-height:1.08}}
.h em{{font-style:normal;color:#3D6AE8}}
.t{{font-size:44px;line-height:1.4;font-weight:500;color:#2A2C38}}
.t b{{color:#14151C;font-weight:800}}
.card{{background:rgba(255,255,255,.72);border:2px solid rgba(255,255,255,.9);border-radius:36px;padding:34px 40px;box-shadow:0 20px 50px rgba(60,50,120,.10)}}
.holo{{background:linear-gradient(120deg,#C9B8FF 0%,#A9D8FF 28%,#FFD6E8 55%,#FFE9B8 78%,#C9B8FF 100%);border:6px solid rgba(255,255,255,.85);border-radius:40px;box-shadow:0 30px 70px rgba(60,50,120,.22);position:relative;overflow:hidden}}
.holo:after{{content:'';position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.55) 45%,transparent 60%)}}
.btn{{display:inline-block;background:#3D6AE8;color:#fff;border-radius:999px;padding:24px 44px;font:800 40px 'Golos Text';box-shadow:0 16px 36px rgba(61,106,232,.3)}}
.hand{{font-family:'Golos Text';font-weight:800;line-height:1}}
.tape{{display:none}}
"""
KICK = "<div class='kick'>✨ Чёрная пятница · до 30 ноября</div><img class='logo' src='logo.png'><div class='rib'></div>"
TAPE = "★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60% ★ ДО 30 НОЯБРЯ ★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60%"


def page(body):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{KICK}{body}</body></html>")


S = {}
S[1] = page(f"""
<div class="wrap" style="top:380px">
 <div class="h" style="font-size:88px">Подготовили для вас предложение на <em>Чёрную пятницу</em></div>
 <div class="t" style="margin-top:50px">Три лекции нашего клуба с врачами — <b>за 1000 ₽</b> вместо 2530 ₽.</div>
 <div class="t" style="margin-top:30px">Вес после 30, перименопауза и желание в отношениях. Рассказываем, что внутри.</div>
 <div class="holo" style="margin-top:70px;width:800px;height:440px;transform:rotate(-4deg);padding:44px 50px">
  <div style="display:flex;justify-content:space-between;align-items:center"><span style="font:600 28px 'Golos Text';letter-spacing:.14em">ПОДАРОЧНЫЙ ПАК · MIRANNA</span><img src="logo.png" style="width:56px;border-radius:14px"></div>
  <div class="h" style="font-size:92px;margin-top:60px">3 лекции</div>
  <div style="font:700 40px 'Golos Text';margin-top:16px">с врачами · <span style="font-family:Unbounded;font-weight:800">1000 ₽</span></div>
 </div>
 <div class="hand" style="font-size:40px;color:#3D6AE8;margin-top:70px">Листайте →</div>
</div>
<div class="tape" style="top:1560px;transform:rotate(-4deg)">{TAPE}</div>""")

LECT = [
    ("sokolova.jpg", "Эндокринолог", "Евгения Соколова",
     ["Почему вес стоит, хотя я ем немного?", "Это отёки, стресс или я просто переедаю?",
      "Что проверить в первую очередь?", "Сколько силовых нужно после 30?"]),
    ("valeria.jpg", "Гинеколог", "Валерия Метальникова",
     ["Что делать уже сейчас, если ничего не беспокоит?", "Цикл сбился, сплю хуже — это уже перименопауза?",
      "Какие анализы нужны, а какие покупают зря?", "МГТ правда повышает риск рака и тромбозов?"]),
    ("angelina.jpg", "Сeксолог", "Ангелина Прыткова",
     ["Желание пропало — или я просто устала?", "Почему одного проникновения часто мало?",
      "Могут ли стресс, таблетки или гормоны снижать желание?", "Как сказать партнёру, чего хочу, — и отказать без вины?"]),
]
for i, (ph, role, name, qs) in enumerate(LECT, 2):
    bub = "".join(f'<div style="align-self:{"flex-start" if k % 2 == 0 else "flex-end"};max-width:860px;background:{"#fff" if k % 2 == 0 else "#3D6AE8"};color:{"#14151C" if k % 2 == 0 else "#fff"};border-radius:{"36px 36px 36px 10px" if k % 2 == 0 else "36px 36px 10px 36px"};padding:28px 36px;font-size:42px;line-height:1.3;font-weight:600;box-shadow:0 16px 40px rgba(20,21,28,.10)">{q}</div>' for k, q in enumerate(qs))
    S[i] = page(f"""<div class="wrap" style="top:270px">
 <div class="h" style="font-size:70px">Вопросы, на которые <em>отвечает врач</em></div>
 <div style="display:flex;gap:26px;align-items:center;margin-top:40px">
  <img src="{ph}" style="width:130px;height:130px;border-radius:50%;object-fit:cover;border:6px solid #fff;box-shadow:0 10px 30px rgba(20,21,28,.15);flex:none">
  <div><div style="font-size:32px;color:#3D6AE8;font-weight:700">Лекция {i - 1} из 3 · {role.lower()}</div><div style="font-size:42px;font-weight:800;margin-top:4px">{name}</div></div>
 </div>
 <div style="margin-top:50px;display:flex;flex-direction:column;gap:22px">{bub}</div>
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

S[6] = page(f"""
<div class="wrap" style="top:330px">
 <div class="h" style="font-size:92px">Все три лекции<br><em>за 1000 ₽</em></div>
 <div class="t" style="margin-top:30px">Вместо 2530 ₽. Предложение действует до 30 ноября.</div>
 <div class="t" style="margin-top:30px">Лекции остаются у вас: смотрите в удобный вечер и возвращайтесь к ним, когда нужно.</div>
 <div style="margin-top:70px"><span class="btn">Забрать лекции ↓</span></div>
</div>
<div class="tape" style="top:1660px;transform:rotate(3deg)">{TAPE}</div>""")

for f in D.glob("story-*.html"):
    f.unlink()
for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
