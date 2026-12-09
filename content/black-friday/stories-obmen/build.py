"""Сторис «Пункт обмена подарков Вселенной» (20.11) — продолжение рилса с Верой. Чёрная пятница:
пак из трёх лекций клуба за 1000 ₽ вместо 2530 ₽, до 30 ноября 23:59 МСК (club.miranna.io/black-friday).
Механика: «подарок Вселенной после 30» на бумажке → штамп «ОБМЕНЯТЬ» → лекция врача и её главные вопросы.
Вопросы лекций — те же, что в сторис stories/ (со страницы пака). Маскировка Instagram: сeксолог (лат. e).
Ссылка: https://club.miranna.io/black-friday?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME, PAPER = "#17181F", "#3D6AE8", "#D4FF3A", "#F4EFE6"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(70% 40% at 100% 0%,#E9E4FF 0%,transparent 70%),radial-gradient(70% 45% at 0% 100%,#FFE8DA 0%,transparent 70%),{PAPER}}}
.top{{position:absolute;left:80px;right:80px;top:140px;display:flex;justify-content:space-between;align-items:center}}
.tag{{font:600 26px 'JetBrains Mono',monospace;letter-spacing:.12em;color:{BLUE}}}
.logo{{width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.03em;line-height:1.06}}
.h em{{font-style:normal;color:{BLUE}}}
.t{{font-size:42px;line-height:1.38;font-weight:500}}
.t b{{font-weight:800}}
.paper{{background:#fff;border-radius:10px;box-shadow:0 18px 40px rgba(30,30,50,.14);font-family:'Caveat';font-weight:600;color:#1C2452;
 display:flex;align-items:center;justify-content:center;text-align:center;line-height:.95}}
.stamp{{position:absolute;border:7px solid {BLUE};color:{BLUE};border-radius:18px;padding:12px 26px;font:800 44px 'Golos Text';letter-spacing:.06em;
 transform:rotate(-12deg);opacity:.9;background:rgba(244,239,230,.55)}}
.ticket{{background:#fff;border-radius:28px;padding:36px 42px;box-shadow:0 18px 44px rgba(30,30,50,.10);position:relative}}
.ticket:before,.ticket:after{{content:'';position:absolute;top:50%;width:44px;height:44px;border-radius:50%;background:{PAPER};transform:translateY(-50%)}}
.ticket:before{{left:-22px}} .ticket:after{{right:-22px}}
.mono{{font-family:'JetBrains Mono',monospace}}
.q{{display:flex;gap:22px;align-items:flex-start;font-size:46px;line-height:1.3;font-weight:600}}
.q:before{{content:'?';flex:none;width:58px;height:58px;border-radius:50%;background:{LIME};display:flex;align-items:center;justify-content:center;font:800 34px 'Unbounded';margin-top:0}}
.btn{{display:inline-block;background:{BLUE};color:#fff;border-radius:999px;padding:24px 46px;font:800 42px 'Golos Text';box-shadow:0 16px 36px rgba(61,106,232,.3)}}
.arrow{{font:800 60px 'Golos Text';color:{BLUE}}}
"""


def page(body, n):
    top = f"<div class='top'><span class='tag'>ЧЁРНАЯ ПЯТНИЦА · ДО 30.11</span><img class='logo' src='logo.png'></div>"
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{top}{body}</body></html>")


def paper(text, w, h, size, x, y, rot, extra=""):
    return (f"<div class='paper' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{size}px;"
            f"transform:rotate({rot}deg)'>{text}</div>{extra}")


S = {}
S[1] = page(f"""<div class="wrap" style="top:300px">
 <div class="h" style="font-size:86px">Пункт обмена подарков <em>Вселенной</em></div>
 <div class="t" style="margin-top:34px;font-size:46px">после 30. Чек не нужен.</div>
</div>
{paper("Отёки<br>по утрам", 400, 300, 92, 90, 820, -7)}
{paper("Плюс 5 кг<br>просто так", 400, 300, 92, 590, 760, 6)}
{paper("Либидо<br>на нуле", 400, 300, 92, 330, 1110, -2)}
<div class="wrap" style="top:1560px">
 <div class="t" style="font-weight:700">Рассказываем, на что меняем →</div>
</div>""", 1)

LECT = [
    (2, ["Плюс 5 кг<br>просто так", "Отёки<br>по утрам"], "sokolova.jpg", "эндокринолога", "Евгения Соколова",
     ["Почему вес стоит, хотя я ем немного?", "Это отёки, стресс или я переедаю?", "Что проверить в первую очередь?"]),
    (3, ["Сплю хуже,<br>цикл скачет"], "valeria.jpg", "гинеколога", "Валерия Метальникова",
     ["Это уже перименопауза?", "Какие анализы нужны, а какие сдают зря?", "МГТ правда повышает риск рака?"]),
    (4, ["Либидо<br>на нуле"], "angelina.jpg", "сeксолога", "Ангелина Прыткова",
     ["Желание пропало — или я просто устала?", "Могут ли стресс и гормоны снижать желание?", "Как сказать партнёру, чего хочу?"]),
]
for n, gifts, ph, role, name, qs in LECT:
    if len(gifts) == 2:
        pp = paper(gifts[0], 360, 250, 80, 90, 290, -6) + paper(gifts[1], 360, 250, 80, 480, 320, 5)
    else:
        pp = paper(gifts[0], 440, 280, 88, 90, 290, -5)
    S[n] = page(f"""{pp}
<div class="stamp" style="left:{560 if len(gifts) == 1 else 640}px;top:{380 if len(gifts) == 1 else 520}px">ОБМЕНЯТЬ</div>
<div class="wrap" style="top:{760 if len(gifts) == 2 else 740}px">
 <div class="arrow">↓ меняем на</div>
 <div class="ticket" style="margin-top:30px;padding:48px 46px">
  <div style="display:flex;gap:28px;align-items:center">
   <img src="{ph}" style="width:180px;height:180px;border-radius:50%;object-fit:cover;flex:none">
   <div><div class="h" style="font-size:56px">Лекцию {role}</div><div class="t" style="font-size:44px;margin-top:8px">{name}</div></div>
  </div>
  <div style="border-top:4px dashed #DADCE6;margin:34px 0"></div>
  <div style="display:flex;flex-direction:column;gap:40px;padding-bottom:10px">{''.join(f'<div class="q">{q}</div>' for q in qs)}</div>
 </div>
</div>
<div class="wrap" style="top:1690px"><div class="t" style="font-weight:700;opacity:.7">Дальше →</div></div>""", n)

S[5] = page(f"""<div class="wrap" style="top:300px">
 <div class="h" style="font-size:80px">А ещё к обмену <em>прилагается</em></div>
</div>
<img src="mat-deck.png" style="position:absolute;left:70px;top:620px;width:560px;border-radius:14px;border:6px solid #fff;transform:rotate(-5deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<img src="mat-w1.png" style="position:absolute;right:80px;top:570px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(6deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<img src="mat-w2.png" style="position:absolute;left:130px;top:930px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(3deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<img src="mat-w3.png" style="position:absolute;right:130px;top:960px;width:300px;border-radius:12px;border:6px solid #fff;transform:rotate(-4deg);box-shadow:0 24px 50px rgba(20,21,28,.18)">
<div class="ticket" style="position:absolute;left:80px;right:80px;top:1400px;display:flex;flex-direction:column;gap:18px;font-size:40px;line-height:1.3;font-weight:600">
 <div>✓ чек-листы и дневник цикла</div><div>✓ памятка «Как говорить с врачом»</div><div>✓ презентации всех трёх врачей</div>
</div>""", 5)

S[6] = page(f"""<div class="wrap" style="top:300px">
 <div class="h" style="font-size:80px">Ваш <em>талон</em> на обмен</div>
 <div class="ticket mono" style="margin-top:60px;font-size:36px;line-height:1.7">
  <div style="display:flex;justify-content:space-between"><span>Лекция эндокринолога</span><span>✓</span></div>
  <div style="display:flex;justify-content:space-between"><span>Лекция гинеколога</span><span>✓</span></div>
  <div style="display:flex;justify-content:space-between"><span>Лекция сeксолога</span><span>✓</span></div>
  <div style="display:flex;justify-content:space-between"><span>Все материалы</span><span>✓</span></div>
  <div style="border-top:4px dashed #DADCE6;margin:26px 0"></div>
  <div style="display:flex;justify-content:space-between;opacity:.55"><span>Было</span><span style="text-decoration:line-through">2530 ₽</span></div>
  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:6px"><span style="font-weight:800">Итого</span><span class="h" style="font-size:76px;font-family:Unbounded">1000 ₽</span></div>
 </div>
 <div class="t" style="margin-top:44px">Обмен работает до 30 ноября. Лекции остаются у вас — смотрите, когда удобно.</div>
 <div style="margin-top:60px"><span class="btn">Обменять подарки ↓</span></div>
</div>
<div class="stamp" style="left:640px;top:420px;font-size:38px">ДО 30.11</div>""", 6)

for f in D.glob("story-*.html"):
    f.unlink()
for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
print("ok")
