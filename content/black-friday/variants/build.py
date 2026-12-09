"""Три альтернативы статичной сторис «BLACK FRIDAY −60% на все записи лекций» (без неона и мигания).
Внизу — обозначенное место под стикер-ссылку (без текста «забрать тут»). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent; FONTS = (D / "fonts.css").read_text()
BASE = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px}
body{position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;font-family:'Golos Text'}
.logo{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}"""
def page(css, body): return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}{BASE}{css}</style></head><body><img class='logo' src='logo.png'>{body}</body></html>"
LINKSLOT = lambda color, top=1500: f"""<div style="position:absolute;left:240px;right:240px;top:{top}px;height:140px;border:5px dashed {color};border-radius:70px;opacity:.55"></div>
<svg style="position:absolute;left:510px;top:{top-90}px" width="60" height="70" viewBox="0 0 60 70"><path d="M30 4 V58 M8 38 L30 62 L52 38" stroke="{color}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>"""

V = {}
# A — типографика: светлый фон, огромное −60%
V["a"] = page("""body{background:linear-gradient(170deg,#F7F3EE 0%,#F1E8F6 55%,#E6ECFB 100%)}
.bf{position:absolute;left:0;right:0;top:330px;text-align:center;font:800 118px 'Unbounded';letter-spacing:-.02em;color:#14151C}
.num{position:absolute;left:0;right:0;top:640px;text-align:center;font:800 250px 'Unbounded';letter-spacing:-.07em;color:#3D6AE8;line-height:1}
.sub{position:absolute;left:0;right:0;top:960px;text-align:center;font:700 64px 'Golos Text';color:#14151C}
.pill{position:absolute;left:50%;top:1100px;transform:translateX(-50%);background:#D4FF3A;border-radius:999px;padding:20px 40px;font:700 40px 'Golos Text';white-space:nowrap}""",
f"""<div class="bf">BLACK<br>FRIDAY</div><div class="num">−60%</div>
<div class="sub">на все записи лекций</div><div class="pill">до 30 ноября</div>{LINKSLOT('#3D6AE8')}""")

# B — бумажный ценник на верёвочке
V["b"] = page("""body{background:radial-gradient(80% 50% at 50% 35%,#FFFFFF 0%,#F3EEE6 70%)}
.tag{position:absolute;left:190px;top:420px;width:700px;height:900px;background:#E9D9C0;border-radius:40px 40px 60px 60px;
 clip-path:polygon(50% 0,100% 18%,100% 100%,0 100%,0 18%);transform:rotate(-5deg);box-shadow:0 40px 80px rgba(80,60,30,.25)}
.hole{position:absolute;left:50%;top:130px;width:70px;height:70px;border-radius:50%;background:#F3EEE6;transform:translateX(-50%);box-shadow:inset 0 4px 8px rgba(0,0,0,.2)}
.in{position:absolute;left:0;right:0;top:250px;text-align:center;color:#2B2016}""",
f"""<svg style="position:absolute;left:0;top:0" width="1080" height="700"><path d="M540 -10 C520 200 600 330 545 520" stroke="#8A6A45" stroke-width="6" fill="none"/></svg>
<div class="tag"><div class="hole"></div><div class="in">
 <div style="font:800 76px 'Unbounded';letter-spacing:.02em">BLACK<br>FRIDAY</div>
 <div style="font:700 56px 'Golos Text';margin-top:44px;line-height:1.2">3 записи лекций<br>врачей</div>
 <div style="font:700 52px 'Golos Text';margin-top:26px">за</div>
 <div style="font:800 140px 'Unbounded';letter-spacing:-.06em;color:#C2410C;line-height:1;margin-top:6px">1000 ₽</div>
</div></div>{LINKSLOT('#8A6A45', 1560)}""")

# C — круглый стикер-распродажа
V["c"] = page("""body{background:linear-gradient(180deg,#E9EEFF 0%,#F6F3EE 100%)}
.bf{position:absolute;left:80px;top:300px;font:800 150px 'Unbounded';line-height:.95;letter-spacing:-.04em;color:#14151C}
.st{position:absolute;left:330px;top:720px;width:620px;height:620px;border-radius:50%;background:#D4FF3A;transform:rotate(-10deg);
 box-shadow:0 30px 60px rgba(60,80,20,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.st:after{content:'';position:absolute;right:70px;bottom:70px;width:110px;height:110px;border-radius:0 0 110px 0;background:linear-gradient(135deg,#B9E52A,#F2FFC4);transform:rotate(0)}""",
f"""<div class="bf">BLACK<br>FRIDAY</div>
<div class="st"><div style="font:800 150px 'Unbounded';letter-spacing:-.07em;color:#14151C">−60%</div>
<div style="font:700 52px 'Golos Text';color:#14151C;margin-top:6px">на все записи<br>лекций</div></div>
{LINKSLOT('#14151C', 1520)}""")

for k, h in V.items(): (D / f"var-{k}.html").write_text(h)
print("ok")
