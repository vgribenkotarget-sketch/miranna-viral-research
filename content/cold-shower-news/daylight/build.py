"""Сторис-новость (отвлечённая тема): «42 минуты дневного света». Новый стиль — «приложение погоды»:
градиент неба от ночи (сторис 1) к солнечному дню (сторис 5), стеклянные карточки-виджеты, крупные цифры Unbounded.
Источник: Zheng N., …, Feng H. General Psychiatry, 2026; 39(3), DOI 10.1002/gps3.70039; пресс-релиз Wiley на ScienceDaily 29.10.2026.
87 577 взрослых носили на запястье датчики (акселерометр + свет); медиана наблюдения 8,1 года; 741 случай деменции.
Средний дневной свет > 1000 люкс («как пасмурный день на улице») — риск деменции на 16% ниже; ≥5000 люкс дольше — ещё ниже.
Меньше 0,7 ч (42 мин) яркого дневного света в день — более сильный предиктор деменции, чем 6 известных факторов риска.
Связи с ночным светом не нашли. Наблюдательное исследование: связь, не доказательство."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
SKY = {
    1: "linear-gradient(180deg,#0B1030 0%,#1A2150 55%,#2E2F6B 100%)",
    2: "linear-gradient(180deg,#141B4A 0%,#3B3F86 55%,#7A5C9E 100%)",
    3: "linear-gradient(180deg,#2C3C8C 0%,#7468B0 50%,#E89A8A 100%)",
    4: "linear-gradient(180deg,#4F86D9 0%,#8DB7EE 55%,#FFD9A0 100%)",
    5: "linear-gradient(180deg,#3E93F0 0%,#86C3FA 55%,#FFE8B0 100%)",
}
CSS = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:#fff;position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:72px;right:72px;top:230px}
.loc{font-size:40px;font-weight:600;display:flex;align-items:center;gap:16px}
.loc small{font-size:30px;font-weight:500;opacity:.75}
.num{font-family:'Unbounded';font-weight:700;letter-spacing:-.04em;line-height:.9}
.glass{background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.22);border-radius:48px;padding:40px 44px;backdrop-filter:blur(20px)}
.lab{font-size:26px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;opacity:.7}
.t{font-size:44px;line-height:1.3;font-weight:600}
.s{font-size:36px;line-height:1.38;font-weight:500}
.dark{color:#13203F}
.dark .glass{background:rgba(255,255,255,.45);border-color:rgba(255,255,255,.7)}
.star{position:absolute;width:6px;height:6px;border-radius:50%;background:#fff}
.sun{position:absolute;border-radius:50%;background:radial-gradient(circle,#FFF6C9 0%,#FFD45C 45%,rgba(255,180,60,0) 72%)}
.moon{position:absolute;border-radius:50%;box-shadow:-34px 18px 0 0 #F3EBD0}
.bar{height:22px;border-radius:11px;background:rgba(255,255,255,.18);overflow:hidden;margin-top:18px}
.bar i{display:block;height:100%;border-radius:11px}
.row{display:flex;justify-content:space-between;align-items:baseline}
.logo{position:absolute;right:72px;top:120px;width:64px;height:64px;border-radius:16px}
.src{position:absolute;left:72px;right:72px;bottom:70px;font-size:22px;opacity:.6}
"""
STARS = "".join(f'<div class="star" style="left:{x}px;top:{y}px;opacity:{o}"></div>' for x, y, o in
                [(120, 160, .7), (300, 90, .5), (520, 140, .8), (760, 70, .4), (930, 210, .6), (860, 520, .5),
                 (180, 640, .4), (980, 900, .5), (90, 1150, .3), (640, 1700, .3), (400, 1820, .4)])
SRC = '<div class="src" style="color:#13203F;opacity:.55">Источник: General Psychiatry, 2026 · пересказ Miranna</div>'
LOGO = '<img class="logo" src="logo.png">'


def page(n, body, dark=False):
    cls = ' class="dark"' if dark else ""
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body{cls} style=\"background:{SKY[n]}\">{body}{LOGO}</body></html>")


CSS += """.hand{font-family:'Caveat',cursive;font-weight:600;line-height:1}
.stk{position:absolute;background:#fff;color:#13203F;border-radius:40px;padding:22px 34px;box-shadow:0 20px 40px rgba(0,0,0,.25);font-size:46px;font-weight:700;display:flex;align-items:center;gap:16px}
.emo{font-family:'Noto Color Emoji'}
.cb{width:78px;height:78px;border-radius:20px;border:5px solid currentColor;flex:none;display:flex;align-items:center;justify-content:center;font-size:56px;font-weight:800}
.item{display:flex;gap:30px;align-items:center}
"""
SRC = '<div class="src">Источник: General Psychiatry, 2026. Это связь, а не гарантия</div>'
S = {}
S[1] = page(1, f"""{STARS}<div class="moon" style="left:860px;top:330px;width:110px;height:110px"></div>
<div class="wrap" style="top:360px">
 <div class="loc">Забота о подписчицах <span class="emo">🫶</span></div>
 <div class="num" style="font-size:98px;line-height:1.08;margin-top:50px;letter-spacing:-.03em">Проверьте, насколько вы сегодня снизили риск деменции</div>
 <div class="glass" style="margin-top:80px">
  <div class="lab">Чек-лист на сегодня</div>
  <div class="item t" style="margin-top:24px"><div class="cb"></div>пункт 1 из 1</div>
 </div>
 <div class="t" style="margin-top:56px;opacity:.85">начинаем →</div>
</div>
<div class="stk" style="left:470px;top:1400px;transform:rotate(-7deg)"><span class="emo" style="font-size:64px">😅</span><span class="hand" style="font-size:64px">шутка. почти</span></div>""")
S[2] = page(2, f"""<div class="wrap" style="top:330px">
 <div class="loc">Пункт 1 <span class="emo">☀️</span></div>
 <div class="num" style="font-size:104px;line-height:1.08;margin-top:50px;letter-spacing:-.03em">Сколько вы сегодня видели дневной свет?</div>
 <div class="s" style="margin-top:44px;opacity:.85">Не у окна, а на улице. Дорога до метро тоже считается.</div>
</div>""")
S[3] = page(4, f"""<div class="sun" style="left:560px;top:1340px;width:620px;height:620px"></div>
<div class="wrap" style="top:300px">
 <div class="loc">Ответ</div>
 <div class="glass" style="margin-top:40px">
  <div class="item"><div class="cb" style="background:#fff;color:#2E6BD8;border-color:#fff">✓</div><div class="num" style="font-size:150px">42<span style="font-size:70px;letter-spacing:0;margin-left:10px">мин</span></div></div>
  <div class="t" style="margin-top:24px">дневного света в день. Меньше — и риск деменции выше</div>
 </div>
 <div class="glass" style="margin-top:28px">
  <div class="num" style="font-size:150px;color:#FFE27A">−16%</div>
  <div class="t" style="margin-top:16px">риск у тех, кто днём больше бывает на свету</div>
 </div>
 <div class="t" style="margin-top:50px">Не набрали? Завтра обед на улице <span class="emo">😉</span></div>
</div>{SRC}""")
S[4] = page(5, f"""<div class="sun" style="left:-120px;top:1340px;width:620px;height:620px"></div>
<div class="wrap" style="top:300px">
 <div class="loc">Кстати</div>
 <div class="num" style="font-size:92px;line-height:1.1;margin-top:44px;letter-spacing:-.03em">Тело реагирует на свет, сон, стресс…</div>
 <div class="num" style="font-size:92px;line-height:1.1;margin-top:30px;letter-spacing:-.03em"><span style="background:#FFE27A;padding:0 14px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone">и на желание тоже</span></div>
 <div class="glass" style="margin-top:300px">
  <div class="t">Про желание поговорим отдельно. Приходите 12 ноября: онлайн-встреча с врачом-сeксологом Ангелиной Прытковой</div>
 </div>
 <div class="s" style="margin-top:40px;font-weight:600">ссылка ↓</div>
</div>
<div class="stk" style="left:470px;top:950px;transform:rotate(6deg)"><span class="emo" style="font-size:72px">👀</span><span class="hand" style="font-size:66px">неожиданно, да?</span></div>""", dark=True)
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
