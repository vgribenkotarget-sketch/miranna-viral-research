"""Сторис 09.11 к рилсу-ответу Ангелины (соавторство) — стиль «кинотеатр»: тёмный зал, розовый неон, билет.
1 — фон под репост рилса (рилс ставится в рамку-экран). 2 — опрос. 3 — билет на встречу 12.11 + ссылка.
Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=kino"""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
PINK, INK, CREAM = "#FF3D7F", "#0E0B12", "#FFF4E6"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(90% 50% at 50% 0%,#3A1030 0%,{INK} 60%)}}
.seats{{position:absolute;left:0;right:0;bottom:0;height:300px;background:
 radial-gradient(60px 70px at 60px 120px,#2A0E1E 98%,transparent) 0 0/120px 300px repeat-x}}
.wrap{{position:absolute;left:80px;right:80px;top:250px}}
.lab{{font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.16em;text-transform:uppercase;color:{PINK}}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.05}}
.neon{{color:#fff;text-shadow:0 0 12px {PINK},0 0 34px {PINK}}}
.emo{{font-family:'Noto Color Emoji'}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1;color:{PINK}}}
.logo{{position:absolute;right:80px;top:120px;width:64px;height:64px;border-radius:16px}}
.screen{{position:absolute;left:180px;right:180px;top:560px;height:1000px;border:4px dashed rgba(255,61,127,.55);border-radius:36px;
 box-shadow:0 0 80px rgba(255,61,127,.25) inset;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.35);font-size:32px;text-align:center}}
.ticket{{position:absolute;left:90px;right:110px;top:520px;background:{CREAM};color:{INK};border-radius:30px;display:flex;overflow:hidden;
 box-shadow:0 30px 80px rgba(255,61,127,.35);transform:rotate(-2deg)}}
.ticket .main{{flex:1;padding:44px 44px 40px}}
.ticket .stub{{width:210px;border-left:5px dashed rgba(14,11,18,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:#FFE3EC}}
.row{{display:flex;gap:30px;margin-top:26px}}
.cell .k{{font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:#8A7F8C}}
.cell .v{{font-size:36px;font-weight:800;margin-top:6px}}
"""
LOGO = '<img class="logo" src="logo.png">'


def page(body):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}{LOGO}</body></html>"


S = {}
S[1] = page(f"""<div class="wrap" style="top:240px">
 <div class="lab">Сегодня на экране</div>
 <div class="h neon" style="font-size:72px;margin-top:20px">Врач-сeксолог смотрит «Плохую девочку» <span class="emo">🍿</span></div>
</div>
<div class="screen"></div>
<div class="hand" style="position:absolute;left:0;right:0;top:1600px;text-align:center;font-size:72px">норм или стрём? ответ в видео ↑</div>
<div class="seats"></div>""")

S[2] = page(f"""<div class="wrap">
 <div class="lab">Пока идут титры</div>
 <div class="h" style="font-size:88px;margin-top:24px">Где ваш мозг в последний раз запомнил <span class="neon">«было хорошо»</span>?</div>
 <div class="emo" style="font-size:150px;margin-top:60px">🧠<span style="font-size:110px">✨</span></div>
</div>
<div class="seats"></div>""")

S[3] = page(f"""<div class="wrap" style="top:240px">
 <div class="lab">Следующий сеанс</div>
 <div class="h neon" style="font-size:76px;margin-top:20px">Через 3 дня — разбор целиком</div>
</div>
<div class="ticket">
 <div class="main">
  <div class="cell"><div class="k">Онлайн-встреча Биохакинг-клуба Miranna</div></div>
  <div class="h" style="font-size:58px;margin-top:16px;color:{INK}">Я тебя люблю, но сeкса не хочу</div>
  <div style="display:flex;gap:24px;align-items:center;margin-top:30px">
   <img src="angelina-big.jpg" style="width:120px;height:120px;border-radius:50%;object-fit:cover;border:5px solid {PINK}">
   <div style="font-size:30px;line-height:1.3"><b>Ангелина Прыткова</b><br>врач-сeксолог</div>
  </div>
  <div class="row"><div class="cell"><div class="k">Дата</div><div class="v">12 ноября</div></div>
   <div class="cell"><div class="k">Начало</div><div class="v">18:30 МСК</div></div>
   <div class="cell"><div class="k">Зал</div><div class="v">Zoom</div></div></div>
  <div class="row"><div class="cell"><div class="k">Место</div><div class="v">любое</div></div>
   <div class="cell"><div class="k">Вопросы</div><div class="v">анонимно</div></div>
   <div class="cell"><div class="k">Запись</div><div class="v">остаётся</div></div></div>
 </div>
 <div class="stub"><div class="emo" style="font-size:80px">🎟️</div><div style="font-family:'JetBrains Mono';font-size:22px;letter-spacing:.12em;color:#8A7F8C;writing-mode:vertical-rl;transform:rotate(180deg)">ВХОДНОЙ · 12.11</div></div>
</div>
<div class="hand" style="position:absolute;left:0;right:0;top:1500px;text-align:center;font-size:76px">взять билет ↓</div>
<div class="seats"></div>""")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
