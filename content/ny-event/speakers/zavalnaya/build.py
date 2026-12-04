"""Коллаб-карусель со спикером: Оксана Завальная (@zav_doc). 1080x1350, стиль «подкаст-кадр»: фото на весь слайд, тёмный градиент, белый текст, лаймовые акценты.
Плашка «Спикер новогоднего спешл-шоу · 17 декабря» — на каждом слайде. Фото: из папки спикера (низ с ИИ-меткой обрезан)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{background:#222}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text';color:#fff;background:#2B2622}
.ph{position:absolute;inset:0;background-image:url(photo.jpg);background-repeat:no-repeat}
.gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,14,.35) 0%,rgba(20,16,14,0) 22%,rgba(20,16,14,0) 42%,rgba(20,16,14,.82) 68%,rgba(20,16,14,.96) 100%)}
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
ul li:before{content:'';position:absolute;left:0;top:30px;width:22px;height:22px;border-radius:50%;background:#D4FF3A}
"""
BADGE = '<div class="badge"><img src="statuette.png"><div>Спикер новогоднего спешл-шоу<small>17 декабря · 18:30 МСК · онлайн</small></div></div>'
def ph(size, pos, extra=""):
    return f'<div class="ph" style="background-size:{size};background-position:{pos};{extra}"></div><div class="gr"></div>'
S = []
S.append(f'''<div class="s" id="z1">{ph("1080px auto","0 -40px")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:760px">
  <div class="nick">@zav_doc</div>
  <div class="name" style="margin-top:12px">Оксана<br>Завальная</div>
  <div class="role" style="margin-top:22px">врач-эндокринолог</div>
  <div style="margin-top:26px;font:700 44px/1.22 'Golos Text';max-width:820px">СПКЯ больше не&nbsp;СПКЯ: <span style="color:#D4FF3A">что изменилось и&nbsp;что это значит для&nbsp;нас</span></div>
 </div><div class="arrow">→</div></div>''')
S.append(f'''<div class="s" id="z2">{ph("1500px auto","-380px -120px","filter:brightness(.55)")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:330px"><div style="font:800 64px/1.05 Unbounded;letter-spacing:-.03em">Кто расскажет</div>
 <ul style="margin-top:30px">
  <li><b>18 лет</b> практики</li>
  <li>Преподаватель «Школы молодого эндокринолога» в&nbsp;ГК&nbsp;«Клиника Фомина»</li>
  <li>Сертифицированный преподаватель «Школы диабета и&nbsp;ожирения»</li>
  <li>Участница Международного конгресса эндокринологии ICE&nbsp;2026 в&nbsp;Киото</li>
  <li>Больше 13&nbsp;лет работает с&nbsp;препаратами группы аГПП-1</li>
  <li>Женское гормональное здоровье: СПКЯ, подготовка к&nbsp;беременности, вес после родов</li></ul></div>
 <div class="hand">@zav_doc</div></div>''')
QUOTES = [
 ("1250px auto","-120px -60px","— Синдром поликистозных яичников переименовали в&nbsp;PMOS. Новое название точнее: главное здесь не&nbsp;кисты, а&nbsp;<mark>гормоны и&nbsp;обмен веществ</mark>."),
 ("1400px auto","-420px -140px","— На&nbsp;самом деле <mark>никаких кист нет</mark>: на&nbsp;УЗИ видны незрелые фолликулы. Старое название годами путало и&nbsp;пациенток, и&nbsp;врачей."),
 ("1250px auto","-60px -20px","— СПКЯ есть примерно у&nbsp;<mark>каждой восьмой женщины</mark>, и&nbsp;у&nbsp;многих он годами не&nbsp;диагностирован. И&nbsp;это не&nbsp;только про беременность: он связан с&nbsp;инсулинорезистентностью и&nbsp;влияет на&nbsp;здоровье на&nbsp;всю жизнь."),
 ("1400px auto","-300px -100px","— Повод прийти к&nbsp;эндокринологу: <mark>нерегулярный цикл, акне, лишние волосы, вес, который трудно сдвинуть</mark>. Это не&nbsp;приговор, а&nbsp;то, с&nbsp;чем можно работать."),
]
for i,(sz,pos,q) in enumerate(QUOTES):
    S.append(f'''<div class="s" id="z{i+3}">{ph(sz,pos)}{BADGE}
 <div class="abs q" style="left:60px;right:60px;bottom:120px">{q}</div><div class="hand">@zav_doc</div></div>''')
S.append(f'''<div class="s" id="z7">{ph("1080px auto","0 -40px","filter:brightness(.7)")}{BADGE}
 <div class="abs" style="left:60px;right:60px;top:720px">
  <div style="font:800 60px/1.08 Unbounded;letter-spacing:-.03em">17&nbsp;декабря Оксана разберёт СПКЯ на&nbsp;новогоднем спешл‑шоу</div>
  <div style="margin-top:20px;font:500 36px/1.3 'Golos Text';opacity:.9">Биохакинг-клуба Miranna</div>
  <div style="margin-top:34px;display:flex;gap:14px;flex-wrap:wrap"><span style="background:#fff;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Golos Text'">17 декабря · 18:30 МСК</span><span style="background:#D4FF3A;color:#14151C;border-radius:999px;padding:16px 28px;font:700 32px 'Golos Text'">онлайн, бесплатно</span></div>
  <div style="margin-top:34px;font:800 44px Unbounded;letter-spacing:-.02em">Регистрация — по&nbsp;ссылке в&nbsp;шапке профиля</div>
 </div></div>''')
(D/"carousel.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
