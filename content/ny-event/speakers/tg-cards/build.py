"""Карточка «Я — спикер» для личных ТГ-каналов спикеров. Стиль = финал Инстаграма (Montserrat, белый, коралл #FF9A80).
Форматы: 1080x1350 (вертикаль) и 1280x720 (горизонталь — превью в Телеграме)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = "@font-face{font-family:'Mont';src:url(fonts3/Montserrat.ttf);font-weight:100 900}"
AC = "#FF9A80"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#777}}
.s{{position:relative;overflow:hidden;margin-bottom:20px;font-family:'Mont';color:#fff;background:#141110}}
.ph{{position:absolute;inset:0;background-repeat:no-repeat}}
.abs{{position:absolute}}
.k{{display:flex;align-items:center;gap:16px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;line-height:1.2}}
.name{{font-weight:700;text-transform:uppercase;line-height:1;letter-spacing:-.01em}}
.ac{{color:{AC}}}
"""
SP = {
    "shadrova": dict(img="pol", n1="Полина", n2="Шадрова", role="акушер-гинеколог, к.&nbsp;м.&nbsp;н.",
                     topic="вакцина от&nbsp;ВПЧ", v=("1300px auto", "-200px -230px"), h=("760px auto", "-30px -110px")),
}


def vert(k, c):
    return f'''<div class="s" id="v-{k}" style="width:1080px;height:1350px">
 <div class="ph" style="background-image:url({c['img']}.jpg);background-size:{c['v'][0]};background-position:{c['v'][1]}"></div>
 <div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,.78) 0%,rgba(18,15,14,0) 24%,rgba(18,15,14,0) 48%,rgba(18,15,14,.85) 64%,rgba(18,15,14,.97) 100%)"></div>
 <div class="abs" style="left:60px;right:60px;top:56px"><div style="font:700 92px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:30px;margin-top:20px"><img src="statuette.png" style="height:70px">Новогоднего спешл-шоу<br>Биохакинг-клуба Miranna</div></div>
 <div class="abs" style="left:60px;right:60px;top:820px">
  <div class="name" style="font-size:96px">{c['n1']}<br>{c['n2']}</div>
  <div style="font:400 36px 'Mont';margin-top:18px;opacity:.9">{c['role']}</div>
  <div style="font:600 42px/1.25 'Mont';margin-top:26px">Моя тема: <span class="ac">{c['topic']}</span></div>
  <div class="ac" style="font:500 34px 'Mont';margin-top:22px">17 декабря · 18:30 МСК · онлайн, бесплатно</div>
 </div></div>'''


def hor(k, c):
    return f'''<div class="s" id="h-{k}" style="width:1280px;height:720px">
 <div class="abs" style="left:560px;top:0;width:720px;height:720px;background-image:url({c['img']}.jpg);background-size:{c['h'][0]};background-position:{c['h'][1]};background-repeat:no-repeat"></div>
 <div class="abs" style="inset:0;background:linear-gradient(90deg,#141110 0%,#141110 44%,rgba(20,17,16,.55) 56%,rgba(20,17,16,0) 72%)"></div>
 <div class="abs" style="left:60px;top:56px;width:620px">
  <div style="font:700 74px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:22px;margin-top:16px"><img src="statuette.png" style="height:52px">Новогоднего спешл-шоу<br>Биохакинг-клуба Miranna</div>
  <div class="name" style="font-size:56px;margin-top:56px">{c['n1']} {c['n2']}</div>
  <div style="font:400 26px 'Mont';margin-top:12px;opacity:.9">{c['role']}</div>
  <div style="font:600 32px/1.25 'Mont';margin-top:30px">Моя тема: <span class="ac">{c['topic']}</span></div>
  <div class="ac" style="font:500 26px 'Mont';margin-top:16px">17 декабря · 18:30 МСК · онлайн, бесплатно</div>
 </div></div>'''


html = "".join(vert(k, c) + hor(k, c) for k, c in SP.items())
(D / "cards.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{html}</body></html>")
