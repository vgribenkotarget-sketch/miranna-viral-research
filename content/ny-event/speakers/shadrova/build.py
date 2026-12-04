"""Коллаб-карусель со спикером: Полина Шадрова (@ask.the.gyn). 1080x1350, стиль «подкаст-кадр»: фото на весь слайд, тёмный градиент, белый текст, лаймовые акценты.
Плашка «Спикер новогоднего спешл-шоу · 17 декабря» — на каждом слайде. Фото: из папки спикера (низ с ИИ-меткой обрезан)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{background:#222}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text';color:#fff;background:#2B2622}
.ph{position:absolute;inset:0;background-repeat:no-repeat}
.gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,14,.12) 0%,rgba(20,16,14,0) 18%,rgba(20,16,14,0) 42%,rgba(20,16,14,.82) 68%,rgba(20,16,14,.96) 100%)}
.badge{position:absolute;left:50px;top:50px;display:flex;align-items:center;gap:16px;background:#D4FF3A;color:#14151C;border-radius:36px;padding:16px 34px 16px 18px;font:800 38px/1.1 Unbounded;border:4px solid #fff;letter-spacing:-.02em;box-shadow:0 12px 30px rgba(0,0,0,.35);z-index:5}
.badge img{height:92px}
.badge small{display:block;font:700 30px 'Golos Text';letter-spacing:0;margin-top:2px}
.nick{font:600 34px 'Golos Text';opacity:.9}
.name{font:800 112px/.95 Unbounded;letter-spacing:-.04em;text-transform:uppercase}
.role{font:500 40px/1.25 'Golos Text';opacity:.92}
.q{font:600 46px/1.3 'Golos Text'}
.q mark{background:none;color:#D4FF3A}
.hand{position:absolute;right:60px;bottom:56px;font:500 26px 'Golos Text';opacity:.75}
.arrow{position:absolute;right:60px;bottom:70px;font:300 90px/1 'Golos Text'}
.abs{position:absolute}
ul{list-style:none}
ul li{font:500 36px/1.3 'Golos Text';padding:16px 0 16px 46px;position:relative;border-bottom:1px solid rgba(255,255,255,.15)}
ul li:before{content:'';position:absolute;left:0;top:24px;width:22px;height:22px;border-radius:50%;background:#D4FF3A}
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
  <div style="margin-top:26px;font:700 46px/1.22 'Golos Text';max-width:880px">Прививка от&nbsp;ВПЧ — <span style="color:#D4FF3A">не&nbsp;только для подростков</span></div>
 </div><div class="arrow">→</div></div>''')
S.append(f'''<div class="s" id="z2" style="background:#15110E">
 <div class="abs" style="left:560px;top:0;width:520px;height:1350px;background:url(p2.jpg) no-repeat;background-size:1150px auto;background-position:-330px -260px"></div>
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(90deg,#15110E 0%,#15110E 52%,rgba(21,17,14,.6) 62%,rgba(21,17,14,0) 78%),linear-gradient(180deg,rgba(21,17,14,0) 70%,rgba(21,17,14,.85) 100%)"></div>
 <div class="abs" style="left:60px;top:70px;width:580px">
  <div class="nick">@ask.the.gyn</div>
  <div class="name" style="font-size:76px;margin-top:10px">Полина<br>Шадрова</div>
  <div style="margin-top:16px;font:500 32px/1.3 'Golos Text';opacity:.9">врач акушер-гинеколог</div>
  <div style="margin-top:20px;font:700 34px/1.28 'Golos Text';color:#D4FF3A">Автор медицинских проектов для девушек и&nbsp;гинекологов</div>
 </div>
 <div class="abs" style="left:60px;top:520px;display:flex;gap:12px"><div style="background:#D4FF3A;color:#14151C;border-radius:22px;padding:16px 18px;width:186px"><div style="font:800 40px/1 Unbounded;letter-spacing:-.03em">к.м.н.</div><div style="font:600 21px/1.2 'Golos Text';margin-top:8px">кандидат медицинских наук</div></div><div style="background:#D4FF3A;color:#14151C;border-radius:22px;padding:16px 18px;width:186px"><div style="font:800 40px/1 Unbounded;letter-spacing:-.03em">200+</div><div style="font:600 21px/1.2 'Golos Text';margin-top:8px">спокойных беременностей с&nbsp;её ведением</div></div><div style="background:#D4FF3A;color:#14151C;border-radius:22px;padding:16px 18px;width:186px"><div style="font:800 40px/1 Unbounded;letter-spacing:-.03em">18,9K</div><div style="font:600 21px/1.2 'Golos Text';margin-top:8px">читают её&nbsp;блог</div></div></div>
 <ul class="abs" style="left:60px;top:735px;width:600px"><li style="font-size:26px;padding:10px 0 10px 40px">Учит коллег: «Академия амбулаторной гинекологии» — курс для гинекологов</li><li style="font-size:26px;padding:10px 0 10px 40px">Соавтор просветительского проекта WomenHealth.pro: 30+ бесплатных лекций для врачей</li><li style="font-size:26px;padding:10px 0 10px 40px">11 научных публикаций, докладчик российских и&nbsp;международных конгрессов</li><li style="font-size:26px;padding:10px 0 10px 40px">Член международных обществ IUSTI, ISSVD, NAWH</li><li style="font-size:26px;padding:10px 0 10px 40px">Ведёт приём в&nbsp;«Медицинском центре доктора Александровского»</li><li style="font-size:26px;padding:10px 0 10px 40px">Победитель конкурса «Твой ход»</li></ul>
</div>''')
QUOTES = [
 ("p1","1400px auto","-190px -250px","— ВПЧ (вирус папилломы человека) — <mark>самая частая инфекция, передающаяся половым путём</mark>: большинство людей встречаются с&nbsp;ним хотя&nbsp;бы раз в&nbsp;жизни."),
 ("p2","1500px auto","-230px -280px","— Вакцина защищает от&nbsp;типов вируса, которые <mark>чаще всего вызывают рак шейки матки</mark>."),
 ("p3","1500px auto","-340px -280px","— Прививку от&nbsp;ВПЧ рекомендуют делать <mark>в&nbsp;9–14 лет, до&nbsp;начала половой жизни</mark> — девочкам, а&nbsp;во&nbsp;многих странах и&nbsp;мальчикам. Но&nbsp;есть ситуации, когда <mark>она полезна и&nbsp;взрослым</mark>: это стоит обсудить со&nbsp;своим гинекологом."),
]
for i,(img,sz,pos,q) in enumerate(QUOTES):
    S.append(f'''<div class="s" id="z{i+3}">{ph(img,sz,pos)}
 <div class="abs q" style="left:60px;right:60px;bottom:120px">{q}</div><div class="hand">@ask.the.gyn</div></div>''')
S.append(f'''<div class="s" id="z6">{ph("p2","1300px auto","-110px -230px","filter:brightness(.92)")}<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(20,16,14,0) 30%,rgba(20,16,14,.75) 42%,rgba(20,16,14,.95) 58%)"></div>
 <div class="abs" style="left:60px;right:60px;bottom:80px">
  <div style="font:800 54px/1.08 Unbounded;letter-spacing:-.03em">17&nbsp;декабря Полина разберёт вакцину от&nbsp;ВПЧ на&nbsp;новогоднем спешл\u2011шоу Биохакинг-клуба Miranna</div>
  <ul style="margin-top:22px">
   <li>Кому нужна вакцина</li>
   <li>В&nbsp;каком возрасте её ставить</li>
   <li>Какую вакцину выбрать и&nbsp;где её сделать</li></ul>
  <div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span style="background:#fff;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Golos Text'">17 декабря · 18:30 МСК</span><span style="background:#D4FF3A;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Golos Text'">онлайн, бесплатно</span></div>
  <div style="margin-top:26px;font:800 40px/1.15 Unbounded;letter-spacing:-.02em">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
