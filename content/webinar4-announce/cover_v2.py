"""Вариант обложки v2 «номер серии»: крупный №04, полоса серии встреч (02 ✓ · 03 ✓ · 04 ●), фото на всю высоту справа с растушёвкой.
python3 cover_v2.py && node render.mjs (рендерит card-cover-v2.html через RENDER_ONLY) """
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
html = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:#14151C;background:linear-gradient(170deg,#F7F3EE 0%,#F4E9F3 55%,#E9EDFB 100%);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.ph{{position:absolute;right:-170px;bottom:0;height:1160px;
 -webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 30%),linear-gradient(0deg,#000 80%,transparent 100%);-webkit-mask-composite:source-in;filter:brightness(1.13) saturate(1.05)}}
.no{{position:absolute;right:64px;top:232px;z-index:2;font-family:'Unbounded';font-weight:800;font-size:260px;line-height:.8;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:4px rgba(61,106,232,.55)}}
.brand{{position:absolute;left:72px;right:72px;top:66px;display:flex;justify-content:space-between;align-items:center;font:500 22px 'JetBrains Mono',monospace;letter-spacing:.2em;color:#3D6AE8}}
.brand .l{{display:flex;align-items:center;gap:14px}} .brand img{{width:52px;height:52px;border-radius:12px}}
.series{{position:absolute;left:72px;top:160px;display:flex;gap:10px;align-items:center}}
.s{{display:flex;align-items:center;gap:10px;border-radius:999px;padding:12px 20px 12px 14px;font-size:24px;font-weight:600;background:rgba(255,255,255,.55);color:#6B6E7E}}
.s i{{font:800 22px 'Unbounded';font-style:normal;background:#fff;border-radius:999px;padding:6px 10px;color:#9BA0B5}}
.s.on{{background:#14151C;color:#fff}} .s.on i{{background:#D4FF3A;color:#14151C}}
.s .ck{{color:#3D6AE8;font-weight:800}}
.col{{position:absolute;left:72px;top:290px;width:600px;display:flex;flex-direction:column;align-items:flex-start}}
h1{{font-family:'Unbounded';font-weight:800;font-size:96px;line-height:.98;letter-spacing:-.045em}}
h1 em{{font-style:normal;color:#3D6AE8}}
.sub{{margin-top:30px;width:520px;font-size:34px;line-height:1.3;font-weight:500;color:#2A2C38}}
.st{{margin-top:44px;width:470px;background:#D4FF3A;border-radius:28px;padding:22px 26px;transform:rotate(-2deg);box-shadow:0 18px 40px rgba(20,21,28,.18)}}
.st b{{display:block;font-family:'Unbounded';font-weight:800;font-size:72px;letter-spacing:-.04em;line-height:1}}
.st span{{display:block;margin-top:8px;font-size:26px;line-height:1.28;font-weight:600}}
.bot{{position:absolute;left:0;right:0;bottom:0;height:150px;background:#14151C;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px}}
.bot .who b{{display:block;font-size:40px;font-weight:800;letter-spacing:-.02em}}
.bot .who span{{display:block;margin-top:4px;font-size:24px;color:#C9CCD9}}
.bot .dt{{text-align:right}} .bot .dt b{{display:block;white-space:nowrap;font-family:'Unbounded';font-weight:700;font-size:34px;color:#D4FF3A}}
.bot .dt span{{display:block;margin-top:4px;font-size:24px;color:#C9CCD9}}
</style></head><body>
<div class="no">04</div>
<img class="ph" src="polina-4.jpg">
<div class="brand"><div class="l"><img src="logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div><span style="opacity:.7">1/7</span></div>
<div class="series"><span class="s"><i>02</i>гинеколог <span class="ck">✓</span></span><span class="s"><i>03</i>сeксолог <span class="ck">✓</span></span><span class="s on"><i>04</i>онколог</span></div>
<div class="col"><h1>Рак:<br>что правда <em>опасно</em></h1>
<div class="sub">Сковородки, гель-лак, родинки, ВПЧ и&nbsp;наследственность — что требует внимания, а&nbsp;что нет</div>
<div class="st"><b>38%</b><span>случаев рака можно предотвратить — по&nbsp;оценке ВОЗ. Как именно — листайте&nbsp;→</span></div></div>
<div class="bot"><div class="who"><b>Полина Шило</b><span>врач-онколог, Санкт-Петербург</span></div><div class="dt"><b>26 ноября · 18:30</b><span>по Москве · онлайн в Zoom</span></div></div>
</body></html>"""
(D / "card-cover-v2.html").write_text(html)
