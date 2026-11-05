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
SRC = '<div class="src">Источник: General Psychiatry, 2026 · пересказ Miranna</div>'
LOGO = '<img class="logo" src="logo.png">'


def page(n, body, dark=False):
    cls = ' class="dark"' if dark else ""
    return (f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head>"
            f"<body{cls} style=\"background:{SKY[n]}\">{body}{LOGO}</body></html>")


S = {}
S[1] = page(1, f"""{STARS}<div class="moon" style="left:860px;top:330px;width:110px;height:110px"></div>
<div class="wrap" style="top:300px">
 <div class="loc">Ваш мозг <small>· прогноз на зиму</small></div>
 <div class="num" style="font-size:360px;margin-top:60px">42<span style="font-size:100px;letter-spacing:0;margin-left:14px">мин</span></div>
 <div class="t" style="font-size:60px;line-height:1.15;font-weight:700;margin-top:30px">яркого дневного света в день. Если меньше — риск деменции выше</div>
 <div class="glass" style="margin-top:60px">
  <div class="lab">Новое исследование · 87 577 человек</div>
  <div class="t" style="margin-top:18px">Если света меньше, это предсказывало деменцию <b style="color:#FFD45C">сильнее, чем 6 известных факторов риска</b></div>
 </div>
 <div class="t" style="margin-top:56px;opacity:.85">что именно нашли →</div>
</div>{SRC}""")
S[2] = page(2, f"""<div class="wrap">
 <div class="loc">Что измеряли <small>· 8 лет наблюдений</small></div>
 <div style="display:flex;gap:28px;margin-top:44px">
  <div class="glass" style="flex:1"><div class="lab">Человек</div><div class="num" style="font-size:84px;margin-top:16px">87 577</div><div class="s" style="font-size:30px;margin-top:12px">носили на руке датчик света</div></div>
  <div class="glass" style="flex:1"><div class="lab">Деменция</div><div class="num" style="font-size:84px;margin-top:16px">741</div><div class="s" style="font-size:30px;margin-top:12px">случай за время наблюдения</div></div>
 </div>
 <div class="glass" style="margin-top:28px">
  <div class="lab">Больше света днём</div>
  <div class="row" style="margin-top:14px"><div class="num" style="font-size:190px;color:#FFD45C">−16%</div></div>
  <div class="t" style="margin-top:10px">риск деменции у тех, у кого днём в среднем было светлее 1000 люкс</div>
  <div class="bar"><i style="width:84%;background:linear-gradient(90deg,#FFD45C,#FFB347)"></i></div>
  <div class="s" style="margin-top:22px;opacity:.85">1000 люкс — это примерно пасмурный день на улице. Кто дольше бывал на ещё более ярком свету, у тех риск был ещё ниже.</div>
 </div>
 <div class="t" style="margin-top:50px;opacity:.85">важные детали →</div>
</div>{SRC}""")
S[3] = page(3, f"""<div class="sun" style="left:340px;top:1500px;width:420px;height:420px;opacity:.75"></div>
<div class="wrap">
 <div class="loc">Важные детали</div>
 <div class="glass" style="margin-top:44px">
  <div class="lab">Ночной свет</div>
  <div class="t" style="margin-top:14px">Связи с деменцией не нашли. Дело именно в свете днём.</div>
 </div>
 <div class="glass" style="margin-top:28px">
  <div class="lab">Пасмурно ≠ темно</div>
  <div class="t" style="margin-top:14px">Даже серый ноябрьский день на улице обычно ярче, чем свет в квартире или офисе.</div>
 </div>
 <div class="glass" style="margin-top:28px;background:rgba(19,32,63,.35)">
  <div class="lab">Честно</div>
  <div class="t" style="margin-top:14px">Это связь, а не доказательство: свет не лечит и ничего не гарантирует. Сами авторы называют его «новым индикатором риска».</div>
 </div>
</div>{SRC}""")
S[4] = page(4, f"""<div class="sun" style="left:520px;top:1300px;width:640px;height:640px"></div>
<div class="wrap" style="top:300px">
 <div class="loc">Проверка на сегодня</div>
 <div class="num" style="font-size:96px;line-height:1.05;margin-top:40px;letter-spacing:-.03em">Сколько вы сегодня были на дневном свету?</div>
 <div class="s" style="margin-top:40px">Не у окна, а на улице: дорога до работы тоже считается.</div>
</div>""", dark=True)
S[5] = page(5, f"""<div class="sun" style="left:-120px;top:1320px;width:640px;height:640px"></div>
<div class="wrap">
 <div class="loc">Дальше — про желание</div>
 <div class="num" style="font-size:84px;line-height:1.08;margin-top:40px;letter-spacing:-.03em">Тело реагирует на свет, сон и стресс — и желание тоже</div>
 <div class="glass" style="margin-top:50px">
  <div class="lab">12 ноября · 18:30 МСК · онлайн</div>
  <div class="t" style="margin-top:16px">Врач-сeксолог <b>Ангелина Прыткова</b> расскажет, почему пропадает желание, даже когда любишь, и что с этим делать.</div>
 </div>
 <div class="s" style="margin-top:44px;font-weight:600">Регистрация — по ссылке ↓</div>
</div>""", dark=True)

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
