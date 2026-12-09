"""Сторис-игра «Собираемся на шоу» к новогоднему спешл-шоу (RU Instagram, 1080x1920).
1 — дресс-код (стикер-опрос), 2 — что в кружке (стикер-опрос), 3 — бинго зрительницы (скрин и отметка 17.12), 4 — регистрация."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--blue:#3D6AE8;--blue2:#2C52C9;--lime:#D4FF3A;--pink:#FF8FC8}
body{background:#888}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text';color:var(--ink);
 background:radial-gradient(620px 520px at 0% 0%,rgba(255,143,200,.55),transparent 70%),radial-gradient(680px 600px at 100% 40%,rgba(120,160,255,.55),transparent 70%),radial-gradient(560px 460px at 20% 100%,rgba(212,255,58,.45),transparent 70%),#F4F5FF}
.abs{position:absolute}
.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em}
.kick{font:700 28px 'Golos Text';letter-spacing:.16em;color:var(--blue2)}
.opt{position:absolute;width:430px;height:560px;background:#fff;border-radius:40px;box-shadow:0 24px 50px rgba(40,40,90,.16);text-align:center}
.opt .c{position:absolute;left:75px;top:50px;width:280px;height:280px;border-radius:50%}
.opt img{position:absolute;left:95px;top:60px;width:240px;filter:drop-shadow(0 14px 18px rgba(0,0,0,.2))}
.opt .t{position:absolute;left:24px;right:24px;top:370px;font:800 35px/1.12 Unbounded;letter-spacing:-.03em}
.opt .t small{display:block;font:600 28px/1.3 'Golos Text';color:#5A5D6E;margin-top:12px;letter-spacing:0}
.vs{position:absolute;left:470px;width:140px;height:140px;border-radius:50%;background:var(--lime);border:6px solid #fff;display:flex;align-items:center;justify-content:center;font:800 40px Unbounded;box-shadow:0 12px 24px rgba(40,40,90,.2);z-index:3}
.grid{position:absolute;left:70px;right:70px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.cell{background:#fff;border-radius:28px;height:300px;box-shadow:0 14px 28px rgba(40,40,90,.12);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:18px;text-align:center;font:700 29px/1.18 'Golos Text'}
.cell img{width:120px;filter:drop-shadow(0 10px 12px rgba(0,0,0,.18))}
.pill{display:inline-block;border-radius:999px;font-weight:700;white-space:nowrap}
.st{position:absolute;filter:drop-shadow(0 14px 18px rgba(40,40,90,.25))}
"""
HEAD = '<div class="abs kick" style="left:0;right:0;top:250px;text-align:center">НОВОГОДНЕЕ СПЕШЛ-ШОУ · 17 ДЕКАБРЯ</div>'
def two(q, a, b):
    (ai, ac, at, asub), (bi, bc, bt, bsub) = a, b
    return f'''{HEAD}
 <div class="abs U" style="left:60px;right:60px;top:310px;text-align:center;font-size:84px;line-height:1.04">{q}</div>
 <div class="opt" style="left:70px;top:620px;transform:rotate(-2deg)"><div class="c" style="background:{ac}"></div><img src="ic/{ai}"><div class="t">{at}<small>{asub}</small></div></div>
 <div class="opt" style="right:70px;top:620px;transform:rotate(2deg)"><div class="c" style="background:{bc}"></div><img src="ic/{bi}"><div class="t">{bt}<small>{bsub}</small></div></div>
 <div class="vs" style="top:830px">или</div>
 <div class="abs" style="left:0;right:0;top:1290px;text-align:center;font:600 36px 'Golos Text';color:#5A5D6E">Голосуйте 👇</div>'''
S = []
S.append(f'<div class="s" id="b1">{two("Дресс-код<br>на&nbsp;шоу?", ("deer_3d.png","#FFD1E6","Пижама с&nbsp;оленями","классика жанра"), ("dress_3d.png","#D9E4FF","Вечернее платье","у&nbsp;нас же премия!"))}<img class="st" src="ic/sparkles_3d.png" style="left:80px;top:420px;width:110px"></div>')
S.append(f'<div class="s" id="b2">{two("Что будет<br>в&nbsp;кружке?", ("hot_beverage_3d.png","#FFE3B8","Какао с&nbsp;зефирками","много зефирок"), ("tangerine_3d.png","#E9FFB0","Чай с&nbsp;мандаринкой","и&nbsp;шкурки на&nbsp;столе"))}<img class="st" src="ic/snowflake_3d.png" style="right:80px;top:430px;width:100px"></div>')
CELLS = [("deer_3d.png","В&nbsp;пижаме с&nbsp;оленями"),("couch_and_lamp_3d.png","Плед до&nbsp;подбородка"),("hot_beverage_3d.png","Какао с&nbsp;зефирками"),
         ("cat_face_3d.png","Кот пришёл смотреть"),None,("memo_3d.png","Конспектирую в&nbsp;заметки"),
         ("light_bulb_3d.png","«Так вот почему!»"),("mobile_phone_3d.png","Переслала кусок маме"),("two_hearts_3d.png","Смотрю с&nbsp;подругой")]
cells = "".join('<div class="cell" style="background:var(--lime)"><img src="ic/statuette.png" style="width:auto;height:170px"><div style="font:800 26px/1.1 Unbounded">17.12<br>18:30</div></div>' if c is None
                else f'<div class="cell"><img src="ic/{c[0]}"><div>{c[1]}</div></div>' for c in CELLS)
S.append(f'''<div class="s" id="b3">{HEAD}
 <div class="abs U" style="left:60px;right:60px;top:310px;text-align:center;white-space:nowrap;font-size:74px;line-height:1.04">Бинго зрительницы</div>
 <div class="abs" style="left:90px;right:90px;top:420px;text-align:center;font:500 36px/1.35 'Golos Text'">Заскринь сейчас — отмечай 17&nbsp;декабря&nbsp;🎯</div>
 <div class="grid" style="top:530px">{cells}</div>
 <div class="abs" style="left:0;right:0;top:1550px;text-align:center"><span class="pill" style="background:var(--ink);color:#fff;padding:20px 34px;font-size:32px">Собрала линию? Выкладывай с&nbsp;отметкой @miranna.io</span></div>
</div>''')
S.append(f'''<div class="s" id="b4">
 <img class="st" src="ic/couch_and_lamp_3d.png" style="left:370px;top:230px;width:340px">
 <div class="abs U" style="left:60px;right:60px;top:620px;text-align:center;font-size:80px;line-height:1.05">Место на&nbsp;диване забронировано?</div>
 <div class="abs" style="left:100px;right:100px;top:860px;text-align:center;font:500 40px/1.4 'Golos Text'">На&nbsp;новогоднем спешл-шоу врачи доказательной медицины разберут главные события года в&nbsp;женском здоровье</div>
 <div class="abs" style="left:0;right:0;top:1120px;display:flex;justify-content:center;gap:14px"><span class="pill" style="background:#fff;padding:18px 30px;font-size:34px;box-shadow:0 12px 30px rgba(40,40,90,.1)">17 декабря · 18:30 МСК</span><span class="pill" style="background:var(--lime);padding:18px 30px;font-size:34px">онлайн, бесплатно</span></div>
 <div class="abs U" style="left:0;right:0;top:1290px;text-align:center;font-size:56px;color:var(--blue)">Регистрация здесь 👇</div>
 <img class="st" src="ic/wrapped_gift_3d.png" style="left:90px;top:1640px;width:150px;transform:rotate(-8deg)">
 <img class="st" src="ic/party_popper_3d.png" style="right:90px;top:1630px;width:150px">
</div>''')
(D/"stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
