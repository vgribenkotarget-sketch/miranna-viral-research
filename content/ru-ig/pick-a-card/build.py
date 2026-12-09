"""RU Instagram · «Вытяни карту» — привычка на 2027 год из 3 саммари Miranna (1080x1350).
Книги: Atomic Habits (James Clear, 18:42) · Tiny Experiments (Anne-Laure Le Cunff, 6:32) · The Let Them Theory (Mel Robbins, 19:49).
python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, CREAM, NAVY, GOLD = "#1D1B19", "#F6F1E8", "#22306E", "#F2C55A"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(rgba(0,0,0,.035) 1px,transparent 1px) 0 0/22px 22px}}
.top{{position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.12em;color:#8A8277}}
.top img{{width:52px;height:52px;border-radius:12px}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.05}}
.abs{{position:absolute}}
.back{{position:absolute;width:290px;height:460px;border-radius:30px;background:{NAVY};border:10px solid #fff;box-shadow:0 26px 44px rgba(30,30,60,.28);overflow:hidden}}
.back:before{{content:'';position:absolute;inset:16px;border:3px solid {GOLD};border-radius:18px}}
.back .n{{position:absolute;left:0;right:0;top:150px;text-align:center;font-family:'Unbounded';font-weight:800;font-size:150px;line-height:1;color:{GOLD}}}
.back img{{position:absolute}}
.face{{position:absolute;border-radius:36px;border:12px solid #fff;box-shadow:0 26px 44px rgba(30,30,60,.22);overflow:hidden}}
.chip{{display:inline-flex;align-items:center;gap:12px;background:{INK};color:#fff;border-radius:999px;padding:14px 26px;font-size:28px;font-weight:600;white-space:nowrap}}
.try{{position:absolute;left:72px;right:72px;background:#fff;border-radius:26px;padding:26px 32px;font-size:32px;line-height:1.35;box-shadow:0 12px 30px rgba(60,40,10,.08)}}
.try b{{display:block;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.12em;color:#8A8277;font-weight:500;margin-bottom:8px}}
.thumb{{position:absolute;border-radius:22px;box-shadow:0 16px 30px rgba(0,0,0,.16);background-size:cover;background-position:center}}
.foot{{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8A8277}}
"""
TOP = '<div class="top"><span>MIRANNA · САММАРИ КНИГ</span><img src="logo.png"></div>'
TOTAL = 5
def page(n, body):
    foot = f'<div class="foot"><span>{"листайте →" if n < TOTAL else "ссылка в шапке профиля"}</span><span>{n}/{TOTAL}</span></div>'
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{TOP}{body}{foot}</body></html>"

def back(n, x, y, rot):
    return f'''<div class="back" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)">
 <img src="ic/crescent_moon_3d.png" style="left:34px;top:34px;width:58px"><img src="ic/star_3d.png" style="right:34px;bottom:34px;width:52px">
 <img src="ic/sparkles_3d.png" style="right:38px;top:40px;width:44px"><div class="n">{n}</div></div>'''

S = {}
S[1] = page(1, f'''
<div class="abs h" style="left:72px;top:150px;width:940px;font-size:84px;white-space:nowrap">Вытяните карту</div>
<div class="abs" style="left:72px;top:290px;width:880px;font-size:44px;line-height:1.3;font-weight:500;color:#3A362F">За&nbsp;ней&nbsp;— ваша привычка на&nbsp;2027&nbsp;год ✨</div>
{back(1, 90, 520, -8)}{back(2, 395, 490, 0)}{back(3, 700, 520, 8)}
<div class="abs" style="left:0;right:0;top:1110px;text-align:center"><span class="chip">Запомните номер и&nbsp;листайте →</span></div>''')

CARDS = [
    (1, "#FFE36B", "seedling_3d.png", "Atomic Habits", "Начните так мало, что&nbsp;невозможно отказаться.",
     "Джеймс Клир: две минуты растяжки лучше часовой тренировки, до&nbsp;которой вы так и&nbsp;не&nbsp;дошли. Повторяйте&nbsp;— и&nbsp;привычка станет частью вас.",
     "Выберите привычку и&nbsp;урежьте её до&nbsp;2&nbsp;минут: одна страница, один подход, один стакан воды.", "i3B1TCRVY_Y", "18:42", "James Clear · Atomic Habits"),
    (2, "#A9D8FF", "test_tube_3d.png", "Tiny Experiments", "Вместо цели&nbsp;— эксперимент на&nbsp;30&nbsp;дней.",
     "Энн-Лор Ле&nbsp;Канфф предлагает не&nbsp;клясться «с&nbsp;понедельника», а&nbsp;проверить: «я&nbsp;буду гулять 20&nbsp;минут в&nbsp;день 30&nbsp;дней». Потом смотрите, что получилось. Не&nbsp;провал, а&nbsp;данные.",
     "Запишите свой эксперимент одной фразой: что, сколько и&nbsp;как долго.", "NQQWUjqL1-4", "6:32", "Anne-Laure Le Cunff · Tiny Experiments"),
    (3, "#FFB3C7", "bird_3d.png", "The Let Them Theory", "Пусть они. А&nbsp;дальше&nbsp;— я.",
     "Мел Роббинс о&nbsp;силах, которые уходят на&nbsp;чужое мнение о&nbsp;наших планах. Отпустите&nbsp;— и&nbsp;потратьте эту энергию на&nbsp;свой следующий шаг.",
     "Поймайте одну мысль «а&nbsp;что подумают», скажите себе «пусть» и&nbsp;сделайте шаг.", "NN_JX_-mB3Y", "19:49", "Mel Robbins · The Let Them Theory"),
]
for n, col, ic, name, head, body, tr, cov, dur, who in CARDS:
    S[n + 1] = page(n + 1, f'''
<div class="face" style="left:72px;top:150px;width:330px;height:470px;background:{col};transform:rotate(-4deg)">
 <div style="position:absolute;left:0;right:0;top:26px;text-align:center;font-family:'JetBrains Mono';font-size:22px;letter-spacing:.16em;color:{INK}">КАРТА {n}</div>
 <img src="ic/{ic}" style="position:absolute;left:55px;top:90px;width:220px">
 <div style="position:absolute;left:20px;right:20px;bottom:30px;text-align:center;font-family:'Unbounded';font-weight:700;font-size:30px;line-height:1.1">{name}</div></div>
<div class="abs h" style="left:450px;top:200px;width:560px;font-size:48px">{head}</div>
<div class="abs" style="left:72px;top:680px;right:72px;font-size:36px;line-height:1.38;font-weight:500;color:#3A362F">{body}</div>
<div class="try" style="top:900px"><b>ПОПРОБУЙТЕ ЗАВТРА</b>{tr}</div>
<div class="thumb" style="left:72px;top:1090px;width:220px;height:124px;background-image:url(covers/{cov}.jpg)"></div>
<div class="abs" style="left:320px;top:1120px"><span class="chip">▶ {dur} · {who}</span></div>''')

S[5] = page(5, f'''
<div class="abs h" style="left:72px;top:160px;width:936px;font-size:84px">Какая карта выпала вам?</div>
<div class="abs" style="left:72px;top:400px;width:900px;font-size:42px;line-height:1.35;font-weight:500;color:#3A362F">Напишите 1, 2 или 3 в&nbsp;комментариях 👇<br>И&nbsp;отправьте подруге, которой<br>нужна карта&nbsp;3&nbsp;😉</div>
<div class="thumb" style="left:72px;top:600px;width:440px;height:248px;background-image:url(covers/i3B1TCRVY_Y.jpg);transform:rotate(-2deg)"></div>
<div class="thumb" style="left:568px;top:600px;width:440px;height:248px;background-image:url(covers/NQQWUjqL1-4.jpg);transform:rotate(2deg)"></div>
<div class="thumb" style="left:320px;top:880px;width:440px;height:248px;background-image:url(covers/NN_JX_-mB3Y.jpg);transform:rotate(-1deg)"></div>
<div class="abs" style="left:0;right:0;top:1170px;text-align:center"><span class="chip">Все 3 саммари&nbsp;— в&nbsp;приложении Miranna</span></div>''')

for n, html in S.items():
    (D / f"slide-{n:02d}.html").write_text(html)
