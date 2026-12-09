"""Версия «сначала встреча»: 6 слайдов, лента с мероприятием на каждом слайде. Коллаб-карусель Miranna × Yessa в фирменном стиле Miranna: синий/бумажный фон, лайм и розовый акценты,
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
.rib{{position:absolute;left:72px;right:72px;bottom:96px;display:flex;align-items:center;gap:12px;font-size:24px;white-space:nowrap;font-weight:700;padding:14px 22px;border-radius:999px;background:rgba(255,255,255,.92);color:{INK};box-shadow:0 8px 20px rgba(20,21,28,.12)}}
.rib i{{width:14px;height:14px;border-radius:50%;background:#FF7A45;flex:none}}
.next{{position:absolute;right:72px;bottom:100px;font-size:28px;font-weight:700;opacity:.8}}
"""
T = 6
def top(): return '<div class="top"><div class="l"><img src="logo.png">MIRANNA × YESSA</div><span>🎧 ДАННЫЕ</span></div>'
def foot(n):
    d = "".join(f'<i class="{"on" if k == n-1 else ""}"></i>' for k in range(T))
    return f'<div class="foot"><span>Данные: открытый каталог Yessa — сервиса чувственных аудиоисторий для женщин · ноябрь 2026</span><div class="dots">{d}</div></div>'
RIB = '<div class="rib"><i></i>12 ноября · встреча с врачом-сeксологом · ссылка в шапке @miranna.io</div>'
def page(n, body, cls, nxt=True):
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>"
            + top() + body + (RIB if 1 < n < T else "") + foot(n) + "</body></html>")
def stat(n, num, title, sub, cls, img="", top=220):
    return page(n, f"""<div class="abs" style="left:72px;right:72px;top:{top}px">
 <div class="num" style="font-size:250px">{num}</div>
 <div class="t" style="margin-top:44px;max-width:900px">{title}</div>
 <div class="s" style="margin-top:28px;max-width:780px">{sub}</div></div>{img}""", cls)
S = {}
S[1] = page(1, f"""<div class="abs" style="left:72px;right:72px;top:180px">
 <div class="h" style="font-size:96px">Женщин заводит <span class="it acc">не&nbsp;то,</span> что вы думаете</div>
</div>
<div class="abs" style="left:72px;right:72px;top:520px;background:#fff;color:{INK};border-radius:44px;padding:36px;box-shadow:0 30px 60px rgba(20,21,28,.28)">
 <div style="display:flex;gap:30px;align-items:center">
  <div style="width:250px;height:250px;border-radius:26px;background:linear-gradient(160deg,{PINK},#9BAEE5);overflow:hidden;flex:none;position:relative">
   <img src="retro/woman.png" style="position:absolute;left:-30px;top:6px;width:310px;filter:grayscale(1) contrast(1.08)"></div>
  <div style="flex:1">
   <div style="font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;color:#6B6F80">СЕЙЧАС ИГРАЕТ</div>
   <div style="font-size:46px;font-weight:800;line-height:1.08;margin-top:12px">Топ историй Yessa</div>
   <div style="font-size:30px;color:#545766;margin-top:10px"><b style="color:{BLUE}">664 000</b> прослушиваний</div>
  </div></div>
 <div style="margin-top:34px;height:10px;border-radius:5px;background:#E3E5EE;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;width:38%;border-radius:5px;background:{BLUE}"></div><div style="position:absolute;left:38%;top:50%;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:{BLUE}"></div></div>
 <div style="display:flex;justify-content:space-between;font-size:22px;color:#6B6F80;margin-top:12px;font-family:'JetBrains Mono',monospace"><span>1:47</span><span>листай →</span></div>
 <div style="display:flex;justify-content:center;gap:70px;align-items:center;margin-top:14px;font-size:50px">
  <span>⏮</span><span style="width:110px;height:110px;border-radius:50%;background:{INK};color:#fff;display:grid;place-items:center;font-size:46px">▶</span><span>⏭</span></div>
</div>
<div class="abs" style="left:72px;right:72px;top:1130px;display:flex;align-items:center;gap:16px;background:#E5484D;color:#fff;border-radius:999px;padding:20px 30px;font-size:32px;font-weight:800;box-shadow:0 12px 26px rgba(0,0,0,.2)">
 <i style="width:18px;height:18px;border-radius:50%;background:#fff;flex:none"></i>Разбор с врачом-сeксологом · 12 ноября, онлайн</div>""", "b")
S[2] = page(2, f"""<div class="abs" style="left:72px;right:72px;top:200px">
 <div class="num" style="font-size:200px">№1</div>
 <div class="t" style="margin-top:34px;max-width:900px">по прослушиваниям — история, где он помогает ей впервые исследовать своё тело</div>
 <div style="margin-top:30px;max-width:640px"><span class="chip">без спешки</span><span class="chip">паузы и «ты в порядке?»</span><span class="chip">контроль у неё</span></div>
 <div class="s" style="margin-top:16px;max-width:600px">А все истории, где он бережно ведёт, — это <b style="color:{BLUE}">21%</b> прослушиваний</div>
</div>
<img class="abs st" src="retro/man.png" style="right:70px;bottom:190px;height:380px">""", "sky")
def two(n, a_num, a_txt, b_num, b_txt, cls, img=""):
    return page(n, f"""<div class="abs" style="left:72px;right:72px;top:200px">
 <div class="num" style="font-size:180px">{a_num}</div>
 <div class="t" style="margin-top:22px;font-size:46px;max-width:880px">{a_txt}</div>
 <div style="height:3px;background:currentColor;opacity:.15;margin:54px 0"></div>
 <div class="num" style="font-size:180px">{b_num}</div>
 <div class="t" style="margin-top:22px;font-size:46px;max-width:640px">{b_txt}</div></div>{img}""", cls)
S[3] = two(3, "62%", "прослушиваний — истории, где он говорит ей <span class='it acc'>«умница»</span> и&nbsp;<span class='it acc'>«ты прекрасна»</span>",
           "32%", "— с заботой после: он не отворачивается к стене, а остаётся рядом", "navy",
           '<img class="abs st" src="retro/ok-woman.png" style="right:70px;bottom:190px;width:300px;transform:rotate(-4deg)">')
S[4] = two(4, "19%", "прослушиваний — истории вообще без проникновения",
           "18%", "— про любящего мужа. О своём партнёре тоже фантазируют — и немало", "lime",
           '<img class="abs st" src="retro/wink-man.png" style="right:70px;bottom:190px;width:270px;transform:rotate(-3deg)">')
S[5] = page(5, f"""<div class="abs" style="left:72px;right:72px;top:280px">
 <div class="s" style="opacity:.75">Что из этого следует</div>
 <div class="h" style="margin-top:30px;font-size:92px">Желанию нужны <span class="it acc">восхищение, забота</span> и&nbsp;время</div>
 <div class="t" style="margin-top:56px;font-size:44px;font-weight:700">Ровно то, что первым пропадает в долгих отношениях</div>
</div>
<img class="abs st" src="retro/smirk-woman.png" style="right:70px;bottom:190px;width:300px;transform:rotate(4deg)">""", "pink")
S[6] = page(6, f"""<div class="abs" style="left:72px;right:72px;top:190px">
 <div class="h" style="font-size:86px">Как вернуть это <span class="it acc">в реальную жизнь?</span></div>
 <div class="s" style="margin-top:30px;opacity:.95">Разберём 12 ноября на онлайн-встрече Биохакинг-клуба Miranna «Я тебя люблю, но сeкса не хочу»</div>
 <div style="margin-top:44px;display:flex;gap:30px;align-items:center">
  <img src="angelina.jpg" style="width:190px;height:190px;border-radius:50%;object-fit:cover;border:7px solid {PINK}">
  <div><div class="t" style="font-size:46px">Ангелина Прыткова</div><div class="s" style="margin-top:8px;font-size:30px">врач-сeксолог, специалист по тазовому дну</div></div></div>
 <div class="t" style="margin-top:40px;font-size:44px">12 ноября · 18:30 МСК · онлайн</div>
 <div class="s" style="margin-top:12px">Вопросы можно задать анонимно, запись останется у вас</div>
 <div style="margin-top:36px;display:flex;flex-direction:column;gap:16px;align-items:flex-start">
  <span style="background:{LIME};color:{INK};border-radius:999px;padding:22px 36px;font-size:38px;font-weight:800;box-shadow:0 12px 26px rgba(0,0,0,.18)">Ссылка — в шапке @miranna.io</span>
  <span style="border:2px solid rgba(255,255,255,.6);border-radius:999px;padding:16px 30px;font-size:30px;font-weight:600">🎧 Сами истории — в @yessa_app</span>
 </div></div>""", "b")
jobs = []
for n, h in S.items():
    p = HERE / f"v1-{n}.html"; p.write_text(h); jobs.append([str(p), str(HERE / f"yessa-collab-v1-{n:02d}.png")])
(HERE / "jobs-v1.json").write_text(json.dumps(jobs))
