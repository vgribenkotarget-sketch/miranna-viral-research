"""Прогрев к вебинару 03 — сторис 02.11, шок-факт «разрыв в оргaзмах». Стиль: табло/поиск (новый).
Источник: Frederick D.A., St. John H.K., Garcia J.R., Lloyd E.A., 2018, Archives of Sexual Behavior 47:273–288,
doi:10.1007/s10508-017-0939-z — онлайн-опрос 52 588 взрослых США; «обычно или всегда» получают оргaзм:
гетеросексуальные мужчины 95%, лесбиянки 86%, гетеросексуальные женщины 65%.
Маскировка Instagram: латинские e/a в «сeкс», «оргaзм», «сeксолог»."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;background:#0E0F14;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.light{background:#F2F0EC;color:#14151C} body.blue{background:#3D6AE8}
.mono{font-family:'JetBrains Mono',monospace;letter-spacing:.14em;text-transform:uppercase}
.abs{position:absolute}
.tag{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;padding:12px 22px;border:2px solid currentColor;border-radius:999px}
h1{font-weight:800;font-size:96px;line-height:1.0;letter-spacing:-.035em}
h2{font-weight:800;font-size:70px;line-height:1.05;letter-spacing:-.03em}
p.s{font-size:42px;line-height:1.3;font-weight:500}
.lime{color:#D4FF3A}.pink{color:#FDB8F6}
.row{display:flex;align-items:center;gap:26px;margin-bottom:46px}
.lbl{font-size:36px;font-weight:600;line-height:1.15;margin-bottom:14px}
.bar{height:96px;border-radius:20px;display:flex;align-items:center;justify-content:flex-end;padding-right:28px;font-family:'Unbounded',sans-serif;font-weight:800;font-size:56px;color:#0E0F14}
.src{font-size:24px;line-height:1.4;color:rgba(255,255,255,.55)}
.light .src{color:#6B6F80}
.quiz{border:3px dashed rgba(255,255,255,.35);border-radius:36px;height:470px;display:flex;align-items:center;justify-content:center;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.14em;color:rgba(255,255,255,.4);text-align:center}
.search{background:#fff;border-radius:60px;box-shadow:0 18px 40px rgba(20,21,28,.12);display:flex;align-items:center;gap:22px;padding:34px 36px;font-size:38px;white-space:nowrap;color:#14151C}
.search svg{flex:none}
.caret{display:inline-block;width:4px;height:52px;background:#3D6AE8;vertical-align:-8px;margin-left:4px}
.card{background:#fff;color:#14151C;border-radius:40px;padding:50px 54px}
.link{border:3px dashed rgba(255,255,255,.5);border-radius:28px;height:130px;display:flex;align-items:center;justify-content:center;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.14em;color:rgba(255,255,255,.7)}
"""
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
SRC = "Frederick et al., 2018, Archives of Sexual Behavior · опрос 52 588 взрослых · доля тех, кто «обычно или всегда» получает оргaзм с партнёром"
S = {}
S[1] = page(f"""
<div class="abs" style="left:80px;right:80px;top:250px">
 <span class="tag lime">ИССЛЕДОВАНИЕ · 52 588 ЧЕЛОВЕК</span>
 <h1 style="margin-top:60px">Учёные спросили: как часто вы получаете <span class="lime">оргaзм</span> с партнёром?</h1>
 <p class="s" style="margin-top:50px;color:rgba(255,255,255,.75)">Угадаете, у кого результат<br>хуже всех?</p>
</div>
<!-- место под стикер «Викторина»: top 1150–1650 -->""")
def bar(label, pct, color, w):
    return f'<div class="lbl">{label}</div><div class="row" style="margin-bottom:54px"><div class="bar" style="width:{w}px;background:{color}">{pct}%</div></div>'
S[2] = page(f"""
<div class="abs" style="left:80px;right:80px;top:250px">
 <span class="tag pink">ОТВЕТ</span>
 <h2 style="margin-top:50px">Обычно или всегда получают оргaзм:</h2>
 <div style="margin-top:80px">
  {bar("Мужчины в парах с женщинами", 95, "#D6E2FC", 880)}
  {bar("Женщины в парах с женщинами", 86, "#FDB8F6", 796)}
  {bar("Женщины в парах с мужчинами", 65, "#D4FF3A", 602)}
 </div>
 <p class="s" style="margin-top:40px">Те же женские тела.<br><span class="lime">Разница — 21 пункт.</span></p>
</div>
<div class="abs src" style="left:80px;right:80px;bottom:150px">{SRC}</div>""")
S[3] = page(f"""
<div class="abs" style="left:80px;right:80px;top:420px">
 <h1>Значит, дело не в «сложном» женском теле</h1>
 <div class="card" style="margin-top:80px">
  <p class="s" style="font-size:40px">Авторы исследования связывают разрыв с тем, что происходит в постели. Женщины, у которых получалось чаще, говорили:</p>
  <p class="s" style="font-size:40px;margin-top:30px;font-weight:700">· близость длится дольше<br>· в ней больше ласк, а не только сeкс<br>· они просят партнёра о том, что им нравится</p>
 </div>
</div>
<div class="abs src" style="left:80px;right:80px;bottom:150px">Frederick et al., 2018, Archives of Sexual Behavior</div>""", "light")
S[4] = page("""
<div class="abs" style="left:60px;right:60px;top:560px">
 <div class="search"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#6B6F80" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
 <span>почему с собой получается, а с ним нет<span class="caret"></span></span></div>
</div>
<div class="abs" style="left:80px;right:80px;top:900px">
 <h2>Иногда такой вопрос проще задать поисковику, чем партнёру</h2>
 <p class="s" style="margin-top:44px;color:#3B3E4C">Потому что неловко, страшно его обидеть и непонятно, с чего начать.</p>
 <!-- место под стикер «Слайдер» 🫣: top 1500–1700 -->
</div>""", "light")
S[5] = page("""
<div class="abs" style="left:80px;right:80px;top:250px">
 <span class="tag lime">БИОХАКИНГ-КЛУБ MIRANNA · ОНЛАЙН</span>
 <h1 style="margin-top:60px;font-size:84px">12 ноября разберём это с врачом-сeксологом</h1>
 <p class="s" style="margin-top:46px">Ангелина Прыткова расскажет, почему с собой получается, а с партнёром нет, и как говорить об этом без обид.</p>
 <p class="s" style="margin-top:34px;color:#D6E2FC">Встреча «Я тебя люблю, но сeкса не хочу»<br>18:30 МСК</p>
</div>
<div class="abs" style="left:80px;right:80px;top:1250px;font-size:40px;font-weight:700;text-align:center">Подробности и запись 👇</div>""", "blue")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
