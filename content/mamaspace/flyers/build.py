"""Builds the Mama Fest flyers (HTML) — render to PDF with headless Chromium (render.sh).

flyer-a-promo40.html            — app first, then coaches with −40% (MIRANNA500)
flyer-b-certificate-XXXX.html   — free session certificates (MIRANNA92), one per number
"""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

APP_LINK = "https://miran.onelink.me/FJ1l?af_xp=custom&pid=partner&c=mamaspace"
TG = "https://t.me/+DpOEZM2_wgUzM2My"

PROMO = "MIRANNA500"
PROMO_FREE = "MIRANNA92"
CERT_CODES = ["MF-2026-0417", "MF-2026-0418", "MF-2026-0419"]
VALID = "31 октября 2026"  # placeholder until the client confirms

CSS = """
@page{size:148mm 210mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#5A5D6B;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#FAF9F7}
html,body{width:148mm;height:210mm}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--paper);position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
a{color:inherit;text-decoration:none}

.hero{position:absolute;left:0;top:0;width:148mm;height:86mm;background:linear-gradient(115deg,#DCE5FD 0%,#E8EDFB 55%,#EEF6F0 100%);clip-path:polygon(0 0,100% 0,100% 80%,0 100%)}
.tile{position:absolute;border-radius:3.2mm}

.wrap{position:absolute;left:12mm;right:12mm;top:10mm;bottom:7mm;display:flex;flex-direction:column;justify-content:space-between}
.top{display:flex;align-items:center;gap:2.6mm}
.top img{width:8.5mm;height:8.5mm;border-radius:2.2mm}
.chip{font-family:'JetBrains Mono',monospace;font-weight:500;font-size:7.2pt;letter-spacing:.3em;color:var(--blue)}
.chip b{color:var(--ink);font-weight:500}

h1{font-weight:800;font-size:20pt;line-height:1.06;letter-spacing:-.025em;width:110mm}
h1 em{font-style:normal;color:var(--blue)}
.lead{font-size:9pt;line-height:1.45;color:var(--sub);font-weight:500;margin-top:2.6mm;width:112mm}
h2{font-weight:800;font-size:12.5pt;letter-spacing:-.015em}
h2 em{font-style:normal;color:var(--blue)}
h3{font-weight:700;font-size:9.6pt;margin-bottom:2.4mm}
.trust{font-size:7.6pt;color:var(--sub);margin-top:1.2mm}
.trust b{color:var(--blue-d);font-weight:700}

/* app features: plain columns with thin dividers, no boxes */
.feat{display:grid;grid-template-columns:repeat(3,1fr);margin-top:4.5mm}
.feat div{padding:0 3mm;border-left:.3mm solid #C9D3F2}
.feat div:first-child{padding-left:0;border-left:0}
.feat b{display:block;font-size:8.4pt;font-weight:700;margin-bottom:.8mm}
.feat span{display:block;font-size:7.2pt;line-height:1.35;color:var(--sub)}

/* offer */
.offer{margin-top:3mm;border-radius:5mm;background:var(--blue);color:#fff;display:flex;align-items:center;padding:4.2mm 5mm 4.2mm 6mm}
.offer .big{font-family:'Unbounded',sans-serif;font-weight:800;line-height:.9;letter-spacing:-.04em}
.offer .cap{font-size:8.8pt;font-weight:600;margin-top:2mm;line-height:1.3}
.offer .num{font-size:7.4pt;opacity:.85;margin-top:1.4mm;font-weight:600}
.offer .r{margin-left:auto;display:flex;flex-direction:column;align-items:flex-end;gap:1.6mm}
.code-l{font-family:'JetBrains Mono',monospace;font-size:6.6pt;letter-spacing:.25em;opacity:.85}
.code{background:var(--lime);color:var(--ink);font-family:'JetBrains Mono',monospace;font-weight:500;font-size:13pt;letter-spacing:.08em;padding:2.4mm 4mm;border-radius:2.6mm;border:.45mm dashed rgba(20,21,28,.55)}
.valid{font-size:6.8pt;opacity:.85}

/* who: plain 2x2 list, colored markers, no cards */
.who{display:grid;grid-template-columns:1fr 1fr;column-gap:6mm;row-gap:2.6mm}
.who div{display:grid;grid-template-columns:3.4mm 1fr;align-items:baseline}
.who i{width:2.2mm;height:2.2mm;border-radius:.6mm;display:block}
.who b{font-size:8.4pt;font-weight:700;display:block}
.who span{grid-column:2;font-size:7.4pt;color:var(--sub);line-height:1.3}

/* steps: one row, numbers + text, no cards */
.steps{display:grid;grid-template-columns:repeat(3,1fr);column-gap:4mm}
.st{display:flex;gap:2mm;align-items:flex-start}
.n{flex:none;width:6mm;height:6mm;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:7.6pt;display:grid;place-items:center}
.st b{display:block;font-weight:700;font-size:8.4pt;line-height:1.2;margin-bottom:.6mm}
.st span{display:block;font-size:7.2pt;line-height:1.3;color:var(--sub)}

.cta{height:12.5mm;border-radius:3.6mm;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 3mm 0 5.5mm}
.cta b{font-weight:700;font-size:11pt}
.cta small{display:block;font-size:6.4pt;opacity:.6;font-weight:500;margin-top:.4mm;font-family:'JetBrains Mono',monospace}
.arrow{width:8.6mm;height:8.6mm;border-radius:50%;background:var(--lime);display:grid;place-items:center}

/* cold shower: light row, no box */
.cs{display:flex;gap:3mm;align-items:center;padding-top:3.4mm;border-top:.3mm solid var(--line)}
.cs img{width:10mm;height:10mm;border-radius:50%;flex:none}
.cs .t{flex:1}
.cs .t b{display:block;font-weight:700;font-size:8.6pt;margin-bottom:.6mm}
.cs .t span{display:block;font-size:7pt;line-height:1.35;color:var(--sub)}
.cs .btn{flex:none;color:var(--blue);font-weight:700;font-size:8pt;white-space:nowrap}

.fine{font-size:5.9pt;color:#8A8D99;display:flex;justify-content:space-between;margin-top:2.4mm}
"""

ARROW = '<svg width="14" height="10" viewBox="0 0 14 10"><path d="M1 5h11M8 1l4 4-4 4" fill="none" stroke="#14151C" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'

DECOR = """
<div class="hero"></div>
<div class="tile" style="right:-4mm;top:7mm;width:17mm;height:17mm;background:var(--blue)"></div>
<div class="tile" style="right:14.5mm;top:7mm;width:9mm;height:9mm;background:var(--pink)"></div>
<div class="tile" style="right:-2mm;top:25.5mm;width:10mm;height:10mm;background:var(--lime)"></div>
"""

TRUST = '<div class="trust"><b>✓</b> Все коучи сертифицированы &nbsp; <b>✓</b> Отбираем вручную &nbsp; <b>✓</b> Только по приглашению</div>'

WHO = """
<section>
<h3>Кто вас ждёт</h3>
<div class="who">
 <div><i style="background:var(--pink)"></i><b>Материнство и дети</b><span>Детский психолог, коучи по родительству</span></div>
 <div><i style="background:var(--blue)"></i><b>Стресс и усталость</b><span>Коучи по стресс-менеджменту</span></div>
 <div><i style="background:var(--lime)"></i><b>Тело и питание</b><span>Нутрициологи, коучи по здоровью</span></div>
 <div><i style="background:var(--peri)"></i><b>Возвращение к работе</b><span>Карьерные коучи</span></div>
</div>
</section>"""

def steps(title):
    return f"""
<section>
<h3>{title}</h3>
<div class="steps">
  <div class="st"><div class="n">1</div><p><b>Скачайте приложение</b><span>по кнопке ниже</span></p></div>
  <div class="st"><div class="n">2</div><p><b>Выберите коуча</b><span>под свой запрос</span></p></div>
  <div class="st"><div class="n">3</div><p><b>Примените промокод</b><span>при оплате сессии</span></p></div>
</div>
</section>"""

CTA = f'<a class="cta" href="{APP_LINK}"><div><b>Скачать Miranna</b><small>iOS и Android</small></div><span class="arrow">{ARROW}</span></a>'

def footer(fine):
    return f"""
<section>
<a class="cs" href="{TG}">
  <img src="cs-avatar.jpg">
  <div class="t"><b>Сообщество «Холодный душ»</b>
  <span>Женщины делятся личным опытом, а мы — выводами научных исследований простым языком.</span></div>
  <span class="btn">Вступить →</span>
</a>
<div class="fine"><span>{fine}</span><span>miranna.io</span></div>
</section>"""

def page(body, title):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>{title}</title>
<style>{FONTS}{CSS}</style></head><body>{DECOR}<div class="wrap">{body}</div></body></html>"""

A = f"""
<div class="top"><img src="logo.png"><span class="chip">MIRANNA <b>×</b> MAMA FEST</span></div>
<section>
<h1>Забота о себе, на которую <em>правда есть время</em></h1>
<div class="lead">Miranna — короткие аудиоразборы книг о женском здоровье и физиологии и подкастов экспертов, которые занимаются именно женским здоровьем и велнесом.</div>
<div class="feat">
  <div><b>🎧 На ходу</b><span>На прогулке с коляской или пока малыш спит</span></div>
  <div><b>📚 Без воды</b><span>Только главное из каждой книги и выпуска</span></div>
  <div><b>🔬 С опорой на науку</b><span>Без мифов и чувства вины</span></div>
</div>
</section>
<section>
<h2>А ещё — <em>личные коучи</em></h2>
{TRUST}
<div class="offer">
  <div><div class="big" style="font-size:32pt">−40%</div><div class="cap">на сессию с любым<br>коучем Miranna</div></div>
  <div class="r"><span class="code-l">ПРОМОКОД</span><span class="code">{PROMO}</span><span class="valid">действует до {VALID}</span></div>
</div>
</section>
{WHO}
{steps("Скидка в 3 шага")}
{CTA}
{footer("Образовательный формат, не заменяет медицинскую помощь.")}
"""

def cert(code):
    return f"""
<div class="top"><img src="logo.png"><span class="chip">ПОДАРОК <b>·</b> MIRANNA × MAMA FEST</span></div>
<section>
<h1>Ваша бесплатная <em>сессия с&nbsp;коучем</em></h1>
<div class="lead">Онлайн-сессия один на один с одним из 50 специалистов: психологи, нутрициологи, коучи по родительству, по стрессу и ментальному благополучию, карьерные коучи.</div>
{TRUST.replace('class="trust"', 'class="trust" style="margin-top:2.4mm"')}
</section>
<div class="offer">
  <div><div class="big" style="font-size:24pt">Сертификат</div><div class="cap">на 1 сессию с любым коучем.</div><div class="num">Сертификат № {code}</div></div>
  <div class="r"><span class="code-l">ПРОМОКОД</span><span class="code">{PROMO_FREE}</span><span class="valid">действует до {VALID}</span></div>
</div>
{WHO}
{steps("Сессия в 3 шага")}
{CTA}
{footer("Сертификат одноразовый, не обменивается на деньги. Не заменяет медицинскую помощь.")}
"""

(HERE / "flyer-a-promo40.html").write_text(page(A, "Miranna × Mama Fest — −40%"))
for code in CERT_CODES:
    (HERE / f"flyer-b-certificate-{code[-4:]}.html").write_text(page(cert(code), f"Miranna × Mama Fest — сертификат {code}"))
print("ok")
