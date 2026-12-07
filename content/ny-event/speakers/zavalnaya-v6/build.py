"""Коллаб-карусель: Оксана Завальная (@zav_doc), СПКЯ. Финальный стиль (как Шадрова/Ким v6), акцент — мягкий голубой.
Порядок: обложка → 3 цитаты (сток s1–s3, пока нет — тёмная карточка) → био → финал."""
import pathlib, os
SET = os.environ.get("SET","s")
D = pathlib.Path(__file__).parent
AC = "#A9C4FF"
FONTS = "@font-face{font-family:'Mont';src:url(fonts3/Montserrat.ttf);font-weight:100 900}"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#222}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Mont';color:#fff;background:#141110}}
.ph{{position:absolute;inset:0;background-repeat:no-repeat}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 0%,rgba(18,15,14,0) 52%,rgba(18,15,14,.7) 68%,rgba(18,15,14,.93) 82%,rgba(18,15,14,.97) 100%)}}
.badge{{position:absolute;left:0;right:0;top:0;padding:44px 56px 40px;display:flex;align-items:center;gap:18px;color:#fff;font:600 34px/1.2 'Mont';letter-spacing:.06em;text-transform:uppercase;background:linear-gradient(180deg,rgba(18,15,14,.45) 0%,rgba(18,15,14,.15) 70%,rgba(18,15,14,0) 100%);z-index:5}}
.badge img{{height:74px}}
.badge small{{display:block;font:500 28px 'Mont';letter-spacing:.04em;text-transform:none;color:{AC};margin-top:6px}}
.nick{{font:500 34px 'Mont';opacity:.9}}
.name{{font:700 104px/1 'Mont';letter-spacing:-.01em;text-transform:uppercase}}
.role{{font:400 38px/1.25 'Mont';opacity:.92}}
.q{{font:400 44px/1.38 'Mont'}}
.q mark{{background:none;color:{AC}}}
.hand{{position:absolute;right:60px;bottom:56px;font:500 26px 'Mont';opacity:.75}}
.arrow{{position:absolute;right:60px;bottom:70px;font:300 90px/1 'Mont'}}
.abs{{position:absolute}}
ul{{list-style:none}}
ul li{{font:400 36px/1.3 'Mont';padding:16px 0 16px 46px;position:relative;border-bottom:1px solid rgba(255,255,255,.15)}}
ul li:before{{content:'';position:absolute;left:0;margin-top:calc(.65em - 11px);width:22px;height:22px;border-radius:50%;background:{AC}}}
"""
BADGE = '<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
NICK = "@zav_doc"
def ph(img, size, pos):
    return f'<div class="ph" style="background-image:url({img});background-size:{size};background-position:{pos}"></div><div class="gr"></div>'
S = []
# 1 обложка
S.append(f'''<div class="s" id="z1">{ph("p3.jpg","1300px auto","-150px -360px")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:800px">
  <div class="nick">{NICK}</div>
  <div class="name" style="margin-top:12px">Оксана<br>Завальная</div>
  <div class="role" style="margin-top:22px">врач-эндокринолог</div>
  <div style="margin-top:26px;font:600 44px/1.25 'Mont';max-width:940px">СПКЯ больше не&nbsp;СПКЯ. <span style="color:{AC}">Что изменилось и&nbsp;что это значит для&nbsp;нас</span></div>
 </div><div class="arrow">→</div></div>''')
# 2–4 цитаты
QUOTES = [
 ("s1","— СПКЯ, синдром поликистозных яичников, переименовали в&nbsp;<mark>PMOS&nbsp;— полиэндокринный метаболический синдром яичников</mark>. Старое название путало: многие думали, что дело в&nbsp;кистах. На&nbsp;самом деле это нарушение гормонов и&nbsp;обмена веществ, которое затрагивает весь организм, а&nbsp;не&nbsp;только яичники."),
 ("s2","— СПКЯ есть примерно у&nbsp;<mark>каждой восьмой женщины</mark>, но&nbsp;многие годами о&nbsp;нём не&nbsp;знают. Он влияет не&nbsp;только на&nbsp;беременность, но&nbsp;и&nbsp;на&nbsp;вес, сахар в&nbsp;крови и&nbsp;здоровье в&nbsp;целом."),
 ("s3","— Повод прийти к&nbsp;эндокринологу: <mark>нерегулярный цикл, акне, лишние волосы, вес, который трудно сдвинуть</mark>."),
]
for i,(img,q) in enumerate(QUOTES):
    img = SET + img[1:]
    f = D/f"{img}.jpg"
    bg = ph(f"{img}.jpg",*(("1150px auto","-35px -190px") if img=="c1" else ("cover","center")))+('<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 49%,rgba(18,15,14,.3) 53%,rgba(18,15,14,.6) 57%,rgba(18,15,14,.85) 62%)"></div>' if img=='c1' else '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 36%,rgba(18,15,14,.55) 50%,rgba(18,15,14,.8) 60%)"></div>') if f.exists() else f'<div class="abs" style="inset:0;background:radial-gradient(70% 50% at 80% 20%,rgba(169,196,255,.22),transparent 70%),radial-gradient(60% 40% at 10% 90%,rgba(169,196,255,.12),transparent 70%),#17181C"></div>'
    S.append(f'''<div class="s" id="z{i+2}">{bg}
 <div class="abs q" style="left:60px;right:60px;bottom:120px">{q}</div><div class="hand">{NICK}</div></div>''')
# 5 био
S.append(f'''<div class="s" id="z5" style="background:#141110">
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:url(p1.jpg) no-repeat;background-size:1040px auto;background-position:385px 0"></div>
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(90deg,#141110 0%,#141110 40%,rgba(20,17,16,.95) 44%,rgba(20,17,16,.86) 48%,rgba(20,17,16,.72) 52%,rgba(20,17,16,.54) 56%,rgba(20,17,16,.34) 60%,rgba(20,17,16,.16) 63%,rgba(20,17,16,.05) 65.5%,rgba(20,17,16,0) 67%),linear-gradient(180deg,rgba(18,15,14,0) 70%,rgba(18,15,14,.85) 100%)"></div>
 <div class="abs" style="left:60px;top:0;bottom:0;width:560px;display:flex;flex-direction:column;justify-content:center"><div>
  <div class="nick">{NICK}</div>
  <div class="name" style="font-size:72px;margin-top:10px">Оксана<br>Завальная</div>
  <div style="margin-top:24px;font:600 36px/1.32 'Mont';color:{AC}">Врач-эндокринолог</div>
 </div>
 <ul style="margin-top:50px;width:510px"><li style="font-size:31px;padding:15px 0 15px 42px">Участница Международного конгресса эндокринологии ICE&nbsp;2026 в&nbsp;Киото</li><li style="font-size:31px;padding:15px 0 15px 42px">Преподаватель «Школы молодого эндокринолога»</li><li style="font-size:31px;padding:15px 0 15px 42px">Сертифицированный преподаватель «Школы диабета и&nbsp;ожирения»</li><li style="font-size:31px;padding:15px 0 15px 42px">Особое направление&nbsp;— женское гормональное здоровье</li></ul>
 </div></div>''')
# 6 финал
S.append(f'''<div class="s" id="z6">{ph("p2.jpg","1080px auto","0 -250px")}<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 34%,rgba(18,15,14,.6) 44%,rgba(18,15,14,.93) 56%)"></div>
 <div class="abs" style="left:60px;right:60px;bottom:80px">
  <div style="font:700 52px/1.12 'Mont';letter-spacing:-.01em">17&nbsp;декабря Оксана разберёт СПКЯ<br>на&nbsp;новогоднем спешл‑шоу&nbsp;Miranna</div>
  <ul style="margin-top:22px">
   <li>Почему СПКЯ переименовали и&nbsp;что это меняет</li>
   <li>Какие симптомы&nbsp;— повод прийти к&nbsp;эндокринологу</li>
   <li>Как СПКЯ связан с&nbsp;весом и&nbsp;обменом веществ</li></ul>
  <div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span style="background:#fff;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">17 декабря · 18:30 МСК</span><span style="background:{AC};color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">онлайн, бесплатно</span></div>
  <div style="margin-top:26px;font:600 38px/1.2 'Mont'">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
(D/("carousel.html" if SET=="s" else f"carousel-{SET}.html")).write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
