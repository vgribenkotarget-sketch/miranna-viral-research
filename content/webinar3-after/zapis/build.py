"""Сторис «Запись встречи №03 доступна» (16.11), 3 шт., 1080x1920. Тепло, уютно, полезно — без отсылки к пледу.
1 ура, запись на сайте → 2 что разобрали + по вашим вопросам → 3 что придёт после покупки (запись, презентация, чек-лист) + ссылка.
Маскировка Instagram: сeкс, сeксолог (лат. e), мастурбирoвать (лат. o).
Ссылка: https://club.miranna.io/pochemu-propalo-zhelanie?utm_source=instagram&utm_campaign=miranna&utm_medium=stories&utm_content=zapis
3D: Microsoft Fluent Emoji (MIT). python3 build.py && node render.mjs"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, BLUE, PINK, ROSE = "#2B1F24", "#3D6AE8", "#FDB8F6", "#C2557A"
BG = "linear-gradient(170deg,#FFF6EF 0%,#FBEAEF 55%,#F3E6F6 100%)"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{BG};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(55% 30% at 85% 10%,rgba(253,184,246,.45),transparent 70%),radial-gradient(60% 30% at 0% 95%,rgba(255,200,170,.35),transparent 70%)}}
.kick{{position:absolute;left:80px;top:150px;font:500 26px 'JetBrains Mono',monospace;letter-spacing:.2em;color:{ROSE}}}
.logo{{position:absolute;right:80px;top:130px;width:64px;height:64px;border-radius:16px}}
.wrap{{position:absolute;left:80px;right:80px;top:260px}}
.h{{font-family:'Lora',serif;font-weight:600;line-height:1.08;letter-spacing:-.01em}}
.h em{{font-style:italic;color:{ROSE}}}
.t{{font-size:40px;line-height:1.38;font-weight:500}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1}}
.card{{background:rgba(255,255,255,.88);border-radius:36px;padding:30px 36px;box-shadow:0 18px 44px rgba(120,60,80,.10)}}
.li{{display:flex;gap:22px;align-items:flex-start;font-size:34px;line-height:1.32;font-weight:500}}
.dot{{flex:none;width:18px;height:18px;border-radius:50%;background:{ROSE};margin-top:14px}}
.chip{{display:inline-block;background:#fff;border:2px solid #F1C9D8;border-radius:999px;padding:14px 26px;font-size:32px;font-weight:600;margin:0 12px 14px 0;box-shadow:0 8px 20px rgba(120,60,80,.06)}}
.emo{{font-family:'Noto Color Emoji'}}
"""
KICK = "<div class='kick'>БИОХАКИНГ-КЛУБ MIRANNA</div><img class='logo' src='logo.png'>"


def page(body):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body>{KICK}{body}</body></html>")


S = {}
S[1] = page(f"""<img src="party_popper_3d.png" style="position:absolute;left:150px;top:800px;width:200px;transform:rotate(-12deg);z-index:2">
<div class="wrap">
 <div class="hand" style="font-size:96px;color:{ROSE}">Ура!</div>
 <div class="h" style="font-size:96px;margin-top:10px;max-width:800px">Запись встречи №03 уже <em>на сайте</em></div>
</div>
<div style="position:absolute;left:0;right:0;top:820px;display:flex;justify-content:center">
 <div style="position:relative">
  <img src="angelina.jpg" style="width:470px;height:470px;border-radius:50%;object-fit:cover;border:14px solid #fff;box-shadow:0 30px 60px rgba(120,60,80,.18)">
  <img src="red_heart_3d.png" style="position:absolute;right:-30px;bottom:10px;width:150px;transform:rotate(12deg)">
 </div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1360px;text-align:center">
 <div class="h" style="font-size:54px">«Я тебя люблю,<br>но сeкса не хочу»</div>
 <div class="t" style="margin-top:18px;font-size:34px;opacity:.8">с врачом-сeксологом Ангелиной Прытковой</div>
 <div class="t" style="margin-top:44px;font-weight:700;color:{ROSE}">Не успели вживую? Не переживайте 🧡</div>
</div>""").replace("🧡", '<span class="emo">🧡</span>')

PROG = ["почему пропадает желание и как отличить это от усталости и привычного сценария",
        "как устроены возбуждение и удовольствие",
        "стресс, недосып, лекарства, гормоны — и когда идти к врачу",
        "фразы, чтобы попросить о своём и отказать без оправданий"]
prog = "".join(f'<div class="li"><span class="dot"></span><div>{t}</div></div>' for t in PROG)
ASK = ["массажёры для удовольствия", "БАДы для либидо", "КОК и желание", "мастурбирoвать в одной позе — нормально ли", "и многое другое"]
S[2] = page(f"""<div class="wrap">
 <div class="h" style="font-size:80px">Что <em>разобрали</em></div>
 <div class="card" style="margin-top:44px;display:flex;flex-direction:column;gap:26px">{prog}</div>
 <div class="h" style="font-size:56px;margin-top:70px">А ещё — <em>по вашим вопросам</em>:</div>
 <div style="margin-top:34px">{''.join(f'<span class="chip">{a}</span>' for a in ASK)}</div>
 <div class="t" style="margin-top:40px;font-size:34px;opacity:.8">Спасибо участницам: благодаря вашим вопросам встреча получилась ещё полезнее.</div>
</div>""")

S[3] = page(f"""<img src="sparkles_3d.png" style="position:absolute;right:80px;top:260px;width:170px">
<div class="wrap">
 <div class="h" style="font-size:78px;max-width:760px">Что придёт <em>после покупки</em></div>
</div>
<div style="position:absolute;left:70px;top:620px;width:560px;transform:rotate(-4deg)"><img src="deck-p1.png" style="width:100%;border-radius:18px;box-shadow:0 24px 50px rgba(120,60,80,.22);border:8px solid #fff"></div>
<div style="position:absolute;right:70px;top:560px;width:350px;transform:rotate(5deg)"><img src="checklist-p1.png" style="width:100%;border-radius:12px;box-shadow:0 24px 50px rgba(120,60,80,.22);border:6px solid #fff"></div>
<div class="card" style="position:absolute;left:80px;right:80px;top:1110px;display:flex;flex-direction:column;gap:24px">
 <div class="li"><span class="emo" style="font-size:44px">🎬</span><div><b>Запись встречи</b> — смотрите в удобный вечер</div></div>
 <div class="li"><span class="emo" style="font-size:44px">📑</span><div><b>Презентация</b> Ангелины</div></div>
 <div class="li"><span class="emo" style="font-size:44px">💗</span><div><b>Чек-лист «Моя карта удовольствия»</b> — что приятно вам, что мешает и что хочется изменить</div></div>
</div>
<div class="hand" style="position:absolute;left:0;right:0;top:1570px;text-align:center;font-size:84px;color:{ROSE}">смотреть запись ↓</div>""")

for n, h in S.items():
    (D / f"story-{n}.html").write_text(h)
