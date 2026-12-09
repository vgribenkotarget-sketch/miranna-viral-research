"""Сторис на 8 декабря: спикеры на сайте → скидка 50% → записи не будет. Стиль лендинга премии."""
import pathlib
D = pathlib.Path(__file__).parent
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#999;font-family:'Golos Text';color:#14151C}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;margin-bottom:20px;
 background:radial-gradient(60% 40% at 90% 75%,rgba(150,180,255,.5),transparent 70%),radial-gradient(55% 35% at 5% 8%,rgba(253,184,246,.5),transparent 70%),#F6F7FF}
.abs{position:absolute}.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em;line-height:1.05}
.hd{position:absolute;left:70px;top:150px;font:700 26px Unbounded;color:#2C52C9;letter-spacing:-.01em}
.pill{display:inline-block;border-radius:999px;font:700 36px 'Golos Text';padding:18px 34px;background:#fff;box-shadow:0 12px 30px rgba(40,40,90,.12);white-space:nowrap}
.pill.l{background:#D4FF3A}.pill.p{background:#FDB8F6}
.st{filter:drop-shadow(0 24px 36px rgba(40,40,90,.25))}
.orn{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}
.orn i{display:block;width:2px;background:#C3C7DC}
.orn b{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}
.cta{position:absolute;left:0;right:0;text-align:center;font:700 40px 'Golos Text'}
"""


def orn(x, h, s, c):
    return f'<div class="orn" style="left:{x}px"><i style="height:{h}px"></i><b style="width:{s}px;height:{s}px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),{c}"></b></div>'


HD = '<div class="hd">Новогоднее спешл-шоу Miranna</div>'
S = []
S.append(f'''<div class="s" id="s1">{orn(760,90,56,'#D4FF3A')}{orn(880,40,40,'#FDB8F6')}{orn(980,150,48,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:250px">
  <div style="font:600 40px 'Golos Text';color:#2C52C9">Друзья,</div>
  <div class="U" style="font-size:76px;margin-top:16px">первые спикеры шоу уже на&nbsp;сайте!</div>
  <div style="font:500 38px/1.4 'Golos Text';margin-top:26px;color:#33364A">Смотрите, кто будет говорить на&nbsp;нашем уникальном новогоднем медицинском шоу:</div>
 </div>
 <div class="abs" style="left:50px;right:50px;top:780px;background:#fff;border-radius:34px;padding:14px;box-shadow:0 30px 70px rgba(40,40,90,.18);transform:rotate(-1.5deg)"><img src="cards.png" style="display:block;width:100%;border-radius:24px"></div>
 <img class="abs st" src="ic/sparkles_3d.png" style="right:40px;top:690px;width:130px">
 <div class="cta" style="top:1650px">Все спикеры&nbsp;— по&nbsp;ссылке 👇</div>
</div>''')
S.append(f'''<div class="s" id="s2">{orn(120,60,50,'#FDB8F6')}{orn(860,110,56,'#D4FF3A')}{orn(960,40,38,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:290px">
  <div class="U" style="font-size:66px">Напоминаем</div>
  <div style="font:500 42px/1.4 'Golos Text';margin-top:30px">На&nbsp;шоу вы&nbsp;не&nbsp;только узнаете от&nbsp;врачей больше, чем за&nbsp;весь год, но&nbsp;и&nbsp;получите</div>
 </div>
 <div class="abs" style="left:70px;right:70px;top:800px;background:#fff;border-radius:40px;padding:56px 56px 60px;box-shadow:0 30px 70px rgba(40,40,90,.16);transform:rotate(-1deg)">
  <div class="U" style="font-size:210px;line-height:.9;background:linear-gradient(180deg,#F6D77A,#C9971F 60%,#A97A12);-webkit-background-clip:text;color:transparent">−50%</div>
  <div style="font:600 42px/1.35 'Golos Text';margin-top:26px">на&nbsp;следующую лекцию Биохакинг‑клуба Miranna в&nbsp;январе</div>
  <div style="margin-top:30px"><span class="pill p" style="box-shadow:none;font-size:30px">Промокод пришлём на&nbsp;почту после регистрации</span></div>
 </div>
 <img class="abs st" src="ic/wrapped_gift_3d.png" style="right:50px;top:590px;width:210px;transform:rotate(10deg)">
 <div class="cta" style="top:1560px">Регистрация&nbsp;— по&nbsp;ссылке 👇</div>
</div>''')
S.append(f'''<div class="s" id="s3">{orn(140,90,52,'#D4FF3A')}{orn(260,40,38,'#FDB8F6')}{orn(880,130,50,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:290px">
  <div style="font:600 40px 'Golos Text';color:#2C52C9">Друзья, ещё одна новость</div>
  <div class="U" style="font-size:88px;margin-top:24px">Записи шоу <span style="background:#D4FF3A;padding:0 14px;border-radius:16px">не&nbsp;будет</span></div>
  <div style="font:500 42px/1.4 'Golos Text';margin-top:34px">Мы&nbsp;не&nbsp;будем отправлять запись, поэтому приходите и&nbsp;смотрите вживую&nbsp;— задавайте вопросы врачам прямо в&nbsp;эфире.</div>
 </div>
 <img class="abs st" src="statuette.png" style="left:640px;top:880px;height:640px;transform:rotate(5deg)">
 <img class="abs st" src="ic/christmas_tree_3d.png" style="left:120px;top:1180px;width:190px;transform:rotate(-6deg)">
 <div class="abs" style="left:70px;top:1000px;display:flex;flex-direction:column;align-items:flex-start;gap:16px"><span class="pill">17 декабря · 18:30 МСК</span><span class="pill l">онлайн, бесплатно</span></div>
 <div class="cta" style="top:1590px">Регистрация&nbsp;— по&nbsp;ссылке 👇</div>
</div>''')
(D / "stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'><style>{CSS}</style></head><body>{''.join(S)}</body></html>")
