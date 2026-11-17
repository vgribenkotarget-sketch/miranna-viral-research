"""Сторис к анонсу вебинара 04 «Суд над вещами, которые „вызывают рак“» (6 шт., 1080x1920).
Подсудимые + улика (реальный заголовок, ../heads) + место под опрос «Виновна / Оправдана». Вердикт — на встрече 26.11.
Ссылка: https://club.miranna.io/kak-snizit-risk-raka?utm_source=insta_miranna_stories&utm_medium=insta_miranna_stories&utm_campaign=insta_miranna_stories&utm_content=insta_miranna_stories
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
LIGHT = "linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%)"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:#14151C;background:{LIGHT};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:#3D6AE8}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.h{{font-family:'Unbounded';font-weight:800;letter-spacing:-.045em;line-height:1}}
.h em{{font-style:normal;color:#3D6AE8}}
.t{{font-size:40px;line-height:1.35;font-weight:500;color:#2A2C38}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.case{{position:absolute;left:70px;right:70px;top:250px;background:#fff;border-radius:40px;padding:46px 50px 50px;box-shadow:0 30px 70px rgba(20,21,28,.12)}}
.no{{font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:#6B6E7E}}
.stamp{{position:absolute;right:46px;top:40px;border:5px solid #E5484D;color:#E5484D;font:800 28px 'Unbounded';letter-spacing:.04em;padding:10px 20px;border-radius:14px;transform:rotate(8deg)}}
.obj{{display:flex;align-items:center;gap:30px;margin-top:60px}}
.obj img{{width:200px;height:200px}}
.lbl{{font:600 24px 'JetBrains Mono';letter-spacing:.14em;color:#3D6AE8;text-transform:uppercase}}
.ev{{position:relative;margin-top:40px;transform:rotate(-2deg)}}
.ev img{{width:100%;display:block;border-radius:10px;box-shadow:0 16px 36px rgba(20,21,28,.2)}}
.ev .pin{{position:absolute;left:50%;top:-18px;width:150px;height:38px;margin-left:-75px;background:rgba(212,255,58,.85);transform:rotate(-3deg)}}
.vote{{position:absolute;left:0;right:0;top:1250px;text-align:center}}
"""
def page(body, kick=True):
    k = "<div class='kick'>СУД НАД ВЕЩАМИ</div><img class='logo' src='logo.png'>" if kick else ""
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{k}{body}</body></html>"

S = {}
S[1] = page(f"""<img src="balance_scale_3d.png" style="position:absolute;right:60px;top:300px;width:330px;transform:rotate(-8deg)">
<div style="position:absolute;left:80px;right:80px;top:640px">
 <div class="h" style="font-size:96px">Суд над вещами, которые <em>«вызывают рак»</em></div>
 <div class="t" style="margin-top:44px">Каждую неделю — новый заголовок. Сегодня перед судом четыре подсудимых.</div>
 <div class="t" style="margin-top:24px;font-weight:700;color:#14151C">Голосуйте: виновны или оправданы? Вердикт вынесет врач-онколог.</div>
</div>
<div class="hand" style="position:absolute;left:80px;top:1560px;font-size:84px;color:#3D6AE8;transform:rotate(-3deg)">первый подсудимый →</div>
<img src="hammer_3d.png" style="position:absolute;right:90px;top:1480px;width:240px;transform:rotate(18deg)">""")

CASES = [
    ("cooking_3d.png", "Сковородка<br>с антипригарным покрытием", "«Вечные химикаты» связали с агрессивным раком груди", "fox.png", "Виновна"),
    ("nail_polish_3d.png", "Лампа<br>для гель-лака", "Ультрафиолет от ламп для маникюра повреждает клетки", "nails.png", "Виновна"),
    ("sun_3d.png", "Солярий", "У посетителей соляриев чаще находят меланому", "iz.png", "Виновен"),
    ("hamburger_3d.png", "Ультра&shy;обработанная еда", "Может повышать риск рака кишечника у молодых женщин", "upf.png", "Виновна"),
]
for i, (img, who, acc, ev, g) in enumerate(CASES, 2):
    ok = "Оправдан" if g == "Виновен" else "Оправдана"
    S[i] = page(f"""<div class="case">
 <div class="no">ДЕЛО №{i - 1} из 4</div><div class="stamp">ОБВИНЯЕТСЯ</div>
 <div class="obj"><img src="{img}"><div class="h" style="font-size:50px;line-height:1.08;max-width:560px">{who}</div></div>
 <div class="lbl" style="margin-top:40px">Обвинение</div>
 <div class="t" style="margin-top:12px;font-size:42px;font-weight:700;color:#14151C">{acc}</div>
 <div class="lbl" style="margin-top:44px">Улика №{i - 1}</div>
 <div class="ev"><div class="pin"></div><img src="../heads/{ev}"></div>
</div>
<div class="vote"><div class="hand" style="font-size:80px;color:#3D6AE8">{g} или {ok.lower()}?</div><div class="t" style="margin-top:14px;font-size:30px;opacity:.7">голосуйте ↓</div></div>""")

S[6] = page(f"""<img src="../polina-4.jpg" style="position:absolute;right:-200px;bottom:0;height:1250px;filter:brightness(1.13) saturate(1.05);-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 30%),linear-gradient(0deg,#000 80%,transparent 100%);-webkit-mask-composite:source-in">
<div style="position:absolute;left:80px;right:80px;top:260px">
 <div class="h" style="font-size:104px">Вердикт —<br><em>26 ноября</em></div>
 <div class="t" style="margin-top:40px;width:640px">Врач-онколог <b>Полина Шило</b> разберёт, что из этого правда опасно, а что — шум. И как снизить риск для себя.</div>
 <div style="margin-top:44px;display:inline-block;background:#D4FF3A;border-radius:30px;padding:24px 30px;transform:rotate(-2deg);box-shadow:0 18px 40px rgba(20,21,28,.16);width:560px">
  <div class="h" style="font-size:76px">38%</div><div style="margin-top:8px;font-size:30px;line-height:1.3;font-weight:600">случаев рака можно предотвратить — по оценке ВОЗ</div></div>
</div>
<div style="position:absolute;left:80px;top:1240px;width:600px;font-size:32px;line-height:1.4;font-weight:600">Онлайн-встреча Биохакинг-клуба<br>18:30 МСК · запись останется</div>
<div class="hand" style="position:absolute;left:80px;top:1440px;font-size:80px;color:#3D6AE8;transform:rotate(-3deg)">записывайтесь ↓</div>""")

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
