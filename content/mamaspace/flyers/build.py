"""Builds the two Mama Fest flyers (HTML) — render to PDF with headless Chromium (render.sh)."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

APP_LINK = "https://miran.onelink.me/FJ1l?af_xp=custom&pid=partner&c=mamaspace"
TG = "https://t.me/+DpOEZM2_wgUzM2My"

# Placeholders until the client sends real data
PROMO = "MIRANNA500"
PROMO_FREE = "MIRANNA92"
CERT_CODES = ["MF-2026-0417", "MF-2026-0418", "MF-2026-0419"]
VALID = "31 октября 2026"
PATH_PROMO = "Профиль → Промокод"
PATH_CERT = "Профиль → Сертификат"

CSS = """
@page{size:148mm 210mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#4B4E5C;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#FAF9F7}
html,body{width:148mm;height:210mm}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--paper);position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
a{color:inherit;text-decoration:none}
.hero{position:absolute;left:0;top:0;width:148mm;height:92mm;background:linear-gradient(115deg,#DCE5FD 0%,#E8EDFB 55%,#EEF6F0 100%);clip-path:polygon(0 0,100% 0,100% 82%,0 100%)}
.tile{position:absolute;border-radius:3.2mm}
.px{position:absolute;width:5mm;height:5mm;border-radius:.6mm;background:#fff;opacity:.55}
.wrap{position:absolute;left:11mm;right:11mm;top:0;bottom:0}
.top{position:absolute;top:10mm;left:0;right:0;display:flex;align-items:center;gap:2.6mm}
.top img{width:8.5mm;height:8.5mm;border-radius:2.2mm}
.chip{font-family:'JetBrains Mono',monospace;font-weight:500;font-size:7.4pt;letter-spacing:.32em;color:var(--blue)}
.chip b{color:var(--ink);font-weight:500}
h1{position:absolute;top:25mm;left:0;width:112mm;font-weight:800;font-size:23pt;line-height:1.04;letter-spacing:-.025em}
h1 em{font-style:normal;color:var(--blue)}
.lead{position:absolute;left:0;width:116mm;font-size:9.1pt;line-height:1.42;color:var(--sub);font-weight:500}
.offer{position:absolute;left:0;right:0;min-height:24mm;border-radius:5mm;background:var(--blue);color:#fff;display:flex;align-items:stretch;overflow:hidden}
.offer .big{font-family:'Unbounded',sans-serif;font-weight:800;line-height:.9;letter-spacing:-.04em}
.offer .l{padding:4.2mm 0 4mm 6mm;display:flex;flex-direction:column;justify-content:center}
.offer .cap{font-size:8.8pt;font-weight:600;margin-top:2.4mm;opacity:.95;line-height:1.3}
.offer .r{margin-left:auto;padding:5mm 5mm 5mm 0;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;gap:1.6mm}
.code-l{font-family:'JetBrains Mono',monospace;font-size:6.6pt;letter-spacing:.25em;opacity:.85}
.code{background:var(--lime);color:var(--ink);font-family:'JetBrains Mono',monospace;font-weight:500;font-size:13pt;letter-spacing:.08em;padding:2.4mm 4mm;border-radius:2.6mm;border:.45mm dashed rgba(20,21,28,.55)}
.valid{font-size:6.8pt;opacity:.85}
.steps{position:absolute;left:0;right:0;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.st{background:#fff;border-radius:4mm;padding:3.2mm 3.4mm 3.4mm;border:.3mm solid #E4E6EF}
.n{width:6.4mm;height:6.4mm;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:8pt;display:grid;place-items:center;margin-bottom:1.8mm}
.st b{display:block;font-weight:700;font-size:8.6pt;line-height:1.2;margin-bottom:1mm}
.st span{font-size:7.2pt;line-height:1.3;color:var(--sub);display:block}
.st code{font-family:'JetBrains Mono',monospace;font-size:6.9pt;background:#F1F3FA;padding:.2mm 1mm;border-radius:1mm;color:var(--ink)}
.steps-h{position:absolute;left:0;font-weight:700;font-size:10pt}
.cta{position:absolute;left:0;right:0;height:13mm;border-radius:3.6mm;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 3mm 0 5.5mm}
.cta b{font-weight:700;font-size:11pt}
.cta small{display:block;font-size:6.4pt;opacity:.6;font-weight:500;margin-top:.4mm;font-family:'JetBrains Mono',monospace;letter-spacing:.02em}
.arrow{width:8.6mm;height:8.6mm;border-radius:50%;background:var(--lime);display:grid;place-items:center}
.cs{position:absolute;left:0;right:0;border-radius:4.4mm;background:#EEF3FF;border:.3mm solid #D9E2FA;display:flex;gap:3.2mm;align-items:center;padding:2.8mm 3.2mm}
.cs img{width:12mm;height:12mm;border-radius:50%;flex:none}
.cs .t{flex:1}
.cs .t b{display:block;font-weight:700;font-size:8.8pt;margin-bottom:.8mm}
.cs .t span{display:block;font-size:6.9pt;line-height:1.35;color:var(--sub)}
.cs .btn{flex:none;background:var(--blue);color:#fff;font-weight:700;font-size:7.6pt;padding:2.6mm 3.4mm;border-radius:2.6mm;white-space:nowrap}
.fine{position:absolute;left:0;right:0;bottom:6mm;font-size:5.9pt;color:#8A8D99;display:flex;justify-content:space-between}
.bul{position:absolute;left:0;right:0;display:flex;gap:2mm;flex-wrap:wrap}
.bul span{font-size:7.3pt;font-weight:600;background:#fff;border:.3mm solid #E1E4EE;border-radius:999px;padding:1.3mm 2.8mm}
"""

ARROW = '<svg width="14" height="10" viewBox="0 0 14 10"><path d="M1 5h11M8 1l4 4-4 4" fill="none" stroke="#14151C" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'

DECOR = """
<div class="hero"></div>
<div class="tile" style="right:-4mm;top:7mm;width:17mm;height:17mm;background:var(--blue)"></div>
<div class="tile" style="right:14.5mm;top:7mm;width:9mm;height:9mm;background:var(--pink)"></div>
<div class="tile" style="right:-2mm;top:25.5mm;width:10mm;height:10mm;background:var(--lime)"></div>
<div class="px" style="right:24mm;top:48mm"></div><div class="px" style="right:19mm;top:53mm"></div><div class="px" style="right:14mm;top:48mm"></div><div class="px" style="right:9mm;top:58mm"></div>
"""

CS_BLOCK = f"""
<a class="cs" href="{TG}">
  <img src="cs-avatar.jpg">
  <div class="t"><b>«Холодный душ» — бесплатно в Telegram</b>
  <span>Разбираем исследования о женском здоровье — с источниками. Гайды, карта добавок и живые ответы мам.</span></div>
  <span class="btn">Вступить</span>
</a>"""

def page(body, title):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>{title}</title>
<style>{FONTS}{CSS}{COACH_CSS}</style></head><body>{DECOR}<div class="wrap">{body}</div></body></html>"""

COACH_CSS = """
.flow{position:absolute;top:21mm;left:0;right:0;bottom:11mm;display:flex;flex-direction:column;gap:2.7mm}
.flow>*{position:static!important}
.flow h1{width:112mm}
.flow .cta{flex:none;height:11.5mm!important}
.flow .trust,.flow .offer,.flow .who,.flow .steps,.flow .note,.flow .cs{flex:none}
.flow .steps-h,.flow .who-h{margin-bottom:-1.4mm}
.flow .cs{margin-top:auto}
.st{padding:2.6mm 3mm 2.8mm!important}
.st{display:grid!important;grid-template-columns:5.4mm 1fr;grid-template-rows:auto 1fr;column-gap:2mm;row-gap:.6mm;align-content:start}
.st b{grid-column:2;grid-row:1;margin-bottom:0!important}
.st span{grid-column:2;grid-row:2}
.st .n{width:5.4mm;height:5.4mm;font-size:7.2pt;margin-bottom:0;grid-column:1;grid-row:1/3}
.st b{font-size:8.2pt!important}

.who-h{position:absolute;left:0;font-weight:700;font-size:10pt}
.who-h span{font-weight:500;color:var(--sub);font-size:8pt;margin-left:1.6mm}
.who{position:absolute;left:0;right:0;display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}
.wc{background:#fff;border:.3mm solid #E4E6EF;border-radius:3.4mm;padding:2.1mm 2.8mm}
.wc b{display:block;font-weight:700;font-size:8.2pt;margin-bottom:.7mm}
.wc span{display:block;font-size:6.7pt;line-height:1.32;color:var(--sub)}
.wc i{font-style:normal;display:inline-block;width:2.4mm;height:2.4mm;border-radius:.6mm;margin-right:1.4mm;vertical-align:.1mm}
.trust{display:flex;gap:1.6mm;flex-wrap:nowrap;margin-top:-1mm}
.trust span{white-space:nowrap;font-size:6.8pt;font-weight:600;color:var(--blue-d);background:#fff;border:.3mm solid var(--pale);border-radius:999px;padding:1mm 2.6mm}
.note{position:absolute;left:0;right:0;background:#FFF8D6;border:.3mm solid #F1E39A;border-radius:3mm;padding:1.8mm 3mm;font-size:6.9pt;line-height:1.35}
.note b{font-weight:700}
"""

WHO = """
<div class="who">
 <div class="wc"><b><i style="background:var(--pink)"></i>Материнство и дети</b><span>Детский психолог, коучи по осознанному родительству, специалисты по СДВГ и аутизму</span></div>
 <div class="wc"><b><i style="background:var(--blue)"></i>Стресс и усталость</b><span>Коучи по стресс-менеджменту и ментальному благополучию, коуч позитивной психологии, нейрокоуч</span></div>
 <div class="wc"><b><i style="background:var(--lime)"></i>Тело и питание</b><span>Нутрициологи, в т.ч. по фертильности, диетолог, коучи по здоровью, коуч по гормонам и циклу</span></div>
 <div class="wc"><b><i style="background:var(--peri)"></i>Возвращение к работе</b><span>Коуч по карьерным переходам, карьерные коучи, эксперт по поиску работы</span></div>
</div>"""

TRUST = '<div class="trust"><span>✓ Все коучи сертифицированы</span><span>✓ Отбираем вручную</span><span>✓ Только по приглашению</span></div>'

A = f"""
<div class="top"><img src="logo.png"><span class="chip">MIRANNA <b>×</b> MAMA FEST</span></div>
<div class="flow">
<h1 style="font-size:20pt">Личный коуч, когда нужен <em>живой разговор</em></h1>
<div class="lead">50 специалистов в Miranna: психологи, нутрициологи, коучи по родительству, по стрессу и ментальному благополучию, карьерные коучи. Онлайн, один на один.</div>
<div class="trust"><span>✓ Все коучи сертифицированы</span><span>✓ Отбираем вручную</span><span>✓ Только по приглашению</span></div>
<div class="offer">
  <div class="l"><div class="big" style="font-size:40pt">−40%</div><div class="cap">на сессию с любым<br>коучем Miranna</div></div>
  <div class="r"><span class="code-l">ПРОМОКОД</span><span class="code">{PROMO}</span><span class="valid">действует до {VALID}</span></div>
</div>
<div class="who-h">Кто вас ждёт<span>— выберите своего специалиста</span></div>
{WHO}
<div class="steps-h">Скидка в 3 шага</div>
<div class="steps">
  <div class="st"><div class="n">1</div><b>Скачайте приложение</b><span>по кнопке ниже</span></div>
  <div class="st"><div class="n">2</div><b>Выберите коуча</b><span>под свой запрос</span></div>
  <div class="st"><div class="n">3</div><b>Примените промокод</b><span>при оплате сессии</span></div>
</div>
<a class="cta" href="{APP_LINK}"><div><b>Скачать Miranna</b><small>iOS и Android</small></div><span class="arrow">{ARROW}</span></a>
{CS_BLOCK}
</div>
<div class="fine"><span>Образовательный формат, не заменяет медицинскую помощь.</span><span>miranna.io</span></div>
"""


A2_CSS = """
.feat{display:grid;grid-template-columns:repeat(3,1fr);gap:2.2mm}
.ft{background:#fff;border:.3mm solid #E4E6EF;border-radius:3.4mm;padding:2.2mm 2.6mm}
.ft b{display:block;font-weight:700;font-size:8pt;line-height:1.2;margin-bottom:.7mm}
.ft span{display:block;font-size:6.6pt;line-height:1.3;color:var(--sub)}
.more{display:flex;align-items:baseline;gap:2mm;flex-wrap:wrap}
.more b{font-weight:800;font-size:12pt;letter-spacing:-.01em}
.more b em{font-style:normal;color:var(--blue)}
.a2 .offer{min-height:18mm}
.a2 .offer .l{padding:3mm 0 3mm 6mm}
.a2 .offer .r{padding:3mm 5mm 3mm 0}
.wl{background:#fff;border:.3mm solid #E4E6EF;border-radius:3.4mm;padding:2mm 3mm;display:flex;flex-direction:column;gap:1.1mm;flex:none}
.wl div{font-size:6.8pt;line-height:1.3;color:var(--sub)}
.wl b{color:var(--ink);font-weight:700;font-size:7.4pt;margin-right:1.4mm}
.wl i{display:inline-block;width:2.2mm;height:2.2mm;border-radius:.5mm;margin-right:1.4mm;vertical-align:.1mm}
.a2 .wc{padding:1.8mm 2.6mm}
.a2 .flow{gap:2.3mm}
"""

A2 = f"""
<div class="top"><img src="logo.png"><span class="chip">MIRANNA <b>×</b> MAMA FEST</span></div>
<div class="flow">
<h1 style="font-size:20pt">Забота о себе, на которую <em>правда есть время</em></h1>
<div class="lead">Miranna — главное из книг и подкастов о здоровье, психологии и привычках в коротких видео- и аудиоразборах.</div>
<div class="feat">
  <div class="ft"><b>🎧 Слушать на ходу</b><span>На прогулке с коляской или пока малыш спит</span></div>
  <div class="ft"><b>📚 Без воды</b><span>Huberman, Mel Robbins и другие — коротко</span></div>
  <div class="ft"><b>🔬 С опорой на науку</b><span>Без мифов и чувства вины</span></div>
</div>
<div class="more"><b>А ещё — <em>личные коучи</em></b></div>
{TRUST}
<div class="offer">
  <div class="l"><div class="big" style="font-size:30pt">−40%</div><div class="cap">на сессию с любым<br>коучем Miranna</div></div>
  <div class="r"><span class="code-l">ПРОМОКОД</span><span class="code">{PROMO}</span><span class="valid">действует до {VALID}</span></div>
</div>
<div class="who-h">Кто вас ждёт<span>— выберите своего специалиста</span></div>
<div class="wl">
 <div><i style="background:var(--pink)"></i><b>Материнство и дети</b><span>детский психолог, коучи по родительству, специалисты по СДВГ</span></div>
 <div><i style="background:var(--blue)"></i><b>Стресс и усталость</b><span>коучи по стресс-менеджменту и ментальному благополучию, нейрокоуч</span></div>
 <div><i style="background:var(--lime)"></i><b>Тело и питание</b><span>нутрициологи, диетолог, коучи по здоровью, коуч по гормонам и циклу</span></div>
 <div><i style="background:var(--peri)"></i><b>Возвращение к работе</b><span>коуч по карьерным переходам, карьерные коучи</span></div>
</div>
<div class="steps-h">Скидка в 3 шага</div>
<div class="steps">
  <div class="st"><div class="n">1</div><b>Скачайте приложение</b><span>по кнопке ниже</span></div>
  <div class="st"><div class="n">2</div><b>Выберите коуча</b><span>под свой запрос</span></div>
  <div class="st"><div class="n">3</div><b>Примените промокод</b><span>при оплате сессии</span></div>
</div>
<a class="cta" href="{APP_LINK}"><div><b>Скачать Miranna</b><small>iOS и Android</small></div><span class="arrow">{ARROW}</span></a>
{CS_BLOCK}
</div>
<div class="fine"><span>Образовательный формат, не заменяет медицинскую помощь.</span><span>miranna.io</span></div>
"""

def cert(CERT_CODE):
    return f"""
<div class="top"><img src="logo.png"><span class="chip">ПОДАРОК <b>·</b> MIRANNA × MAMA FEST</span></div>
<div class="flow">
<h1 style="font-size:20pt">Ваша бесплатная <em>сессия с&nbsp;коучем</em></h1>
<div class="lead">Онлайн-сессия один на один с одним из 50 специалистов: психологи, нутрициологи, коучи по родительству, по стрессу и ментальному благополучию, карьерные коучи.</div>
<div class="trust"><span>✓ Все коучи сертифицированы</span><span>✓ Отбираем вручную</span><span>✓ Только по приглашению</span></div>
<div class="offer">
  <div class="l"><div class="big" style="font-size:24pt">Сертификат</div><div class="cap">на 1 сессию с любым<br>коучем.</div><div class="cap" style="margin-top:1.6mm;font-size:7.4pt;opacity:.85">Сертификат № {CERT_CODE}</div></div>
  <div class="r"><span class="code-l">ПРОМОКОД</span><span class="code">{PROMO_FREE}</span><span class="valid">действует до {VALID}</span></div>
</div>
<div class="who-h">Кто вас ждёт<span>— выберите своего специалиста</span></div>
{WHO}
<div class="steps-h">Сессия в 3 шага</div>
<div class="steps">
  <div class="st"><div class="n">1</div><b>Скачайте приложение</b><span>по кнопке ниже</span></div>
  <div class="st"><div class="n">2</div><b>Выберите коуча</b><span>под свой запрос</span></div>
  <div class="st"><div class="n">3</div><b>Примените промокод</b><span>при оплате сессии</span></div>
</div>
<a class="cta" href="{APP_LINK}"><div><b>Скачать Miranna</b><small>iOS и Android</small></div><span class="arrow">{ARROW}</span></a>
{CS_BLOCK}
</div>
<div class="fine"><span>Сертификат одноразовый, не обменивается на деньги. Не заменяет медицинскую помощь.</span><span>miranna.io</span></div>
"""

(HERE / "flyer-a2-app-promo40.html").write_text(page(A2, "Miranna × Mama Fest — приложение + −40%").replace("<body>", "<body class=\"a2\">").replace("</style>", A2_CSS + "</style>", 1))
(HERE / "flyer-a-promo40.html").write_text(page(A, "Miranna × Mama Fest — −40%"))
for code in CERT_CODES:
    (HERE / f"flyer-b-certificate-{code[-4:]}.html").write_text(page(cert(code), f"Miranna × Mama Fest — сертификат {code}"))
print("ok")
