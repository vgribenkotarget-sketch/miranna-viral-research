"""Коллаб-карусель со спикером: Полина Шадрова (@ask.the.gyn). 1080x1350, стиль «подкаст-кадр»: фото на весь слайд, тёмный градиент, белый текст, лаймовые акценты.
Плашка «Спикер новогоднего спешл-шоу · 17 декабря» — на каждом слайде. Фото: из папки спикера (низ с ИИ-меткой обрезан)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = "@font-face{font-family:'Mont';src:url(fonts3/Montserrat.ttf);font-weight:100 900}"
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{background:#222}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Mont';color:#fff;background:#141110}
.ph{position:absolute;inset:0;background-repeat:no-repeat}
.gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 0%,rgba(18,15,14,0) 52%,rgba(18,15,14,.7) 68%,rgba(18,15,14,.93) 82%,rgba(18,15,14,.97) 100%)}
.badge{position:absolute;left:0;right:0;top:0;padding:44px 56px 40px;display:flex;align-items:center;gap:18px;color:#fff;font:600 34px/1.2 'Mont';letter-spacing:.06em;text-transform:uppercase;background:linear-gradient(180deg,rgba(18,15,14,.45) 0%,rgba(18,15,14,.15) 70%,rgba(18,15,14,0) 100%);z-index:5}
.badge img{height:74px}
.badge small{display:block;font:500 28px 'Mont';letter-spacing:.04em;text-transform:none;color:#FFB877;margin-top:6px}
.nick{font:500 34px 'Mont';opacity:.9}
.name{font:700 104px/1 'Mont';letter-spacing:-.01em;text-transform:uppercase}
.role{font:400 38px/1.25 'Mont';opacity:.92}
.q{font:400 44px/1.38 'Mont'}
.q mark{background:none;color:#FFB877}
.hand{position:absolute;right:60px;bottom:56px;font:500 26px 'Mont';opacity:.75}
.arrow{position:absolute;right:60px;bottom:70px;font:300 90px/1 'Mont'}
.abs{position:absolute}
ul{list-style:none}
ul li{font:400 36px/1.3 'Mont';padding:16px 0 16px 46px;position:relative;border-bottom:1px solid rgba(255,255,255,.15)}
ul li:before{content:'';position:absolute;left:0;top:24px;width:22px;height:22px;border-radius:50%;background:#FFB877}
"""
BADGE = '<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
def ph(img, size, pos, extra=""):
    return f'<div class="ph" style="background-image:url({img}.jpg);background-size:{size};background-position:{pos};{extra}"></div><div class="gr"></div>'
S = []
S.append(f'''<div class="s" id="z1">{ph("p3pad","2200px auto","-680px -560px")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:760px">
  <div class="nick">@dr.ekaterinakim</div>
  <div class="name" style="margin-top:12px">Екатерина<br>Ким</div>
  <div class="role" style="margin-top:22px">эндокринолог, диетолог, к.&nbsp;м.&nbsp;н.</div>
  <div style="margin-top:26px;font:600 44px/1.25 'Mont';max-width:900px">Оземпик — хит года. <span style="color:#FFB877">Что о&nbsp;нём важно знать женщинам</span></div>
 </div><div class="arrow">→</div></div>''')
S.append(f'''<div class="s" id="z2" style="background:#141110">
 <div class="abs" style="left:560px;top:0;width:520px;height:1350px;background:url(p3pad.jpg) no-repeat;background-size:2300px auto;background-position:-870px -800px"></div>
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(90deg,#141110 0%,#141110 52%,rgba(18,15,14,.6) 62%,rgba(18,15,14,0) 78%),linear-gradient(180deg,rgba(18,15,14,0) 70%,rgba(18,15,14,.85) 100%)"></div>
 <div class="abs" style="left:60px;top:0;bottom:0;width:560px;display:flex;flex-direction:column;justify-content:center"><div>
  <div class="nick">@dr.ekaterinakim</div>
  <div class="name" style="font-size:76px;margin-top:10px">Екатерина<br>Ким</div>
  <div style="margin-top:24px;font:600 36px/1.32 'Mont';color:#FFB877">Врач-эндокринолог,<br>диетолог, кандидат<br>медицинских наук.</div>
 </div>
 <ul style="margin-top:44px;width:560px"><li style="font-size:30px;padding:12px 0 12px 42px">Красный диплом Сеченовского университета</li><li style="font-size:30px;padding:12px 0 12px 42px">Ординатура и&nbsp;аспирантура в&nbsp;НМИЦ эндокринологии им.&nbsp;академика И.&nbsp;И.&nbsp;Дедова</li><li style="font-size:30px;padding:12px 0 12px 42px">Бо́льшая часть практики&nbsp;— лечение ожирения</li><li style="font-size:30px;padding:12px 0 12px 42px">Обучает врачей, спикер медицинских конгрессов</li><li style="font-size:30px;padding:12px 0 12px 42px">Соавтор научных работ в&nbsp;российских и&nbsp;международных журналах</li><li style="font-size:30px;padding:12px 0 12px 42px">Автор телеграм-канала «Карманный эндокринолог»</li></ul>
 </div></div>''')
QUOTES = [
 ("p1","1300px auto","-110px 0","— Препараты вроде Оземпика — это <mark>лекарства с&nbsp;показаниями</mark>, а&nbsp;не&nbsp;модный способ быстро сбросить пару килограммов."),
 ("s_pen","1080px auto","0 -110px","— Их назначает врач после обследования. <mark>Подбирать дозу по&nbsp;советам из&nbsp;соцсетей</mark> — плохая идея."),
 ("s_gym","1080px auto","0 -40px","— Лекарство не&nbsp;отменяет основы: <mark>питание, движение и&nbsp;сон</mark> всё равно работают на&nbsp;результат."),
 ("p2","1500px auto","-200px -60px","— Если вы <mark>планируете беременность</mark>, скажите об&nbsp;этом врачу заранее: это важно при таком лечении."),
]
for i,(img,sz,pos,q) in enumerate(QUOTES):
    S.append(f'''<div class="s" id="z{i+3}">{ph(img,sz,pos)}
 <div class="abs q" style="left:60px;right:60px;bottom:120px">{q}</div><div class="hand">@dr.ekaterinakim</div></div>''')
S.append(f'''<div class="s" id="z7">{ph("p1","1250px auto","-85px 0")}<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 34%,rgba(18,15,14,.6) 44%,rgba(18,15,14,.93) 56%)"></div>
 <div class="abs" style="left:60px;right:60px;bottom:80px">
  <div style="font:700 52px/1.12 'Mont';letter-spacing:-.01em">17&nbsp;декабря Екатерина разберёт Оземпик и&nbsp;аналоги на&nbsp;новогоднем спешл\u2011шоу Биохакинг-клуба Miranna</div>
  <ul style="margin-top:22px">
   <li>Что важно знать женщинам о&nbsp;препаратах для снижения веса</li>
   <li>Как быть с&nbsp;планированием беременности</li>
   <li>Что стоит за&nbsp;модой на&nbsp;«микродозинг»</li></ul>
  <div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span style="background:#fff;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">17 декабря · 18:30 МСК</span><span style="background:#FFB877;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">онлайн, бесплатно</span></div>
  <div style="margin-top:26px;font:600 38px/1.2 'Mont'">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
