"""Сторис-новость (отвлечённая тема): «Такое „прости“ злит сильнее молчания». Стиль «редактура красной ручкой»:
бумага, крупный шрифт, красные зачёркивания и рукописные пометки.
Источник: Davison B., Struthers C. W., Li J. S., Muise A. The Journal of Social Psychology, 2026, DOI 10.1080/00224545.2026.2724518;
пересказ PsyPost, 08.11.2026. Исследование 3: 334 студента представляли ответ партнёра после обиды — извинение,
защитное «не-извинение» (обвиняет, огрызается) или отсутствие ответа. Не-извинение вызывало больше деструктивных реакций
(обида, отдаление, нежелание прощать), чем отсутствие ответа, и у тревожных, и у спокойных участников; у спокойных — особенно
резкий скачок. Авторы называют это сравнение exploratory (предварительным). Не-извинение = оправдания, отрицание, перекладывание
вины, нападение."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
RED, INK, PAPER = "#E0352B", "#17171C", "#F3EEE4"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{PAPER};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 119px,rgba(23,23,28,.035) 119px 120px)}}
.wrap{{position:absolute;left:80px;right:80px;top:250px}}
.lab{{font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.14em;text-transform:uppercase;color:#77736A}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.02}}
.q{{font-family:'Lora',serif;font-style:italic;font-weight:600;line-height:1.15}}
.hand{{font-family:'Caveat',cursive;font-weight:600;color:{RED};line-height:1}}
.emo{{font-family:'Noto Color Emoji'}}
.strike{{position:relative;display:inline}}
.strike:after{{content:'';position:absolute;left:-10px;right:-10px;top:55%;height:5px;background:{RED};opacity:.8;border-radius:4px;transform:rotate(-1.5deg)}}
.circ{{position:absolute;border:6px solid {RED};border-radius:50%}}
.card{{background:#fff;border-radius:36px;padding:40px 44px;box-shadow:0 14px 34px rgba(0,0,0,.08)}}
.logo{{position:absolute;right:80px;top:120px;width:64px;height:64px;border-radius:16px}}
.src{{position:absolute;left:80px;right:80px;bottom:80px;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8F8A80}}
.row{{display:flex;align-items:center;gap:26px}}
"""
LOGO = '<img class="logo" src="logo.png">'
SRC = '<div class="src">The Journal of Social Psychology, 2026 · предварительный результат</div>'


def page(body):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}{LOGO}</body></html>"


S = {}
S[1] = page(f"""<div class="wrap">
 <div class="lab">Вопрос дня</div>
 <div class="h" style="font-size:150px;margin-top:30px">Что обиднее?</div>
 <div class="card row" style="margin-top:70px"><div class="emo" style="font-size:96px">🤐</div><div class="q" style="font-size:58px">Он просто молчит</div></div>
 <div class="hand" style="font-size:80px;margin:34px 0 34px 40px">или</div>
 <div class="card" style="transform:rotate(-1.5deg)"><div class="q" style="font-size:64px">«Прости, что ты так это восприняла»</div></div>
</div>
<div class="hand" style="position:absolute;left:600px;top:1420px;font-size:70px;transform:rotate(-6deg)">голосуйте ↓</div>""")

S[2] = page(f"""<div class="wrap">
 <div class="lab">Ответ</div>
 <div class="h" style="font-size:108px;margin-top:30px">Такое «прости» злит <span style="position:relative">сильнее<span class="circ" style="left:-22px;top:4px;right:-22px;bottom:-14px;transform:rotate(-3deg)"></span></span>, чем молчание</div>
 <div style="margin-top:70px;font-size:42px;line-height:1.35;font-weight:500">Психологи попросили 334 участников представить ссору с партнёром. Одним он не отвечал. Другим присылал «извинение» с оправданиями и упрёками.</div>
 <div style="margin-top:40px;font-size:42px;line-height:1.35;font-weight:700">Второе вызывало больше обиды и желания отдалиться. Даже у тех, кто обычно не накручивает себя.</div>
 <div class="hand" style="font-size:72px;margin-top:60px;transform:rotate(-3deg)">как его узнать →</div>
</div>{SRC}""")


def line(phrase, note):
    return (f'<div style="margin-top:46px"><div class="q" style="font-size:56px"><span class="strike">{phrase}</span></div>'
            f'<div class="hand" style="font-size:58px;margin:12px 0 0 30px">↳ {note}</div></div>')


S[3] = page(f"""<div class="wrap">
 <div class="lab">Это не извинение</div>
 {line("«Прости, но ты сама начала»", "перекладывает вину")}
 {line("«Я такого не говорил»", "отрицает")}
 {line("«Ну я же устал, понимаешь»", "оправдывается")}
 {line("«Тебе вообще не угодишь!»", "нападает")}
 <div class="card" style="margin-top:80px;transform:rotate(1.5deg)"><div class="hand" style="font-size:56px">правильно:</div><div class="q" style="font-size:62px;margin-top:10px">«Прости. Я был неправ»</div></div>
</div>""")

S[4] = page(f"""<div class="wrap">
 <div class="lab">А теперь честно</div>
 <div class="h" style="font-size:104px;margin-top:60px">Какую из этих фраз говорили вы сами?</div>
 <div class="emo" style="font-size:200px;margin-top:60px;transform:rotate(-8deg);display:inline-block">🙃</div>
</div>
<div class="hand" style="position:absolute;left:470px;top:1060px;font-size:66px;transform:rotate(-4deg)">мы — все четыре</div>""")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
