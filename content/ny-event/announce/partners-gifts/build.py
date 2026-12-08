"""Карусель «Посмотрите, какие подарки получат участницы шоу» — партнёры Hairmates, Purpur, FitStars.
Подача: благодарность + подборка, без цифр скидок, промокодов и ссылок на бренды. 1080x1350, стиль лендинга.
girl.png — стикер девушки со стока (вырезан фон, белая обводка); если файла нет — место пустое."""
import pathlib
D = pathlib.Path(__file__).parent
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#999;font-family:'Golos Text';color:#14151C}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;
 background:radial-gradient(60% 45% at 90% 80%,rgba(150,180,255,.5),transparent 70%),radial-gradient(55% 40% at 5% 6%,rgba(253,184,246,.5),transparent 70%),#F6F7FF}
.abs{position:absolute}.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em;line-height:1.04}
.hd{position:absolute;left:70px;top:64px;font:700 24px Unbounded;color:#2C52C9;letter-spacing:-.01em}
.pn{position:absolute;right:70px;top:66px;font:600 22px 'Golos Text';color:#8A8DA0}
.pill{display:inline-block;border-radius:999px;font:700 30px 'Golos Text';padding:14px 28px;background:#fff;box-shadow:0 12px 30px rgba(40,40,90,.12);white-space:nowrap}
.pill.l{background:#D4FF3A}.pill.p{background:#FDB8F6}
.st{filter:drop-shadow(0 22px 30px rgba(40,40,90,.25))}
.orn{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}
.orn i{display:block;width:2px;background:#C3C7DC}
.orn b{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}
.card{position:absolute;left:70px;right:70px;background:#fff;border-radius:40px;box-shadow:0 30px 70px rgba(40,40,90,.15)}
.wm{font:800 96px/1 Unbounded;letter-spacing:-.04em}
.tag{font:600 26px 'Golos Text';color:#5B5E70;letter-spacing:.02em;text-transform:uppercase}
.txt{font:500 36px/1.42 'Golos Text';color:#2A2D3C}
"""


def orn(x, h, s, c):
    return f'<div class="orn" style="left:{x}px"><i style="height:{h}px"></i><b style="width:{s}px;height:{s}px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),{c}"></b></div>'


N = 5
def hd(n): return f'<div class="hd">Новогоднее спешл-шоу Miranna</div><div class="pn">{n}/{N}</div>'
girl = (D / "girl.png").exists()
S = []
S.append(f'''<div class="s" id="s1">{orn(700,40,44,'#D4FF3A')}{orn(800,10,34,'#FDB8F6')}{orn(880,60,38,'#3D6AE8')}{hd(1)}
 <div class="abs" style="left:70px;top:180px;width:940px">
  <div class="U" style="font-size:74px">Посмотрите, какие <span style="background:#D4FF3A;padding:0 10px;border-radius:14px">подарки</span> получат <span style="color:#E0459B">все участницы</span> новогоднего шоу</div>
 </div>
 {'<img class="abs st" src="stk/shock.png" style="right:-30px;bottom:-20px;width:720px">' if girl else ''}
 <img class="abs st" src="ic/wrapped_gift_3d.png" style="left:80px;top:700px;width:260px;transform:rotate(-10deg)">
 <img class="abs st" src="ic/sparkles_3d.png" style="left:330px;top:660px;width:110px">
 <div class="abs" style="left:70px;bottom:80px;display:flex;flex-direction:column;align-items:flex-start;gap:14px"><span class="pill">17 декабря · 18:30 МСК</span><span class="pill l">онлайн, бесплатно</span></div>
</div>''')
BR = [
 ("<img src='logo-hairmates.png' style='height:84px'>", "Аксессуары для волос", "Бренд стильных аксессуаров для любого типа волос. Все аксессуары производятся в&nbsp;небольших семейных мастерских в&nbsp;Италии и&nbsp;Дании.", "#FDB8F6",
  [("stk/hm02.png",60,820,330,-6),("stk/hm08.png",420,800,190,8),("stk/hm04.png",640,850,330,5)]),
 ("<img src='logo-purpur.png' style='height:100px'>", "Игры и&nbsp;лубриканты", "Бренд сближающих игр и&nbsp;лубрикантов для комфортного секса. Те&nbsp;самые карточные игры, с&nbsp;которыми хочется говорить обо всём.", "#E6D3FF",
  [("stk/pp02.png",70,840,300,-8),("stk/pp07.png",400,800,250,4),("stk/pp13.png",690,850,300,9)]),
 ("<img src='logo-fitstars.svg' style='height:84px'>", "Тренировки дома", "Платформа с&nbsp;программами тренировок для занятий дома без дополнительного оборудования.", "#D4FF3A",
  [("stk/fs02.png",60,830,320,-6),("stk/fs08.png",340,960,420,3),("stk/fs06.png",700,820,310,7)]),
]
for i, (name, tag, txt, col, stk) in enumerate(BR):
    n = i + 2
    st = ''.join(f'<img class="abs st" src="{f}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)">' for f, x, y, w, r in stk)
    S.append(f'''<div class="s" id="s{n}">{orn(820,70,48,col)}{orn(930,130,38,'#3D6AE8')}{hd(n)}
 <div class="abs" style="left:70px;top:150px"><span class="pill l" style="font-size:28px">Подарок от&nbsp;партнёра шоу</span></div>
 <div class="card" style="top:250px;padding:54px 60px 58px;border-top:16px solid {col}">
  <div class="tag">{tag}</div>
  <div class="wm" style="margin-top:20px">{name}</div>
  <div class="txt" style="margin-top:32px;font-size:34px">{txt}</div>
 </div>
 {st}
</div>''')
S.append(f'''<div class="s" id="s5">{orn(660,110,52,'#D4FF3A')}{orn(770,40,38,'#FDB8F6')}{orn(880,150,50,'#3D6AE8')}{hd(5)}
 <div class="abs" style="left:70px;right:70px;top:210px">
  <div class="U" style="font-size:80px">Спасибо нашим партнёрам!</div>
  <div class="txt" style="margin-top:36px;font-size:40px">Очень приятно видеть, что такие классные бренды поддерживают <span style="background:#D4FF3A;padding:0 8px;border-radius:8px">доказательную медицину</span>, осведомлённость о&nbsp;женском здоровье и&nbsp;просто здравый смысл 🤍</div>
 </div>
 <div class="abs" style="left:70px;top:820px;display:flex;gap:14px"><span class="pill">17 декабря · 18:30 МСК</span><span class="pill l">онлайн, бесплатно</span></div>
 <div class="abs" style="left:70px;top:950px;font:700 34px 'Golos Text'">Регистрация&nbsp;— по&nbsp;ссылке в&nbsp;шапке профиля</div>
 <img class="abs st" src="statuette.png" style="left:890px;top:900px;height:410px;transform:rotate(6deg)"><img class="abs st" src="ic/wrapped_gift_3d.png" style="left:90px;top:1060px;width:220px;transform:rotate(-8deg)">
</div>''')
(D / "gifts.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'><style>{CSS}</style></head><body>{''.join(S)}</body></html>")
