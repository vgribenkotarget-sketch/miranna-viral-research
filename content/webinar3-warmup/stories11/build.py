"""Прогрев к вебинару 03 — «вопросы, которые разберём» (5 сторис). Вопросы от первого лица, как их задают женщины,
без ответов (ответы — на встрече 12.11), без упрёков врачам. Стиль: пастельные карточки «анонимный вопрос», крупная цитата.
Темы из канала t.me/dr_pangy (посты 4709, 4735–4736, 4027), пересказ. Маскировка Instagram: латинская e в «сeкс», «сeксолог»."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:#14151C;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.abs{position:absolute}
.env{position:absolute;left:70px;right:70px;top:430px;background:#fff;border-radius:56px;padding:70px 64px 64px;box-shadow:0 30px 60px rgba(20,21,28,.10)}
.lab{display:flex;align-items:center;gap:18px;font-size:30px;font-weight:600;color:#6B6F80}
.lab .ic{width:64px;height:64px;border-radius:20px;display:grid;place-items:center;font-size:34px}
.quote{font-family:'Lora',serif;font-style:italic;font-weight:600;font-size:82px;line-height:1.12;letter-spacing:-.01em;margin-top:44px}
.mark{font-family:'Lora',serif;font-size:220px;line-height:.6;position:absolute;right:56px;top:70px;opacity:.18}
.foot{position:absolute;left:70px;right:70px;top:1210px;display:flex;align-items:center;gap:20px;font-size:34px;font-weight:600}
.foot i{flex:none;width:18px;height:18px;border-radius:50%;background:#14151C}
.num{position:absolute;left:70px;top:330px;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;color:#14151C;opacity:.55}
h1{font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-.035em}
p.s{font-size:42px;line-height:1.32;font-weight:500}
.chip{display:block;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35);border-radius:28px;padding:22px 30px;font-family:'Lora',serif;font-style:italic;font-weight:600;font-size:38px;line-height:1.2;margin-top:18px}
"""
BG = ["linear-gradient(165deg,#FBE3F8 0%,#F6D3F2 100%)", "linear-gradient(165deg,#E3EAFE 0%,#D2DDFC 100%)",
      "linear-gradient(165deg,#F2FBD0 0%,#E6F6A8 100%)", "linear-gradient(165deg,#F7F1E8 0%,#EFE4D2 100%)"]
IC = ["#FDB8F6", "#9BAEE5", "#D4FF3A", "#F1D9B5"]
def page(body, bg):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body style='background:{bg}'>{body}</body></html>"
QS = [
    "Пью противозачаточные — и желание будто выключили. Это из‑за таблеток?",
    "Принимаю антидепрессанты, и желание пропало. Так теперь будет всегда?",
    "Себя хочется, а мужа — нет. Что это значит?",
    "Хочется близости раз в месяц. Это нормально?",
]
S = {}
for n, q in enumerate(QS, 1):
    S[n] = page(f"""
<div class="num">ВОПРОС {n} ИЗ {len(QS)}</div>
<div class="env">
 <div class="mark">“</div>
 <div class="lab"><div class="ic" style="background:{IC[n-1]}">✉️</div>Вопрос к сeксологу</div>
 <div class="quote">«{q}»</div>
</div>
<div class="foot"><i></i>Разберём на встрече с врачом-сeксологом 12 ноября</div>
<!-- место под стикер «Опрос» («Тоже про меня» / «Не про меня») или ссылку, top 1300–1700 -->""", BG[n-1])
chips = "".join(f'<span class="chip">«{q}»</span>' for q in QS)
S[5] = f"""<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body style='background:#3D6AE8;color:#fff'>
<div class="abs" style="left:70px;right:70px;top:230px">
 <div style="font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;color:#D4FF3A">БИОХАКИНГ-КЛУБ MIRANNA · ОНЛАЙН</div>
 <h1 style="margin-top:44px">Ответы на эти и другие вопросы — 12 ноября</h1>
 <p class="s" style="margin-top:36px">Разберём на встрече с врачом-сeксологом «Я тебя люблю, но сeкса не хочу». 18:30 МСК. Свой вопрос можно задать анонимно.</p>
 <div style="margin-top:44px">{chips}</div>
</div>
<!-- стикеры «Обратный отсчёт» 12.11 18:30 и ссылка «Записаться», top 1560–1800 -->
</body></html>"""
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
