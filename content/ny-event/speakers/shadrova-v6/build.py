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
.badge{position:absolute;left:0;right:0;top:0;padding:48px 56px 90px;display:flex;align-items:center;gap:18px;color:#fff;font:600 34px/1.2 'Mont';letter-spacing:.06em;text-transform:uppercase;background:linear-gradient(180deg,rgba(18,15,14,.7) 0%,rgba(18,15,14,.35) 60%,rgba(18,15,14,0) 100%);z-index:5}
.badge img{height:74px}
.badge small{display:block;font:500 28px 'Mont';letter-spacing:.04em;text-transform:none;color:#FF9A80;margin-top:6px}
.nick{font:500 34px 'Mont';opacity:.9}
.name{font:700 104px/1 'Mont';letter-spacing:-.01em;text-transform:uppercase}
.role{font:400 38px/1.25 'Mont';opacity:.92}
.q{font:400 44px/1.38 'Mont'}
.q mark{background:none;color:#FF9A80}
.hand{position:absolute;right:60px;bottom:56px;font:500 26px 'Mont';opacity:.75}
.arrow{position:absolute;right:60px;bottom:70px;font:300 90px/1 'Mont'}
.abs{position:absolute}
ul{list-style:none}
ul li{font:400 36px/1.3 'Mont';padding:16px 0 16px 46px;position:relative;border-bottom:1px solid rgba(255,255,255,.15)}
ul li:before{content:'';position:absolute;left:0;top:24px;width:22px;height:22px;border-radius:50%;background:#FF9A80}
"""
BADGE = '<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
def ph(img, size, pos, extra=""):
    return f'<div class="ph" style="background-image:url({img}.jpg);background-size:{size};background-position:{pos};{extra}"></div><div class="gr"></div>'
S = []
S.append(f'''<div class="s" id="z1">{ph("p3","1300px auto","-200px -230px")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:760px">
  <div class="nick">@ask.the.gyn</div>
  <div class="name" style="margin-top:12px">Полина<br>Шадрова</div>
  <div class="role" style="margin-top:22px">акушер-гинеколог, к.&nbsp;м.&nbsp;н.</div>
  <div style="margin-top:26px;font:600 44px/1.25 'Mont';max-width:880px">Прививка от&nbsp;ВПЧ — <span style="color:#FF9A80">не&nbsp;только для подростков</span></div>
 </div><div class="arrow">→</div></div>''')
S.append(f'''<div class="s" id="z2" style="background:#141110">
 <div class="abs" style="left:560px;top:0;width:520px;height:1350px;background:url(p2.jpg) no-repeat;background-size:1150px auto;background-position:-250px -260px"></div>
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(90deg,#141110 0%,#141110 52%,rgba(18,15,14,.6) 62%,rgba(18,15,14,0) 78%),linear-gradient(180deg,rgba(18,15,14,0) 70%,rgba(18,15,14,.85) 100%)"></div>
 <div class="abs" style="left:60px;top:90px;width:590px">
  <div class="nick">@ask.the.gyn</div>
  <div class="name" style="font-size:76px;margin-top:10px">Полина<br>Шадрова</div>
  <div style="margin-top:24px;font:600 36px/1.32 'Mont';color:#FF9A80">Врач акушер-гинеколог, кандидат медицинских наук, спикер международных конгрессов.</div>
 </div>
 <ul class="abs" style="left:60px;top:580px;width:590px"><li style="font-size:32px;padding:16px 0 16px 42px">Преподаёт молодым гинекологам</li><li style="font-size:32px;padding:16px 0 16px 42px">Соавтор просветительского проекта WomenHealth.pro</li><li style="font-size:32px;padding:16px 0 16px 42px">Автор научных публикаций</li><li style="font-size:32px;padding:16px 0 16px 42px">Член международных обществ IUSTI, ISSVD, NAWH</li><li style="font-size:32px;padding:16px 0 16px 42px">Победитель конкурса «Твой ход»</li><li style="font-size:32px;padding:16px 0 16px 42px">Автор блога «Гинеколог без демагогии»</li></ul>
</div>''')
QUOTES = [
 ("p1","1400px auto","-190px -250px","— ВПЧ (вирус папилломы человека) — <mark>самая частая инфекция, передающаяся половым путём</mark>: большинство людей встречаются с&nbsp;ним хотя&nbsp;бы раз в&nbsp;жизни."),
 ("u_syr","1080px auto","0 -150px","— Вакцина защищает от&nbsp;типов вируса, которые <mark>чаще всего вызывают рак шейки матки</mark>."),
 ("u_cond","1080px auto","0 -60px","— Прививку от&nbsp;ВПЧ рекомендуют делать <mark>в&nbsp;9–14 лет, до&nbsp;начала половой жизни</mark> — девочкам, а&nbsp;во&nbsp;многих странах и&nbsp;мальчикам. Но&nbsp;есть ситуации, когда <mark>она полезна и&nbsp;взрослым</mark>: это стоит обсудить со&nbsp;своим гинекологом."),
]
for i,(img,sz,pos,q) in enumerate(QUOTES):
    S.append(f'''<div class="s" id="z{i+3}">{ph(img,sz,pos)}
 <div class="abs q" style="left:60px;right:60px;bottom:120px">{q}</div><div class="hand">@ask.the.gyn</div></div>''')
S.append(f'''<div class="s" id="z6">{ph("p1","1250px auto","-140px -330px")}<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 40%,rgba(18,15,14,.6) 48%,rgba(18,15,14,.93) 58%)"></div>
 <div class="abs" style="left:60px;right:60px;bottom:80px">
  <div style="font:700 52px/1.12 'Mont';letter-spacing:-.01em">17&nbsp;декабря Полина разберёт вакцину от&nbsp;ВПЧ на&nbsp;новогоднем спешл\u2011шоу Биохакинг-клуба Miranna</div>
  <ul style="margin-top:22px">
   <li>Кому нужна вакцина</li>
   <li>В&nbsp;каком возрасте её ставить</li>
   <li>Какую вакцину выбрать и&nbsp;где её сделать</li></ul>
  <div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span style="background:#fff;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">17 декабря · 18:30 МСК</span><span style="background:#FF9A80;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">онлайн, бесплатно</span></div>
  <div style="margin-top:26px;font:600 38px/1.2 'Mont'">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
