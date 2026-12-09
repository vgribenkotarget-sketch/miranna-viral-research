"""Коллаб-карусель: Анна Марон (@doctor_maron), «Реабилитация года» — МГТ в менопаузе.
Стиль как Ким/Шадрова/Завальная v6, акцент — мягкий лавандовый.
Прямых цитат спикера нет → слайды 2–4 = вопросы, которые она разберёт (не цитаты).
Регалии — только из био-документа спикера."""
import pathlib
D = pathlib.Path(__file__).parent
AC = "#CDB8FF"
FONTS = "@font-face{font-family:'Mont';src:url(fonts3/Montserrat.ttf);font-weight:100 900}"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#222}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Mont';color:#fff;background:#141110}}
.ph{{position:absolute;inset:0;background-repeat:no-repeat}}
.gr{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 0%,rgba(18,15,14,0) 50%,rgba(18,15,14,.35) 56%,rgba(18,15,14,.7) 64%,rgba(18,15,14,.9) 76%,rgba(18,15,14,.97) 100%)}}
.badge{{position:absolute;left:0;right:0;top:0;padding:44px 56px 40px;display:flex;align-items:center;gap:18px;color:#fff;font:600 34px/1.2 'Mont';letter-spacing:.06em;text-transform:uppercase;background:linear-gradient(180deg,rgba(18,15,14,.5) 0%,rgba(18,15,14,.2) 70%,rgba(18,15,14,0) 100%);z-index:5}}
.badge img{{height:74px}}
.badge small{{display:block;font:500 28px 'Mont';letter-spacing:.04em;text-transform:none;color:{AC};margin-top:6px}}
.nick{{font:500 34px 'Mont';opacity:.9}}
.name{{font:700 104px/1 'Mont';letter-spacing:-.01em;text-transform:uppercase}}
.role{{font:400 38px/1.25 'Mont';opacity:.92}}
.hand{{position:absolute;right:60px;bottom:56px;font:500 26px 'Mont';opacity:.75}}
.arrow{{position:absolute;right:60px;bottom:70px;font:300 90px/1 'Mont'}}
.abs{{position:absolute}}
ul{{list-style:none}}
ul li{{font:400 36px/1.3 'Mont';padding:16px 0 16px 46px;position:relative;border-bottom:1px solid rgba(255,255,255,.15)}}
ul li:before{{content:'';position:absolute;left:0;margin-top:calc(.65em - 11px);width:22px;height:22px;border-radius:50%;background:{AC}}}
"""
BADGE = '<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
NICK = "@doctor_maron"
def ph(img, size, pos, gr=True):
    return f'<div class="ph" style="background-image:url({img});background-size:{size};background-position:{pos}"></div>' + ('<div class="gr"></div>' if gr else '')
S = []
# 1 обложка
S.append(f'''<div class="s" id="z1">{ph("p3.jpg","1300px auto","-110px -170px")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:760px">
  <div class="nick">{NICK}</div>
  <div class="name" style="margin-top:12px">Анна<br>Марон</div>
  <div class="role" style="margin-top:22px">акушер-гинеколог</div>
  <div style="margin-top:26px;font:600 46px/1.25 'Mont';max-width:820px">20&nbsp;лет женщин пугали гормональной терапией.<br><span style="color:{AC}">Из-за одного исследования</span></div>
 </div><div class="arrow">→</div></div>''')
# 2–5 история МГТ (факты: JAMA 2002 WHI, JAMA 2004 тренды назначений, FDA 10.11.2025)
ST = [
 ("2002", "Новость, после которой миллионы женщин <span style='color:%s'>отказались от&nbsp;гормонов</span>" % AC,
  "В&nbsp;США досрочно остановили крупнейшее исследование гормональной терапии: у&nbsp;женщин на&nbsp;гормонах чаще находили рак груди. Новость облетела газеты и&nbsp;ТВ по&nbsp;всему&nbsp;миру",
  "И&nbsp;началась паника"),
 ("−66%", "Женщины испугались <span style='color:%s'>и&nbsp;бросили терапию</span>" % AC,
  "Назначения упали на&nbsp;66%. Приливы, бессонницу и&nbsp;перепады настроения снова стали просто терпеть",
  "Но&nbsp;в&nbsp;новостях не&nbsp;рассказали главного"),
 ("&lt;0,1%", "Оказалось, риск рака груди вырос <span style='color:%s'>всего&nbsp;на&nbsp;столько</span>" % AC,
  "Участницы исследования были гораздо старше&nbsp;— в&nbsp;среднем 63&nbsp;года. И&nbsp;проверяли один препарат с&nbsp;синтетическим гормоном.<br><br><b style='font-weight:700;font-size:44px;opacity:1;color:#fff'>Но&nbsp;эти 20&nbsp;лет женщины просто терпели симптомы</b>",
  ""),
]
BG = f'<div class="abs" style="inset:0;background:radial-gradient(70% 50% at 85% 12%,rgba(205,184,255,.26),transparent 70%),radial-gradient(60% 40% at 8% 95%,rgba(205,184,255,.14),transparent 70%),#17161C"></div>'
IMGS = {0:("news.jpg","auto 1700px","70% -330px","grayscale(1)"), 1:("hand.jpg","1080px auto","0 -110px","none")}
for i,(k,q,sub,hook) in enumerate(ST):
    hk = f'''<div class="abs" style="left:60px;right:60px;bottom:64px;display:flex;align-items:center;justify-content:space-between;gap:30px;padding-top:30px;border-top:{'2px solid rgba(205,184,255,.35)' if hook else 'none'}">
  <div style="font:700 38px/1.2 'Mont';color:{AC}">{hook}</div><div style="font:300 80px/1 'Mont'">→</div></div>'''
    lab = f'''<div class="abs" style="left:60px;top:70px;font:600 30px 'Mont';letter-spacing:.08em;text-transform:uppercase;color:{AC};z-index:3">История МГТ · {i+1}/3</div>'''
    if i in IMGS:
        img,sz,pos,flt = IMGS[i]
        S.append(f'''<div class="s" id="t{i+1}"><div class="ph" style="background-image:url({img});background-size:{sz};background-position:{pos};filter:{flt}"></div>
 <div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(23,22,28,.55) 0%,rgba(23,22,28,0) 14%,rgba(23,22,28,0) 33%,rgba(23,22,28,.55) 42%,rgba(23,22,28,.85) 50%,rgba(23,22,28,.96) 57%,#17161C 65%)"></div>
 {lab}
 <div class="abs" style="left:60px;right:60px;bottom:236px">
  <div style="font:800 140px/1 'Mont';letter-spacing:-.03em;color:{AC};white-space:nowrap">{k}</div>
  <div style="margin-top:26px;font:700 56px/1.15 'Mont';letter-spacing:-.01em">{q}</div>
  <div style="margin-top:28px;font:400 34px/1.42 'Mont';opacity:.9;max-width:900px">{sub}</div>
 </div>{hk}</div>''')
    else:
        S.append(f'''<div class="s" id="t{i+1}">{BG}
 {lab}
 <div class="abs" style="left:52px;top:150px;font:800 180px/1 'Mont';letter-spacing:-.03em;color:{AC};white-space:nowrap">{k}</div>
 <div class="abs" style="left:60px;right:60px;top:{380 if k else 200}px">
  <div style="font:700 {58 if k else 96}px/1.15 'Mont';letter-spacing:-.01em">{q}</div>
  <div style="margin-top:40px;font:400 36px/1.42 'Mont';opacity:.9;max-width:900px">{sub}</div>
 </div>
 {hk}</div>''')
# 5 био
LI = 'style="font-size:31px;padding:15px 0 15px 42px"'
S.append(f'''<div class="s" id="z5" style="background:#141110">
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:url(p2.jpg) no-repeat;background-size:auto 1350px;background-position:210px 0"></div>
 <div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:linear-gradient(90deg,#141110 0%,#141110 42%,rgba(20,17,16,.95) 46%,rgba(20,17,16,.86) 50%,rgba(20,17,16,.72) 54%,rgba(20,17,16,.54) 58%,rgba(20,17,16,.34) 62%,rgba(20,17,16,.16) 65%,rgba(20,17,16,.05) 67.5%,rgba(20,17,16,0) 69%),linear-gradient(180deg,rgba(18,15,14,0) 70%,rgba(18,15,14,.85) 100%)"></div>
 <div class="abs" style="left:60px;top:0;bottom:0;width:560px;display:flex;flex-direction:column;justify-content:center"><div>
  <div class="nick">{NICK}</div>
  <div class="name" style="font-size:72px;margin-top:10px">Анна<br>Марон</div>
  <div style="margin-top:24px;font:600 36px/1.32 'Mont';color:{AC}">Акушер-гинеколог</div>
 </div>
 <ul style="margin-top:46px;width:510px"><li {LI}>Руководитель направления хронической тазовой боли и&nbsp;реабилитации</li><li {LI}>Основательница проекта Lovenopain&nbsp;— помощь женщинам с&nbsp;тазовой болью</li><li {LI}>Член международных обществ ICS и&nbsp;ISSWSH</li><li {LI}>Приглашённый спикер проектов о&nbsp;сексуальном просвещении</li></ul>
 </div></div>''')
# 6 финал
S.append(f'''<div class="s" id="z6">{ph("p1.jpg","1250px auto","-95px -200px",False)}<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,0) 40%,rgba(18,15,14,.35) 45%,rgba(18,15,14,.7) 51%,rgba(18,15,14,.92) 58%,rgba(18,15,14,.97) 100%)"></div>
 <div class="abs" style="left:60px;right:60px;bottom:80px">
  <div style="font:700 52px/1.12 'Mont';letter-spacing:-.01em">17&nbsp;декабря Анна разберёт МГТ<br>на&nbsp;новогоднем спешл‑шоу&nbsp;Miranna</div>
  <ul style="margin-top:22px">
   <li>Почему у&nbsp;МГТ была такая репутация</li>
   <li>Кому она может подойти, а&nbsp;кому&nbsp;нет</li>
   <li>С&nbsp;какими вопросами идти к&nbsp;врачу</li></ul>
  <div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span style="background:#fff;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">17 декабря · 18:30 МСК</span><span style="background:{AC};color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Mont'">онлайн, бесплатно</span></div>
  <div style="margin-top:26px;font:600 38px/1.2 'Mont'">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
