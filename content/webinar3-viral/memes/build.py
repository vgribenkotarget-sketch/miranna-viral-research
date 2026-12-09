"""Мем-серия для Threads (вебинар 03): 6 новых шаблонов, нарисованы в HTML -> meme-N.png (1080x1350, node render.mjs).
Шаблоны: поиск-автодополнение, бинго, экран блокировки, настройки iOS, прогноз погоды, «в кино / в жизни»."""
import pathlib

HERE = pathlib.Path(__file__).parent

BASE = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:#14151C}
.wm{position:absolute;right:44px;bottom:36px;display:flex;align-items:center;gap:10px;font:600 26px 'Inter';opacity:.55}
.wm img{width:34px;height:34px;border-radius:8px}
.hand{font-family:'Caveat',cursive;font-weight:600}
"""

def page(body, css, wm_color="#14151C"):
    wm = f'<div class="wm" style="color:{wm_color}"><img src="logo.png">miranna</div>'
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'>"
            f"<style>{BASE}{css}</style></head><body>{body}{wm}</body></html>")

MEMES = []

# 1 — автодополнение поиска
SUG = ["хотя люблю", "после родов", "вечером после работы", "это нормально?", "а он обижается"]
MEMES.append(page(f"""
<div class="q">Поиск в 23:47</div>
<div class="box">
  <div class="bar"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#5F6368" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
  <span>почему я не хочу мужа<i class="caret"></i></span></div>
  {''.join(f'<div class="s"><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#9AA0A6" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span>почему я не хочу мужа <b>{s}</b></span></div>' for s in SUG)}
</div>
<div class="note hand">история поиска, которую лучше не показывать мужу</div>""", """
body{background:#F1F3F4}
.q{position:absolute;left:80px;top:220px;font-size:44px;font-weight:700;color:#5F6368}
.box{position:absolute;left:60px;right:60px;top:330px;background:#fff;border-radius:44px;box-shadow:0 10px 40px rgba(0,0,0,.12);padding:10px 0 26px}
.bar{display:flex;align-items:center;gap:26px;padding:34px 44px;font-size:46px;border-bottom:2px solid #E8EAED}
.caret{display:inline-block;width:4px;height:52px;background:#1A73E8;vertical-align:-10px;margin-left:4px}
.s{display:flex;align-items:center;gap:28px;padding:26px 44px;font-size:40px;color:#202124}
.s b{font-weight:700}
.note{position:absolute;left:80px;right:80px;top:1060px;font-size:80px;color:#3D6AE8;transform:rotate(-3deg)}
"""))

# 2 — бинго
CELLS = ["уложила детей в 23:40", "он: «ну может?»", "вспомнила про отчёт", "соседи за стенкой",
         "не нравлюсь себе в зеркале", "уснула посреди разговора", "«а ребёнок точно спит?»", "болит спина",
         "СВОБОДНАЯ КЛЕТКА:<br>«давай завтра»", "завтра вставать в 6", "посуда в раковине", "весь день кто-то трогал",
         "свекровь звонила", "ПМС", "холодные ноги", "листала телефон до часу"]
MEMES.append(page(f"""
<div class="t">Бинго «пятница, 22:00»</div>
<div class="sub">Сколько у вас в ряд?</div>
<div class="grid">{''.join(f'<div class="c{" free" if "СВОБОДНАЯ" in c else ""}">{c}</div>' for c in CELLS)}</div>""", """
body{background:#FDB8F6}
.t{position:absolute;left:70px;right:70px;top:90px;font-size:78px;font-weight:800;letter-spacing:-.03em;text-align:center}
.sub{position:absolute;left:0;right:0;top:200px;text-align:center;font-size:38px;font-weight:500}
.grid{position:absolute;left:70px;right:70px;top:290px;display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:225px;gap:12px}
.c{background:#fff;border:4px solid #14151C;border-radius:22px;display:flex;align-items:center;justify-content:center;text-align:center;padding:14px;font-size:30px;font-weight:600;line-height:1.18}
.free{background:#D4FF3A;font-weight:800;font-size:27px}
"""))

# 3 — экран блокировки
NOTIF = [("📅", "Календарь", "сейчас", "Свидание с мужем · 21:00"),
         ("💬", "Рабочий чат", "2 мин", "Глянь до утра, пожалуйста 🙏"),
         ("🏫", "Родительский чат", "5 мин", "Завтра нужен костюм снежинки"),
         ("❤️", "Здоровье", "15 мин", "Сон прошлой ночью: 5 ч 12 мин"),
         ("✅", "Напоминания", "1 ч", "Записаться к врачу. Опять"),
         ("💬", "Любимый", "сейчас", "Ну что, сегодня? 😏")]
MEMES.append(page(f"""
<div class="top hand">Моё либидо в 21:00 пытается пробиться через это:</div>
<div class="time">21:00</div><div class="date">пятница, 7 ноября</div>
<div class="stack">{''.join(f'<div class="n"><div class="ic">{i}</div><div class="tx"><div class="h"><b>{a}</b><span>{w}</span></div><div>{m}</div></div></div>' for i, a, w, m in NOTIF)}</div>""", """
body{background:linear-gradient(160deg,#3D6AE8 0%,#7B5CD6 55%,#FDB8F6 100%);color:#fff}
.top{position:absolute;left:60px;right:60px;top:40px;font-size:58px;line-height:1.05;text-align:center}
.time{position:absolute;left:0;right:0;top:215px;text-align:center;font-size:170px;font-weight:600;letter-spacing:-.02em}
.date{position:absolute;left:0;right:0;top:185px;text-align:center;font-size:36px;font-weight:600;opacity:.9}
.stack{position:absolute;left:50px;right:50px;top:450px;display:flex;flex-direction:column;gap:14px}
.n{display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.78);color:#14151C;border-radius:34px;padding:22px 28px;backdrop-filter:blur(10px)}
.ic{width:72px;height:72px;border-radius:18px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:40px;flex:none}
.tx{flex:1;font-size:33px;line-height:1.25}
.h{display:flex;justify-content:space-between;font-size:30px}.h span{color:#6B6F80}
"""))

# 4 — настройки iOS
ROWS = [("Режим «мама»", "on", "Включён круглосуточно"),
        ("Фоновые мысли о работе", "on", ""),
        ("Спонтанное желание", "na", "Временно недоступно"),
        ("Отзывчивое желание", "lime", "Включается в процессе. Это нормально"),
        ("Уведомления «а ты хочешь?»", "off", "Слишком частые"),
        ("Объятия без продолжения", "on", "Рекомендуется")]
def toggle(state):
    if state == "na":
        return '<span class="na">—</span>'
    col = {"on": "#34C759", "lime": "#B5E000", "off": "#E9E9EA"}[state]
    side = "right:4px" if state != "off" else "left:4px"
    return f'<span class="tg" style="background:{col}"><i style="{side}"></i></span>'
MEMES.append(page(f"""
<div class="nav"><span class="back">‹ Настройки</span></div>
<div class="ttl">Желание</div>
<div class="grp">{''.join(f'<div class="row"><div><div class="nm">{n}</div>{f"<div class=ds>{d}</div>" if d else ""}</div>{toggle(s)}</div>' for n, s, d in ROWS)}</div>
<div class="foot">Версия: 35+ · Обновление 12 ноября</div>""", """
body{background:#F2F2F7}
.nav{position:absolute;left:44px;top:70px;font-size:40px;color:#007AFF}
.ttl{position:absolute;left:60px;top:150px;font-size:88px;font-weight:800;letter-spacing:-.02em}
.grp{position:absolute;left:44px;right:44px;top:300px;background:#fff;border-radius:30px;overflow:hidden}
.row{display:flex;justify-content:space-between;align-items:center;padding:30px 36px;border-bottom:2px solid #E5E5EA;min-height:130px}
.row:last-child{border-bottom:0}
.nm{font-size:40px}.ds{font-size:29px;color:#8E8E93;margin-top:6px}
.tg{position:relative;width:112px;height:68px;border-radius:34px;flex:none}
.tg i{position:absolute;top:4px;width:60px;height:60px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(0,0,0,.2)}
.na{font-size:40px;color:#C7C7CC;flex:none;width:112px;text-align:center}
.foot{position:absolute;left:60px;right:60px;top:1200px;font-size:30px;color:#8E8E93;text-align:center}
"""))

# 5 — прогноз погоды
DAYS = [("Пн", "🌧\ufe0f", "дедлайн", 10), ("Вт", "⛈\ufe0f", "ребёнок заболел", 5), ("Ср", "🌫\ufe0f", "не выспалась", 15),
        ("Чт", "☁️", "свекровь в гостях", 10), ("Пт", "🌤\ufe0f", "выспалась!", 55), ("Сб", "☀️", "дети у бабушки", 90),
        ("Вс", "🌩\ufe0f", "«ну что опять не так?»", 5)]
MEMES.append(page(f"""
<div class="city">Прогноз либидо</div>
<div class="big">10%</div><div class="cond">Переменная облачность, местами усталость</div>
<div class="card"><div class="ch">🗓 ПРОГНОЗ НА 7 ДНЕЙ</div>
{''.join(f'<div class="d"><b>{d}</b><span class="e">{e}</span><span class="w">{w}</span><span class="p">{p}%</span></div>' for d, e, w, p in DAYS)}</div>""", """
body{background:linear-gradient(180deg,#4A6FA5 0%,#8BA7D6 100%);color:#fff}
.city{position:absolute;left:0;right:0;top:90px;text-align:center;font-size:58px;font-weight:600}
.big{position:absolute;left:0;right:0;top:160px;text-align:center;font-size:190px;font-weight:300;letter-spacing:-.04em}
.cond{position:absolute;left:0;right:0;top:400px;text-align:center;font-size:38px;font-weight:600}
.card{position:absolute;left:50px;right:50px;top:500px;background:rgba(20,30,60,.28);border-radius:36px;padding:22px 40px}
.ch{font-size:26px;font-weight:600;opacity:.75;padding:8px 0 14px;border-bottom:2px solid rgba(255,255,255,.25)}
.d{display:flex;align-items:center;gap:26px;padding:17px 0;border-bottom:2px solid rgba(255,255,255,.18);font-size:36px}
.d:last-child{border-bottom:0}
.d b{width:70px;font-weight:600}.e{width:60px;font-size:44px}.w{flex:1}.p{font-weight:700;width:96px;text-align:right}
"""))

# 6 — в кино / в жизни
MEMES.append(page("""
<div class="half a"><div class="lb">ЖЕЛАНИЕ В КИНО</div><div class="tx">Взгляд → поцелуй у двери → всё случилось само</div></div>
<div class="half b"><div class="lb">ЖЕЛАНИЕ В ЖИЗНИ</div>
<div class="tx2">— Дверь закрыл?<br>— А ребёнок точно спит?<br>— Мне завтра в 7 вставать<br>— Подожди, я посуду домою<br>— Давай сначала полежим</div>
<div class="nt hand">и это не «со мной что-то не так»: у многих женщин желание включается не сразу, а&nbsp;по&nbsp;ходу</div></div>""", """
body{background:#14151C}
.half{position:absolute;left:0;right:0;padding:56px 70px}
.a{top:0;height:400px;background:#14151C;color:#fff}
.b{top:400px;bottom:0;background:#D6E2FC}
.lb{font-size:30px;font-weight:700;letter-spacing:.14em;color:#FDB8F6}
.b .lb{color:#3D6AE8}
.tx{margin-top:40px;font-size:68px;font-weight:800;line-height:1.1;letter-spacing:-.02em}
.tx2{margin-top:30px;font-size:50px;font-weight:600;line-height:1.5}
.nt{margin-top:40px;font-size:58px;line-height:1.05;color:#3D6AE8}
""", wm_color="#14151C"))

for k, html in enumerate(MEMES, 1):
    (HERE / f"meme-{k}.html").write_text(html)
print(len(MEMES), "memes")
