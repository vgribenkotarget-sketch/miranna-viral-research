import re, sys, html, pathlib

SRC = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
OUT = pathlib.Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

def section(title_start):
    m = re.search(r"^## " + re.escape(title_start) + r".*?$(.*?)(?=^## |\Z)", SRC, re.S | re.M)
    return m.group(1)

def rows(text):
    out = []
    for line in text.splitlines():
        if line.startswith("|") and not line.startswith("| ---"):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out[1:]  # drop header

CLEAN = [
    (" (приём из Семенович)", ""), ("(ветер, Семенович)", "(как ветер)"),
    (" (Семенович: три расстояния, фигуры)", ""), (" (Шевцова)", ""),
    ("Схема усложнения взята из теста Head-Toes-Knees-Shoulders", "Взрослый меняет пары по ходу игры"),
    ("\\~", "~"),
    ("Вариант на два положения (Вернуться к В1)", "Упрощённо: только два положения — ладонь и кулак"),
    ("Становится основой приёма «Стоп-вдох»", "Используйте как первый шаг приёма «Стоп-вдох»"),
]
def clean(s):
    for a, b in CLEAN:
        s = s.replace(a, b)
    s = s.replace("\\", "")
    return html.escape(s)

BLOCKS = [
    ("А", "Дыхание и ритуал", "Блок А. Дыхание", "a",
     "Учимся длинному спокойному выдоху. Это тот самый навык, который потом помогает остановиться во время вспышки. Дышим мягко, без задержек дыхания, 3–5 повторов. Если закружилась голова — останавливаемся."),
    ("Б", "Тело и баланс", "Блок Б. Тело", "b",
     "Учимся управлять телом медленно и точно. Движения делаем неторопливо, 6–8 раз, по команде взрослого. Главное здесь не сила и не скорость, а правило: двигаться только тогда и так, как договорились."),
    ("В", "Руки и пальцы", "Блок В. Руки", "c",
     "Учимся удерживать последовательность движений и переключаться. Порядок везде один: сначала правая рука, потом левая, потом обе; сначала со счётом вслух, потом про себя; сначала медленно, потом быстрее. 8–10 повторов."),
    ("Г", "Игры на правило", "Блок Г. Игра", "d",
     "Главный блок программы. Здесь ребёнок тренирует то, ради чего всё затевалось: остановиться по сигналу, подождать, сделать наоборот, удержать правило в голове. Игру всегда заканчиваем тихой фазой."),
]
ages = {
    "3-5": dict(col=2, label="3–5 лет", grid="Сетка 28 дней: 3–5 лет",
        note="В этом возрасте каждое упражнение лучше подавать через сказку или роль: «мы ёжики», «ты канатоходец в цирке». В роли дети держат правило заметно дольше. Удерживать позу малыши могут секунды, а не минуты, и это нормально."),
    "6-7": dict(col=3, label="6–7 лет", grid="Сетка 28 дней: 6–7 лет",
        note="В этом возрасте дети уже любят игры с правилами. Добавляются упражнения для двух рук сразу и игры, где нужно сдержать слово («Да и нет не говорите»). С третьей недели пусть ребёнок сам следит, соблюдаются ли правила, в том числе вами."),
    "8-10": dict(col=4, label="8–10 лет", grid="Сетка 28 дней: 8–10 лет",
        note="В этом возрасте добавляем скорость, обратные варианты и две задачи сразу. Чем раньше ребёнок станет ведущим, тем лучше. После упражнения спросите: «Что помогло не ошибиться?» — замечать это важнее, чем сделать идеально."),
}

catalog = {}
for code, name, short, cls, intro in BLOCKS:
    t = section(f"Блок {code}.")
    items = []
    for r in rows(t):
        m = re.match(r"(\S+?)\. (.+)", r[0])
        items.append(dict(code=m.group(1), name=m.group(2), how=r[1], v={2: r[2], 3: r[3], 4: r[4]}, up=r[5]))
    catalog[code] = items

def grid_rows(age):
    return rows(section(ages[age]["grid"]))

WEEKS = [
    ("1", "Знакомство", "Простые версии, одна задача за раз, медленный темп.", "Показываете и делаете вместе."),
    ("2", "Правила", "Сигналы, «наоборот», запретные движения, темп быстрее.", "Называете правило, подсказываете."),
    ("3", "Две задачи", "Движение плюс счёт или слово, обе руки, меньше подсказок.", "Подсказываете, только если ребёнок ошибся."),
    ("4", "Сам ведущий", "Ребёнок ведёт игру и придумывает правила. «Стоп-вдох» в жизни.", "Играете по правилам ребёнка."),
]

CSS = """
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
:root { --ink:#22303a; --muted:#5d6b75; --line:#dfe5e8; --paper:#ffffff;
  --brand:#2f6f73; --brand-soft:#e3f0ef;
  --a:#3d7fb8; --a-soft:#e6f0f8; --b:#4c8a4a; --b-soft:#e8f3e6;
  --c:#c07a1c; --c-soft:#fbf0de; --d:#c4553f; --d-soft:#f9e6e1; }
* { box-sizing:border-box; }
body { margin:0; font-family:'Golos Text', 'Inter', sans-serif; color:var(--ink); font-size:10.5pt; line-height:1.45; background:var(--paper); }
h1,h2,h3 { font-family:'Nunito', 'Inter', sans-serif; margin:0; text-wrap:balance; }
.page { page-break-after:always; }
.page:last-child { page-break-after:auto; }
.cover { height:262mm; display:flex; flex-direction:column; justify-content:space-between; padding:6mm 2mm; }
.cover .top { display:flex; justify-content:space-between; align-items:center; color:var(--muted); font-size:10pt; letter-spacing:.08em; text-transform:uppercase; }
.age-pill { background:var(--brand); color:#fff; border-radius:999px; padding:3mm 6mm; font-family:'Nunito'; font-weight:800; font-size:13pt; letter-spacing:0; text-transform:none; }
.cover .kicker { font-family:'Nunito'; font-weight:800; font-size:15pt; color:var(--d); margin-bottom:5mm; max-width:160mm; }
.cover h1 { font-size:46pt; line-height:1.02; font-weight:900; color:var(--brand); }
.cover .sub { font-size:11.5pt; line-height:1.5; color:var(--ink); margin-top:7mm; max-width:160mm; }
.cover .sub p { margin:0 0 3mm; }
.cover blockquote { margin:4mm 0; padding:3mm 0 3mm 5mm; border-left:3px solid var(--brand); font-family:'Nunito'; font-weight:700; font-size:12.5pt; color:var(--brand); }
.cover blockquote cite { display:block; font-family:'Golos Text'; font-weight:400; font-style:normal; font-size:8.8pt; color:var(--muted); margin-top:1.5mm; }
.dots { display:flex; gap:4mm; }
.dot { width:14mm; height:14mm; border-radius:50%; display:flex; align-items:center; justify-content:center; font-family:'Nunito'; font-weight:900; font-size:16pt; color:#fff; }
.dot.a{background:var(--a)} .dot.b{background:var(--b)} .dot.c{background:var(--c)} .dot.d{background:var(--d)}
.legend { display:grid; grid-template-columns:repeat(4,1fr); gap:4mm; margin-top:6mm; }
.legend div { font-size:10pt; color:var(--muted); }
.legend b { display:block; color:var(--ink); font-size:11pt; }
.cover .foot { font-size:8.5pt; color:var(--muted); border-top:1px solid var(--line); padding-top:3mm; }
h2 { font-size:20pt; font-weight:900; color:var(--brand); margin-bottom:4mm; }
h3 { font-size:13pt; font-weight:800; margin:5mm 0 2mm; }
p { margin:0 0 2.5mm; }
.lead { font-size:11.5pt; }
.frame { display:grid; grid-template-columns:repeat(5,1fr); gap:3mm; margin:3mm 0 4mm; }
.frame div { border-radius:3mm; padding:3mm; font-size:9.5pt; }
.frame b { display:block; font-family:'Nunito'; font-size:11pt; }
.frame .t { color:var(--muted); font-size:8.5pt; }
.f-a{background:var(--a-soft)} .f-b{background:var(--b-soft)} .f-c{background:var(--c-soft)} .f-d{background:var(--d-soft)} .f-e{background:var(--brand-soft)}
table { width:100%; border-collapse:collapse; }
.weeks td, .weeks th { border-bottom:1px solid var(--line); padding:2mm 2mm; vertical-align:top; text-align:left; font-size:9.5pt; }
.weeks th { font-size:8.5pt; color:var(--muted); text-transform:uppercase; letter-spacing:.06em; font-weight:600; }
.weeks td:first-child { font-family:'Nunito'; font-weight:900; color:var(--brand); font-size:12pt; width:10mm; }
.weeks td b { font-family:'Nunito'; font-size:10.5pt; color:var(--ink); white-space:nowrap; }
ul { margin:0 0 3mm; padding-left:5mm; } li { margin-bottom:1.2mm; }
.note { background:var(--brand-soft); border-radius:3mm; padding:3.5mm 4mm; margin:4mm 0; }
.grid th { background:var(--brand); color:#fff; font-size:8.5pt; padding:1.6mm 1.8mm; text-align:left; font-weight:600; }
.grid td { border-bottom:1px solid var(--line); padding:2mm 1.8mm; font-size:9pt; line-height:1.3; vertical-align:middle; }
.grid tr.wk td { background:#f3f6f7; font-family:"Nunito"; font-weight:800; font-size:8.6pt; color:var(--brand); padding:0.9mm 1.6mm; }
.grid tr.choice td { color:var(--muted); font-style:italic; }
.grid td.day, .grid th.dayh { font-family:'Nunito'; font-weight:900; width:10mm; text-align:center; }
.grid td.box, .grid th.boxh { width:8mm; text-align:center; }
.box span { display:inline-block; width:4.2mm; height:4.2mm; border:1.3px solid var(--brand); border-radius:1mm; }
.code { font-weight:700; margin-right:0.8mm; }
.grid { table-layout:fixed; }
.grid td, .grid th { overflow-wrap:anywhere; }
.code.a{color:var(--a)} .code.b{color:var(--b)} .code.c{color:var(--c)} .code.d{color:var(--d)}
.blockhead { border-radius:3mm; padding:4mm 5mm; margin-bottom:4mm; }
.blockhead h2 { margin-bottom:1.5mm; }
.bh-a{background:var(--a-soft)} .bh-a h2{color:var(--a)}
.bh-b{background:var(--b-soft)} .bh-b h2{color:var(--b)}
.bh-c{background:var(--c-soft)} .bh-c h2{color:var(--c)}
.bh-d{background:var(--d-soft)} .bh-d h2{color:var(--d)}
.cards { display:grid; grid-template-columns:1fr 1fr; gap:3.5mm; }
.card { border:1px solid var(--line); border-radius:3mm; padding:3.2mm 3.6mm; break-inside:avoid; border-top:2.2mm solid; }
.card.a{border-top-color:var(--a)} .card.b{border-top-color:var(--b)} .card.c{border-top-color:var(--c)} .card.d{border-top-color:var(--d)}
.card h3 { margin:0 0 1.5mm; font-size:12pt; }
.card .lbl { font-size:7.6pt; text-transform:uppercase; letter-spacing:.07em; color:var(--muted); font-weight:600; margin-top:1.8mm; }
.card p { margin:0.4mm 0 0; font-size:9.6pt; }
.card .mine { background:#f6f8f9; border-radius:2mm; padding:1.6mm 2.2mm; margin-top:1.2mm; font-weight:500; }
.steps { counter-reset:s; list-style:none; padding:0; margin:3mm 0 5mm; display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; }
.steps li { background:var(--d-soft); border-radius:3mm; padding:3.5mm; margin:0; font-size:9.6pt; }
.steps li b { display:block; font-family:'Nunito'; font-size:14pt; color:var(--d); margin-bottom:1mm; }
.disc { font-size:8.6pt; color:var(--muted); border-top:1px solid var(--line); padding-top:3mm; margin-top:6mm; }
"""

def cover(a):
    return f"""<section class="page cover">
  <div class="top"><span>Домашняя программа · 10 минут в день</span><span class="age-pill">{a['label']}</span></div>
  <div>
    <h1>28 дней игр<br>на развитие мозга</h1>
    <div class="sub">
      <p>Скорее всего, вы уже многое перепробовали: объясняли, договаривались, были то строже, то мягче. И, возможно, не раз слышали, что ребёнка «просто надо воспитывать». Вы делаете достаточно.</p>
      <p>Умение остановиться, подождать и успокоиться — это не черта характера, а навык. За него отвечает префронтальная кора, одна из самых поздно созревающих частей мозга. У ребёнка она только учится работать, и ей нужна тренировка, а не строгость.</p>
      <blockquote>«Никто не рождается с этими навыками — мы рождаемся со способностью их развить». Они развиваются через практику.<cite>Гарвардский центр развития ребёнка (Harvard University, Center on the Developing Child)</cite></blockquote>
      <p>Одна из лучших тренировок — игра. Достаточно 10 минут в день вместе с вами. Дальше каждый день расписан по шагам: откройте нужный и просто играйте.</p>
    </div>
    <div class="legend">
      <div><div class="dots"><div class="dot a">А</div></div><b>Дыхание</b>длинный спокойный выдох</div>
      <div><div class="dots"><div class="dot b">Б</div></div><b>Тело</b>баланс и точные движения</div>
      <div><div class="dots"><div class="dot c">В</div></div><b>Руки</b>последовательность и переключение</div>
      <div><div class="dots"><div class="dot d">Г</div></div><b>Игры на правило</b>стоп, жди, наоборот</div>
    </div>
  </div>
  <div class="foot">Программа носит игровой и образовательный характер и не заменяет диагностику и занятия со специалистом.</div>
</section>"""

def howto(a):
    weeks = "".join(f"<tr><td>{n}</td><td><b>{t}</b><br>{w}</td><td>{r}</td></tr>" for n, t, w, r in WEEKS)
    return f"""<section class="page">
  <h2>Как заниматься</h2>
  <p class="lead">Каждый день — четыре коротких блока подряд, всего около 10 минут. Упражнения повторяются, но с каждой неделей становятся чуть сложнее. Именно повторение с усложнением даёт результат, поэтому важнее заниматься регулярно, чем долго.</p>
  <h3>Одно занятие</h3>
  <div class="frame">
    <div class="f-a"><b>А · Дыхание</b><span class="t">1–2 мин</span><br>Всегда одинаковое начало</div>
    <div class="f-b"><b>Б · Тело</b><span class="t">2–3 мин</span><br>Баланс, движения по команде</div>
    <div class="f-c"><b>В · Руки</b><span class="t">2 мин</span><br>Пальцы, хлопки, рисование</div>
    <div class="f-d"><b>Г · Игра</b><span class="t">3 мин</span><br>Стоп, жди, наоборот</div>
    <div class="f-e"><b>Финал</b><span class="t">30 сек</span><br>3 выдоха и отметка в плане</div>
  </div>
  <h3>Как меняются недели</h3>
  <table class="weeks"><tr><th></th><th>Что меняется</th><th>Что делаете вы</th></tr>{weeks}</table>
  <div class="note"><b>Для {a['label']}.</b> {a['note']}</div>
  <h3>Правила, которые помогают</h3>
  <ul>
    <li>Лучшее время — утро или после сада/школы. Не перед сном и не на голодный желудок.</li>
    <li>Короткие инструкции. Хвалите сразу и за попытку, а не за идеальный результат.</li>
    <li>Не получается — вернитесь к более простой версии. Получается слишком легко — возьмите следующий уровень. Задача должна быть трудной, но выполнимой.</li>
    <li>Пропустили день — просто продолжайте со следующего, ничего не нужно догонять.</li>
    <li>Каждый день расписан на отдельной странице. Откройте нужный день и делайте упражнения по порядку сверху вниз, листать никуда не нужно.</li>
  </ul>
</section>"""

def plan(age):
    rs = grid_rows(age)
    cls = ["a", "b", "c", "d"]
    names = {1: "Знакомство", 2: "Правила", 3: "Две задачи", 4: "Сам ведущий"}
    head = '<tr><th class="dayh">День</th><th>А · Дыхание</th><th>Б · Тело</th><th>В · Руки</th><th>Г · Игра на правило</th><th class="boxh">✓</th></tr>'
    def body(weeks):
        out = ""; lastw = None
        for r in rs:
            d, w = r[0], r[1]
            if int(w) not in weeks: continue
            if w != lastw:
                out += f'<tr class="wk"><td colspan="6">Неделя {w} · {names[int(w)]}</td></tr>'; lastw = w
            choice = r[2].startswith("Любимое") or r[2].startswith("Ребёнок")
            cells = ""
            for i, c in enumerate(r[2:6]):
                m = re.match(r"([АБВГ]\d+) (.+)", c)
                cells += f'<td><span class="code {cls[i]}">{m.group(1)}</span> {html.escape(m.group(2))}</td>' if m else f"<td>{html.escape(c)}</td>"
            out += f'<tr class="{"choice" if choice else ""}"><td class="day">{d}</td>{cells}<td class="box"><span></span></td></tr>'
        return out
    return f"""<section class="page">
  <h2>План на 28 дней</h2>
  <p>Дни 7, 14 и 21 — дни выбора: ребёнок сам выбирает любимое упражнение из каждого блока. В день 28 он ведёт всё занятие, а вы выполняете его команды. Это обзор всего месяца: отмечайте сделанные дни в последней колонке. Подробная инструкция на каждый день начинается со следующих страниц.</p>
  <table class="grid">{head}{body((1,2))}</table>
</section>
<section class="page">
  <h2>План на 28 дней · недели 3–4</h2>
  <p>С третьей недели те же упражнения возвращаются в более сложных версиях. Что именно усложнить, написано на странице каждого дня.</p>
  <table class="grid">{head}{body((3,4))}</table>
</section>"""

def exercises(age):
    col = ages[age]["col"]
    out = ""
    for code, name, short, cls, intro in BLOCKS:
        cards = ""
        for it in catalog[code]:
            mine = it["v"][col]
            if mine.strip().lower().startswith("не даём"):
                continue
            cards += f"""<div class="card {cls}"><h3>{clean(it['code'])}. {clean(it['name'])}</h3>
  <div class="lbl">Как играть</div><p>{clean(it['how'])}</p>
  <div class="lbl">Для вашего ребёнка</div><p class="mine">{clean(mine)}</p>
  <div class="lbl">Недели 3–4: усложняем</div><p>{clean(it['up'])}</p></div>"""
        out += f"""<section class="page">
  <div class="blockhead bh-{cls}"><h2>Блок {code}. {name}</h2><p>{intro}</p></div>
  <div class="cards">{cards}</div>
</section>"""
    return out

def stop(age):
    third = "Ребёнок пробует назвать чувство сам: «Я злюсь, потому что…»." if age == "8-10" else "Вы называете чувство: «Ты злишься, потому что хочешь показать прямо сейчас»."
    return f"""<section class="page">
  <h2>Приём «Стоп-вдох»</h2>
  <p class="lead">Это мост из игр в настоящую жизнь. Три недели мы тренируем его в спокойные моменты, а с четвёртой недели используем, когда ребёнок злится, обижается или не может подождать.</p>
  <ol class="steps">
    <li><b>1. Стоп</b>Спокойно дайте сигнал, знакомый по играм: синяя ладошка или слово «черепаха».</li>
    <li><b>2. Выдох</b>Три длинных выдоха «на свечу» или по ладошке. Вместе с вами.</li>
    <li><b>3. Назвать</b>{third}</li>
    <li><b>4. План</b>Один понятный шаг: «Я договорю и сразу посмотрю. Подержишь рисунок?»</li>
  </ol>
  <h3>Что важно вам</h3>
  <ul>
    <li>Сначала успокойтесь сами. Под стрессом самоконтроль снижается и у взрослых.</li>
    <li>Не объясняйте и не воспитывайте во время вспышки. Поговорите позже, когда все спокойны.</li>
    <li>Хвалите конкретно: «Ты сам остановился и подождал. Это было трудно».</li>
    <li>Постепенно убирайте подсказки: сначала делаете вместе, потом только даёте сигнал, потом ребёнок справляется сам.</li>
  </ul>
  <h3>Как понять, что дело идёт</h3>
  <ul>
    <li>Ребёнок сам вспоминает правила игр и следит за их соблюдением.</li>
    <li>В игре он держит паузу дольше, чем в первую неделю.</li>
    <li>Хотя бы иногда сигнал «стоп» срабатывает в настоящей ситуации. Это уже успех: навык растёт постепенно, у каждого ребёнка в своём темпе.</li>
  </ul>
  <div class="disc">Программа носит игровой и образовательный характер и не заменяет диагностику и занятия со специалистом. Если у ребёнка есть неврологический диагноз или судорожная готовность, перед началом проконсультируйтесь с врачом. Дыхательные упражнения выполняются мягко, без задержек дыхания; при головокружении упражнение нужно прекратить. Упражнения составлены по мотивам открытых материалов о развитии исполнительных функций у детей и упражнений, которые используют детские нейропсихологи.</div>
</section>"""

DAY_CSS = """
.day-page > * { margin-bottom:2.4mm; }
.step ol.how { margin:0.5mm 0 1mm; padding-left:4.5mm; font-size:9.3pt; line-height:1.35; }
.step ol.how li { margin-bottom:0.6mm; }
.step .prep { font-size:9pt; color:var(--ink); }
.step .today.hard { background:#fffaf0; }
.dhead { display:flex; justify-content:space-between; align-items:flex-end; border-bottom:2px solid var(--brand); padding-bottom:2.5mm; }
.dhead .num { font-family:'Nunito'; font-weight:900; font-size:28pt; line-height:1; color:var(--brand); }
.dhead .wk { text-align:right; font-size:10pt; color:var(--muted); }
.dhead .wk b { display:block; font-family:'Nunito'; font-size:13pt; color:var(--ink); }
.role { background:var(--brand-soft); border-radius:2.5mm; padding:1.8mm 3.2mm; font-size:9.4pt; }
.step { display:grid; grid-template-columns:9mm 1fr; gap:2.5mm; border-radius:3mm; padding:2.2mm 3mm; break-inside:avoid; }
.step.a{background:var(--a-soft)} .step.b{background:var(--b-soft)} .step.c{background:var(--c-soft)} .step.d{background:var(--d-soft)}
.step .n { width:8.5mm; height:8.5mm; border-radius:50%; color:#fff; font-family:'Nunito'; font-weight:900; font-size:15pt; display:flex; align-items:center; justify-content:center; }
.step.a .n{background:var(--a)} .step.b .n{background:var(--b)} .step.c .n{background:var(--c)} .step.d .n{background:var(--d)}
.step .meta { font-size:8.2pt; text-transform:uppercase; letter-spacing:.07em; color:var(--muted); font-weight:600; }
.step h3 { margin:0.2mm 0 0.8mm; font-size:12.5pt; }
.step p { margin:0 0 0.7mm; font-size:9.3pt; line-height:1.35; }
.step .today { background:#fff; border-radius:2mm; padding:1.3mm 2.4mm; margin-top:0.8mm; clear:both; }
.step .today b { color:var(--ink); }
.opts { font-size:10pt; }
.fin { display:flex; justify-content:space-between; align-items:center; border:1.5px dashed var(--brand); border-radius:3mm; padding:2mm 3.5mm; font-size:9.4pt; }
.fin .chk { display:flex; align-items:center; gap:2mm; font-family:'Nunito'; font-weight:800; color:var(--brand); }
.fin .chk span { width:6.5mm; height:6.5mm; border:2px solid var(--brand); border-radius:1.5mm; display:inline-block; }
.step .play { font-size:9.3pt; }
.poem { font-style:italic; font-size:8.9pt; line-height:1.3; border-left:2.5px solid var(--c); padding:0.3mm 0 0.3mm 2.6mm; margin:0.8mm 0 1mm; }
.notes { font-size:9pt; color:var(--muted); }
.notes .ln { border-bottom:1px solid var(--line); height:7mm; }
"""
CSS += DAY_CSS

BLOCKMETA = {
    "А": ("a", "Дыхание", "1–2 минуты · 3–5 спокойных выдохов"),
    "Б": ("b", "Тело", "2–3 минуты · 6–8 раз, медленно"),
    "В": ("c", "Руки", "2 минуты · 8–10 повторов"),
    "Г": ("d", "Игра на правило", "3 минуты · закончить тихо"),
}
WEEKNAME = {1: "Знакомство", 2: "Правила", 3: "Две задачи", 4: "Сам ведущий"}
ROLE = {
    1: "Показывайте и делайте всё вместе с ребёнком. Медленно, по одной задаче.",
    2: "Ребёнок уже знает упражнения. Темп чуть быстрее; вы только называете правило и подсказываете.",
    3: "Сегодня усложнённые версии. Подсказывайте, только если ребёнок ошибся.",
    4: "Усложнённые версии, и ребёнок как можно больше ведёт сам: считает, даёт сигналы. Вы играете по его правилам.",
}
BYCODE = {it["code"]: (b, it) for b in catalog for it in catalog[b]}

exec(open(pathlib.Path(__file__).parent / 'play.py', encoding='utf-8').read())
exec(open(pathlib.Path(__file__).parent / 'instr.py', encoding='utf-8').read())
AGEI = {'3-5':0,'6-7':1,'8-10':2}

def playblock(age, code):
    pl = PLAY.get(code, ("","",""))[AGEI[age]]
    out = f'<p class="play"><b>Как подать:</b> {html.escape(pl)}</p>' if pl else ""
    poem = (POEM_35.get(code) if age == "3-5" else None) or POEM.get(code)
    if poem:
        out += '<div class="poem">' + "<br>".join(html.escape(x) for x in poem.split("\n")) + '</div>'
    return out

def prep_for(text, age):
    tags = {"3-5": ("Для малышей", "Для 3–5 лет"), "6-7": ("Для 6–7 лет",), "8-10": ("Для 8–10 лет",)}
    sents = re.split(r"(?<=\.)\s+", text)
    out = []
    for snt in sents:
        hit = None
        for a, ts in tags.items():
            for t in ts:
                if snt.startswith(t):
                    hit = (a, t)
        if hit is None:
            out.append(snt)
        elif hit[0] == age:
            rest = snt[len(hit[1]):].lstrip(" :—-")
            out.append(rest[0].upper() + rest[1:])
    res = " ".join(out).strip()
    return res or "Ничего."

def prep_page(age):
    used = []
    for r in grid_rows(age):
        for c in r[2:6]:
            m = re.match(r"([АБВГ]\d+)", c)
            if m and m.group(1) not in used:
                used.append(m.group(1))
    order = sorted(used, key=lambda c: ("АБВГ".index(c[0]), int(c[1:])))
    rows_ = ""
    for c in order:
        pr = prep_for(I[c]["prep"], age)
        if pr.startswith("Ничего"):
            continue
        rows_ += f"<tr><td><b>{html.escape(BYCODE[c][1]['name'])}</b></td><td>{html.escape(pr)}</td></tr>"
    return f"""<section class="page"><h2>Что подготовить заранее</h2>
<p class="lead">Большинству упражнений ничего не нужно. Для остальных соберите всё один раз в коробку — на всё уйдёт около 20 минут, и потом каждый день не придётся ничего искать.</p>
<table class="weeks"><tr><th>Упражнение</th><th>Что нужно</th></tr>{rows_}</table></section>"""

def day_pages(age):
    col = ages[age]["col"]
    rs = grid_rows(age)
    out = ""
    for r in rs:
        d, w = int(r[0]), int(r[1])
        head = f"""<div class="dhead"><div class="num">День {d}</div><div class="wk"><b>Неделя {w} · {WEEKNAME[w]}</b>около 10 минут</div></div>"""
        steps = ""
        special = r[2].startswith("Любимое") or r[2].startswith("Ребёнок")
        src = r
        if special:
            src = next(rr for rr in rs if int(rr[0]) == (22 if d == 28 else d - 6))
            role = ("Финальный день: сегодня ведёт ребёнок. Он объясняет и показывает упражнения, считает и даёт сигналы, а вы выполняете его команды. Подсказывайте только по инструкции ниже." if d == 28
                    else f"День повторения: те же упражнения, что в день {d-6}, но теперь ребёнок уже знает их. Если он просит другое любимое упражнение этой недели — можно заменить.")
        else:
            role = ROLE[w]
        for i, c in enumerate(src[2:6]):
            code = re.match(r"([АБВГ]\d+)", c).group(1)
            b_, it = BYCODE[code]
            cls, label, timing = BLOCKMETA[b_]
            ins = I[code]; ai = AGEI[age]
            stepsli = "".join(f"<li>{html.escape(x)}</li>" for x in ins["steps"])
            body = f'<p class="prep"><b>Подготовьте:</b> {html.escape(prep_for(ins["prep"], age))}</p><ol class="how">{stepsli}</ol>'
            body += f'<p class="today"><b>Для вашего возраста:</b> {html.escape(ins["age"][ai])}</p>'
            if w >= 3:
                body += f'<p class="today hard"><b>Усложнение (недели 3–4):</b> {html.escape(ins["hard"][ai])}</p>'
            steps += f"""<div class="step {cls}"><div class="n">{i+1}</div><div><div class="meta">{label} · {timing}</div>
<h3>{clean(it['name'])}</h3>{body}{playblock(age, code)}</div></div>"""
            notes = "Что получилось? Что было трудно?"
        out += f"""<section class="page day-page">{head}<div class="role">{role}</div>{steps}
<div class="fin"><div>Финал: три спокойных выдоха вместе и похвала за старание.</div><div class="chk"><span></span>Сделано</div></div>
<div class="notes">{notes}<div class="ln"></div></div></section>"""
    return out

def plan_check(age):
    return plan(age).replace("План на 28 дней</h2>", "Чек-лист: все 28 дней</h2>", 1)

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Golos+Text:wght@400;500;600;700&display=swap">'
for age, a in ages.items():
    doc = f"<!doctype html><html lang='ru'><head><meta charset='utf-8'>{FONTS}<style>{CSS}</style></head><body>" + cover(a) + howto(a) + prep_page(age) + stop(age) + plan_check(age) + day_pages(age) + "</body></html>"
    (OUT / f"program-{age}.html").write_text(doc, encoding="utf-8")
    print("wrote", age)
