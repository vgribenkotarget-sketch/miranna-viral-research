"""Прогрев к вебинару 03 — сторис 02.11: «бонобо и рассогласование возбуждения». Стиль: VHS-кассета + протокол.
Источники:
- Chivers M.L., Bailey J.M., 2005, Biological Psychology — у женщин генитальная реакция на видео спаривания бонобо при
  отсутствии субъективного возбуждения (по The Globe and Mail; повтор — Chivers et al., 2007, J Pers Soc Psychol).
- Archives of Sexual Behavior, 2024 (doi:10.1007/s10508-024-02917-2) — андрофильные женщины: генитальная реакция на все
  стимулы, включая бонобо, без субъективного возбуждения.
- Chivers M.L., Seto M.C., Lalumière M.L., Laan E., Grimbos T., 2010, Archives of Sexual Behavior — метаанализ 132 исследований:
  согласованность генитального и субъективного возбуждения у мужчин r=.66, у женщин r=.26.
Маскировка Instagram: латинская e в «сeкс», «сeксолог»."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;background:#111;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.paper{background:#EDE6D6;color:#1E1E1E} body.blue{background:#3D6AE8}
.abs{position:absolute}
.mono{font-family:'JetBrains Mono',monospace}
h1{font-weight:800;font-size:88px;line-height:1.02;letter-spacing:-.035em}
h2{font-weight:800;font-size:68px;line-height:1.06;letter-spacing:-.03em}
p.s{font-size:42px;line-height:1.32;font-weight:500}
.vhs{position:absolute;left:60px;right:60px;top:300px;height:640px;border-radius:26px;overflow:hidden;
 background:radial-gradient(ellipse at 50% 55%,#3a5a3a 0%,#1d2b1d 60%,#0b120b 100%)}
.vhs:after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.06) 0 2px,transparent 2px 5px);mix-blend-mode:screen}
.vhs .osd{position:absolute;font-family:'JetBrains Mono',monospace;font-size:34px;color:#F5F5F5;text-shadow:2px 2px 0 rgba(0,0,0,.6);letter-spacing:.08em}
.rec{display:inline-block;width:26px;height:26px;border-radius:50%;background:#FF3B30;margin-right:12px;vertical-align:-2px}
.apes{position:absolute;left:0;right:0;top:170px;text-align:center;font-size:250px;filter:blur(3px) saturate(.7) contrast(1.1);opacity:.92}
.sheet{background:#FBF8F1;border-radius:18px;box-shadow:0 20px 40px rgba(0,0,0,.18);padding:56px 56px 60px;transform:rotate(-1.2deg)}
.sheet .hd{font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.16em;color:#8A8270;border-bottom:2px dashed #CFC6B2;padding-bottom:22px;margin-bottom:30px}
.line{display:flex;gap:24px;align-items:flex-start;font-size:42px;line-height:1.25;margin:26px 0}
.line b{font-weight:800}
.ok{flex:none;width:58px;height:58px;border-radius:12px;background:#D4FF3A;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800}
.no{flex:none;width:58px;height:58px;border-radius:12px;background:#FDB8F6;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800}
.stamp{display:inline-block;border:6px solid #E5484D;color:#E5484D;font-weight:800;font-size:46px;padding:10px 26px;border-radius:12px;transform:rotate(-6deg);letter-spacing:.04em}
.src{font-size:24px;line-height:1.4;color:rgba(255,255,255,.5)}
.paper .src{color:#8A8270}
.lime{color:#D4FF3A}.pink{color:#FDB8F6}
"""
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
S = {}
S[1] = page("""
<div class="vhs">
 <div class="osd" style="left:36px;top:30px"><span class="rec"></span>REC</div>
 <div class="osd" style="right:36px;top:30px">ЛАБОРАТОРИЯ</div>
 <div class="apes">🐒🐒</div>
 <div class="osd" style="left:36px;bottom:30px">ПЛЕЙ ▶</div>
 <div class="osd" style="right:36px;bottom:30px">00:01:47</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1010px">
 <h1>Женщинам показали видео, как спариваются обезьяны</h1>
 <p class="s" style="margin-top:36px;color:rgba(255,255,255,.75)">А датчики следили, как реагирует тело. Что они показали?</p>
</div>
<!-- место под стикер «Викторина»: «Ничего» / «Возбуждение» ✅ / «Отвращение», top 1500–1800 -->""")
S[2] = page("""
<div class="abs" style="left:70px;right:70px;top:330px">
 <div class="sheet">
  <div class="hd">ПРОТОКОЛ ЭКСПЕРИМЕНТА · ВИДЕО «БОНОБО»</div>
  <div class="line"><div class="ok">✓</div><div><b>Датчики:</b> тело отреагировало возбуждением</div></div>
  <div class="line"><div class="no">✕</div><div><b>Сами женщины:</b> «Меня это вообще не возбуждает»</div></div>
  <div style="margin-top:44px"><span class="stamp">ПОВТОРИЛИ В 2024</span></div>
 </div>
 <h2 style="margin-top:110px">Так кто врёт: тело или голова?</h2>
</div>
<div class="abs src" style="left:80px;right:80px;bottom:150px">Chivers, Bailey, 2005, Biological Psychology; повтор — Archives of Sexual Behavior, 2024</div>""", "paper")
S[3] = page("""
<div class="abs" style="left:80px;right:80px;top:520px">
 <h1>Никто <span class="lime">не врёт</span></h1>
 <p class="s" style="margin-top:56px">У женщин тело часто откликается автоматически, почти на всё, что хоть как-то связано с сeксом. Это рефлекс, а не «хочу».</p>
 <p class="s" style="margin-top:44px;color:rgba(255,255,255,.75)">Учёные свели 132 исследования: у мужчин реакция тела и собственное ощущение возбуждения совпадают заметно чаще, чем у женщин.</p>
</div>
<div class="abs src" style="left:80px;right:80px;bottom:150px">Chivers et al., 2010, Archives of Sexual Behavior — метаанализ 132 исследований</div>""")
S[4] = page("""
<div class="abs" style="left:80px;right:80px;top:380px">
 <h2>Поэтому бывает и наоборот</h2>
 <div class="sheet" style="margin-top:70px;transform:rotate(1deg)">
  <div class="line"><div class="no">✕</div><div>Любишь его, хочешь близости, а тело не откликается</div></div>
  <div class="line"><div class="no">✕</div><div>Тело откликается, а хотеть не хочется</div></div>
 </div>
 <p class="s" style="margin-top:80px">И кажется, что с тобой что-то не так. Но желание и возбуждение — <b>разные процессы</b>, и они не обязаны совпадать.</p>
</div>
<!-- место под стикер «Слайдер» 🫣: top 1560–1760 -->""", "paper")
S[5] = page("""
<div class="abs" style="left:80px;right:80px;top:300px">
 <div class="mono" style="font-size:26px;letter-spacing:.18em;color:#D4FF3A">БИОХАКИНГ-КЛУБ MIRANNA · ОНЛАЙН</div>
 <h1 style="margin-top:56px;font-size:84px">12 ноября разберём это с врачом-сeксологом</h1>
 <p class="s" style="margin-top:46px">Ангелина Прыткова расскажет, как устроены желание и возбуждение, почему они не всегда совпадают и что с этим делать.</p>
 <p class="s" style="margin-top:34px;color:#D6E2FC">Встреча «Я тебя люблю, но сeкса не хочу»<br>18:30 МСК</p>
</div>
<div class="abs" style="left:80px;right:80px;top:1250px;font-size:40px;font-weight:700;text-align:center">Подробности и запись 👇</div>""", "blue")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
