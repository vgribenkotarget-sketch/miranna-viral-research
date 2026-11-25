"""Рилс-тренд «Пост: мне скучно…» → «Комменты 💅» (25.11.2026). Карточки-скрины комментов разных стилей,
кривая обрезка как у референса (ref.mp4). python3.13 cards.py && node render.mjs && python3.13 build.py
Каждый коммент — реальная практика/товар из открытых источников, см. sources.md."""
import pathlib
D = pathlib.Path(__file__).parent
# (ник, текст, стиль, лайки)
C = [
    ("nastya.lsk", "детокс-пластыри на стопы. утром чёрные — «шлаки вышли». потом капнула на новый пластырь водой. тоже почернел 🙂", "ig", ""),
    ("_marina.vb", "турмалиновые трусы с магнитами с озона. жду, когда «активируются», третий месяц", "tt", ""),
    ("kseniya.d", "нефритовое яйцо. теперь у меня есть дорогой камень и вопросы к себе", "ig", ""),
    ("olya_olya", "загорала промежностью. это реально был тренд в 2019, я не придумываю 🌞", "tt2", ""),
    ("lenochka.87", "сидела над тазиком с полынью, как гвинет пэлтроу. «пропаривание». кот смотрел с осуждением", "ig", ""),
    ("vika.mrrr", "тампон с йогуртом с сахаром от молочницы, потому что на форуме написали «девочки, это спасение» 💀", "tt2", ""),
    ("anyuta_s", "купила на маркетплейсе китайские фитотампоны «от новообразований». в отзывах писали «выходит вся гадость». вышли только деньги", "ig", ""),
    ("dasha.zh", "чистое масло чайного дерева туда, «от запаха». итог: ожог и очень молчаливый гинеколог", "tt", ""),
    ("yulia_kmn", "чеснок. туда. да, туда.", "dark", "24 тыс."),
]
AV = ["#c9a7a0", "#6b5b53", "#d8b4a6", "#2b2b2b", "#a77d6c", "#e3c1b4", "#8a6f66", "#3b3030", "#b98e7c"]
WHEN = ["2 дн.", "5 ч", "1 нед.", "3 дн."]
css = """*{margin:0;padding:0;box-sizing:border-box}body{background:transparent;font-family:sans-serif}
.c{width:1080px;overflow:hidden}.av{flex:none;border-radius:50%}
.ig{background:#fff;padding:26px 30px;display:flex;gap:22px;align-items:flex-start}
.ig .n{font:700 25px sans-serif;color:#111}.ig .n i{font:400 24px sans-serif;color:#888;font-style:normal;margin-left:10px}
.ig .t{font:400 30px/1.32 sans-serif;color:#111;margin-top:6px}.ig .r{font:500 23px sans-serif;color:#888;margin-top:12px}
.tt{background:#f8f8f8;padding:30px 34px;display:flex;gap:22px;align-items:flex-start}
.tt .n{font:500 24px sans-serif;color:#8a8b91}.tt .t{font:400 30px/1.3 sans-serif;color:#161823;margin-top:6px}
.tt2{background:#fff;padding:22px 30px;display:flex;gap:20px;align-items:center}
.tt2 .n{font:italic 400 22px sans-serif;color:#aaa}.tt2 .t{font:400 31px/1.3 sans-serif;color:#222}
.dark{background:#1f2326;padding:24px 30px 30px;display:flex;gap:22px;align-items:flex-start;color:#fff}
.dark .n{font:700 28px sans-serif}.dark .n i{font:400 26px sans-serif;color:#9aa0a6;font-style:normal;margin-left:10px}
.dark .t{font:400 36px/1.3 sans-serif;margin-top:8px}.dark .lk{flex:none;text-align:center;color:#9aa0a6;font:500 26px sans-serif;margin-top:20px}
"""
html = ""
for i, (nick, txt, st, likes) in enumerate(C):
    s = 62 if st == "tt2" else 70
    ring = "border:3px solid #5fc1e6;" if st == "tt2" else ""
    av = f'<div class="av" style="width:{s}px;height:{s}px;{ring}background:radial-gradient(circle at 40% 35%,#ffffff40 0,#0000 40%),{AV[i]}"></div>'
    if st == "ig":
        inner = f'{av}<div><div class="n">{nick}<i>{WHEN[i % 4]}</i></div><div class="t">{txt}</div><div class="r">Ответить</div></div>'
    elif st == "tt":
        inner = f'{av}<div><div class="n">{nick}</div><div class="t">«{txt}»</div></div>'
    elif st == "tt2":
        inner = f'{av}<div><div class="n">{nick}</div><div class="t">{txt}</div></div>'
    else:
        inner = (f'{av}<div style="flex:1"><div class="n">{nick}<i>1 д. · ❤️ автор</i></div><div class="t">{txt}</div></div>'
                 f'<div class="lk">♡<br>{likes}</div>')
    html += f'<div class="c {st}" id="k{i + 1}">{inner}</div>\n'
(D / "cards").mkdir(exist_ok=True)
(D / "cards" / "cards.html").write_text(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{html}</body></html>")
print(len(C))
