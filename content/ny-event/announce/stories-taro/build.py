"""Сторис «Таро-расклад на 2027» (по приколу) к новогоднему спешл-шоу. RU Instagram, 1080x1920.
1 — выбери карту 1/2/3; 2–4 — карты раскрываются (номинация + кто «раскроет» её 17 декабря); 5 — «Таро по приколу, а врачи — по науке» + регистрация."""
import pathlib, random
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
random.seed(7)
STARS = "".join(f'<i style="left:{random.randint(0,1070)}px;top:{random.randint(0,1910)}px;width:{s}px;height:{s}px;opacity:{random.uniform(.35,.9):.2f}"></i>' for s in [random.choice([3,4,5,6]) for _ in range(90)])
CSS = """*{margin:0;padding:0;box-sizing:border-box}
:root{--gold:#F2C55A;--lime:#D4FF3A;--pink:#FF8FC8;--blue:#3D6AE8}
body{background:#333}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text';color:#fff;
 background:radial-gradient(700px 600px at 15% 10%,rgba(224,69,155,.45),transparent 70%),radial-gradient(760px 640px at 95% 60%,rgba(61,106,232,.55),transparent 70%),linear-gradient(180deg,#1A1845 0%,#262A6B 55%,#1A1845 100%)}
.sky i{position:absolute;border-radius:50%;background:#fff;box-shadow:0 0 8px rgba(255,255,255,.9)}
.abs{position:absolute}
.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em}
.kick{font:700 28px 'Golos Text';letter-spacing:.18em;color:var(--gold)}
.back{position:absolute;width:290px;height:480px;border-radius:28px;background:linear-gradient(160deg,#2E3A8C,#1C2260);border:8px solid var(--gold);box-shadow:0 30px 50px rgba(0,0,0,.45)}
.back:before{content:'';position:absolute;inset:14px;border:2px solid rgba(242,197,90,.6);border-radius:18px}
.back .n{position:absolute;left:0;right:0;top:160px;text-align:center;font:800 150px/1 Unbounded;color:var(--gold)}
.back img{position:absolute}
.face{position:absolute;left:190px;width:700px;height:1060px;border-radius:40px;background:#FFF8E8;border:14px solid var(--gold);box-shadow:0 40px 70px rgba(0,0,0,.5);color:#1A1845}
.face:before{content:'';position:absolute;inset:16px;border:3px solid rgba(200,146,42,.55);border-radius:26px}
.st{position:absolute;filter:drop-shadow(0 14px 20px rgba(0,0,0,.35))}
.pill{display:inline-block;border-radius:999px;font-weight:700;white-space:nowrap}
"""
def back(n,x,y,r):
    return f'<div class="back" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="ic/crescent_moon_3d.png" style="left:30px;top:30px;width:60px"><img src="ic/star_3d.png" style="right:30px;bottom:30px;width:54px"><img src="ic/sparkles_3d.png" style="right:34px;top:36px;width:46px"><div class="n">{n}</div></div>'
S=[]
S.append(f'''<div class="s" id="t1"><div class="sky">{STARS}</div>
 <div class="abs kick" style="left:0;right:0;top:250px;text-align:center">НОВОГОДНЕЕ СПЕШЛ-ШОУ</div>
 <div class="abs U" style="left:60px;right:60px;top:310px;text-align:center;font-size:96px;line-height:1.02">Таро-расклад<br>на&nbsp;2027 🔮</div>
 <div class="abs" style="left:120px;right:120px;top:560px;text-align:center;font:500 40px/1.4 'Golos Text';color:#E6E8FF">Выбери карту, запомни номер и&nbsp;листай</div>
 {back(1,90,800,-9)}{back(2,395,770,0)}{back(3,700,800,9)}
 <img class="st" src="ic/crystal_ball_3d.png" style="left:440px;top:1360px;width:200px">
 <div class="abs" style="left:0;right:0;top:1640px;text-align:center"><span class="pill" style="background:var(--lime);color:#1A1845;padding:22px 40px;font-size:38px">1, 2 или 3? Листай →</span></div>
</div>''')
CARDS=[("1","I","Железная леди","magnet_3d.png","В&nbsp;2027-м ты перестанешь списывать усталость на&nbsp;характер. Карта советует узнать, почему «нормальный» анализ на&nbsp;ферритин бывает не&nbsp;таким уж нормальным.","гематолог","Новая норма года","#D4FF3A"),
       ("2","II","Королева сердец","red_heart_3d.png","Главная роль 2027 года — у&nbsp;тебя. И&nbsp;у&nbsp;твоего сердца: кардиологи призывают смотреть на&nbsp;сердце женщины по-новому.","кардиолог","Главная роль года","#FF8FC8"),
       ("3","III","Императрица","crown_3d.png","Страхи, которые копились годами, уходят. В&nbsp;2027-м ты будешь знать о&nbsp;гормональной терапии больше, чем знали наши мамы.","гинеколог‑эндокринолог","Реабилитация года","#A9C4FF")]
for n,rom,name,ic,txt,doc,nom,col in CARDS:
    S.append(f'''<div class="s" id="t{int(n)+1}"><div class="sky">{STARS}</div>
 <div class="abs kick" style="left:0;right:0;top:230px;text-align:center">ТВОЯ КАРТА · {n}</div>
 <div class="face" style="top:300px">
  <div style="position:absolute;left:0;right:0;top:50px;text-align:center;font:800 44px Unbounded;color:#C8922A">{rom}</div>
  <div style="position:absolute;left:170px;top:130px;width:340px;height:340px;border-radius:50%;background:{col}"></div>
  <img src="ic/{ic}" style="position:absolute;left:200px;top:150px;width:280px;filter:drop-shadow(0 14px 20px rgba(0,0,0,.25))">
  <div style="position:absolute;left:40px;right:40px;top:510px;text-align:center;white-space:nowrap;font:800 48px/1.05 Unbounded;letter-spacing:-.03em">{name}</div>
  <div style="position:absolute;left:60px;right:60px;top:610px;text-align:center;font:500 34px/1.4 'Golos Text';color:#2E2B4A">{txt}</div>
  <div style="position:absolute;left:0;right:0;bottom:56px;text-align:center"><span class="pill" style="background:#1A1845;color:#fff;padding:14px 26px;font-size:26px">Номинация «{nom}»</span></div>
 </div>
 <div class="abs" style="left:80px;right:80px;top:1420px;text-align:center;font:600 38px/1.35 'Golos Text'">Подробно карту раскроет <span style="color:var(--lime)">{doc}</span> 17&nbsp;декабря</div>
 <img class="st" src="ic/sparkles_3d.png" style="left:90px;top:250px;width:110px">
 <img class="st" src="ic/star_3d.png" style="right:90px;top:1300px;width:100px">
</div>''')
S.append(f'''<div class="s" id="t5"><div class="sky">{STARS}</div>
 <img class="st" src="ic/crystal_ball_3d.png" style="left:420px;top:260px;width:240px">
 <div class="abs U" style="left:70px;right:70px;top:560px;text-align:center;font-size:72px;line-height:1.05">Таро — по&nbsp;приколу.<br><span style="color:var(--lime)">Врачи — по&nbsp;науке</span> 😉</div>
 <div class="abs" style="left:100px;right:100px;top:860px;text-align:center;font:500 40px/1.4 'Golos Text';color:#E6E8FF">На&nbsp;новогоднем спешл-шоу профильные врачи разберут 9&nbsp;главных событий года в&nbsp;женском здоровье</div>
 <div class="abs" style="left:0;right:0;top:1120px;display:flex;justify-content:center;gap:14px"><span class="pill" style="background:#fff;color:#1A1845;padding:18px 30px;font-size:34px">17 декабря · 18:30 МСК</span><span class="pill" style="background:var(--lime);color:#1A1845;padding:18px 30px;font-size:34px">онлайн, бесплатно</span></div>
 <div class="abs U" style="left:0;right:0;top:1300px;text-align:center;font-size:56px;color:var(--gold)">Регистрация здесь 👇</div>
</div>''')
(D/"stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
