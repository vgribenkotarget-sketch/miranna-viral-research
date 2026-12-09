"""Прогрев к вебинару 03 — сторис 03.11: сон и желание. Стиль: экраны трекера сна (тёмная тема iOS).
Источник: Kalmbach D.A., Arnedt J.T., Pillai V., Ciesla J.A., 2015, The Journal of Sexual Medicine 12(5):1221–1232
(пилотное исследование, 171 молодая женщина, 14 дней утренних опросов): дольше сон — выше желание на следующий день (p=0,02);
+1 час сна — шансы на близость с партнёром на следующий день выше на 14%. Корреляция, не доказанная причина.
Маскировка Instagram: латинская e в «сeкс», «сeксолог»."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;background:#000;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.night{background:radial-gradient(ellipse at 50% 0%,#1B2550 0%,#0B0E1F 55%,#05060C 100%)}
body.blue{background:#3D6AE8}
.abs{position:absolute}
.card{background:#1C1C1E;border-radius:44px;padding:44px 48px}
.lbl{font-size:30px;font-weight:600;color:#8E8E93;letter-spacing:.01em}
.big{font-family:'Golos Text';font-weight:800;font-size:150px;letter-spacing:-.04em;line-height:1}
.big small{font-size:64px;font-weight:700;color:#8E8E93;margin:0 18px 0 8px}
h1{font-weight:800;font-size:90px;line-height:1.02;letter-spacing:-.035em}
h2{font-weight:800;font-size:68px;line-height:1.06;letter-spacing:-.03em}
p.s{font-size:42px;line-height:1.32;font-weight:500}
.mut{color:#A1A1A8}
.teal{color:#5AC8FA}.lime{color:#D4FF3A}
.bars{display:flex;align-items:flex-end;gap:22px;height:300px;margin-top:40px}
.bars div{flex:1;border-radius:14px 14px 6px 6px;background:#3A3A5C;position:relative}
.bars div.hi{background:linear-gradient(#5AC8FA,#5E5CE6)}
.bars span{position:absolute;bottom:-50px;left:0;right:0;text-align:center;font-size:26px;color:#8E8E93}
.src{font-size:24px;line-height:1.4;color:rgba(255,255,255,.45)}
.note{display:flex;gap:26px;align-items:center;background:rgba(60,60,67,.55);backdrop-filter:blur(20px);border-radius:36px;padding:28px 32px;margin-bottom:22px}
.note .ic{flex:none;width:76px;height:76px;border-radius:18px;display:grid;place-items:center;font-size:44px}
.note b{display:block;font-size:31px;font-weight:700}
.note span{display:block;font-size:31px;color:#E5E5EA;margin-top:4px;line-height:1.25}
.note i{font-style:normal;font-size:24px;color:#A1A1A8;margin-left:auto;align-self:flex-start}
.clock{font-weight:600;font-size:200px;letter-spacing:-.03em;text-align:center;line-height:1}
"""
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"
S = {}
S[1] = page("""
<div class="abs" style="left:70px;right:70px;top:240px">
 <div class="card">
  <div class="lbl">🛏 СОН · ВЧЕРА</div>
  <div class="big" style="margin-top:22px">5<small>ч</small>12<small>мин</small></div>
  <div class="bars"><div style="height:40%"><span>23</span></div><div style="height:85%"><span>01</span></div><div style="height:55%"><span>02</span></div><div style="height:70%"><span>03</span></div><div style="height:35%"><span>04</span></div><div style="height:60%"><span>05</span></div><div style="height:20%"><span>06</span></div></div>
 </div>
 <h1 style="margin-top:120px">Сон трекаем. А связь сна и желания?</h1>
 <p class="s mut" style="margin-top:34px">Как думаете, что даёт один лишний час сна?</p>
</div>
<!-- место под стикер «Викторина»: «Ничего» / «Больше сил на тренировку» / «Больше шансов на близость» ✅, top 1500–1800 -->""")
S[2] = page("""
<div class="abs" style="left:70px;right:70px;top:240px">
 <div class="lbl" style="color:#5AC8FA">ИССЛЕДОВАНИЕ · 171 ЖЕНЩИНА · 14 ДНЕЙ</div>
 <h2 style="margin-top:30px">Каждое утро женщины отмечали, сколько спали и была ли близость</h2>
 <div class="card" style="margin-top:70px">
  <div class="lbl">+1 ЧАС СНА</div>
  <div class="big lime" style="margin-top:16px">+14%</div>
  <p class="s" style="margin-top:22px;font-size:38px">к шансам на близость с партнёром на следующий день</p>
 </div>
 <p class="s mut" style="margin-top:56px;font-size:38px">И чем дольше сон, тем сильнее было желание на следующий день.</p>
</div>
<div class="abs src" style="left:70px;right:70px;bottom:140px">Kalmbach et al., 2015, The Journal of Sexual Medicine · пилотное исследование, молодые женщины, связь, а не доказанная причина</div>""")
S[3] = page("""
<div class="abs" style="left:70px;right:70px;top:230px">
 <div class="mut" style="text-align:center;font-size:34px;font-weight:600">вторник, 3 ноября</div>
 <div class="clock" style="margin-top:6px">23:47</div>
 <div style="margin-top:90px">
  <div class="note"><div class="ic" style="background:#FF9F0A">⏰</div><div><b>Будильник</b><span>Прозвенит через 6 ч 43 мин</span></div><i>сейчас</i></div>
  <div class="note"><div class="ic" style="background:#34C759">💬</div><div><b>Чат класса</b><span>Завтра принести поделку из природного материала</span></div><i>23:12</i></div>
  <div class="note"><div class="ic" style="background:#007AFF">📧</div><div><b>Работа</b><span>Можешь до 9:00 посмотреть презентацию?</span></div><i>22:58</i></div>
  <div class="note"><div class="ic" style="background:#FF375F">❤️</div><div><b>Он</b><span>ты идёшь? 😏</span></div><i>23:46</i></div>
 </div>
 <h2 style="margin-top:110px;font-size:62px;text-align:center">И где-то тут должно появиться желание</h2>
</div>""", "night")
S[4] = page("""
<div class="abs" style="left:80px;right:80px;top:380px">
 <h1>Когда сна пять часов, тело выбирает сон</h1>
 <p class="s" style="margin-top:56px">И это не холодность и не «разлюбила». Недосып, стресс и бесконечный список дел жмут на «тормоз» желания.</p>
 <p class="s mut" style="margin-top:44px">А мы часто ищем причину в себе.</p>
</div>
<!-- место под стикер «Слайдер» 😴 «Сколько вы спали сегодня?» или опрос «6 ч и меньше / больше 7 ч», top 1450–1700 -->""")
S[5] = page("""
<div class="abs" style="left:80px;right:80px;top:300px">
 <div style="font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.18em;color:#D4FF3A">БИОХАКИНГ-КЛУБ MIRANNA · ОНЛАЙН</div>
 <h1 style="margin-top:56px;font-size:84px">12 ноября разберём это с врачом-сeксологом</h1>
 <p class="s" style="margin-top:46px">Ангелина Прыткова расскажет, как стресс, недосып, лекарства и гормоны влияют на желание и когда идти к врачу, а не «стараться».</p>
 <p class="s" style="margin-top:34px;color:#D6E2FC">Встреча «Я тебя люблю, но сeкса не хочу»<br>18:30 МСК</p>
</div>
<div class="abs" style="left:80px;right:80px;top:1260px;font-size:40px;font-weight:700;text-align:center">Подробности и запись 👇</div>""", "blue")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
