"""Карточки спикеров для личных ТГ-каналов. Стиль = финал Инстаграма (Montserrat, белый, коралл #FF9A80).
Вариант A: крупно «Я — спикер» + «Новогоднего спешл-шоу Биохакинг-клуба Miranna».
Вариант B: без «Я» — сверху «Спикер новогоднего спешл-шоу» (как на обложке в Инстаграме).
Форматы: 1080x1350 (v) и 1280x720 (h)."""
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
                     head="Расскажу о&nbsp;<span class='ac'>вакцине от&nbsp;ВПЧ</span>:",
                     pts="— кому она нужна<br>— в&nbsp;каком возрасте её ставить<br>— какую выбрать и&nbsp;где сделать",
                     v=("1300px auto", "-200px -230px"), h=("760px auto", "-30px -110px")),
}
DATE = "17 декабря · 18:30 МСК · онлайн, бесплатно"


def top_v(var):
    if var == "a":
        return '''<div style="font:700 92px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:30px;margin-top:20px"><img src="statuette.png" style="height:70px">Новогоднего спешл-шоу<br>Биохакинг-клуба Miranna</div>'''
    return f'''<div class="k" style="font-size:34px"><img src="statuette.png" style="height:80px"><div>Спикер новогоднего спешл-шоу<div style="font:500 28px 'Mont';letter-spacing:.04em;text-transform:none;color:{AC};margin-top:6px">Биохакинг-клуба Miranna</div></div></div>'''


def top_h(var):
    if var == "a":
        return '''<div style="font:700 74px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:22px;margin-top:16px"><img src="statuette.png" style="height:52px">Новогоднего спешл-шоу<br>Биохакинг-клуба Miranna</div>'''
    return f'''<div class="k" style="font-size:26px"><img src="statuette.png" style="height:62px"><div>Спикер новогоднего спешл-шоу<div style="font:500 22px 'Mont';letter-spacing:.04em;text-transform:none;color:{AC};margin-top:4px">Биохакинг-клуба Miranna</div></div></div>'''


def vert(k, c, var):
    return f'''<div class="s" id="{var}-v-{k}" style="width:1080px;height:1350px">
 <div class="ph" style="background-image:url({c['img']}.jpg);background-size:{c['v'][0]};background-position:{c['v'][1]}"></div>
 <div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(18,15,14,.78) 0%,rgba(18,15,14,0) 24%,rgba(18,15,14,0) 46%,rgba(18,15,14,.85) 60%,rgba(18,15,14,.97) 100%)"></div>
 <div class="abs" style="left:60px;right:60px;top:56px">{top_v(var)}</div>
 <div class="abs" style="left:60px;right:60px;bottom:60px">
  <div class="name" style="font-size:90px">{c['n1']}<br>{c['n2']}</div>
  <div style="font:400 34px 'Mont';margin-top:14px;opacity:.9">{c['role']}</div>
  <div style="font:600 40px/1.25 'Mont';margin-top:24px">{c['head']}</div>
  <div style="font:400 32px/1.5 'Mont';margin-top:10px">{c['pts']}</div>
  <div class="ac" style="font:500 32px 'Mont';margin-top:18px">{DATE}</div>
 </div></div>'''


def hor(k, c, var):
    return f'''<div class="s" id="{var}-h-{k}" style="width:1280px;height:720px">
 <div class="abs" style="left:560px;top:0;width:720px;height:720px;background-image:url({c['img']}.jpg);background-size:{c['h'][0]};background-position:{c['h'][1]};background-repeat:no-repeat"></div>
 <div class="abs" style="inset:0;background:linear-gradient(90deg,#141110 0%,#141110 44%,rgba(20,17,16,.55) 56%,rgba(20,17,16,0) 72%)"></div>
 <div class="abs" style="left:60px;top:52px;width:640px">
  {top_h(var)}
  <div class="name" style="font-size:50px;margin-top:{40 if var == 'a' else 56}px">{c['n1']} {c['n2']}</div>
  <div style="font:400 24px 'Mont';margin-top:10px;opacity:.9">{c['role']}</div>
  <div style="font:600 29px/1.25 'Mont';margin-top:24px">{c['head']}</div>
  <div style="font:400 24px/1.5 'Mont';margin-top:6px">{c['pts']}</div>
  <div class="ac" style="font:500 24px 'Mont';margin-top:14px">{DATE}</div>
 </div></div>'''


html = "".join(vert(k, c, v) + hor(k, c, v) for k, c in SP.items() for v in ("a", "b"))
(D / "cards.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{html}</body></html>")
