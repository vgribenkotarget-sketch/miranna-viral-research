"""Прогрев к вебинару 2 (перименопауза), RU-аккаунт, 1080x1920. Две серии по 7 сторис.
Серия A — «Я больше не чувствую себя как раньше». Серия B — «Страх МГТ: откуда он взялся».
Вебинар не анонсируем. Пустые места внизу — под стикеры."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD;--soft:#EEF3FF}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.dark{background:var(--ink);color:#fff}
body.blue{background:var(--blue);color:#fff}
.pad{position:absolute;left:84px;right:84px;top:250px}
.brand{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:.22em;color:var(--blue)}
.dark .brand,.blue .brand{color:#fff}
.brand img{width:46px;height:46px;border-radius:13px}
h1{margin-top:40px;font-weight:800;font-size:82px;line-height:1.03;letter-spacing:-.03em}
h1 em{font-style:normal;color:var(--blue)}
.dark h1 em,.blue h1 em{color:var(--lime)}
.sub{margin-top:30px;font-size:38px;line-height:1.32;font-weight:500;color:#2A2C38}
.dark .sub{color:#C9CCDA}.blue .sub{color:#E6ECFF}
.sub b{font-weight:800}
.tile{position:absolute;border-radius:30px}
.it{display:flex;gap:26px;align-items:center;background:#fff;border-radius:32px;padding:26px 30px}
.ic{flex:none;width:96px;height:96px;border-radius:26px;background:var(--lime);display:grid;place-items:center}
.it b{display:block;font-size:38px;font-weight:800;line-height:1.12}
.it span{display:block;margin-top:6px;font-size:30px;color:var(--sub)}
.col{display:flex;flex-direction:column;gap:20px}
.note{background:#fff;border-radius:30px;padding:28px 32px}
.note .k{font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.12em;color:var(--blue);text-transform:uppercase}
.note p{margin-top:10px;font-size:34px;line-height:1.3}
.chip{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;background:var(--lime);color:var(--ink);border-radius:999px;padding:10px 18px}
"""
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA · ХОЛОДНЫЙ ДУШ</span></div>'
I = {
 "tape": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round"><rect x="2.5" y="8" width="19" height="8" rx="2"/><path d="M6.5 8v3M10 8v2M13.5 8v3M17 8v2"/></svg>',
 "pulse": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h4l2-5 4 10 2-5h6"/></svg>',
 "cuff": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round"><rect x="4" y="9" width="11" height="9" rx="2"/><path d="M15 13h3a2 2 0 0 0 0-4h-1M8 9V6h3v3"/></svg>',
 "hand": '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 11V6a2 2 0 0 1 4 0v4M11 9a2 2 0 0 1 4 0v2M15 10a2 2 0 0 1 4 0v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-5-3l-2-4a2 2 0 0 1 3-2l2 2"/></svg>',
}


def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"


def it(icon, title, text):
    return f'<div class="it"><div class="ic">{I[icon]}</div><div><b>{title}</b><span>{text}</span></div></div>'



def card(k, text, dark=False):
    st = ' style="background:var(--ink);color:#fff"' if dark else ""
    kc = ' style="color:var(--lime)"' if dark else ""
    return f'<div class="note"{st}><div class="k"{kc}>{k}</div><p>{text}</p></div>'


def chat(text, me=False):
    al = "flex-end" if me else "flex-start"
    bg = "var(--blue);color:#fff" if me else "#fff;color:var(--ink)"
    return f'<div style="align-self:{al};max-width:82%;background:{bg};border-radius:34px;padding:26px 32px;font-size:36px;line-height:1.3">{text}</div>'


A, B = {}, {}

# ───────── Серия A: «Я больше не чувствую себя как раньше»
A[1] = page(f"""
<div class="tile" style="right:-40px;top:1480px;width:200px;height:200px;background:var(--blue);transform:rotate(14deg)"></div>
<div class="tile" style="right:190px;top:1430px;width:70px;height:70px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad">
  {LOGO}
  <h1>«Я больше <em>не чувствую себя</em> как раньше»</h1>
  <div class="sub">Сплю — и не высыпаюсь. Тревожусь без повода. Забываю слова посреди фразы. Знакомо?</div>
</div>
""", "dark")

A[2] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Что обычно <em>говорим себе</em></h1>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:640px;gap:22px">
  {chat("Просто устала, работа")}
  {chat("Это стресс, пройдёт после отпуска")}
  {chat("Наверное, выгорание")}
  {chat("Мне 40, а не 60 — для климакса рано", True)}
</div>
""")

A[3] = page(f"""
<div class="pad">
  {LOGO}
  <h1>А вот что <em>часто упускают</em></h1>
  <div class="sub">Перименопауза — переход к менопаузе — чаще всего начинается в <b>40–45 лет</b>, а иногда и раньше. Длится в среднем около <b>4 лет</b>, а бывает и до 10.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1050px;background:var(--lime);border-radius:36px;padding:40px 44px">
  <div style="font-size:44px;font-weight:800;line-height:1.15">И первые изменения бывают не в цикле</div>
  <div style="margin-top:14px;font-size:32px;line-height:1.3">Сон, тревожность, настроение, концентрация могут меняться, пока цикл ещё кажется обычным.</div>
</div>
""")

A[4] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Значит, всё <em>из-за гормонов?</em></h1>
  <div class="sub" style="font-size:48px;font-weight:800;color:var(--ink)">Не обязательно.</div>
  <div class="sub">Похожую картину дают и другие причины, которые важно не пропустить:</div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:1000px">
  {card("щитовидная железа", "Усталость, тревожность, проблемы со сном")}
  {card("дефицит железа, анемия", "Слабость, рассеянность, «нет сил»")}
  {card("тревога и депрессия", "Сон, настроение, концентрация")}
</div>
""")

A[5] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Один симптом — <em>ещё не диагноз</em></h1>
  <div class="sub">В 35–45 нельзя автоматически списывать всё на гормоны. И нельзя отмахиваться: «рано, это нервы».</div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:950px">
  {card("что помогает врачу", "Не один анализ, а картина: что изменилось, когда началось, как меняется со временем.")}
  {card("что можно сделать уже сейчас", "Записывать: цикл, сон, настроение, приливы, энергию. Хотя бы пару недель.", True)}
</div>
""")

A[6] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Что из этого <em>изменилось у вас</em> за последний год?</h1>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:760px;gap:18px">
  {card("1", "Сон")}{card("2", "Настроение и тревожность")}{card("3", "Цикл")}{card("4", "Память и концентрация")}{card("5", "Энергия")}
</div>
""")

A[7] = page(f"""
<div class="tile" style="right:-30px;top:1500px;width:170px;height:170px;background:var(--lime);transform:rotate(14deg)"></div>
<div class="tile" style="right:150px;top:1470px;width:66px;height:66px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad">
  {LOGO}
  <h1>Скоро разберём это <em>с врачом</em></h1>
  <div class="sub">Как понять, что происходит: перименопауза или другая причина. И с чем идти на приём, чтобы выйти с понятным планом, а не с «это возраст».</div>
  <div class="sub" style="margin-top:34px;font-weight:700;color:#fff">Хотите, чтобы мы напомнили? Жмите 🔥</div>
</div>
""", "blue")

# ───────── Серия B: «Страх МГТ»
B[1] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Гормональная терапия в менопаузе. <em>Первая мысль?</em></h1>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:820px;gap:20px">
  {chat("Гормоны = рак")}
  {chat("Потом не слезешь")}
  {chat("От них толстеют")}
  {chat("Мне ещё рано об этом думать")}
</div>
""", "dark")

B[2] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Откуда <em>этот страх</em>?</h1>
  <div class="sub">В 2002 году крупное исследование <b>WHI</b> досрочно остановили одну из его частей: у женщин на комбинированной терапии нашли больше случаев рака груди и сердечно-сосудистых событий.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1090px;background:#fff;border-radius:36px;padding:38px 42px">
  <div style="font-size:40px;font-weight:800;line-height:1.2">Новость облетела мир за неделю.</div>
  <div style="margin-top:14px;font-size:32px;line-height:1.3;color:var(--sub)">А вот цифры из этого исследования прочитали гораздо меньше людей.</div>
</div>
""")

B[3] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Угадаете? <em>На сколько</em> выросли случаи?</h1>
  <div class="sub">Инвазивный рак груди, комбинированная терапия, на 10 000 женщин за год наблюдения.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:980px;display:flex;flex-direction:column;gap:20px">
  <div style="border:3px solid #2C2F42;border-radius:30px;padding:30px 36px;font-size:40px;font-weight:700">А · в 2 раза</div>
  <div style="border:3px solid #2C2F42;border-radius:30px;padding:30px 36px;font-size:40px;font-weight:700">Б · в 10 раз</div>
  <div style="border:3px solid #2C2F42;border-radius:30px;padding:30px 36px;font-size:40px;font-weight:700">В · примерно на 8 случаев</div>
  <div style="margin-top:6px;font-size:28px;color:#8A8EA0">Ответ — в следующей сторис</div>
</div>
""", "dark")

B[4] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Ответ: <em>примерно на 8</em> на 10 000 в год</h1>
</div>
<div style="position:absolute;left:84px;right:84px;top:620px;display:grid;grid-template-columns:1fr 1fr;gap:22px">
  <div style="background:#fff;border-radius:34px;padding:34px"><div style="font-family:'Unbounded',sans-serif;font-weight:800;font-size:96px;color:#A3A8BA">33</div><div style="font-size:30px;line-height:1.3">случая без терапии (плацебо)</div></div>
  <div style="background:var(--blue);color:#fff;border-radius:34px;padding:34px"><div style="font-family:'Unbounded',sans-serif;font-weight:800;font-size:96px;color:var(--lime)">41</div><div style="font-size:30px;line-height:1.3">случай на комбинированной терапии</div></div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:1040px">
  {card("относительный риск", "«+24%» звучит страшно. Абсолютная разница — около 8 случаев на 10 000 женщин в год.")}
  {card("и ещё деталь", "В той же программе у женщин на терапии только эстрогеном значимого роста рака груди не нашли.")}
</div>
<div style="position:absolute;left:84px;right:84px;top:1640px;font-size:24px;color:var(--sub)">Данные WHI: JAMA, 2002; эстроген-монотерапия — JAMA, 2004.</div>
""")

B[5] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Значит, МГТ <em>безопасна для всех?</em></h1>
  <div class="sub" style="font-size:48px;font-weight:800;color:var(--ink)">Тоже нет.</div>
  <div class="sub">Ни «безопасно всем», ни «опасно всем». Риск зависит от вас:</div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:1000px">
  {card("от чего зависит", "Возраст и время с начала менопаузы, вид терапии, форма приёма, ваша история здоровья и семьи.")}
  {card("поэтому", "Решение — не в интернете и не у подруги, а вместе с врачом, который видит вашу картину.", True)}
</div>
""")

B[6] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Какой вопрос про МГТ <em>вы бы задали врачу?</em></h1>
  <div class="sub">Самые частые — мы соберём и разберём.</div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:820px;gap:18px">
  {card("например", "«Если у мамы был рак груди — мне нельзя?»")}
  {card("например", "«Если начать, потом нельзя отменить?»")}
  {card("например", "«Мне нет 45 — это рано?»")}
</div>
""")

B[7] = page(f"""
<div class="tile" style="right:-30px;top:1500px;width:170px;height:170px;background:var(--lime);transform:rotate(14deg)"></div>
<div class="tile" style="right:150px;top:1470px;width:66px;height:66px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad">
  {LOGO}
  <h1>Без страха и без <em>универсальных назначений</em></h1>
  <div class="sub">Скоро разберём с врачом: кому МГТ может помочь, как оценивать риски и что делать, если гормоны не подходят или вы их не хотите.</div>
  <div class="sub" style="margin-top:34px;font-weight:700;color:#fff">Хотите узнать первой? Жмите 🔥</div>
</div>
""", "blue")

for i, html in A.items():
    (HERE / f"a-{i}.html").write_text(html)
for i, html in B.items():
    (HERE / f"b-{i}.html").write_text(html)
