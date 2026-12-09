"""Рилс «Пост: расскажите самую упоротую историю с первого раза в тренажёрке» → «Комменты 💅» (25.11.2026), без Веры. Карточки-скрины комментов разных стилей,
кривая обрезка как у референса (ref.mp4). python3.13 cards.py && node render.mjs && python3.13 build.py
Каждый коммент — пересказ реальной истории, см. stories.md.
Шрифты: TikTok Sans (fonts/, как в TikTok-референсе), Inter вместо SF Pro для карточек в стиле Instagram.
Карточки верстаются шириной 800 и в build.py увеличиваются до 1080 (крупно, как в референсе)."""
import pathlib
D = pathlib.Path(__file__).parent
# (ник, текст, стиль, лайки)
C = [  # [в] — придумано, [р] — пересказ реальной истории (stories.md)
    ("nastya.lsk", "первая тренировка. нажала на дорожке 16 вместо 6. дорожка осталась, я — нет", "ig", ""),  # в
    ("_marina.vb", "качаю пресс, мужик пристал с разговором. я замерла. он: «глухонемая, что ли?» я: «да». он ушёл", "tt", ""),  # р
    ("kseniya.d", "тренер спросил, есть ли у меня травмы. я сказала «моральные». он записал", "ig", ""),  # в
    ("olya_olya", "10 минут прикладывала браслет к шкафчику, он не открывался. это был чужой шкафчик. хозяйка стояла рядом голая и молча смотрела", "tt2", ""),  # в
    ("lenochka.87", "телефон упал на дорожку и с «дзынь» провалился внутрь. менеджер разбирал тренажёр. я ушла из зала навсегда", "ig", ""),  # р
    ("vika.mrrr", "выложила сторис с первой тренировки. на фоне в зеркале мужик делал выпады в одних трусах. заметила через 3 часа и 400 просмотров", "tt2", ""),  # в
    ("anyuta_s", "первый абонемент в жизни. повторила за соседом упражнение на руки. 10 минут крутила педали руками на глазах у всего зала. это был тренажёр для ног", "ig", ""),  # р
    ("dasha.zh", "хотела выглядеть уверенно. уверенно подошла, уверенно села на тренажёр задом наперёд и уверенно сделала три подхода", "tt", ""),  # в
    ("yulia_kmn", "упала с дорожки в полном зале. и шорты тоже упали", "dark", "31 тыс."),  # р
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
