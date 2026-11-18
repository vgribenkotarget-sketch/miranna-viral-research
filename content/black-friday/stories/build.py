"""Сторис «Чёрная пятница» (18.11): пак из трёх лекций клуба за 1000 ₽ вместо 2530 ₽ (−60%), до 30 ноября 23:59 МСК.
Данные — со страницы http://club.miranna.io/black-friday. 6 сторис (ценность лекций, цена — в конце) 1080x1920, чёрный фон + салатовый акцент Miranna.
Маскировка Instagram: сeксолог, сeкса (лат. e).
Ссылка: https://club.miranna.io/black-friday?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PINK, SUB = "#0F1015", "#1A1416", "#F6C9D8", "#FDB8F6", "#A9ACBA"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#1A1416;background:radial-gradient(80% 50% at 20% 10%,#FFF6F2 0%,transparent 70%),radial-gradient(90% 60% at 90% 90%,#F3D5E0 0%,transparent 70%),#F9E8EE;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.rib{{position:absolute;right:-150px;top:120px;width:620px;height:84px;transform:rotate(45deg);background:linear-gradient(180deg,#0E0C0D 0%,#3B3537 38%,#121011 55%,#2A2527 80%,#0E0C0D 100%);box-shadow:0 14px 30px rgba(40,10,20,.25)}}
.rib:after{{content:'';position:absolute;left:0;right:0;top:10px;height:3px;background:rgba(255,255,255,.18)}}
.kick{{position:absolute;left:80px;top:140px;background:#1A1416;color:#fff;border-radius:999px;padding:12px 26px;font:600 26px 'Golos Text'}}
.logo{{display:none}}
.wrap{{position:absolute;left:80px;right:120px;top:290px}}
.h{{font-family:'Lora',serif;font-weight:600;letter-spacing:-.01em;line-height:1.1}}
.h em{{font-style:italic;color:#A8325F}}
.t{{font-size:44px;line-height:1.4;font-weight:500;color:#3A2E33}}
.t b{{color:#1A1416;font-weight:800}}
.card{{background:rgba(255,255,255,.9);border-radius:36px;padding:34px 40px;box-shadow:0 20px 50px rgba(120,40,70,.10)}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.tape{{display:none}}
"""
KICK = "<div class='kick'>🖤 Чёрная пятница · до 30 ноября</div><img class='logo' src='logo.png'><div class='rib'></div>"
TAPE = "★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60% ★ ДО 30 НОЯБРЯ ★ ТРИ ЛЕКЦИИ ЗА 1000 ₽ ★ СКИДКА 60%"


def page(body):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{KICK}{body}</body></html>")


S = {}
S[1] = page(f"""<svg style="position:absolute;right:20px;top:60px" width="300" height="260" viewBox="0 0 300 260"><defs><linearGradient id="sat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0E0C0D"/><stop offset=".45" stop-color="#4A4245"/><stop offset=".6" stop-color="#151213"/><stop offset="1" stop-color="#2A2527"/></linearGradient></defs><path d="M150 130 C 90 40, 20 60, 40 120 C 55 170, 120 150, 150 130 Z" fill="url(#sat)"/><path d="M150 130 C 210 40, 280 60, 260 120 C 245 170, 180 150, 150 130 Z" fill="url(#sat)"/><path d="M140 135 L 95 240 L 125 225 L 150 250 L 152 140 Z" fill="url(#sat)"/><path d="M160 135 L 205 240 L 175 225 L 150 250 L 148 140 Z" fill="url(#sat)"/><circle cx="150" cy="132" r="26" fill="url(#sat)"/></svg>
<div class="wrap" style="top:380px">
 <div class="h" style="font-size:88px">Подготовили для вас предложение на <em>Чёрную пятницу</em></div>
 <div class="t" style="margin-top:50px">Три лекции нашего клуба с врачами — <b>за 1000 ₽</b> вместо 2530 ₽.</div>
 <div class="t" style="margin-top:30px">Вес после 30, перименопауза и желание в отношениях. Рассказываем, что внутри.</div>
 <div style="display:flex;align-items:center;margin-top:70px">
  <img src="sokolova.jpg" style="width:170px;height:170px;border-radius:50%;object-fit:cover;border:8px solid #fff;box-shadow:0 14px 34px rgba(120,40,70,.18)">
  <img src="valeria.jpg" style="width:170px;height:170px;border-radius:50%;object-fit:cover;border:8px solid #fff;box-shadow:0 14px 34px rgba(120,40,70,.18);margin-left:-40px">
  <img src="angelina.jpg" style="width:170px;height:170px;border-radius:50%;object-fit:cover;border:8px solid #fff;box-shadow:0 14px 34px rgba(120,40,70,.18);margin-left:-40px">
  <div class="t" style="margin-left:30px;font-size:36px;line-height:1.3">эндокринолог,<br>гинеколог, сeксолог</div></div>
 <div class="hand" style="font-size:84px;color:#A8325F;margin-top:70px;transform:rotate(-3deg)">листайте →</div>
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
    bub = "".join(f'<div style="align-self:{"flex-start" if k % 2 == 0 else "flex-end"};max-width:860px;background:{"#fff" if k % 2 == 0 else "#1A1416"};color:{"#14151C" if k % 2 == 0 else "#fff"};border-radius:{"36px 36px 36px 10px" if k % 2 == 0 else "36px 36px 10px 36px"};padding:28px 36px;font-size:42px;line-height:1.3;font-weight:600;box-shadow:0 16px 40px rgba(20,21,28,.10)">{q}</div>' for k, q in enumerate(qs))
    S[i] = page(f"""<div class="wrap" style="top:270px">
 <div class="h" style="font-size:70px">Вопросы, на которые <em>отвечает врач</em></div>
 <div style="display:flex;gap:26px;align-items:center;margin-top:40px">
  <img src="{ph}" style="width:130px;height:130px;border-radius:50%;object-fit:cover;border:6px solid #fff;box-shadow:0 10px 30px rgba(20,21,28,.15);flex:none">
  <div><div style="font-size:32px;color:#A8325F;font-weight:700">Лекция {i - 1} из 3 · {role.lower()}</div><div style="font-size:42px;font-weight:800;margin-top:4px">{name}</div></div>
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
 <div class="hand" style="font-size:92px;color:#A8325F;margin-top:60px;transform:rotate(-3deg)">забрать лекции ↓</div>
</div>
<div class="tape" style="top:1660px;transform:rotate(3deg)">{TAPE}</div>""")

for f in D.glob("story-*.html"):
    f.unlink()
for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
