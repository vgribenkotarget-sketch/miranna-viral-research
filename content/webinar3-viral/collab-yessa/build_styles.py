"""Два стиля коллаб-карусели Yessa (обложка + 2 слайда), текст без изменений:
A — ретро-коллаж (красный/кремовый, Oswald + Playfair italic, ч/б вырезки 50-х, сгенерированы gpt_image_2_5);
B — постер фильма «Чего хочет женщина» (What Women Want, 2000)."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
F = (HERE / "fonts.css").read_text() + (HERE / "fonts2/fonts2.css").read_text()
RED, CREAM, INK = "#B3141C", "#F3E4CB", "#1A1A1A"
FOOT = "Данные: открытый каталог Yessa — сервиса чувственных аудиоисторий для женщин · ноябрь 2026"
BASE = f"""*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px}}
body{{position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;font-family:'Golos Text',sans-serif}}
.abs{{position:absolute}}
.O{{font-family:'Oswald',sans-serif;font-weight:700;text-transform:uppercase;letter-spacing:-.01em;line-height:.92}}
.P{{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;line-height:1.05}}
.foot{{position:absolute;left:60px;right:60px;bottom:34px;font-size:20px;opacity:.7}}
.brand{{position:absolute;left:60px;top:48px;font-family:'Oswald';font-weight:600;font-size:26px;letter-spacing:.12em}}
.grain:after{{content:'';position:absolute;inset:0;pointer-events:none;opacity:.18;background-image:radial-gradient(rgba(0,0,0,.5) 1px,transparent 1px);background-size:4px 4px}}
"""
def page(body, bg, color):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{F}{BASE}</style></head><body class='grain' style='background:{bg};color:{color}'>{body}</body></html>"
S = {}
# ---------- A: ретро-коллаж ----------
S["A1"] = page(f"""<div class="brand">MIRANNA × YESSA</div>
<div class="abs" style="left:60px;right:60px;top:120px;text-align:center">
 <div class="O" style="font-size:132px">Что на самом деле</div>
 <div class="P" style="font-size:150px;margin-top:-6px">заводит</div>
 <div class="O" style="font-size:190px;margin-top:-10px">женщин?</div>
</div>
<img src="retro/woman.png" class="abs" style="left:250px;top:640px;width:560px;filter:contrast(1.1) grayscale(1)">
<div class="abs P" style="left:60px;top:700px;width:250px;font-size:34px;line-height:1.2">664 000 прослушиваний чувственных аудиоисторий для женщин в Yessa</div>
<div class="abs" style="right:50px;top:1050px;background:{CREAM};color:{RED};padding:18px 30px;transform:rotate(-4deg);font-family:'Oswald';font-weight:700;font-size:44px;text-transform:uppercase;box-shadow:0 10px 20px rgba(0,0,0,.25)">Ответ удивил →</div>
<div class="foot">{FOOT}</div>""", RED, CREAM)
S["A2"] = page(f"""<div class="brand" style="color:{RED}">MIRANNA × YESSA</div>
<div class="abs" style="left:60px;right:60px;top:130px">
 <div class="O" style="font-size:300px;color:{RED}">№1</div>
 <div class="O" style="font-size:66px;color:{RED};margin-top:20px;line-height:1.02">по прослушиваниям — история, где он помогает ей впервые исследовать своё тело</div>
 <div class="P" style="font-size:42px;color:{INK};margin-top:36px;width:600px">без спешки · паузы и «ты в порядке?» · контроль у неё</div>
 <div style="margin-top:40px;font-size:34px;color:{INK};width:520px;line-height:1.3;font-weight:600">А все истории, где он бережно ведёт, — это <span style="color:{RED};font-family:'Oswald';font-size:48px">21%</span> прослушиваний</div>
</div>
<img src="retro/man.png" class="abs" style="right:-20px;bottom:40px;height:620px">
<div class="foot" style="color:{INK}">{FOOT}</div>""", CREAM, RED)
S["A3"] = page(f"""<div class="brand">MIRANNA × YESSA</div>
<div class="abs" style="left:60px;right:60px;top:120px">
 <div class="O" style="font-size:330px">62%</div>
 <div class="O" style="font-size:62px;margin-top:10px;line-height:1.04">прослушиваний — истории, где он говорит ей</div>
 <div class="P" style="font-size:80px;margin-top:10px">«умница» и «ты прекрасна»</div>
 <div class="P" style="font-size:34px;margin-top:24px;opacity:.9">Слова одобрения звучат почти в каждой второй истории</div>
</div>
<div class="abs" style="left:300px;top:880px;background:#fff;padding:16px 16px 50px;transform:rotate(3deg);box-shadow:0 18px 30px rgba(0,0,0,.35)"><img src="retro/couple-raw.png" style="width:440px;height:300px;object-fit:cover;object-position:50% 20%;filter:grayscale(1) contrast(1.1);display:block"></div>
<div class="foot">{FOOT}</div>""", RED, CREAM)
# ---------- B: постер «Чего хочет женщина» ----------
TITLE = "font-family:'Golos Text';font-weight:800;font-style:italic;letter-spacing:-.04em;line-height:.9;color:#fff"
S["B1"] = page(f"""<img src="retro/poster-main.jpg" class="abs" style="left:0;top:0;width:1080px;height:900px;object-fit:cover;object-position:50% 0">
<div class="abs" style="left:0;right:0;top:640px;height:270px;background:linear-gradient(transparent,#000)"></div>
<div class="abs" style="left:0;right:0;top:900px;bottom:0;background:#000"></div>
<div class="brand" style="color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.5)">MIRANNA × YESSA</div>
<div class="abs" style="left:70px;right:60px;top:760px;{TITLE};font-size:118px">Что на самом деле заводит женщин?</div>
<div class="abs" style="left:70px;right:70px;top:1110px;color:#fff;font-size:34px;line-height:1.3;opacity:.9">664 000 прослушиваний чувственных аудиоисторий для женщин в Yessa</div>
<div class="abs" style="left:70px;top:1210px;color:#F6C9DE;font-size:40px;font-weight:800">Ответ удивил →</div>
<div class="foot" style="color:#fff;opacity:.45">{FOOT}</div>""", "#000", "#fff")
S["B2"] = page(f"""<img src="retro/poster-office.jpg" class="abs" style="left:0;top:0;width:1080px;height:720px;object-fit:cover;object-position:50% 30%">
<div class="abs" style="left:0;right:0;top:520px;height:220px;background:linear-gradient(transparent,#000)"></div>
<div class="abs" style="left:0;right:0;top:720px;bottom:0;background:#000"></div>
<div class="brand" style="color:#fff">MIRANNA × YESSA</div>
<div class="abs" style="left:70px;right:60px;top:600px;{TITLE};font-size:220px">№1</div>
<div class="abs" style="left:70px;right:70px;top:820px;color:#fff;font-size:46px;font-weight:700;line-height:1.2">по прослушиваниям — история, где он помогает ей впервые исследовать своё тело</div>
<div class="abs" style="left:70px;right:70px;top:1010px;color:#F6C9DE;font-size:32px;font-weight:600">без спешки · паузы и «ты в порядке?» · контроль у неё</div>
<div class="abs" style="left:70px;right:70px;top:1090px;color:#fff;font-size:32px;opacity:.85">А все истории, где он бережно ведёт, — это 21% прослушиваний</div>
<div class="foot" style="color:#fff;opacity:.45">{FOOT}</div>""", "#000", "#fff")
S["B3"] = page(f"""<img src="retro/poster-2.jpg" class="abs" style="left:0;top:0;width:1080px;height:760px;object-fit:cover;object-position:50% 85%">
<div class="abs" style="left:0;right:0;top:560px;height:220px;background:linear-gradient(transparent,#000)"></div>
<div class="abs" style="left:0;right:0;top:760px;bottom:0;background:#000"></div>
<div class="brand" style="color:#fff">MIRANNA × YESSA</div>
<div class="abs" style="left:70px;right:60px;top:600px;{TITLE};font-size:240px">62%</div>
<div class="abs" style="left:70px;right:70px;top:860px;color:#fff;font-size:46px;font-weight:700;line-height:1.2">прослушиваний — истории, где он говорит ей «умница» и «ты прекрасна»</div>
<div class="abs" style="left:70px;right:70px;top:1010px;color:#fff;font-size:32px;opacity:.85">Слова одобрения звучат почти в каждой второй истории</div>
<div class="foot" style="color:#fff;opacity:.45">{FOOT}</div>""", "#000", "#fff")
jobs = []
for k, h in S.items():
    p = HERE / f"style-{k}.html"; p.write_text(h); jobs.append([str(p), str(HERE / f"style-{k}.png")])
(HERE / "jobs-style.json").write_text(json.dumps(jobs))
