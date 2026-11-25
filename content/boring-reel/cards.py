"""Рилс-тренд «Пост: мне скучно…» → «Комменты 💅» (25.11.2026). Карточки-скрины комментов разных стилей,
кривая обрезка как у референса (ref.mp4). python3.13 cards.py && node render.mjs && python3.13 build.py
Каждый коммент — реальная практика/товар из России и СНГ, см. sources.md.
Шрифты: TikTok Sans (fonts/, как в TikTok-референсе), Inter вместо SF Pro для карточек в стиле Instagram.
Карточки верстаются шириной 800 и в build.py увеличиваются до 1080 (крупно, как в референсе)."""
import pathlib
D = pathlib.Path(__file__).parent
# (ник, текст, стиль, лайки)
C = [
    ("nastya.lsk", "детокс-пластыри на стопы с вб. утром чёрные — «шлаки вышли». потом капнула на новый пластырь водой. тоже почернел 🙂", "ig", ""),
    ("_marina.vb", "турмалиновые трусы с магнитами с озона. жду, когда «активируются», третий месяц", "tt", ""),
    ("kseniya.d", "чистка печени по малахову: масло с лимоном и грелка на ночь. утром «вышли камни». потом узнала, что это мыло из того же масла", "ig", ""),
    ("olya_olya", "пила перекись по неумывакину, потому что тётя сказала «это от всего»", "tt2", ""),
    ("lenochka.87", "мама протирала мне лицо мочой от прыщей. уринотерапия, малахов, 2004 год", "ig", ""),
    ("vika.mrrr", "тампон с йогуртом с сахаром от молочницы, потому что на форуме написали «девочки, это спасение» 💀", "tt2", ""),
    ("anyuta_s", "купила на маркетплейсе китайские фитотампоны «от новообразований». в отзывах писали «выходит вся гадость». вышли только деньги", "ig", ""),
    ("dasha.zh", "чистое масло чайного дерева туда, «от запаха». итог: ожог и очень молчаливый гинеколог", "tt", ""),
    ("yulia_kmn", "чеснок. туда. да, туда.", "dark", "24 тыс."),
]
AV = ["#c9a7a0", "#6b5b53", "#d8b4a6", "#2b2b2b", "#a77d6c", "#e3c1b4", "#8a6f66", "#3b3030", "#b98e7c"]
WHEN = ["2 дн.", "5 ч", "1 нед.", "3 дн."]
css = (D / "fonts" / "tt.css").read_text() + """
*{margin:0;padding:0;box-sizing:border-box}body{background:transparent}
.c{width:800px;overflow:hidden}.av{flex:none;border-radius:50%}
.ig{background:#fff;padding:44px 30px 40px;display:flex;gap:22px;align-items:flex-start;font-family:Inter}
.ig .n{font-weight:600;font-size:25px;color:#111}.ig .n i{font-weight:400;font-size:24px;color:#888;font-style:normal;margin-left:10px}
.ig .t{font-weight:400;font-size:30px;line-height:1.32;color:#111;margin-top:6px}.ig .r{font-weight:500;font-size:23px;color:#888;margin-top:12px}
.tt{background:#f8f8fa;padding:54px 34px;display:flex;gap:22px;align-items:center;font-family:TT}
.tt .n{font-weight:600;font-size:25px;color:#8a8b91}.tt .t{font-weight:500;font-size:30px;line-height:1.3;color:#161823;margin-top:4px}
.tt2{background:#fff;padding:40px 30px;display:flex;gap:20px;align-items:center;font-family:TT}
.tt2 .n{font-style:italic;font-weight:400;font-size:22px;color:#aaa}.tt2 .t{font-weight:500;font-size:31px;line-height:1.3;color:#222}
.dark{background:#1f2326;padding:34px 30px 40px;display:flex;gap:22px;align-items:flex-start;color:#fff;font-family:Inter}
.dark .n{font-weight:600;font-size:28px}.dark .n i{font-weight:400;font-size:26px;color:#9aa0a6;font-style:normal;margin-left:10px}
.dark .t{font-weight:400;font-size:36px;line-height:1.3;margin-top:8px}.dark .lk{flex:none;text-align:center;color:#9aa0a6;font-weight:500;font-size:26px;margin-top:20px}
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
