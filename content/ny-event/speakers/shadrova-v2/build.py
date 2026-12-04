"""Шадрова v2 (тест): тоньше шрифты, больше воздуха, бережная палитра (персик/крем вместо лайма),
слайды 2–4 — без фото: тёплые типографские карточки с 3D-объектами (Fluent Emoji, MIT). Текст = финал v1."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
PEACH, INK, CREAM = "#F2C4AE", "#2A211C", "#F6EEE6"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#999}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text';color:#fff;background:#1C1714}}
.ph{{position:absolute;inset:0;background-repeat:no-repeat}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,23,20,0) 40%,rgba(28,23,20,.7) 62%,rgba(28,23,20,.94) 100%)}}
.abs{{position:absolute}}
.badge{{position:absolute;left:56px;top:54px;display:flex;align-items:center;gap:14px;background:rgba(246,238,230,.92);color:{INK};border-radius:999px;padding:12px 30px 12px 16px;font:600 30px/1.15 'Golos Text';box-shadow:0 10px 30px rgba(0,0,0,.18)}}
.badge img{{height:58px}}
.badge small{{display:block;font:500 24px 'Golos Text';opacity:.75}}
.nick{{font:500 30px 'Golos Text';opacity:.85;letter-spacing:.02em}}
.name{{font:600 104px/.98 'Golos Text';letter-spacing:-.01em;text-transform:uppercase}}
.role{{font:400 36px/1.3 'Golos Text';opacity:.9}}
.hook{{font:500 44px/1.25 'Golos Text'}}
.hook em{{font-style:normal;color:{PEACH}}}
.card{{color:{INK}}}
.card .who{{font:500 28px 'Golos Text';letter-spacing:.06em;text-transform:uppercase;opacity:.6}}
.card .q{{font:500 50px/1.3 'Golos Text'}}
.card .q mark{{background:linear-gradient(transparent 58%,{PEACH} 58%);color:inherit;padding:0 4px}}
.obj{{position:absolute;filter:drop-shadow(0 26px 34px rgba(90,50,30,.22))}}
ul{{list-style:none}}
ul li{{font:400 32px/1.32 'Golos Text';padding:16px 0 16px 38px;position:relative;border-bottom:1px solid rgba(255,255,255,.14)}}
ul li:before{{content:'';position:absolute;left:0;top:30px;width:14px;height:14px;border-radius:50%;background:{PEACH}}}
.pill{{display:inline-block;border-radius:999px;padding:14px 26px;font:500 30px 'Golos Text'}}
"""
BADGE = '<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
def ph(img,size,pos): return f'<div class="ph" style="background-image:url({img}.jpg);background-size:{size};background-position:{pos}"></div><div class="gr"></div>'
def card(bg, n, q, obj, extra=""):
    return f'''<div class="s card" style="background:{bg}">{extra}
 <div class="abs who" style="left:80px;top:90px">Полина Шадрова · акушер-гинеколог</div>
 <div class="abs" style="left:80px;top:150px;width:110px;height:3px;background:{INK};opacity:.25"></div>
 {obj}
 <div class="abs q" style="left:80px;right:80px;bottom:130px">{q}</div>
 <div class="abs" style="right:80px;bottom:60px;font:500 24px 'Golos Text';opacity:.5">@ask.the.gyn · {n}/6</div></div>'''
S=[]
S.append(f'''<div class="s">{ph("p3","1300px auto","-200px -230px")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:780px">
  <div class="nick">@ask.the.gyn</div>
  <div class="name" style="margin-top:14px">Полина<br>Шадрова</div>
  <div class="role" style="margin-top:20px">акушер-гинеколог, к.&nbsp;м.&nbsp;н.</div>
  <div class="hook" style="margin-top:30px">Прививка от&nbsp;ВПЧ — <em>не&nbsp;только для подростков</em></div>
 </div><div class="abs" style="right:60px;bottom:66px;font:300 80px/1 'Golos Text'">→</div></div>''')
S.append(card("radial-gradient(700px 600px at 85% 20%,#F7D9CB,transparent 70%),"+CREAM,2,
 "— ВПЧ (вирус папилломы человека) — <mark>самая частая инфекция, передающаяся половым путём</mark>: большинство людей встречаются с&nbsp;ним хотя&nbsp;бы раз в&nbsp;жизни.",
 '<img class="obj" src="ic/microbe_3d.png" style="right:90px;top:220px;width:360px">'))
S.append(card("radial-gradient(700px 600px at 20% 25%,#F9E7DC,transparent 70%),#F1DCD1",3,
 "— Вакцина защищает от&nbsp;типов вируса, которые <mark>чаще всего вызывают рак шейки матки</mark>.",
 '<img class="obj" src="ic/shield_3d.png" style="left:330px;top:230px;width:420px">'))
S.append(card("radial-gradient(700px 600px at 80% 15%,#F6E2D4,transparent 70%),#EEE4D8",4,
 "— Прививку от&nbsp;ВПЧ рекомендуют делать <mark>в&nbsp;9–14 лет, до&nbsp;начала половой жизни</mark> — девочкам, а&nbsp;во&nbsp;многих странах и&nbsp;мальчикам. Но&nbsp;есть ситуации, когда <mark>она полезна и&nbsp;взрослым</mark>: это стоит обсудить со&nbsp;своим гинекологом.",
 f'<div class="abs" style="left:80px;top:210px;font:600 230px/1 \'Golos Text\';letter-spacing:-.04em;color:{INK}">9–14</div><img class="obj" src="ic/syringe_3d.png" style="right:80px;top:200px;width:250px;transform:rotate(18deg)">').replace('font:500 50px/1.3','font:500 44px/1.3'))
S.append(f'''<div class="s" style="background:#1C1714">
 <div class="abs" style="left:560px;top:0;width:520px;height:1350px;background:url(p2.jpg) no-repeat;background-size:1150px auto;background-position:-250px -260px"></div>
 <div class="abs" style="inset:0;background:linear-gradient(90deg,#1C1714 0%,#1C1714 52%,rgba(28,23,20,.55) 62%,rgba(28,23,20,0) 78%)"></div>
 <div class="abs" style="left:60px;top:100px;width:590px">
  <div class="nick">@ask.the.gyn</div>
  <div class="name" style="font-size:80px;margin-top:12px">Полина<br>Шадрова</div>
  <div style="margin-top:28px;font:500 36px/1.35 'Golos Text';color:{PEACH}">Врач акушер-гинеколог, кандидат медицинских наук, спикер международных конгрессов.</div>
 </div>
 <ul class="abs" style="left:60px;top:600px;width:590px">'''+"".join(f"<li>{t}</li>" for t in ["Преподаёт молодым гинекологам","Соавтор просветительского проекта WomenHealth.pro","Автор научных публикаций","Член международных обществ IUSTI, ISSVD, NAWH","Победитель конкурса «Твой ход»","Автор блога «Гинеколог без демагогии»"])+'''</ul></div>''')
S.append(f'''<div class="s">{ph("p1","1250px auto","-140px -330px")}
 <div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(28,23,20,0) 36%,rgba(28,23,20,.55) 46%,rgba(28,23,20,.92) 60%)"></div>
 <div class="abs" style="left:60px;right:60px;bottom:80px">
  <div style="font:600 54px/1.15 'Golos Text'">17&nbsp;декабря Полина разберёт вакцину от&nbsp;ВПЧ на&nbsp;новогоднем спешл‑шоу Биохакинг-клуба Miranna</div>
  <ul style="margin-top:22px">'''+"".join(f"<li>{t}</li>" for t in ["Кому нужна вакцина","В&nbsp;каком возрасте её ставить","Какую вакцину выбрать и&nbsp;где её сделать"])+f'''</ul>
  <div style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap"><span class="pill" style="background:{CREAM};color:{INK}">17 декабря · 18:30 МСК</span><span class="pill" style="background:{PEACH};color:{INK}">онлайн, бесплатно</span></div>
  <div style="margin-top:28px;font:500 38px 'Golos Text'">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
html="".join(s.replace('<div class="s','<div id="z%d" class="s'%(i+1),1) for i,s in enumerate(S))
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{html}</body></html>")
