"""Сторис Miranna в день вебинара, 8 октября, 1080x1920. Рендер: render.sh.
Используют стили из build.py; пустые зоны внизу — под стикеры Instagram."""
from build import HERE, page, BRAND

# 5 — утро: «Сегодня»
S5 = page("""
.cap{position:absolute;right:-60px;top:620px;width:520px;height:760px;border-radius:260px;overflow:hidden;background:#5a1418;box-shadow:0 30px 80px rgba(20,21,28,.18)}
.cap img{position:absolute;left:-210px;top:-10px;height:840px}
h1{margin-top:34px;font-size:150px}
.sub{margin-top:30px;width:470px}
.time{position:absolute;left:84px;top:1130px;width:430px}
.time b{display:block;font-family:'Unbounded',sans-serif;font-weight:800;font-size:68px;letter-spacing:-.02em;color:var(--blue)}
.time span{display:block;margin-top:8px;font-size:27px;color:var(--sub);font-weight:500}
""", f"""
<div class="tile" style="right:420px;top:1330px;width:84px;height:84px;background:var(--lime);transform:rotate(12deg)"></div>
<div class="tile" style="right:70px;top:560px;width:54px;height:54px;border-radius:18px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="cap"><img src="sokolova-src.png"></div>
<div class="pad">
{BRAND}
<span class="chip" style="margin-top:56px"><i></i>Эфир с врачом-эндокринологом</span>
<h1><em>Сегодня</em></h1>
<div class="sub">Говорим о том, почему вес встал после 30 — спокойно и по делу</div>
</div>
<div class="time"><b>18:00</b><span>по Москве · Zoom · 45 минут</span></div>
""")

# 6 — спикер
S6 = page("""
body{background:var(--wine);color:#fff}
.brand{color:#fff}
.photo{position:absolute;right:-110px;top:180px;height:900px}
.shade{position:absolute;left:0;right:0;top:0;height:1150px;background:linear-gradient(90deg,var(--wine) 34%,rgba(74,21,24,0) 62%),linear-gradient(0deg,var(--wine) 4%,rgba(74,21,24,0) 30%)}
.lbl{margin-top:60px;align-self:flex-start;background:var(--lime);color:var(--ink);font-weight:700;font-size:26px;padding:12px 24px;border-radius:999px}
h1{margin-top:28px;font-size:78px;width:560px}
.card{margin-top:auto;background:#fff;color:var(--ink);border-radius:34px;padding:38px 40px}
.card ul{list-style:none;display:flex;flex-direction:column;gap:18px}
.card li{position:relative;padding-left:34px;font-size:29px;line-height:1.32}
.card li:before{content:'';position:absolute;left:0;top:13px;width:14px;height:14px;border-radius:50%;background:var(--blue)}
.card b{font-weight:800}
.q{margin-top:26px;width:500px;font-size:28px;line-height:1.38;color:#F3D9DB}
""", f"""
<img class="photo" src="sokolova-src.png"><div class="shade"></div>
<div class="pad" style="bottom:300px">
{BRAND}
<span class="lbl">Кто ведёт эфир</span>
<h1>Евгения Соколова</h1>
<div class="q">Врач, который объясняет биохимию простым языком — без запугивания и без «сама виновата».</div>
<div class="card"><ul>
<li><b>Врач-эндокринолог</b>, главный врач «Клиники Фомина» в Санкт-Петербурге</li>
<li>Команда из <b>100+ врачей</b> и больше <b>35 000 пациентов</b> в год</li>
<li>Международный эксперт <b>EASD</b></li>
<li>Руководит магистратурой <b>Public Health Sciences в ИТМО</b></li>
<li>Авторка канала «Врач-не-палач»</li>
</ul></div>
</div>
""")

# 7 — чек-лист (публиковать, только если он правда бонус участницам)
S7 = page("""
h1{margin-top:60px;font-size:80px}
.sub{margin-top:28px}
.doc{position:absolute;left:150px;top:860px;width:560px;border-radius:26px;overflow:hidden;box-shadow:0 30px 70px rgba(20,21,28,.20);transform:rotate(-4deg)}
.doc.b{left:430px;top:900px;transform:rotate(5deg)}
.doc img{width:100%;display:block}
""", f"""
<div class="tile" style="right:-30px;top:330px;width:130px;height:130px;background:var(--lime);transform:rotate(12deg)"></div>
<div class="doc b"><img src="cl-1-blur.png"></div>
<div class="doc"><img src="cl-0.png"></div>
<div class="pad">
{BRAND}
<h1>После эфира —<br><em style="white-space:nowrap">чек-лист</em><br><em>от врача</em></h1>
<div class="sub">Когда идти к врачу, к какому именно и что не нужно делать самой</div>
</div>
""")

# 8 — за час
S8 = page("""
body{background:var(--blue);color:#fff}
.brand{color:#fff}
.big{margin-top:70px;font-family:'Unbounded',sans-serif;font-weight:800;font-size:150px;line-height:.95;letter-spacing:-.04em;color:var(--lime)}
h1{margin-top:24px;font-size:76px}
.sub{margin-top:30px;color:#E6ECFF}
.meta{margin-top:40px;display:flex;gap:14px;flex-wrap:wrap}
.meta span{background:#fff;color:var(--ink);font-weight:700;font-size:28px;padding:14px 26px;border-radius:999px}
""", f"""
<div class="tile" style="right:-50px;top:360px;width:200px;height:200px;background:rgba(255,255,255,.10);transform:rotate(18deg)"></div>
<div class="tile" style="right:150px;top:330px;width:64px;height:64px;border-radius:20px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad">
{BRAND}
<div class="big">1 час</div>
<h1>и начинаем</h1>
<div class="sub">Наливайте чай, устраивайтесь поудобнее. Евгения Соколова ответит и на ваши вопросы.</div>
<div class="meta"><span>18:00 МСК</span><span>Zoom</span><span>850 ₽</span></div>
</div>
""")

# 9 — старт
S9 = page("""
body{background:var(--ink);color:#fff}
.brand{color:#fff}
.live{margin-top:70px;align-self:flex-start;display:inline-flex;align-items:center;gap:14px;background:#fff;color:var(--ink);font-weight:800;font-size:30px;padding:14px 28px;border-radius:999px}
.live i{width:18px;height:18px;border-radius:50%;background:#FF3B4E;display:block;box-shadow:0 0 0 8px rgba(255,59,78,.18)}
h1{margin-top:36px;font-size:120px}
h1 em{color:var(--lime)}
.sub{margin-top:30px;color:#C9CCDA}
.ph{position:absolute;right:84px;top:250px;width:150px;height:150px;border-radius:50%;overflow:hidden;border:6px solid var(--lime)}
.ph img{position:absolute;left:-46px;top:-6px;height:220px}
""", f"""
<div class="ph"><img src="sokolova-src.png"></div>
<div class="tile" style="left:-60px;bottom:520px;width:200px;height:200px;background:var(--blue);transform:rotate(16deg)"></div>
<div class="pad">
{BRAND}
<span class="live"><i></i>Эфир</span>
<h1>Мы <em>начали</em></h1>
<div class="sub">Подключайтесь — ещё можно успеть к началу разбора</div>
</div>
""")

# 10 — после эфира
S10 = page("""
h1{margin-top:80px;font-size:96px}
.sub{margin-top:34px}
.soft{margin-top:44px;background:#fff;border-radius:30px;padding:34px 38px;font-size:32px;line-height:1.4;box-shadow:0 10px 30px rgba(61,106,232,.10)}
""", f"""
<div class="tile" style="right:-30px;top:330px;width:150px;height:150px;background:var(--lime);transform:rotate(14deg)"></div>
<div class="tile" style="right:140px;top:300px;width:60px;height:60px;border-radius:18px;background:var(--pink);transform:rotate(-8deg)"></div>
<div class="pad">
{BRAND}
<h1>Спасибо,<br><em>что были<br>с нами</em></h1>
<div class="soft">И спасибо Евгении Соколовой за честный и бережный разговор. Берегите себя — маленькими шагами, без гонки.</div>
</div>
""")

for i, html in zip(range(5, 11), [S5, S6, S7, S8, S9, S10]):
    (HERE / f"story-{i}.html").write_text(html)
