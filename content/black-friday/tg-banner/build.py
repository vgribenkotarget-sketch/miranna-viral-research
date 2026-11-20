"""Картинка 1080x1080 к посту «Холодный душ» про Чёрную пятницу. Три арт-направления (design-pack / banner-design):
A — «Кобальт»: фирменный синий фон, белая бирка, лаймовая лента; B — «Лайм»: светлый фон, лаймовая бирка;
C — «Перламутр»: мягкий лавандовый градиент, белая глянцевая бирка (как жемчужные сторис ЧП).
Бирка — CSS (clip-path), люверс и шнурок — SVG. Шрифты: Unbounded + Golos Text (+ Caveat для цены от руки).
python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, LIME = "#14151C", "#3D6AE8", "#D4FF3A"

BASE = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1080px}}
body{{position:relative;overflow:hidden;font-family:'Golos Text';-webkit-font-smoothing:antialiased}}
.logo{{position:absolute;right:64px;top:60px;width:64px;height:64px;border-radius:16px}}
.tagwrap{{position:absolute;left:70px;top:150px;width:480px;height:780px;transform:rotate(-6deg);transform-origin:240px -150px}}
.tag{{position:absolute;inset:0;clip-path:polygon(50% 0,100% 15%,100% 100%,0 100%,0 15%);border-radius:28px}}
.hole{{position:absolute;left:50%;top:78px;width:58px;height:58px;margin-left:-29px;border-radius:50%}}
.stamp{{position:absolute;left:52px;right:52px;top:180px;border:7px solid currentColor;border-radius:16px;padding:18px 0 14px;
 text-align:center;font:800 66px/1 'Unbounded';letter-spacing:.01em;transform:rotate(-3deg)}}
.what{{position:absolute;left:0;right:0;top:420px;text-align:center;font:700 46px/1.15 'Golos Text'}}
.old{{position:absolute;left:0;right:0;top:560px;text-align:center;font:700 48px 'Golos Text';opacity:.55}}
.old s{{text-decoration-thickness:6px}}
.new{{position:absolute;left:0;right:0;top:620px;text-align:center;font:800 92px/1 'Unbounded';letter-spacing:-.04em}}
.side{{position:absolute;left:690px;right:50px;top:290px}}
.k{{font:600 26px 'JetBrains Mono',monospace;letter-spacing:.12em}}
.h{{font:800 48px/1.1 'Unbounded';letter-spacing:-.02em;margin-top:22px}}
.row{{display:flex;align-items:center;gap:14px;font:700 34px 'Golos Text';margin-top:20px}}
.dot{{width:18px;height:18px;border-radius:50%;flex:none}}
.pill{{display:inline-block;margin-top:44px;padding:18px 28px;border-radius:999px;font:800 34px 'Golos Text'}}
"""


def string_svg(color, w=8):
    # шнурок от верха кадра к люверсу (в координатах до поворота бирки)
    return f"""<svg style="position:absolute;left:0;top:0;overflow:visible" width="500" height="200">
 <path d="M240 107 C 240 20, 290 -70, 320 -190" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round"/></svg>"""


def page(css, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}{BASE}{css}</style></head><body>{body}<img class='logo' src='logo.png'></body></html>"


def tag(tag_bg, ink, hole_bg, ring, price_color, string, shadow):
    return f"""<div class="tagwrap" style="filter:drop-shadow({shadow})">
 <div class="tag" style="background:{tag_bg}"></div>
 <div class="hole" style="background:{hole_bg};box-shadow:0 0 0 10px {ring}, inset 0 3px 6px rgba(0,0,0,.25)"></div>
 {string_svg(string)}
 <div class="stamp" style="color:{ink}">BLACK<br>FRIDAY</div>
 <div class="what" style="color:{ink}">3 записи лекций<br>врачей</div>
 <div class="old" style="color:{ink}"><s>2530 ₽</s></div>
 <div class="new" style="color:{price_color}">1000 ₽</div>
</div>"""


def side(ink, kcol, dot, pill_bg, pill_col):
    rows = "".join(f'<div class="row" style="color:{ink}"><span class="dot" style="background:{dot}"></span>{r}</div>'
                   for r in ["Эндокринолог", "Гинеколог", "Сексолог"])
    return f"""<div class="side">
 <div class="k" style="color:{kcol}">БИОХАКИНГ-КЛУБ</div>
 <div class="h" style="color:{ink}">Записи<br>лекций<br>с врачами</div>
 <div style="margin-top:20px">{rows}</div>
 <div class="pill" style="background:{pill_bg};color:{pill_col}">до 30 ноября</div>
</div>"""


V = {}
V["a-kobalt"] = page(f"body{{background:radial-gradient(70% 60% at 25% 20%,#5B82F0 0%,{BLUE} 55%,#2C4FC0 100%)}}",
                     tag("#FFFFFF", INK, BLUE, "#E7EAF3", BLUE, LIME, "0 40px 60px rgba(10,20,80,.35)")
                     + side("#FFFFFF", LIME, LIME, LIME, INK))
V["b-laim"] = page("body{background:#F4F2EC}",
                   tag(LIME, INK, "#F4F2EC", "#1d1e26", BLUE, INK, "0 36px 60px rgba(60,80,0,.25)")
                   + side(INK, BLUE, BLUE, INK, LIME))
V["c-perlamutr"] = page("body{background:radial-gradient(60% 50% at 10% 0%,#E6DEFF 0%,transparent 70%),radial-gradient(60% 50% at 100% 30%,#DDF1FF 0%,transparent 70%),radial-gradient(70% 55% at 20% 100%,#FFE6D8 0%,transparent 70%),#F6F3FB}",
                        tag("linear-gradient(150deg,#FFFFFF 0%,#F3EEFF 55%,#EAF4FF 100%)", INK, "#F6F3FB", "#D9DBE8", BLUE, "#B9A8F0", "0 36px 70px rgba(60,50,120,.22)")
                        + side(INK, BLUE, BLUE, BLUE, "#FFFFFF"))
for k, h in V.items():
    (D / f"{k}.html").write_text(h)
print("ok")
