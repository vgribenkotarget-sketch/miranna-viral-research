"""Обложка второго поста в «Холодный душ» 26.11 (угол: скрининги), 1280x960, стиль обложки v2 «серия».
python3 tg_cover_skrining.py -> telegram/tg-holoddush-2.html -> PNG"""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text().replace("url(fonts/", "url(../fonts/")
HEADS = [("fox.png", 660, 50, 470, -4), ("nails.png", 820, 150, 420, 3), ("upf.png", 660, 260, 400, 2)]
heads = "" and "".join(f'<div class="hd" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><img src="../heads/{f}"></div>' for f, x, y, w, r in HEADS)
html = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1280px;height:960px}}
body{{font-family:'Golos Text',sans-serif;color:#14151C;background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.hd{{position:absolute;box-shadow:0 14px 30px rgba(20,21,28,.18);border-radius:8px;overflow:hidden;background:#fff;opacity:.92}}
.hd img{{display:block;width:100%}}
.ph{{position:absolute;right:-110px;bottom:0;height:860px;z-index:2;filter:brightness(1.13) saturate(1.05);
 -webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 30%),linear-gradient(0deg,#000 80%,transparent 100%);-webkit-mask-composite:source-in}}
.brand{{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:14px;font:500 20px 'JetBrains Mono',monospace;letter-spacing:.2em;color:#3D6AE8}}
.brand img{{width:46px;height:46px;border-radius:11px}}
.series{{position:absolute;left:64px;top:132px;display:flex;gap:10px}}
.s{{display:flex;align-items:center;gap:10px;border-radius:999px;padding:10px 18px 10px 12px;font-size:21px;font-weight:600;background:rgba(255,255,255,.7);color:#6B6E7E}}
.s i{{font:800 19px 'Unbounded';font-style:normal;background:#fff;border-radius:999px;padding:5px 9px;color:#9BA0B5}}
.s.on{{background:#14151C;color:#fff}} .s.on i{{background:#D4FF3A;color:#14151C}} .s .ck{{color:#3D6AE8;font-weight:800}}
.col{{position:absolute;left:64px;top:206px;width:640px;z-index:3}}
h1{{font-family:'Unbounded';font-weight:800;font-size:68px;line-height:1.02;letter-spacing:-.045em}}
h1 em{{font-style:normal;color:#3D6AE8}}
.sub{{margin-top:24px;width:520px;font-size:28px;line-height:1.3;font-weight:500;color:#2A2C38}}
.st{{margin-top:34px;display:inline-block;background:#D4FF3A;border-radius:22px;padding:16px 22px;transform:rotate(-2deg);box-shadow:0 14px 30px rgba(20,21,28,.16);font-size:23px;font-weight:600;line-height:1.3;width:430px}}
.st b{{font-family:'Unbounded';font-weight:800;font-size:46px;letter-spacing:-.04em;margin-right:10px;vertical-align:-4px}}
.bot{{position:absolute;left:0;right:0;bottom:0;height:120px;background:#14151C;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 64px;z-index:4}}
.bot .who b{{display:block;font-size:34px;font-weight:800;letter-spacing:-.02em}}
.bot .who span{{display:block;margin-top:2px;font-size:21px;color:#C9CCD9}}
.bot .dt{{text-align:right}} .bot .dt b{{display:block;white-space:nowrap;font-family:'Unbounded';font-weight:700;font-size:32px;color:#D4FF3A}}
.bot .dt span{{display:block;margin-top:4px;font-size:21px;color:#C9CCD9}}
</style></head><body>
{heads}
<img class="ph" src="../polina-4.jpg">
<div class="brand"><img src="../logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>
<div class="series"><span class="s"><i>02</i>гинеколог <span class="ck">✓</span></span><span class="s"><i>03</i>сексолог <span class="ck">✓</span></span><span class="s on"><i>04</i>онколог</span></div>
<div class="col">
<h1>Что проверять,<br>если <em>ничего</em><br><em>не болит</em></h1>
<div class="sub">Онкомаркеры, МРТ всего тела, флюорография — что из этого скрининг, а&nbsp;что нет</div>
<div class="st"><b>≈40%</b>случаев рака в России выявляют НЕ на ранней стадии</div>
</div>
<div class="bot"><div class="who"><b>Полина Шило</b><span>врач-онколог · онлайн-встреча в Zoom</span></div><div class="dt"><b>Сегодня · 18:30</b><span>по Москве · запись останется</span></div></div>
</body></html>"""
(D / "telegram" / "tg-holoddush-2.html").write_text(html)
