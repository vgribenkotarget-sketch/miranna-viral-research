"""Сторис после вебинара 03 (13.11): «вчера прошёл ещё один уютный вечерочек в Биохакинг-клубе».
Стиль: тепло и уют — кремовый фон, свет «от камина», плед в клетку укрывает низ сторис, полароиды со скринами.
Скрины: положите shot-1.jpg ... shot-4.jpg (или .png) в эту папку — встанут в рамки сами; без них рисуется заглушка.
Маскировка для Instagram: сeкс (лат. e), мастурбирoвать (лат. o). Обращение на «вы».
3D-объекты: Microsoft Fluent Emoji 3D (MIT), см. FLUENT-LICENSE.txt.
python3 build.py && node render.mjs -> story-N.png (1080x1920)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, TERRA, MUST, CREAM, RED = "#3B2A20", "#C8643B", "#E3A740", "#FBF3E8", "#A9483A"
PLAID = (f"repeating-linear-gradient(90deg,rgba(255,255,255,.0) 0 60px,rgba(255,240,220,.35) 60px 78px,rgba(255,255,255,0) 78px 150px,rgba(60,30,20,.18) 150px 170px),"
         f"repeating-linear-gradient(0deg,rgba(255,255,255,.0) 0 60px,rgba(255,240,220,.35) 60px 78px,rgba(255,255,255,0) 78px 150px,rgba(60,30,20,.18) 150px 170px),{RED}")
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(60% 35% at 80% 8%,rgba(255,190,110,.45),transparent 70%),radial-gradient(70% 40% at 10% 100%,rgba(240,150,90,.25),transparent 70%)}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.18em;color:{TERRA}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:250px}}
.h{{font-family:'Lora',serif;font-weight:700;line-height:1.1;letter-spacing:-.01em}}
.t{{font-size:40px;line-height:1.38;font-weight:500}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.plaid{{position:absolute;left:-120px;right:-120px;height:520px;background:{PLAID};border-radius:60px 60px 0 0;box-shadow:0 -20px 50px rgba(80,30,15,.25)}}
.plaid:after{{content:'';position:absolute;left:0;right:0;top:-1px;height:34px;border-radius:60px 60px 0 0;
 background:repeating-linear-gradient(90deg,rgba(255,240,220,.5) 0 6px,transparent 6px 22px);opacity:.6}}
.pol{{position:absolute;background:#fff;padding:22px 22px 80px;box-shadow:0 26px 50px rgba(60,30,15,.25)}}
.pol .ph{{width:100%;height:100%;background:#E9DFD3 center/cover;display:flex;align-items:center;justify-content:center;font:600 40px 'Caveat';color:#9C8B7A}}
.pol .cap{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font:600 46px 'Caveat';color:{INK}}}
.pol:before{{content:'';position:absolute;left:50%;top:-22px;width:170px;height:46px;margin-left:-85px;background:rgba(255,236,200,.75);transform:rotate(-3deg)}}
.note{{background:#FFF9F0;border-radius:28px;padding:26px 34px;font-size:38px;line-height:1.3;font-weight:600;box-shadow:0 14px 30px rgba(90,45,20,.14);display:flex;gap:22px;align-items:center}}
.dot{{flex:none;width:18px;height:18px;border-radius:50%;background:{TERRA}}}
"""
KICK = "<div class='kick'>БИОХАКИНГ-КЛУБ MIRANNA</div><img class='logo' src='logo.png'>"


def shot(n):
    for ext in ("jpg", "jpeg", "png"):
        if (D / f"shot-{n}.{ext}").exists():
            return f'<div class="ph" style="background-image:url(shot-{n}.{ext})"></div>'
    return f'<div class="ph">скрин {n}</div>'


def pol(n, x, y, w, h, rot, cap=""):
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return f'<div class="pol" style="left:{x}px;top:{y}px;width:{w}px;height:{h + 102}px;transform:rotate({rot}deg)">{shot(n)}{c}</div>'


def page(body, plaid_top=1500, plaid_rot=-4):
    pl = f'<div class="plaid" style="top:{plaid_top}px;transform:rotate({plaid_rot}deg)"></div>'
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{KICK}{body}{pl}</body></html>")


S = {}
# 1 — обложка: вчера был уютный вечер
S[1] = page(f"""<img src="candle_3d.png" style="position:absolute;right:70px;top:250px;width:200px;transform:rotate(6deg)">
<div class="wrap">
 <div class="hand" style="font-size:70px;color:{TERRA}">вчера</div>
 <div class="h" style="font-size:86px;margin-top:10px;max-width:760px">прошёл ещё один уютный вечерочек в&nbsp;нашем Биохакинг-клубе</div>
</div>
{pol(1, 90, 990, 900, 410, -3, "встреча №03 🧡")}
<img src="hot_beverage_3d.png" style="position:absolute;left:60px;top:1370px;width:230px;z-index:3;transform:rotate(-8deg)">
<div class="hand" style="position:absolute;right:90px;top:1660px;z-index:3;font-size:64px;color:#FFF3E2;transform:rotate(-4deg)">«Я тебя люблю, но сeкса не хочу»</div>""", 1560)

# 2 — спасибо за вопросы + что разобрали сверх плана
TOP = ["массажёры для удовольствия", "работают ли БАДы для либидо", "как КОК влияют на желание",
       "нормально ли мастурбирoвать в одной позе"]
notes = "".join(f'<div class="note" style="transform:rotate({r}deg)"><span class="dot"></span>{t}</div>'
                for t, r in zip(TOP, (-1.2, 1, -.8, 1.2)))
S[2] = page(f"""<div class="wrap">
 <div class="h" style="font-size:74px">Спасибо всем участницам за&nbsp;вопросы&nbsp;🧡</div>
 <div class="t" style="margin-top:30px">Благодаря вашим вопросам, кроме запланированного, мы&nbsp;разобрали ещё:</div>
 <div style="display:flex;flex-direction:column;gap:22px;margin-top:44px">{notes}</div>
 <div class="hand" style="font-size:66px;color:{TERRA};margin-top:40px;transform:rotate(-2deg)">…и ещё много всего</div>
</div>
{pol(2, 560, 1330, 420, 240, 4)}""", 1640, 3).replace("🧡", '<span style="font-family:\'Noto Color Emoji\'">🧡</span>')

# 3 — как у камина с подружками
S[3] = page(f"""<img src="fire_3d.png" style="position:absolute;right:80px;top:250px;width:190px">
<div class="wrap">
 <div class="h" style="font-size:84px;max-width:740px">Ну прям будто у&nbsp;камина с&nbsp;подружками посидели</div>
</div>
{pol(3, 90, 720, 560, 330, -4)}
{pol(4, 450, 1060, 560, 330, 3)}
<div class="hand" style="position:absolute;left:110px;top:1210px;font-size:110px;color:{TERRA};transform:rotate(-8deg)">кайф</div>""", 1600)

# 4 — запись скоро на сайте
S[4] = page(f"""<img src="red_heart_3d.png" style="position:absolute;right:80px;top:250px;width:170px;transform:rotate(10deg)">
<div class="wrap">
 <div class="h" style="font-size:90px;max-width:720px">Скоро на сайте появится запись</div>
 <div class="t" style="margin-top:34px">Если не успели вчера — посмотрите в удобный вечер. Можно тоже под пледом и с чаем.</div>
 <div class="t" style="margin-top:24px;font-weight:700">Напишем в сторис, как только выложим.</div>
</div>
<div style="position:absolute;left:140px;right:140px;top:1080px;height:200px;border:4px dashed rgba(200,100,59,.0)"></div>
<div class="hand" style="position:absolute;left:0;right:0;top:960px;text-align:center;font-size:66px;color:{TERRA}">страница клуба ↓</div>
<img src="hot_beverage_3d.png" style="position:absolute;right:90px;top:1390px;width:210px;z-index:3;transform:rotate(8deg)">""", 1540)

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)

# --- сторис «запись уже на сайте» (16.11): zapis-1, zapis-2
# Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=zapis
Z = {}
Z[1] = page(f"""<img src="candle_3d.png" style="position:absolute;right:70px;top:250px;width:200px;transform:rotate(6deg)">
<div class="wrap">
 <div class="hand" style="font-size:72px;color:{TERRA}">обещали — выложили</div>
 <div class="h" style="font-size:88px;margin-top:14px;max-width:780px">Запись уютного вечерочка уже на&nbsp;сайте</div>
 <div class="t" style="margin-top:30px">«Я тебя люблю, но сeкса не хочу» с врачом-сeксологом Ангелиной Прытковой</div>
</div>
{pol(1, 90, 1010, 900, 410, 3, "можно пересматривать 🧡")}
<img src="hot_beverage_3d.png" style="position:absolute;left:60px;top:1380px;width:230px;z-index:3;transform:rotate(-8deg)">""", 1560)
ZIN = ["вся встреча с Ангелиной: желание, возбуждение, «газ и тормоз»", "фразы, чтобы попросить о своём и отказать без оправданий",
       "ответы на вопросы участниц: массажёры, БАДы, КОК и не только"]
zn = "".join(f'<div class="note" style="transform:rotate({r}deg)"><span class="dot"></span>{t}</div>' for t, r in zip(ZIN, (-1.2, 1, -.8)))
Z[2] = page(f"""<img src="red_heart_3d.png" style="position:absolute;right:80px;top:250px;width:170px;transform:rotate(10deg)">
<div class="wrap">
 <div class="h" style="font-size:84px;max-width:740px">Не успели вживую?</div>
 <div class="t" style="margin-top:26px">Посмотрите запись в удобный вечер — можно тоже под пледом и с чаем. Внутри:</div>
 <div style="display:flex;flex-direction:column;gap:22px;margin-top:40px">{zn}</div>
</div>
<div class="hand" style="position:absolute;left:0;right:0;top:1230px;text-align:center;font-size:72px;color:{TERRA}">купить запись ↓</div>
<img src="hot_beverage_3d.png" style="position:absolute;right:90px;top:1390px;width:210px;z-index:3;transform:rotate(8deg)">""", 1560)
for n, h in Z.items():
    (D / f"zapis-{n}.html").write_text(h)
