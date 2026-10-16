"""Карточки для посевов: анонс в 1 карточке и в 2 карточках (1080x1350)."""
exec(open(__file__.replace("build_posev.py", "build.py")).read())

def mark(n=None, total=None, color="var(--blue)"):
    num = f'<span style="opacity:.7">{n}/{total}</span>' if n else ""
    return f'<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>{num}</div>'

COMMON = """
body{background:linear-gradient(170deg,#F7F6F3 0%,#ECEAF9 50%,#DCE3FB 100%)}
.blob{position:absolute;right:-90px;bottom:-60px;width:600px;height:740px;border-radius:300px 300px 0 0;background:var(--blue)}
.ph{position:absolute;right:-60px;bottom:0;height:720px}
.tag{margin-top:40px;align-self:flex-start;background:var(--blue);color:#fff;font-size:27px;font-weight:600;padding:14px 26px;border-radius:999px;display:inline-flex;gap:12px;align-items:center}
.tag i{width:12px;height:12px;border-radius:50%;background:var(--lime);display:block}
h1{margin-top:24px;font-weight:800;font-size:88px;line-height:.98;letter-spacing:-.035em}
h1 em{font-style:normal;color:var(--blue)}
.hook{margin-top:26px;display:inline-flex;align-self:flex-start;align-items:center;gap:18px;background:var(--ink);color:#fff;border-radius:24px;padding:16px 24px}
.hook b{font-family:'Unbounded',sans-serif;font-size:50px;color:var(--lime);line-height:1}
.hook span{font-size:27px;line-height:1.25;font-weight:600;width:420px}
"""

# ── 1 карточка: всё главное
S1 = page(COMMON + """
.list{position:absolute;left:72px;top:700px;width:470px;display:flex;flex-direction:column;gap:14px}
.list div{display:flex;gap:14px;align-items:flex-start;font-size:31px;line-height:1.22;font-weight:600}
.list div:before{content:'';flex:none;margin-top:9px;width:16px;height:16px;border-radius:5px;background:var(--lime);border:2px solid var(--ink)}
.spk{position:absolute;right:40px;bottom:250px;background:#fff;border-radius:22px;padding:14px 20px;box-shadow:0 12px 30px rgba(20,21,28,.18)}
.spk b{display:block;font-size:27px;font-weight:800}
.spk span{font-size:21px;color:var(--sub)}
.cta{position:absolute;left:0;right:0;bottom:0;height:150px;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px}
.cta .d{font-size:34px;font-weight:800}
.cta .d span{display:block;font-size:24px;font-weight:500;color:#B9BCCB;margin-top:4px}
.cta .u{background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:34px;padding:18px 28px;border-radius:999px}
""", f"""
<div class="blob" style="bottom:90px;height:700px"></div><img class="ph" src="cut-2w.png" style="bottom:150px;height:640px">
<div class="pad" style="bottom:150px">
{mark()}
<span class="tag"><i></i>Онлайн-встреча с врачом-гинекологом</span>
<h1>Перименопауза:<br><em>что стоит знать<br>уже в 35</em></h1>
<div class="hook"><b>14%</b><span>женщин сразу узнают её симптомы. Остальные думают, что это стресс</span></div>
</div>
<div class="list">
 <div>Что делать заранее</div>
 <div>Какие анализы правда нужны</div>
 <div>Когда обсуждать МГТ</div>
 <div>Ответы врача в эфире</div>
</div>
<div class="spk"><b>Валерия Метальникова</b><span>врач-гинеколог, клиника «Наше время»</span></div>
<div class="cta"><div class="d">29 октября, 18:30 МСК<span>онлайн · запись всем участницам</span></div><div class="u">club.miranna.io</div></div>
""")

# ── 2 карточки: 1 — крючок + кто/когда, 2 — что получите + регистрация
D1 = page(COMMON + """
.left{position:absolute;left:72px;bottom:72px;width:470px;display:flex;flex-direction:column;gap:22px}
.date{display:flex;align-items:center;gap:16px;background:#fff;border-radius:24px;padding:20px 22px;box-shadow:0 14px 34px rgba(20,21,28,.10)}
.date b{display:block;font-size:34px;font-weight:800;white-space:nowrap}
.date span{font-size:24px;color:var(--sub);font-weight:500}
.date .ic{width:58px;height:58px;flex:none;border-radius:16px;background:var(--lime);display:grid;place-items:center}
.who b{display:block;font-size:46px;font-weight:800;line-height:1.02;letter-spacing:-.02em}
.who span{display:block;margin-top:10px;font-size:27px;line-height:1.3;color:var(--sub)}
.who span strong{color:var(--blue);font-weight:700}
.swipe{position:absolute;right:56px;top:72px}
""", f"""
<div class="blob"></div><img class="ph" src="cut-2w.png">
<div class="pad">
{mark(1, 2)}
<span class="tag"><i></i>Онлайн-встреча с врачом-гинекологом</span>
<h1>Перименопауза:<br><em>что стоит знать<br>уже в 35</em></h1>
<div class="hook"><b>14%</b><span>женщин сразу узнают её симптомы. Остальные думают, что это стресс</span></div>
</div>
<div class="left">
<div class="who"><b>Валерия<br>Метальникова</b><span><strong>Врач-гинеколог</strong> клиники доказательной медицины «Наше время»</span></div>
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>29 октября, 18:30</b><span>по Москве · онлайн</span></div></div>
</div>
""")

D2 = page("""
body{background:var(--blue);color:#fff}
h2{margin-top:56px;font-weight:800;font-size:82px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--lime)}
.list{margin-top:44px;display:flex;flex-direction:column;gap:20px}
.it{display:flex;gap:24px;align-items:center;background:#fff;color:var(--ink);border-radius:28px;padding:28px 30px}
.it .n{flex:none;width:64px;height:64px;border-radius:18px;background:var(--lime);display:grid;place-items:center;font-family:'Unbounded',sans-serif;font-weight:800;font-size:28px}
.it p{font-size:36px;line-height:1.22;font-weight:600}
.reg{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:20px}
.reg .d{font-size:34px;font-weight:800}
.reg .d span{display:block;margin-top:6px;font-size:25px;font-weight:500;color:#DCE4FF}
.reg .u{background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:40px;padding:22px 32px;border-radius:999px;transform:rotate(-2deg)}
""", f"""
<div class="pad">
{mark(2, 2, "#fff")}
<h2>За 1 час <em>разберёте</em></h2>
<div class="list">
 <div class="it"><div class="n">01</div><p>Что делать уже сейчас, даже если ничего не беспокоит</p></div>
 <div class="it"><div class="n">02</div><p>Что стоит за изменениями цикла, сна и настроения</p></div>
 <div class="it"><div class="n">03</div><p>Какие анализы правда нужны — и что покажет АМГ</p></div>
 <div class="it"><div class="n">04</div><p>МГТ без мифов: «рак?», «тромбозы?», кому подходит</p></div>
 <div class="it"><div class="n">05</div><p>Вопросы врачу в эфире + дневник симптомов</p></div>
</div>
<div class="reg"><div class="d">29 октября, 18:30 МСК<span>онлайн · запись всем участницам</span></div><div class="u">club.miranna.io</div></div>
</div>
""")

for name, html in {"single-1": S1, "double-1": D1, "double-2": D2}.items():
    (HERE / f"{name}.html").write_text(html)
