"""Сторис для RU-аккаунта о таблице «Маркеры женского здоровья» (1080x1920).
История: «38 маркеров — но все вам не нужны». Факты — из markers-ru.pdf. Пустые места внизу — под стикеры."""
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


S = {}

S[1] = page(f"""
<div class="tile" style="right:-40px;top:1500px;width:200px;height:200px;background:var(--blue);transform:rotate(14deg)"></div>
<div class="tile" style="right:190px;top:1450px;width:70px;height:70px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad">
  {LOGO}
  <h1>Сколько показателей <em>нужно отслеживать,</em> чтобы следить за здоровьем?</h1>
  <div class="sub">Честно: в интернете вам насчитают и 10, и 50.</div>
</div>
""", "dark")

S[2] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Мы собрали <em>38 маркеров женского здоровья</em> в одну таблицу</h1>
  <div class="sub">Давление, пульс, ApoB, HbA1c, ферритин, щитовидная железа, витамин D, сила хвата, VO₂max и другие. Для каждого — как часто проверять и на что смотреть.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1120px;background:var(--lime);border-radius:36px;padding:40px 44px">
  <div style="font-size:48px;font-weight:800;line-height:1.12">И сразу главное: все 38 вам не нужны.</div>
  <div style="margin-top:14px;font-size:32px;line-height:1.3">Это карта, а не чек-лист. Бежать сдавать всё подряд не нужно.</div>
</div>
""")

S[3] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Угадаете? <em>Какой из них</em> можно проверить дома?</h1>
  <div class="sub">Без анализов и без записи к врачу.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:980px;display:flex;flex-direction:column;gap:20px">
  <div style="border:3px solid #2C2F42;border-radius:30px;padding:30px 36px;font-size:40px;font-weight:700">А · Ферритин</div>
  <div style="border:3px solid #2C2F42;border-radius:30px;padding:30px 36px;font-size:40px;font-weight:700">Б · ApoB</div>
  <div style="border:3px solid #2C2F42;border-radius:30px;padding:30px 36px;font-size:40px;font-weight:700">В · Отношение талии к росту</div>
  <div style="margin-top:6px;font-size:28px;color:#8A8EA0">Ответ — в следующей сторис</div>
</div>
""", "dark")

S[4] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Ответ: <em>отношение талии к росту.</em> И не только</h1>
  <div class="sub">По таблице это один из лучших простых показателей висцерального жира. Нужна только сантиметровая лента.</div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:930px">
  <div class="chip" style="align-self:flex-start">НАЧАТЬ МОЖНО ДОМА</div>
  {it("tape", "Талия к росту", "сантиметровая лента · раз в месяц")}
  {it("pulse", "Пульс в покое", "утром · раз в неделю")}
  {it("cuff", "Давление", "домашний тонометр · раз в неделю")}
  {it("hand", "Сила хвата", "кистевой динамометр · раз в квартал")}
</div>
""")

S[5] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Три показателя, <em>которые стоит знать</em></h1>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:680px">
  <div class="note"><div class="k">VO₂max · 2 раза в год</div><p>Выносливость. Смотрите на возрастной перцентиль, а не на «одно число».</p></div>
  <div class="note"><div class="k">DXA · раз в 1–2 года</div><p>Плотность костей и соотношение жира и мышц.</p></div>
  <div class="note"><div class="k">Сила хвата · раз в квартал</div><p>Лучше всего работает как ваш личный показатель динамики.</p></div>
  <div class="note" style="background:var(--ink);color:#fff"><div class="k" style="color:var(--lime)">анализы крови</div><p>Их лучше выбирать и разбирать вместе с хорошим врачом. Без спешки.</p></div>
</div>
""")

S[6] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Пришёл анализ <em>с флажком?</em> Не паникуйте</h1>
  <div class="sub">В таблице есть колонка «Примечания» — как раз для этого момента:</div>
</div>
<div class="col" style="position:absolute;left:84px;right:84px;top:880px">
  <div class="note"><div class="k">Глюкоза натощак</div><p>Единичное значение зависит от стресса и сна.</p></div>
  <div class="note"><div class="k">вчСРБ</div><p>Не сдавайте во время или после инфекции и после тяжёлой тренировочной недели.</p></div>
  <div class="note"><div class="k">ВСР</div><p>Сравнивайте только со своим базовым уровнем.</p></div>
</div>
""")

S[7] = page(f"""
<div class="tile" style="right:-30px;top:280px;width:170px;height:170px;background:var(--lime);transform:rotate(14deg)"></div>
<div class="tile" style="right:150px;top:250px;width:66px;height:66px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad">
  {LOGO}
  <h1>Полная таблица — <em>бесплатно</em> в «Холодном душе»</h1>
  <div class="sub">38 маркеров женского здоровья: как часто проверять, на что смотреть и что сначала обсудить с врачом.</div>
  <div class="sub" style="margin-top:34px;font-weight:700;color:#fff">Смотрите на динамику, а не на одну цифру. И сравнивайте себя только с собой.</div>
</div>
""", "blue")

for i, html in S.items():
    (HERE / f"story-{i}.html").write_text(html)
