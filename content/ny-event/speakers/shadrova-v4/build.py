"""Шадрова v4 (тест стиля): журнальный — кремовое паспарту, фото в рамке, текст на светлом поле,
заголовки Lora (сериф), текст Montserrat, акцент — винный/бордо. Текст = финал."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D/"fonts.css").read_text() + "@font-face{font-family:'Mont';src:url(fonts3/Montserrat.ttf);font-weight:100 900}"
CREAM, INK, WINE, ROSE = "#F5EFE8", "#2B2320", "#8E2F45", "#E9D3CF"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#888}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;background:{CREAM};color:{INK};font-family:'Mont'}}
.abs{{position:absolute}}
.ph{{position:absolute;left:50px;right:50px;top:50px;border-radius:6px;background-repeat:no-repeat;overflow:hidden}}
.top{{position:absolute;left:50px;right:50px;top:0;height:50px;display:flex;justify-content:space-between;align-items:center;font:500 22px 'Mont';letter-spacing:.14em;text-transform:uppercase;color:#8A7B74}}
.badge{{position:absolute;left:80px;top:80px;background:{WINE};color:#fff;border-radius:999px;padding:14px 30px 14px 16px;display:flex;align-items:center;gap:14px;font:600 32px/1.15 'Mont';box-shadow:0 10px 26px rgba(60,20,30,.3)}}
.badge img{{height:64px}}
.badge small{{display:block;font:400 24px 'Mont';opacity:.85}}
.serif{{font-family:'Lora';font-weight:600}}
.it{{font-family:'Lora';font-style:italic;font-weight:500;color:{WINE}}}
.q{{font:400 42px/1.42 'Mont'}}
.q mark{{background:none;color:{WINE};font-weight:600}}
.foot{{position:absolute;left:50px;right:50px;bottom:22px;display:flex;justify-content:space-between;font:500 22px 'Mont';color:#8A7B74;letter-spacing:.06em}}
ul{{list-style:none}}
ul li{{font:400 32px/1.32 'Mont';padding:14px 0 14px 34px;position:relative;border-bottom:1px solid rgba(43,35,32,.12)}}
ul li:before{{content:'';position:absolute;left:0;top:28px;width:12px;height:12px;border-radius:50%;background:{WINE}}}
.pill{{display:inline-block;border-radius:999px;padding:14px 26px;font:600 30px 'Mont'}}
"""
BADGE='<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
def frame(img,h,size,pos): return f'<div class="ph" style="height:{h}px;background-image:url({img}.jpg);background-size:{size};background-position:{pos}"></div>'
def foot(n): return f'<div class="foot"><span>@ask.the.gyn</span><span>{n} / 6</span></div>'
S=[]
S.append(f'''<div class="s">{frame("p3",820,"1200px auto","-180px -180px")}{BADGE}
 <div class="abs" style="left:80px;right:80px;top:900px">
  <div class="serif" style="font-size:88px;line-height:1">Полина Шадрова</div>
  <div style="margin-top:14px;font:400 32px 'Mont';color:#6E605A">акушер-гинеколог, к.&nbsp;м.&nbsp;н. · @ask.the.gyn</div>
  <div style="margin-top:34px;font:500 46px/1.25 'Mont'">Прививка от&nbsp;ВПЧ — <span class="it" style="font-size:52px">не&nbsp;только для подростков</span></div>
 </div>{foot(1)}</div>''')
Q=[("p1","1750px auto","-420px -470px","— ВПЧ (вирус папилломы человека) — <mark>самая частая инфекция, передающаяся половым путём</mark>: большинство людей встречаются с&nbsp;ним хотя&nbsp;бы раз в&nbsp;жизни.",830),
   ("u_syr","980px auto","0 -220px","— Вакцина защищает от&nbsp;типов вируса, которые <mark>чаще всего вызывают рак шейки матки</mark>.",950),
   ("u_cond","980px auto","0 -80px","— Прививку от&nbsp;ВПЧ рекомендуют делать <mark>в&nbsp;9–14 лет, до&nbsp;начала половой жизни</mark> — девочкам, а&nbsp;во&nbsp;многих странах и&nbsp;мальчикам. Но&nbsp;есть ситуации, когда <mark>она полезна и&nbsp;взрослым</mark>: это стоит обсудить со&nbsp;своим гинекологом.",640)]
for i,(img,sz,pos,q,h) in enumerate(Q):
    S.append(f'''<div class="s">{frame(img,h,sz,pos)}
 <div class="abs" style="left:80px;top:{h+50+40}px;font:600 78px/1 'Lora';color:{WINE}">«</div>
 <div class="abs q" style="left:80px;right:80px;top:{h+50+100}px">{q}</div>{foot(i+2)}</div>''')
S.append(f'''<div class="s">
 <div class="ph" style="left:auto;right:50px;width:420px;height:1250px;background-image:url(p2.jpg);background-size:1050px auto;background-position:-330px -200px"></div>
 <div class="abs" style="left:80px;top:110px;width:520px">
  <div style="font:500 24px 'Mont';letter-spacing:.14em;text-transform:uppercase;color:#8A7B74">Кто разберёт тему</div>
  <div class="serif" style="font-size:78px;line-height:1.02;margin-top:18px">Полина<br>Шадрова</div>
  <div style="margin-top:26px;font:500 33px/1.36 'Mont';color:{WINE}">Врач акушер-гинеколог, кандидат медицинских наук, спикер международных конгрессов.</div>
  <ul style="margin-top:26px">'''+"".join(f"<li>{t}</li>" for t in ["Преподаёт молодым гинекологам","Соавтор просветительского проекта WomenHealth.pro","Автор научных публикаций","Член международных обществ IUSTI, ISSVD, NAWH","Победитель конкурса «Твой ход»","Автор блога «Гинеколог без демагогии»"])+f'''</ul></div>{foot(5)}</div>''')
S.append(f'''<div class="s">{frame("p1","1300px auto","-130px -230px".replace("-230","-260"),) if False else frame("p1",560,"1250px auto","-140px -300px")}
 <div class="abs" style="left:80px;right:80px;top:650px">
  <div class="serif" style="font-size:52px;line-height:1.15">17&nbsp;декабря Полина разберёт вакцину от&nbsp;ВПЧ на&nbsp;<span class="it">новогоднем спешл-шоу</span> Биохакинг-клуба Miranna</div>
  <ul style="margin-top:22px">'''+"".join(f"<li>{t}</li>" for t in ["Кому нужна вакцина","В&nbsp;каком возрасте её ставить","Какую вакцину выбрать и&nbsp;где её сделать"])+f'''</ul>
  <div style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap"><span class="pill" style="background:{WINE};color:#fff">17 декабря · 18:30 МСК</span><span class="pill" style="background:{ROSE};color:{INK}">онлайн, бесплатно</span></div>
  <div style="margin-top:24px;font:600 34px 'Mont'">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div>{foot(6)}</div>''')
html="".join(x.replace('<div class="s"',f'<div id="z{i+1}" class="s"',1) for i,x in enumerate(S))
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{html}</body></html>")
