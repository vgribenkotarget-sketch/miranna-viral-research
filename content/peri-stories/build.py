"""Прогрев к вебинару 2 (перименопауза), RU-аккаунт, 1080x1920. Две серии по 7 сторис.
Серия A — «Один день». Серия B — «Страх МГТ». Своя палитра серии: тёплые кремовый, персик,
лаванда, шалфей, коралл, слива; заголовки Lora, рукописные пометки Caveat, SVG-иллюстрации.
Вебинар не анонсируем. Пустые места внизу — под стикеры."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text() + (HERE / "fonts2.css").read_text()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--plum:#2B1B34;--cream:#FFF4E8;--peach:#FFD3BA;--coral:#F0643C;--lav:#DCD2FF;--sage:#D5E9C9;--sub:#5E4F66;--blue:#3D6AE8}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--plum);background:var(--cream);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.peach{background:var(--peach)} body.lav{background:var(--lav)} body.sage{background:var(--sage)}
body.plum{background:var(--plum);color:var(--cream)} body.coral{background:var(--coral);color:var(--cream)}
.pad{position:absolute;left:84px;right:84px;top:200px}
.brand{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:.22em}
.brand img{width:46px;height:46px;border-radius:13px}
h1{font-family:'Lora',serif;font-weight:600;font-size:86px;line-height:1.04;letter-spacing:-.015em}
h1 em{font-style:italic;font-weight:600;color:var(--coral)}
.plum h1 em{color:var(--peach)} .coral h1 em{color:var(--plum)}
.sub{margin-top:30px;font-size:37px;line-height:1.34;font-weight:500;color:var(--sub)}
.plum .sub{color:#E3D6E8} .coral .sub{color:#FFF1EA}
.sub b{font-weight:800;color:var(--plum)} .plum .sub b{color:var(--cream)}
.pill{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;text-transform:uppercase;border:2.5px solid currentColor;border-radius:999px;padding:10px 20px;margin-bottom:34px}
.hand{font-family:'Caveat',cursive;font-weight:600;font-size:76px;line-height:1}
.col{display:flex;flex-direction:column;gap:20px}
.box{background:#fff;border-radius:30px;padding:30px 34px;border:3px solid var(--plum)}
.box .k{font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:.12em;color:var(--coral);text-transform:uppercase}
.box p{margin-top:10px;font-size:34px;line-height:1.3}
.abs{position:absolute}
"""
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA · ХОЛОДНЫЙ ДУШ</span></div>'
P, C, PE, L, S, W = "#2B1B34", "#F0643C", "#FFD3BA", "#DCD2FF", "#D5E9C9", "#FFF4E8"

# ── иллюстрации (плоские, с толстым контуром)
ART = {
"clock": f'''<svg width="300" height="300" viewBox="0 0 200 200" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<g stroke="{C}" stroke-width="6"><path d="M100 8v14M160 30l-9 10M40 30l9 10M188 92h-14M26 92H12"/></g>
<path d="M44 52a22 22 0 0 1 30-14M156 52a22 22 0 0 0-30-14" fill="{C}"/>
<circle cx="100" cy="108" r="62" fill="{W}"/><circle cx="100" cy="108" r="50" fill="{L}"/>
<path d="M100 108V76M100 108l22 12"/><circle cx="100" cy="108" r="5" fill="{P}"/>
<path d="M62 162l-12 18M138 162l12 18"/></svg>''',
"cup": f'''<svg width="190" height="190" viewBox="0 0 100 100" fill="none" stroke="{P}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<path d="M18 40h52v26a18 18 0 0 1-18 18H36a18 18 0 0 1-18-18z" fill="{W}"/><path d="M70 46h6a10 10 0 0 1 0 20h-6"/>
<path d="M32 14c-4 6 4 10 0 16M46 10c-4 6 4 10 0 16M60 14c-4 6 4 10 0 16" stroke="{C}"/></svg>''',
"bubble": f'''<svg width="420" height="330" viewBox="0 0 210 165" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<path d="M30 20h140a24 24 0 0 1 24 24v50a24 24 0 0 1-24 24H90l-34 30v-30H30A24 24 0 0 1 6 94V44a24 24 0 0 1 24-24z" fill="{W}"/>
<circle cx="64" cy="70" r="9" fill="{C}" stroke="none"/><circle cx="100" cy="70" r="9" fill="{C}" stroke="none"/><circle cx="136" cy="70" r="9" fill="{C}" stroke="none"/></svg>''',
"cloud": f'''<svg width="400" height="360" viewBox="0 0 200 180" fill="none" stroke="{W}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<path d="M52 100a30 30 0 0 1 4-60 40 40 0 0 1 76-6 32 32 0 0 1 20 62z" fill="{PE}" stroke="{PE}"/>
<path d="M108 100l-16 30h22l-14 32" stroke="{C}" stroke-width="7"/>
<path d="M60 118l-8 16M76 128l-8 16M140 118l-8 16M156 108l-8 16" stroke="{L}"/></svg>''',
"lens": f'''<svg width="300" height="300" viewBox="0 0 150 150" fill="none" stroke="{P}" stroke-width="6" stroke-linecap="round">
<circle cx="62" cy="62" r="42" fill="{W}"/><path d="M93 93l38 38" stroke-width="14"/>
<text x="62" y="80" font-family="Lora" font-style="italic" font-weight="600" font-size="52" fill="{C}" stroke="none" text-anchor="middle">?</text></svg>''',
"cal": f'''<svg width="300" height="300" viewBox="0 0 150 150" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<rect x="14" y="24" width="122" height="112" rx="16" fill="{W}"/><path d="M14 54h122" /><rect x="14" y="24" width="122" height="30" rx="14" fill="{P}"/>
<path d="M44 14v20M106 14v20" stroke="{W}"/>
<g fill="{P}" stroke="none"><circle cx="40" cy="76" r="5"/><circle cx="64" cy="76" r="5"/><circle cx="88" cy="76" r="5"/><circle cx="112" cy="76" r="5"/><circle cx="40" cy="102" r="5"/><circle cx="64" cy="102" r="5"/><circle cx="112" cy="102" r="5"/></g>
<ellipse cx="88" cy="103" rx="16" ry="13" stroke="{C}" stroke-width="5"/></svg>''',
"paper": f'''<svg width="420" height="320" viewBox="0 0 210 160" fill="none" stroke="{P}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<path d="M18 14h160v128a10 10 0 0 1-10 10H22a10 10 0 0 1-10-10V40" fill="{W}"/><path d="M178 40h18v104a8 8 0 0 1-16 0" fill="{PE}"/>
<text x="30" y="52" font-family="Lora" font-weight="600" font-size="30" fill="{P}" stroke="none">2002</text>
<path d="M30 70h134M30 84h134" stroke-width="7" stroke="{C}"/><path d="M30 104h60M30 116h60M30 128h60M104 104h60M104 116h60M104 128h44" stroke="#B9AFC0"/></svg>''',
"scale": f'''<svg width="420" height="300" viewBox="0 0 210 150" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<path d="M105 18v112M70 138h70M30 40h150" /><circle cx="105" cy="16" r="8" fill="{C}"/>
<path d="M30 40l-22 46h44zM180 40l-22 46h44z"/><path d="M8 86a22 12 0 0 0 44 0z" fill="{L}"/><path d="M158 86a22 12 0 0 0 44 0z" fill="{PE}"/></svg>''',
"flame": f'''<svg width="300" height="360" viewBox="0 0 150 180" fill="none" stroke="{P}" stroke-width="5" stroke-linejoin="round">
<path d="M75 10c10 34 50 52 50 100a50 50 0 0 1-100 0c0-26 14-40 24-52 4 18 12 26 20 28-8-30 0-54 6-76z" fill="{PE}"/>
<path d="M75 96c6 14 22 20 22 40a22 22 0 0 1-44 0c0-12 8-20 14-26 2 8 6 10 8 12z" fill="{W}"/></svg>''',
}

ARROW = f'<svg width="120" height="120" viewBox="0 0 60 60" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 8c22 6 34 20 34 42"/><path d="M34 40l10 12 9-14"/></svg>'


def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"


def box(k, text, bg="#fff"):
    return f'<div class="box" style="background:{bg}"><div class="k">{k}</div><p>{text}</p></div>'


def ask(q, top, rot=-3):
    """Рукописный вопрос со стрелкой — под ним ставится стикер."""
    return f'<div class="abs" style="left:84px;right:84px;top:{top}px;display:flex;align-items:flex-end;gap:16px;transform:rotate({rot}deg)"><span class="hand">{q}</span>{ARROW}</div>'


def scene(pill, time, title, text, q, cls, art, art_pos):
    return page(f"""
<div class="abs" style="{art_pos}">{ART[art]}</div>
<div class="pad">
  {LOGO}
  <div style="margin-top:70px"><span class="pill">{pill}</span></div>
  <div style="font-family:'Unbounded',sans-serif;font-weight:800;font-size:150px;line-height:1;letter-spacing:-.04em">{time}</div>
  <h1 style="margin-top:300px">{title}</h1>
  <div class="sub">{text}</div>
</div>
{ask(q, 1330)}
""", cls)


A, B = {}, {}

# ───────── Серия A: «Один день»
A[1] = scene("утро", "07:00", "Спала 8 часов. <em>А встаёшь, будто не спала.</em>",
             "Кофе, потом ещё один. А к обеду сил уже нет.", "Знакомо?", "peach", "clock",
             "right:30px;top:250px") \
    .replace("</body>", f'<div class="abs" style="right:250px;top:520px;transform:rotate(-8deg)">{ART["cup"]}</div></body>')

A[2] = scene("день", "11:20", "Забыла слово <em>посреди фразы.</em>",
             "Простое, которое знаешь всю жизнь. Делаешь паузу, улыбаешься и надеешься, что никто не заметил.",
             "Насколько знакомо?", "lav", "bubble", "right:50px;top:420px")

A[3] = scene("вечер", "19:40", "Сорвалась <em>из-за ерунды.</em>",
             "А через полчаса плачешь над рекламой и не понимаешь, что с тобой происходит.",
             "Это про вас?", "plum", "cloud", "right:40px;top:380px")


def sticky(text, bg, rot, left, top, w=560):
    return f'<div class="abs" style="left:{left}px;top:{top}px;width:{w}px;background:{bg};padding:40px 40px 46px;transform:rotate({rot}deg);box-shadow:0 14px 0 rgba(43,27,52,.12);font-family:\'Caveat\',cursive;font-weight:600;font-size:64px;line-height:1.05">{text}</div>'


A[4] = page(f"""
<div class="pad">
  {LOGO}
  <h1 style="margin-top:80px">И каждый раз <em>находим объяснение</em></h1>
</div>
{sticky("«Просто устала, работа»", "#FFE680", -4, 90, 720)}
{sticky("«Стресс. Пройдёт после отпуска»", PE, 3, 420, 930)}
{sticky("«Наверное, выгорание»", L, -2, 110, 1180)}
{sticky("«Мне 40, а не 60 — для климакса рано»", S, 4, 380, 1400, 600)}
""", "cream")

A[5] = page(f"""
<div class="abs" style="right:70px;top:260px">{ART["lens"]}</div>
<div class="pad">
  {LOGO}
  <h1 style="margin-top:300px">А если это <em>не только усталость?</em></h1>
  <div class="sub">Перименопауза — переход к менопаузе — чаще начинается в <b>40–45 лет</b>, иногда раньше, и длится в среднем около <b>4 лет</b>. Первые изменения бывают не в цикле, а в сне, настроении, памяти.</div>
</div>
<div class="abs" style="left:84px;right:84px;top:1330px;background:var(--plum);color:var(--cream);border-radius:36px;padding:40px 44px">
  <div style="font-family:'Lora',serif;font-size:46px;font-weight:600;line-height:1.15">Но ставить себе диагноз самой <em style="color:var(--peach)">не стоит</em></div>
  <div style="margin-top:14px;font-size:32px;line-height:1.3;color:#E3D6E8">Похожую картину дают щитовидная железа, дефицит железа, тревога и депрессия. Разобраться помогает врач.</div>
</div>
""", "sage")

CHECK = '<span style="display:inline-block;width:52px;height:52px;border:4px solid var(--plum);border-radius:12px;margin-right:26px;vertical-align:middle;background:#fff"></span>'
items = "".join(f'<div style="font-family:\'Caveat\',cursive;font-weight:600;font-size:66px;padding:18px 0;border-bottom:3px dashed #D9CCE0">{CHECK}{t}</div>'
                for t in ["Сон", "Настроение и тревожность", "Цикл", "Память и концентрация", "Энергия"])
A[6] = page(f"""
<div class="pad">
  {LOGO}
  <h1 style="margin-top:80px">Что <em>изменилось у вас</em> за последний год?</h1>
</div>
<div class="abs" style="left:70px;right:70px;top:700px;background:#fff;border-radius:28px;border:3px solid var(--plum);padding:30px 50px 40px;transform:rotate(-1.5deg)">
  <div style="font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;color:var(--coral)">МОЙ СПИСОК</div>
  {items}
</div>
<div class="abs" style="left:84px;right:84px;top:1520px;font-size:34px;line-height:1.3;color:var(--sub)"><b style="color:var(--plum)">Совет:</b> запишите свой список. С ним проще говорить с врачом, чем с «как-то мне не так».</div>
""", "lav")

A[7] = page(f"""
<div class="abs" style="right:70px;top:1180px;transform:rotate(6deg)">{ART["cal"]}</div>
<div class="pad">
  {LOGO}
  <h1 style="margin-top:120px">Скоро разберём это <em>с врачом</em></h1>
  <div class="sub">Как понять, что происходит: перименопауза или другая причина. И с чем идти на приём, чтобы выйти с понятным планом, а не с «это возраст».</div>
</div>
{ask("Напомнить? Жмите 🔥", 1000, -4)}
""", "coral")

# ───────── Серия B: «Страх МГТ»
def quote_bubble(text, left, top, rot):
    return f'<div class="abs" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);background:var(--cream);color:var(--plum);max-width:880px;border-radius:40px 40px 40px 8px;padding:28px 38px;font-size:40px;font-weight:700">{text}</div>'


B[1] = page(f"""
<div class="pad">
  {LOGO}
  <div style="margin-top:70px;font-family:'Lora',serif;font-size:220px;line-height:.6;color:var(--peach)">“</div>
  <h1>Климакс надо просто <em>перетерпеть</em></h1>
  <div class="sub">Так говорили нашим мамам и бабушкам. А про гормональную терапию до сих пор слышно:</div>
</div>
{quote_bubble("Гормоны = рак", 90, 1010, -3)}
{quote_bubble("Потом не слезешь", 470, 1130, 2)}
{quote_bubble("От них толстеют", 140, 1260, -1)}
{ask("Слышали такое?", 1440)}
""", "plum")

B[2] = page(f"""
<div class="abs" style="right:60px;top:300px;transform:rotate(-4deg)">{ART["paper"]}</div>
<div class="pad">
  {LOGO}
  <h1 style="margin-top:420px">Откуда <em>этот страх?</em></h1>
  <div class="sub">В 2002 году крупное исследование <b>WHI</b> досрочно остановило одну из своих частей: у женщин на комбинированной терапии нашли больше случаев рака груди и сердечно-сосудистых событий.</div>
</div>
<div class="abs" style="left:84px;right:84px;top:1340px;border-left:8px solid var(--coral);padding:6px 0 6px 34px">
  <div style="font-family:'Lora',serif;font-size:48px;font-weight:600;line-height:1.15">Новость облетела мир за неделю.</div>
  <div style="margin-top:14px;font-size:34px;line-height:1.3;color:var(--sub)">А вот цифры из этого исследования прочитали гораздо меньше людей.</div>
</div>
""", "cream")


def qcard(letter, text, bg, rot):
    return f'<div style="display:flex;align-items:center;gap:30px;background:{bg};border:3px solid var(--plum);border-radius:30px;padding:28px 34px;transform:rotate({rot}deg)"><span style="font-family:\'Lora\',serif;font-style:italic;font-weight:600;font-size:70px;line-height:1;color:var(--coral)">{letter}</span><span style="font-size:42px;font-weight:700">{text}</span></div>'


B[3] = page(f"""
<div class="pad">
  {LOGO}
  <div style="margin-top:70px"><span class="pill">квиз</span></div>
  <h1>Угадаете? <em>На сколько</em> выросли случаи?</h1>
  <div class="sub">Инвазивный рак груди, комбинированная терапия, на 10 000 женщин за год наблюдения.</div>
</div>
<div class="col abs" style="left:84px;right:84px;top:990px;gap:26px">
  {qcard("А", "в 2 раза", "#fff", -1.5)}
  {qcard("Б", "в 10 раз", PE, 1)}
  {qcard("В", "примерно на 8 случаев", S, -1)}
</div>
<div class="abs hand" style="left:84px;top:1560px;font-size:56px;transform:rotate(-2deg)">ответ — в следующей сторис →</div>
""", "lav")


def dots(n, hi=0):
    d = "".join(f'<i style="width:30px;height:30px;border-radius:50%;background:{C if k >= n - hi else P};display:block"></i>' for k in range(n))
    return f'<div style="display:grid;grid-template-columns:repeat(14,30px);gap:12px">{d}</div>'


B[4] = page(f"""
<div class="pad">
  {LOGO}
  <h1 style="margin-top:80px">Ответ: <em>примерно на 8</em> на 10 000 в год</h1>
</div>
<div class="abs" style="left:84px;right:84px;top:640px;display:flex;flex-direction:column;gap:40px">
  <div style="display:flex;gap:40px;align-items:center"><div style="width:220px"><div style="font-family:'Lora',serif;font-weight:600;font-size:110px;line-height:1;color:#9C8FA6">33</div><div style="font-size:28px;line-height:1.25;color:var(--sub)">без терапии (плацебо)</div></div>{dots(33)}</div>
  <div style="display:flex;gap:40px;align-items:center"><div style="width:220px"><div style="font-family:'Lora',serif;font-weight:600;font-size:110px;line-height:1;color:var(--coral)">41</div><div style="font-size:28px;line-height:1.25;color:var(--sub)">на комбинированной терапии</div></div>{dots(41, 8)}</div>
</div>
<div class="col abs" style="left:84px;right:84px;top:1130px">
  {box("относительный риск", "«+24%» звучит страшно. Абсолютная разница — около 8 случаев на 10 000 женщин в год.")}
  {box("и ещё деталь", "В той же программе у женщин на терапии только эстрогеном значимого роста рака груди не нашли.", PE)}
</div>
<div class="abs" style="left:84px;right:84px;top:1680px;font-size:24px;color:var(--sub)">Данные WHI: JAMA, 2002; эстроген-монотерапия — JAMA, 2004.</div>
""", "cream")

B[5] = page(f"""
<div class="abs" style="right:60px;top:290px">{ART["scale"]}</div>
<div class="pad">
  {LOGO}
  <h1 style="margin-top:380px">Значит, МГТ <em>безопасна для всех?</em></h1>
  <div class="hand" style="margin-top:20px;font-size:96px;color:var(--coral);transform:rotate(-2deg)">Тоже нет.</div>
  <div class="sub" style="margin-top:16px">Ни «безопасно всем», ни «опасно всем». Риск зависит от вас:</div>
</div>
<div class="col abs" style="left:84px;right:84px;top:1290px">
  {box("от чего зависит", "Возраст и время с начала менопаузы, вид терапии, форма приёма, ваша история здоровья и семьи.")}
  {box("поэтому", "Решение — не в интернете и не у подруги, а вместе с врачом, который видит вашу картину.", L)}
</div>
""", "sage")

B[6] = page(f"""
<div class="pad">
  {LOGO}
  <h1 style="margin-top:80px">Какой вопрос про МГТ <em>вы бы задали врачу?</em></h1>
  <div class="sub">Самые частые — соберём и разберём.</div>
</div>
{quote_bubble("«Если у мамы был рак груди — мне нельзя?»", 84, 830, -2)}
{quote_bubble("«Если начать, потом нельзя отменить?»", 130, 1020, 1.5)}
{quote_bubble("«Мне нет 45 — это рано?»", 120, 1170, -1)}
{ask("Ваш вопрос", 1370, -3)}
""", "peach").replace("background:var(--cream);color:var(--plum)", "background:#fff;color:var(--plum)")

B[7] = page(f"""
<div class="abs" style="right:80px;top:1180px;transform:rotate(-6deg)">{ART["flame"]}</div>
<div class="pad">
  {LOGO}
  <h1 style="margin-top:120px">Без страха и <em>без универсальных назначений</em></h1>
  <div class="sub">Скоро разберём с врачом: кому МГТ может помочь, как оценивать риски и что делать, если гормоны не подходят или вы их не хотите.</div>
</div>
{ask("Узнать первой? Жмите 🔥", 1060, -4)}
""", "coral")

for i, html in A.items():
    (HERE / f"a-{i}.html").write_text(html)
for i, html in B.items():
    (HERE / f"b-{i}.html").write_text(html)
