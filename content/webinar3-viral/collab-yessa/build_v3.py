"""Коллаб-карусель Miranna × Yessa в фирменном стиле Miranna: синий/бумажный фон, лайм и розовый акценты,
Golos 800 + Lora italic, небольшие ч/б ретро-вырезки как стикеры (белая обводка). Текст — как в carousel-texts.md."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, BLUE, PALE, PINK, LIME, PAPER = "#14151C", "#3D6AE8", "#D6E2FC", "#FDB8F6", "#D4FF3A", "#F7F6F3"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
body.b{{background:{BLUE};color:#fff}} body.p{{background:{PAPER};color:{INK}}}
body.sky{{background:#D6E2FC;color:{INK}}} body.navy{{background:#1B2A6B;color:#fff}} body.lime{{background:{LIME};color:{INK}}}
body.peri{{background:#9BAEE5;color:{INK}}} body.pink{{background:{PINK};color:{INK}}}
.abs{{position:absolute}}
.top{{position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.2em}}
.top .l{{display:flex;align-items:center;gap:12px}} .top img{{width:46px;height:46px;border-radius:12px}}
.h{{font-weight:800;letter-spacing:-.035em;line-height:.98}}
.it{{font-family:'Lora',serif;font-style:italic;font-weight:600;letter-spacing:-.01em}}
.num{{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.05em;line-height:.9}}
.b .num{{color:{LIME}}} .p .num,.sky .num{{color:{BLUE}}} .navy .num{{color:#FF7A45}} .lime .num{{color:{BLUE}}} .peri .num{{color:#fff}} .pink .num{{color:{BLUE}}}
.b .acc,.navy .acc{{color:{PINK}}} .p .acc,.sky .acc,.lime .acc,.pink .acc{{color:{BLUE}}} .peri .acc{{color:#fff}}
.t{{font-size:50px;font-weight:800;line-height:1.12;letter-spacing:-.02em}}
.s{{font-size:36px;line-height:1.35;font-weight:500;opacity:.85}}
.chip{{display:inline-block;border-radius:999px;padding:12px 26px;font-size:30px;font-weight:700;margin:0 10px 12px 0}}
.b .chip,.navy .chip{{background:rgba(255,255,255,.16)}} .p .chip,.sky .chip,.lime .chip,.peri .chip,.pink .chip{{background:#fff;color:{INK}}}
.st{{filter:drop-shadow(6px 0 0 #fff) drop-shadow(-6px 0 0 #fff) drop-shadow(0 6px 0 #fff) drop-shadow(0 -6px 0 #fff) drop-shadow(0 18px 24px rgba(20,21,28,.28)) grayscale(1) contrast(1.08)}}
.mark{{background:linear-gradient(transparent 58%,{LIME} 58%,{LIME} 92%,transparent 92%);padding:0 6px}}
.foot{{position:absolute;left:72px;right:72px;bottom:42px;display:flex;justify-content:space-between;align-items:center;font-size:20px;opacity:.65}}
.dots{{display:flex;gap:9px}} .dots i{{width:11px;height:11px;border-radius:50%;background:currentColor;opacity:.3}} .dots i.on{{opacity:1}}
.next{{position:absolute;right:72px;bottom:100px;font-size:28px;font-weight:700;opacity:.8}}
"""
T = 9
def top(): return '<div class="top"><div class="l"><img src="logo.png">MIRANNA × YESSA</div><span>🎧 ДАННЫЕ</span></div>'
def foot(n):
    d = "".join(f'<i class="{"on" if k == n-1 else ""}"></i>' for k in range(T))
    return f'<div class="foot"><span>Данные: открытый каталог Yessa — сервиса чувственных аудиоисторий для женщин · ноябрь 2026</span><div class="dots">{d}</div></div>'
def page(n, body, cls, nxt=True):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>"
            + top() + body + (f'<div class="next">дальше →</div>' if nxt and 2 < n < 8 else "") + foot(n) + "</body></html>")
def stat(n, num, title, sub, cls, img="", top=220):
    return page(n, f"""<div class="abs" style="left:72px;right:72px;top:{top}px">
 <div class="num" style="font-size:250px">{num}</div>
 <div class="t" style="margin-top:44px;max-width:900px">{title}</div>
 <div class="s" style="margin-top:28px;max-width:780px">{sub}</div></div>{img}""", cls)
S = {}
S[1] = page(1, f"""<div class="abs" style="left:72px;right:72px;top:210px">
 <div class="h" style="font-size:118px">Женщин заводит <span class="it acc">не&nbsp;то,</span> что вы думаете</div>
 <div class="s" style="margin-top:44px;font-size:38px;max-width:560px;opacity:.95">Это показали <b style="color:{LIME}">664 000</b> прослушиваний чувственных аудиоисторий для женщин в Yessa</div>
 <div style="margin-top:44px;display:inline-block;background:#FF7A45;color:#fff;border-radius:999px;padding:20px 34px;font-size:40px;font-weight:800;box-shadow:0 12px 26px rgba(0,0,0,.18)">Смотрим, что →</div>
</div>
<img class="abs st" src="retro/woman.png" style="right:40px;bottom:90px;width:380px;transform:rotate(4deg)">""", "b")
S[3] = page(3, f"""<div class="abs" style="left:72px;right:72px;top:210px">
 <div class="num" style="font-size:230px">№1</div>
 <div class="t" style="margin-top:40px;max-width:900px">по прослушиваниям — история, где он помогает ей впервые исследовать своё тело</div>
 <div style="margin-top:34px;max-width:640px"><span class="chip">без спешки</span><span class="chip">паузы и «ты в порядке?»</span><span class="chip">контроль у неё</span></div>
 <div class="s" style="margin-top:20px;max-width:600px">А все истории, где он бережно ведёт, — это <b style="color:{BLUE}">21%</b> прослушиваний</div>
</div>
<img class="abs st" src="retro/man.png" style="right:70px;bottom:120px;height:430px">""", "sky")
S[4] = stat(4, "62%", "прослушиваний — истории, где он говорит ей <span class='it acc'>«умница»</span> и&nbsp;<span class='it acc'>«ты прекрасна»</span>",
            "Слова одобрения звучат почти в каждой второй истории", "navy",
            '<div class="abs" style="right:80px;bottom:150px;background:#fff;padding:12px 12px 40px;transform:rotate(-4deg);box-shadow:0 18px 30px rgba(0,0,0,.3)"><img src="retro/couple-raw.png" style="width:300px;height:230px;object-fit:cover;object-position:50% 20%;filter:grayscale(1) contrast(1.1);display:block"></div>')
S[5] = stat(5, "32%", "прослушиваний — истории с заботой после",
            "Когда он не отворачивается к стене, а остаётся рядом: обнимает, укрывает, спрашивает, как ты", "lime", '<img class="abs st" src="retro/ok-woman.png" style="right:70px;bottom:160px;width:320px;transform:rotate(-4deg)">', top=300)
S[6] = stat(6, "19%", "прослушиваний — истории вообще без проникновения", "Удовольствие не равно одному сценарию", "peri", '<img class="abs st" src="retro/glasses-woman.png" style="right:90px;bottom:160px;width:240px;transform:rotate(3deg)">', top=300)
S[7] = stat(7, "18%", "прослушиваний — истории про любящего мужа", "О своём партнёре тоже фантазируют — и немало", "pink", '<img class="abs st" src="retro/wink-man.png" style="right:80px;bottom:160px;width:290px;transform:rotate(-3deg)">', top=300)
S[2] = page(2, f"""<div class="abs" style="left:72px;right:72px;top:210px">
 <div class="h" style="font-size:92px">Кстати, <span class="it acc">об&nbsp;этом</span> поговорим 12&nbsp;ноября</div>
 <div class="s" style="margin-top:44px;opacity:.95">На онлайн-встрече Биохакинг-клуба Miranna «Я тебя люблю, но сeкса не хочу» разберём:</div>
 <div style="margin-top:40px;display:flex;flex-direction:column;gap:20px;font-size:36px;line-height:1.3;font-weight:600">
  <div style="background:#fff;border-radius:26px;padding:28px 32px"><b style="color:{BLUE}">01</b>&nbsp; почему желание уходит, даже когда любишь</div>
  <div style="background:#fff;border-radius:26px;padding:28px 32px"><b style="color:{BLUE}">02</b>&nbsp; как вернуть то, что включает желание, в реальную жизнь</div>
 </div>
 <div style="margin-top:60px;display:flex;gap:30px;align-items:center">
  <img src="angelina-big.jpg" style="width:180px;height:180px;border-radius:50%;object-fit:cover;border:6px solid {PINK}">
  <div><div class="t" style="font-size:40px">Ангелина Прыткова</div><div class="s" style="font-size:28px;margin-top:6px">врач-сeксолог · 12 ноября, 18:30 МСК, онлайн</div>
  <div style="margin-top:12px;display:inline-block;background:{LIME};color:{INK};border-radius:999px;padding:10px 22px;font-size:28px;font-weight:800">Ссылка — в шапке @miranna.io</div></div>
 </div>
 <div class="t" style="margin-top:50px;font-size:44px;color:{BLUE}">А теперь — данные →</div>
</div>""", "p")
S[8] = page(8, f"""<div class="abs" style="left:72px;right:72px;top:320px">
 <div class="s" style="opacity:.75">Что из этого следует</div>
 <div class="h" style="margin-top:30px;font-size:92px">Желанию нужны <span class="it acc">восхищение, забота</span> и&nbsp;время</div>
 <div class="t" style="margin-top:56px;font-size:44px;font-weight:700">Ровно то, что первым пропадает в долгих отношениях</div>
 <div class="t" style="margin-top:60px;font-size:40px;color:{LIME}">Как это вернуть →</div>
</div>
<img class="abs st" src="retro/smirk-woman.png" style="right:70px;bottom:130px;width:280px;transform:rotate(4deg)">""", "navy")
S[9] = page(9, f"""<div class="abs" style="left:72px;right:72px;top:160px">
 <span style="display:inline-block;background:#FF7A45;color:#fff;border-radius:999px;padding:12px 26px;font-size:28px;font-weight:800">12 ноября · 18:30 МСК · онлайн</span>
 <div class="h" style="font-size:70px;margin-top:22px">Вернуть это <span class="it acc">в&nbsp;реальную жизнь</span></div>
 <div class="s" style="margin-top:16px;font-size:30px;opacity:.95">Встреча Биохакинг-клуба Miranna «Я тебя люблю, но сeкса не хочу». Вы узнаете:</div>
 <div style="margin-top:20px;display:flex;flex-direction:column;gap:10px;font-size:29px;line-height:1.28;font-weight:600">
  <div style="background:#fff;border-radius:24px;padding:16px 24px"><b style="color:{BLUE}">01</b>&nbsp; почему желание уходит, даже когда любишь, — и что его тормозит</div>
  <div style="background:#fff;border-radius:24px;padding:16px 24px"><b style="color:{BLUE}">02</b>&nbsp; как устроены возбуждение и удовольствие</div>
  <div style="background:#fff;border-radius:24px;padding:16px 24px"><b style="color:{BLUE}">03</b>&nbsp; готовые фразы: как сказать, что вам нравится, — без ссор и вины</div>
  <div style="background:#fff;border-radius:24px;padding:16px 24px"><b style="color:{BLUE}">04</b>&nbsp; удовольствие для себя: как без стыда понять, что нравится именно вам</div>
 </div>
 <div style="margin-top:20px;font-size:28px;font-weight:700">🎁 Бонус — чек-лист «Моя карта удовольствия» от Ангелины</div>
 <div style="margin-top:18px;display:flex;gap:22px;align-items:center">
  <img src="angelina-big.jpg" style="width:100px;height:100px;border-radius:50%;object-fit:cover;border:6px solid {PINK}">
  <div><div class="t" style="font-size:36px">Ангелина Прыткова</div><div class="s" style="font-size:26px;margin-top:4px">врач-сeксолог · вопросы анонимно · запись останется у вас</div></div>
 </div>
 <div style="margin-top:20px;display:flex;gap:14px;align-items:center;flex-wrap:nowrap">
  <span style="background:{LIME};color:{INK};border-radius:999px;padding:16px 26px;font-size:28px;font-weight:800">Ссылка — в шапке @miranna.io</span>
  <span style="border:2px solid rgba(20,21,28,.3);border-radius:999px;padding:12px 20px;font-size:24px;font-weight:600">🎧 Истории — в @yessa_app</span>
 </div>
</div>""", "sky")
jobs = []
for n, h in S.items():
    p = HERE / f"v3-{n}.html"; p.write_text(h); jobs.append([str(p), str(HERE / f"yessa-collab-v3-{n:02d}.png")])
(HERE / "jobs-v3.json").write_text(json.dumps(jobs))
