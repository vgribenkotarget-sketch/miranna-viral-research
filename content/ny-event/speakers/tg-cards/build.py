"""Карточки спикеров для личных ТГ-каналов. Стиль = финал Инстаграма (Montserrat, белый, коралл #FF9A80).
Вариант A: крупно «Я — спикер» + «Новогоднего спешл-шоу Miranna».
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
.ac{{color:var(--ac)}}
"""
SP = {
    "kim": dict(img="kim", ac="#FFB877", n1="Екатерина", n2="Ким", role="эндокринолог, диетолог, к.&nbsp;м.&nbsp;н.",
                head="Расскажу об&nbsp;<span class='ac'>Оземпике и&nbsp;аналогах</span>:",
                pts="— что важно знать женщинам<br>— если планируете беременность<br>— откуда мода на&nbsp;«микродозинг»",
                v=("1300px auto", "-110px -290px"), vb="-110px -430px", h=("760px auto", "-30px -300px"), simg="kim_full", st=("1600px auto", "-290px -60px")),
    "shadrova": dict(img="pol", ac="#FF9A80", n1="Полина", n2="Шадрова", role="акушер-гинеколог, к.&nbsp;м.&nbsp;н.",
                     head="Расскажу о&nbsp;<span class='ac'>вакцине от&nbsp;ВПЧ</span>:",
                     pts="— кому она нужна<br>— в&nbsp;каком возрасте её проводить<br>— какую выбрать и&nbsp;где сделать",
                     v=("1300px auto", "-200px -120px"), vb="-200px -250px", h=("760px auto", "-30px -110px")),
    "zavalnaya": dict(img="zav3", ac="#A9C4FF", n1="Оксана", n2="Завальная", role="врач-эндокринолог",
                head="Расскажу про&nbsp;<span class='ac'>СПКЯ</span>:",
                pts="— почему у&nbsp;него новое название<br>— какие симптомы&nbsp;— повод к&nbsp;врачу<br>— как он связан с&nbsp;весом",
                v=("1300px auto", "-150px -340px"), vb="-150px -420px", hsrc="zav2", grad={"a":"linear-gradient(180deg,rgba(18,15,14,.7) 0%,rgba(18,15,14,0) 22%,rgba(18,15,14,0) 50%,rgba(18,15,14,0.18) 55%,rgba(18,15,14,0.4) 60%,rgba(18,15,14,0.65) 65%,rgba(18,15,14,0.85) 71%,rgba(18,15,14,0.95) 80%,rgba(18,15,14,0.97) 100%)","b":"linear-gradient(180deg,rgba(18,15,14,.7) 0%,rgba(18,15,14,0) 16%,rgba(18,15,14,0) 35%,rgba(18,15,14,.12) 40%,rgba(18,15,14,.28) 44%,rgba(18,15,14,.46) 48%,rgba(18,15,14,.64) 52%,rgba(18,15,14,.8) 56%,rgba(18,15,14,.92) 62%,rgba(18,15,14,.97) 100%)"}, sgrad="linear-gradient(180deg,rgba(18,15,14,.7) 0%,rgba(18,15,14,0) 20%,rgba(18,15,14,0) 49%,rgba(18,15,14,0.18) 53%,rgba(18,15,14,0.4) 57%,rgba(18,15,14,0.65) 61%,rgba(18,15,14,0.85) 66%,rgba(18,15,14,0.95) 74%,rgba(18,15,14,0.97) 100%)", h=("1000px auto", "-260px -380px"), gs={"a":("56%","68%"),"b":("48%","58%")},
                simg="zav3", st=("1800px auto", "-450px -420px"), sgb=("57%","67%"), stop=1300),
    "maron": dict(img="maron", ac="#CDB8FF", n1="Анна", n2="Марон", role="акушер-гинеколог",
                head="Расскажу о&nbsp;<span class='ac'>МГТ в&nbsp;менопаузе</span>:",
                pts="— откуда у&nbsp;неё пугающая репутация<br>— кому она может подойти<br>— с&nbsp;какими вопросами идти к&nbsp;врачу",
                v=("1300px auto", "-90px -170px"), vb="-90px -330px", h=("950px auto", "-100px -270px"), st=("1600px auto", "-236px -60px"), grad={"a":"linear-gradient(180deg,rgba(18,15,14,.8) 0%,rgba(18,15,14,.35) 9%,rgba(18,15,14,0) 20%,rgba(18,15,14,0) 50%,rgba(18,15,14,.25) 54%,rgba(18,15,14,.55) 58%,rgba(18,15,14,.8) 62%,rgba(18,15,14,.93) 67%,rgba(18,15,14,.97) 100%)","b":"linear-gradient(180deg,rgba(18,15,14,.8) 0%,rgba(18,15,14,.35) 9%,rgba(18,15,14,0) 20%,rgba(18,15,14,0) 36%,rgba(18,15,14,.25) 40%,rgba(18,15,14,.55) 44%,rgba(18,15,14,.8) 48%,rgba(18,15,14,.93) 53%,rgba(18,15,14,.97) 100%)"}, sgrad="linear-gradient(180deg,rgba(18,15,14,.8) 0%,rgba(18,15,14,.35) 9%,rgba(18,15,14,0) 22%,rgba(18,15,14,0) 56%,rgba(18,15,14,.25) 60%,rgba(18,15,14,.55) 64%,rgba(18,15,14,.8) 68%,rgba(18,15,14,.93) 73%,rgba(18,15,14,.97) 100%)"),
}
DATE = "17 декабря · 18:30 МСК · онлайн, бесплатно"


def top_v(var):
    if var == "a":
        return '''<div style="font:700 92px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:30px;margin-top:20px"><img src="statuette.png" style="height:70px">Новогоднего спешл-шоу<br>Miranna</div>'''
    return f'''<div class="k" style="font-size:34px"><img src="statuette.png" style="height:80px"><div>Спикер новогоднего спешл-шоу<div style="font:500 28px 'Mont';letter-spacing:.04em;text-transform:none;color:var(--ac);margin-top:6px">Miranna</div></div></div>'''


def top_h(var):
    if var == "a":
        return '''<div style="font:700 74px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:22px;margin-top:16px"><img src="statuette.png" style="height:52px">Новогоднего спешл-шоу<br>Miranna</div>'''
    return f'''<div class="k" style="font-size:26px"><img src="statuette.png" style="height:62px"><div>Спикер новогоднего спешл-шоу<div style="font:500 22px 'Mont';letter-spacing:.04em;text-transform:none;color:var(--ac);margin-top:4px">Miranna</div></div></div>'''


def name_v(c, var):
    if var == "a":
        return ""
    return f'''<div class="name" style="font-size:90px">{c['n1']}<br>{c['n2']}</div>
  <div style="font:400 34px 'Mont';margin-top:14px;opacity:.9">{c['role']}</div>'''


def name_h(c, var):
    if var == "a":
        return ""
    return f'''<div class="name" style="font-size:50px;margin-top:48px">{c['n1']} {c['n2']}</div>
  <div style="font:400 24px 'Mont';margin-top:10px;opacity:.9">{c['role']}</div>'''


def boxph(img, w, left, top, H):
    """Фото меньшего размера на тёмном фоне с мягко растушёванными краями (для плотных портретов)."""
    d = "rgba(20,17,16,1)"; t = "rgba(20,17,16,0)"
    return (f'<div class="abs" style="left:{left}px;top:{top}px;width:{w}px;height:{H}px;background:url({img}.jpg) no-repeat;background-size:{w}px auto"></div>'
            f'<div class="abs" style="left:{left-2}px;top:0;width:200px;bottom:0;background:linear-gradient(90deg,{d},{t})"></div>'
            f'<div class="abs" style="left:{left+w-160}px;top:0;width:162px;bottom:0;background:linear-gradient(90deg,{t},{d})"></div>'
            f'<div class="abs" style="left:0;right:0;top:{top-2}px;height:180px;background:linear-gradient(180deg,{d},{t})"></div>'
            f'<div class="abs" style="left:0;right:0;top:{top+round(w*1.302)-260}px;height:262px;background:linear-gradient(180deg,{t},{d})"></div>'
            f'<div class="abs" style="left:0;right:0;top:{top+round(w*1.302)}px;bottom:0;background:{d}"></div>')


def vert(k, c, var):
    return f'''<div class="s" id="{var}-v-{k}" style="--ac:{c['ac']};width:1080px;height:1350px">
 {boxph(c['img'], *c['box'][var], 1350) if c.get('box') else f"""<div class="ph" style="background-image:url({c['img']}.jpg);background-size:{c['v'][0]};background-position:{c['v'][1] if var == 'a' else c['vb']}"></div>"""}
 <div class="abs" style="inset:0;background:{c['grad'][var] if c.get('grad') else "linear-gradient(180deg,{('rgba(20,17,16,1) 0%,rgba(20,17,16,1) '+c['vg'][0]+',rgba(20,17,16,0) '+c['vg'][1]) if (var=='a' and c.get('vg')) else 'rgba(18,15,14,.78) 0%,rgba(18,15,14,0) 24%'},rgba(18,15,14,0) {c.get('gs',{}).get(var,('56%','68%') if var == 'a' else ('46%','60%'))[0]},rgba(18,15,14,.85) {c.get('gs',{}).get(var,('56%','68%') if var == 'a' else ('46%','60%'))[1]},rgba(18,15,14,.97) 100%)"}"></div>
 <div class="abs" style="left:60px;right:60px;top:56px">{top_v(var)}</div>
 <div class="abs" style="left:60px;right:60px;bottom:60px">
  {name_v(c, var)}
  <div style="font:600 {58 if var == 'a' else 40}px/1.2 'Mont';margin-top:{0 if var == 'a' else 24}px">{c['head']}</div>
  <div style="font:400 {40 if var == 'a' else 32}px/1.5 'Mont';margin-top:{16 if var == 'a' else 10}px">{c['pts']}</div>
  <div class="ac" style="font:500 {36 if var == 'a' else 32}px 'Mont';margin-top:{26 if var == 'a' else 18}px">{DATE}</div>
 </div></div>'''


def hor(k, c, var):
    return f'''<div class="s" id="{var}-h-{k}" style="--ac:{c['ac']};width:1280px;height:720px">
 <div class="abs" style="left:560px;top:0;width:720px;height:720px;background-image:url({c.get('hsrc',c['img'])}.jpg);background-size:{c['h'][0]};background-position:{c['h'][1]};background-repeat:no-repeat"></div>
 <div class="abs" style="inset:0;background:linear-gradient(90deg,#141110 0%,#141110 44%,rgba(20,17,16,.55) 56%,rgba(20,17,16,0) 72%)"></div>
 <div class="abs" style="left:60px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center">
  <div>{top_h(var)}</div>
  {name_h(c, var)}
  <div style="font:600 {38 if var == 'a' else 29}px/1.25 'Mont';margin-top:{48 if var == 'a' else 24}px">{c['head']}</div>
  <div style="font:400 {29 if var == 'a' else 24}px/1.5 'Mont';margin-top:8px">{c['pts']}</div>
  <div class="ac" style="font:500 {27 if var == 'a' else 24}px 'Mont';margin-top:16px">{DATE}</div>
 </div></div>'''


def story(k, c):
    return f'''<div class="s" id="a-s-{k}" style="--ac:{c['ac']};width:1080px;height:1920px">
 {boxph(c.get('simg',c['img']), *c['sbox'], 1920) if c.get('sbox') else f"""<div class="ph" style="background-image:url({c.get('simg',c['img'])}.jpg);background-size:{c.get('st',('1600px auto','-330px -130px'))[0]};background-position:{c.get('st',('1600px auto','-330px -130px'))[1]}"></div>"""}
 <div class="abs" style="inset:0;background:{c['sgrad'] if c.get('sgrad') else f"""linear-gradient(180deg,rgba(20,17,16,1) 0%,rgba(20,17,16,1) {c.get('sg',('0%','22%'))[0]},rgba(18,15,14,0) {c.get('sg',('0%','22%'))[1]},rgba(18,15,14,0) {c.get('sgb',('57%','67%'))[0]},rgba(18,15,14,.88) {c.get('sgb',('57%','67%'))[1]},rgba(18,15,14,.97) 100%)"""}"></div>
 <div class="abs" style="left:70px;right:70px;top:170px">
  <div style="font:700 110px/1 'Mont';letter-spacing:-.02em">Я&nbsp;— спикер</div>
  <div class="k" style="font-size:34px;margin-top:24px"><img src="statuette.png" style="height:84px">Новогоднего спешл-шоу<br>Miranna</div></div>
 <div class="abs" style="left:70px;right:70px;top:{c.get('stop',1300)}px">
  <div style="font:600 60px/1.2 'Mont'">{c['head']}</div>
  <div style="font:400 42px/1.5 'Mont';margin-top:18px">{c['pts']}</div>
  <div class="ac" style="font:500 38px 'Mont';margin-top:28px">{DATE}</div>
 </div></div>'''


ONLY = __import__("os").environ.get("ONLY")
SP = {k:v for k,v in SP.items() if not ONLY or k==ONLY}
html = "".join(story(k, c) for k, c in SP.items()) + "".join(vert(k, c, v) + hor(k, c, v) for k, c in SP.items() for v in ("a", "b"))
(D / "cards.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{html}</body></html>")
