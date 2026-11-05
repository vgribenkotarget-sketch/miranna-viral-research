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
T = 10
def top(): return '<div class="top"><div class="l"><img src="logo.png">MIRANNA × YESSA</div><span>🎧 ДАННЫЕ</span></div>'
def foot(n):
    d = "".join(f'<i class="{"on" if k == n-1 else ""}"></i>' for k in range(T))
    return f'<div class="foot"><span>Данные: открытый каталог Yessa — сервиса чувственных аудиоисторий для женщин · ноябрь 2026</span><div class="dots">{d}</div></div>'
def page(n, body, cls, nxt=True):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>"
            + top() + body + (f'<div class="next">дальше →</div>' if nxt and n in (5,6,7,8) else "") + foot(n) + "</body></html>")
def stat(n, num, title, sub, cls, img="", top=220):
    return page(n, f"""<div class="abs" style="left:72px;right:72px;top:{top}px">
 <div class="num" style="font-size:250px">{num}</div>
 <div class="t" style="margin-top:44px;max-width:900px">{title}</div>
 <div class="s" style="margin-top:28px;max-width:780px">{sub}</div></div>{img}""", cls)
S = {}
S[1] = page(1, f"""<div class="abs" style="left:72px;right:72px;top:180px">
 <div class="h" style="font-size:96px">Женщин заводит <span class="it acc">не&nbsp;то,</span> что вы думаете</div>
</div>
<div class="abs" style="left:72px;right:72px;top:490px;background:#fff;color:{INK};border-radius:40px;padding:30px;box-shadow:0 30px 60px rgba(20,21,28,.28)">
 <div style="display:flex;gap:30px;align-items:center">
  <div style="width:200px;height:200px;border-radius:22px;background:linear-gradient(160deg,{PINK},#9BAEE5);overflow:hidden;flex:none;position:relative">
   <img src="retro/woman.png" style="position:absolute;left:-24px;top:4px;width:250px;filter:grayscale(1) contrast(1.08)"></div>
  <div style="flex:1">
   <div style="font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;color:#6B6F80">СЕЙЧАС ИГРАЕТ</div>
   <div style="font-size:46px;font-weight:800;line-height:1.08;margin-top:12px">Топ историй Yessa</div>
   <div style="font-size:30px;color:#545766;margin-top:10px"><b style="color:{BLUE}">664 000</b> прослушиваний</div>
  </div></div>
 <div style="margin-top:26px;height:10px;border-radius:5px;background:#E3E5EE;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;width:38%;border-radius:5px;background:{BLUE}"></div><div style="position:absolute;left:38%;top:50%;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:{BLUE}"></div></div>
 <div style="display:flex;justify-content:space-between;font-size:22px;color:#6B6F80;margin-top:12px;font-family:'JetBrains Mono',monospace"><span>1:47</span><span>12:30</span></div>
 <div style="display:flex;justify-content:center;gap:70px;align-items:center;margin-top:6px;font-size:40px">
  <span>⏮</span><span style="width:84px;height:84px;border-radius:50%;background:{INK};color:#fff;display:grid;place-items:center;font-size:46px">▶</span><span>⏭</span></div>
</div>
<div class="abs" style="left:72px;right:72px;top:1010px">
 <div class="s" style="font-size:36px;opacity:.95;max-width:880px">Это показали <b style="color:{LIME}">664 000</b> прослушиваний чувственных аудиоисторий для женщин в Yessa</div>
 <div style="margin-top:22px;display:inline-block;background:#FF7A45;color:#fff;border-radius:999px;padding:16px 30px;font-size:34px;font-weight:800">Смотрим, что →</div>
</div>""", "b")
S[2] = page(2, f"""<div class="abs" style="left:72px;right:72px;top:210px">
 <div class="num" style="font-size:230px">№1</div>
 <div class="t" style="margin-top:40px;max-width:900px">по прослушиваниям — история, где он помогает ей впервые исследовать своё тело</div>
 <div style="margin-top:34px;max-width:640px"><span class="chip">без спешки</span><span class="chip">паузы и «ты в порядке?»</span><span class="chip">контроль у неё</span></div>
 <div class="s" style="margin-top:20px;max-width:600px">А все истории, где он бережно ведёт, — это <b style="color:{BLUE}">21%</b> прослушиваний</div>
 <div class="t" style="margin-top:34px;font-size:38px;max-width:600px;color:{BLUE}">Почему именно это? →</div>
</div>
<img class="abs st" src="retro/man.png" style="right:70px;bottom:120px;height:430px">""", "sky")
S[4] = page(4, f"""<div class="abs" style="left:72px;right:72px;top:250px">
 <div class="s" style="opacity:.85">Встречу ведёт врач-сeксолог</div>
 <div style="margin-top:24px;display:flex;gap:34px;align-items:center">
  <img src="angelina-big.jpg" style="width:260px;height:260px;border-radius:50%;object-fit:cover;border:9px solid {PINK}">
  <div><div class="h" style="font-size:62px">Ангелина Прыткова</div>
  <div class="s" style="margin-top:12px;font-size:30px;opacity:.95">врач-сeксолог и специалист по тазовому дну клиники «Наше время», 6 лет практики</div></div>
 </div>
 <div class="t" style="margin-top:64px;font-size:42px;line-height:1.28">Разбирает, где дело в теле, а где в нагрузке и сценарии пары. <span class="it acc">Без чувства вины</span> и «надо стараться ради партнёра»</div>
 <div style="margin-top:56px"><span class="chip">онлайн · 12 ноября, 18:30 МСК</span><span class="chip">вопросы — анонимно</span><span class="chip">запись останется у вас</span></div>
 <div class="t" style="margin-top:64px;font-size:42px;color:{LIME}">А теперь — что ещё показали данные →</div>
</div>""", "b")
S[5] = stat(5, "62%", "прослушиваний — истории, где он говорит ей <span class='it acc'>«умница»</span> и&nbsp;<span class='it acc'>«ты прекрасна»</span>",
            "Слова одобрения звучат почти в каждой второй истории", "navy",
            '<div class="abs" style="right:80px;bottom:170px;background:#fff;padding:12px 12px 40px;transform:rotate(-4deg);box-shadow:0 18px 30px rgba(0,0,0,.3)"><img src="retro/couple-raw.png" style="width:260px;height:200px;object-fit:cover;object-position:50% 20%;filter:grayscale(1) contrast(1.1);display:block"></div>')
S[6] = stat(6, "32%", "прослушиваний — истории с заботой после",
            "Когда он не отворачивается к стене, а остаётся рядом: обнимает, укрывает, спрашивает, как ты", "lime", '<img class="abs st" src="retro/ok-woman.png" style="right:70px;bottom:160px;width:320px;transform:rotate(-4deg)">', top=300)
S[7] = stat(7, "19%", "прослушиваний — истории вообще без проникновения", "Удовольствие не равно одному сценарию", "peri", '<img class="abs st" src="retro/glasses-woman.png" style="right:90px;bottom:160px;width:240px;transform:rotate(3deg)">', top=300)
S[8] = stat(8, "18%", "прослушиваний — истории про любящего мужа", "О своём партнёре тоже фантазируют — и немало", "pink", '<img class="abs st" src="retro/wink-man.png" style="right:80px;bottom:160px;width:290px;transform:rotate(-3deg)">', top=300)
S[3] = page(3, f"""<div class="abs" style="left:72px;right:72px;top:170px">
 <span style="display:inline-block;background:#FF7A45;color:#fff;border-radius:999px;padding:12px 26px;font-size:28px;font-weight:800">Онлайн-встреча с врачом-сeксологом · 12 ноября</span>
 <div class="h" style="font-size:72px;margin-top:22px">Почему нам так важно, <span class="it acc">чтобы не&nbsp;торопили?</span></div>
 <div class="s" style="margin-top:24px;opacity:.95">Об этом и не только — на онлайн-встрече с врачом-сeксологом. Разберём:</div>
 <div style="margin-top:24px;display:flex;flex-direction:column;gap:10px;font-size:29px;line-height:1.25"><div style="background:#fff;border-radius:24px;padding:16px 24px"><b>Либидо или усталость</b><span style="opacity:.7"> — как отличить и почему у них разные решения</span></div><div style="background:#fff;border-radius:24px;padding:16px 24px"><b>Газ и тормоз желания</b><span style="opacity:.7"> — что его включает, а что глушит</span></div><div style="background:#fff;border-radius:24px;padding:16px 24px"><b>Возбуждение и удовольствие</b><span style="opacity:.7"> — почему одного проникновения часто мало</span></div><div style="background:#fff;border-radius:24px;padding:16px 24px"><b>Стресс, недосып, лекарства, гормоны</b><span style="opacity:.7"> — когда идти к врачу, а не «стараться»</span></div><div style="background:#fff;border-radius:24px;padding:16px 24px"><b>Удовольствие для себя</b><span style="opacity:.7"> — как без стыда понять, что нравится именно вам</span></div></div>
 <div class="t" style="margin-top:30px;font-size:38px;color:{BLUE}">Кто ведёт встречу →</div>
</div>""", "p")
S[9] = page(9, f"""<div class="abs" style="left:72px;right:72px;top:320px">
 <div class="s" style="opacity:.75">Что из этого следует</div>
 <div class="h" style="margin-top:30px;font-size:92px">Желанию нужны <span class="it acc">восхищение, забота</span> и&nbsp;время</div>
 <div class="t" style="margin-top:56px;font-size:44px;font-weight:700">Ровно то, что первым пропадает в долгих отношениях</div>
 <div class="t" style="margin-top:60px;font-size:40px;color:{LIME}">Как это вернуть →</div>
</div>
<img class="abs st" src="retro/smirk-woman.png" style="right:70px;bottom:130px;width:280px;transform:rotate(4deg)">""", "navy")
S[10] = page(10, f"""<div class="abs" style="left:72px;right:72px;top:190px">
 <div class="h" style="font-size:72px">Приходите поговорить <span class="it acc">12&nbsp;ноября</span></div>
 <div class="t" style="margin-top:18px;font-size:40px">в 18:30 МСК · онлайн</div>
 <div style="margin-top:22px;display:inline-block;background:{LIME};color:{INK};border-radius:20px;padding:16px 26px;font-size:34px;font-weight:800">Регистрация: club.miranna.io</div>
 <div class="h" style="font-size:56px;margin-top:44px">С чем <span class="it acc">уйдёте</span></div>
 <div style="margin-top:24px;display:flex;flex-direction:column;gap:14px;font-size:31px;line-height:1.28;font-weight:600"><div style="display:flex;gap:16px"><b style="color:{BLUE}">✓</b><span>понимание своего желания: что включает, чего не хватает, что тормозит</span></div><div style="display:flex;gap:16px"><b style="color:{BLUE}">✓</b><span>понимание тела: как устроены возбуждение, удовольствие и оргaзм</span></div><div style="display:flex;gap:16px"><b style="color:{BLUE}">✓</b><span>готовые фразы для разговора с партнёром — без ссор и оправданий</span></div><div style="display:flex;gap:16px"><b style="color:{BLUE}">✓</b><span>одно конкретное изменение, с которого начать</span></div></div>
 <div style="margin-top:28px;background:#fff;border-radius:24px;padding:20px 26px;font-size:30px;font-weight:700">🎁 Бонус: чек-лист «Моя карта удовольствия» — остаётся у вас</div>
 <div class="s" style="font-size:28px;margin-top:30px">Вопросы можно задать анонимно, запись останется у вас</div>
 <div style="margin-top:34px;display:flex;gap:14px;align-items:center">
  <span style="background:{LIME};color:{INK};border-radius:999px;padding:16px 26px;font-size:28px;font-weight:800">Ссылка — в шапке @miranna.io</span>
  <span style="border:2px solid rgba(20,21,28,.3);border-radius:999px;padding:12px 20px;font-size:24px;font-weight:600">🎧 Истории — в @yessa_app</span>
 </div>
</div>""", "sky")
jobs = []
for n, h in S.items():
    p = HERE / f"v5-{n}.html"; p.write_text(h); jobs.append([str(p), str(HERE / f"yessa-collab-v5-{n:02d}.png")])
(HERE / "jobs-v5.json").write_text(json.dumps(jobs))
