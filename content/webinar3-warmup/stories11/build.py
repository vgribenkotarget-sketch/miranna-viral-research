"""Прогрев к вебинару 03 — сторис «вопросы без ответов» (телевикторина). Только вопросы, ответы — на встрече 12.11.
Стикер — «Опрос» (не «Викторина»: викторина сразу раскрывает ответ). Без ответов и без атрибуции спикеру.
Темы из канала t.me/dr_pangy (посты 4709, 4735–4736, 4027), пересказ. Маскировка Instagram: латинская e в «сeкс», «сeксолог»."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:radial-gradient(ellipse at 50% 30%,#3B2A8C 0%,#1E1452 55%,#0E0A2A 100%)}
body.ans{background:radial-gradient(ellipse at 50% 30%,#F7F3EE 0%,#EDE7F7 60%,#DDE4FB 100%);color:#14151C}
body.blue{background:#3D6AE8}
.abs{position:absolute}
.top{position:absolute;left:80px;right:80px;top:230px;display:flex;justify-content:space-between;align-items:center}
.badge{font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;padding:12px 24px;border-radius:999px;border:2px solid #D4FF3A;color:#D4FF3A}
.ans .badge{border-color:#3D6AE8;color:#3D6AE8}
.dots{display:flex;gap:14px}.dots i{width:22px;height:22px;border-radius:50%;background:rgba(255,255,255,.25)}.dots i.on{background:#D4FF3A}
.ans .dots i{background:#C9CFE3}.ans .dots i.on{background:#3D6AE8}
.qbox{position:absolute;left:60px;right:60px;top:380px;border-radius:48px;padding:60px 56px;background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.04));border:3px solid rgba(255,255,255,.25)}
.kicker{font-size:32px;font-weight:600;color:#C9C3F2;line-height:1.3}
h1{font-weight:800;font-size:76px;line-height:1.06;letter-spacing:-.03em;margin-top:26px}
h2{font-weight:800;font-size:64px;line-height:1.08;letter-spacing:-.03em}
p.s{font-size:40px;line-height:1.34;font-weight:500}
.mut{color:#C9C3F2}.ans .mut{color:#545766}
.lime{color:#D4FF3A}.blue-t{color:#3D6AE8}
.hint{position:absolute;left:80px;right:80px;font-size:30px;color:rgba(255,255,255,.55);text-align:center;font-family:'JetBrains Mono',monospace;letter-spacing:.1em}
.ok{display:inline-flex;align-items:center;gap:16px;background:#D4FF3A;color:#14151C;border-radius:999px;padding:16px 30px;font-weight:800;font-size:38px}
.doc{display:flex;align-items:center;gap:24px;background:#fff;border-radius:999px;padding:12px 34px 12px 12px;box-shadow:0 14px 34px rgba(20,21,28,.10);align-self:flex-start}
.doc img{width:96px;height:96px;border-radius:50%;object-fit:cover}
.doc b{display:block;font-size:32px;font-weight:800}.doc span{display:block;font-size:26px;color:#545766}
.card{background:#fff;border-radius:40px;padding:48px 50px;box-shadow:0 16px 36px rgba(61,106,232,.12)}
.warn{display:flex;gap:20px;align-items:flex-start;background:#FDE8E8;border-radius:28px;padding:30px 34px;font-size:34px;line-height:1.3;font-weight:600;color:#7A1F22}
"""
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
N = 4
def top(n):
    d = "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(N))
    return f'<div class="top"><span class="badge">ВОПРОС {n} ИЗ {N}</span><div class="dots">{d}</div></div>'
def q(n, kicker, title, sub="", fs=96):
    sub_html = f'<p class="s mut" style="margin-top:40px">{sub}</p>' if sub else ""
    return page(top(n) + f"""
<div class="qbox">
 <div class="kicker">{kicker}</div>
 <h1 style="font-size:{fs}px">{title}</h1>{sub_html}
</div>
<div class="hint" style="top:1780px">ОТВЕТ — НА ВСТРЕЧЕ 12 НОЯБРЯ</div>
<!-- место под стикер «Опрос», top 1300–1650 -->""")
S = {}
S[1] = q(1, "История с приёма врача", "Гинеколог выписала противозачаточные таблетки, чтобы вернуть желание", "Как думаете, сработает?", fs=80)
S[2] = q(2, "Сочетание, которого побаиваются сeксологи", "Антидепрессанты и противозачаточные одновременно. Что будет с желанием?", fs=84)
S[3] = q(3, "Вопрос, который стесняются задать", "Можно ли хотеть себя, но не хотеть мужа?")
S[4] = q(4, "Вопрос про «норму»", "Нормально ли хотеть близости раз в месяц?")
S[5] = page("""
<div class="abs" style="left:80px;right:80px;top:300px">
 <div style="font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;color:#D4FF3A">БИОХАКИНГ-КЛУБ MIRANNA · ОНЛАЙН</div>
 <h1 style="margin-top:56px;font-size:84px">Ответы на все четыре — 12 ноября</h1>
 <p class="s" style="margin-top:46px">Разберём с врачом-сeксологом на встрече «Я тебя люблю, но сeкса не хочу». И ответим на ваши вопросы — анонимно.</p>
 <p class="s" style="margin-top:34px;color:#D6E2FC">18:30 МСК</p>
</div>
<!-- стикер «Вопрос» ~top 980; «Обратный отсчёт» 12.11 18:30 и ссылка «Записаться», top 1350–1750 -->""", "blue")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
