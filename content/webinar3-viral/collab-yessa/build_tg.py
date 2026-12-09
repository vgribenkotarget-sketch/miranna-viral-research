"""Посев в Telegram-канал Yessa: альбом из 5 карточек одной историей (данные Yessa → вывод → встреча → что будет).
Стиль и обложка — из коллаб-карусели (build_v5.py). Отличия от Instagram: 5 карточек вместо 10, без маскировки,
CTA «по ссылке в посте» вместо «в шапке @miranna.io», точки альбома на 5."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
SRC = (HERE / "build_v5.py").read_text()
head, rest = SRC.split("\nS = {}", 1)
body = rest.split("\njobs = []")[0]
g = {"__file__": str(HERE / "build_v5.py")}
exec(head, g)
N = 5
DATA = "Данные: открытый каталог Yessa — сервиса чувственных аудиоисторий для женщин · ноябрь 2026"
def foot(n):
    d = "".join(f'<i class="{"on" if k == n - 1 else ""}"></i>' for k in range(N))
    return f'<div class="foot"><span>{DATA if n <= 3 else ""}</span><div class="dots">{d}</div></div>'
g["foot"] = foot
exec("S = {}" + body, g)
page, S5 = g["page"], g["S"]
PINK, LIME, INK, BLUE = g["PINK"], g["LIME"], g["INK"], g["BLUE"]

T = {}
T[1] = S5[1]
T[2] = S5[2].replace("Почему именно это? →", "И это не всё →")


def tile(num, txt):
    return (f'<div style="background:rgba(255,255,255,.1);border-radius:32px;padding:30px 30px 34px">'
            f'<div class="num" style="font-size:120px">{num}</div>'
            f'<div class="s" style="margin-top:14px;font-size:32px;line-height:1.3">{txt}</div></div>')


T[3] = page(3, f"""<div class="abs" style="left:72px;right:72px;top:190px">
 <div class="h" style="font-size:66px">Что ещё <span class="it acc">чаще всего</span> слушают</div>
 <div style="margin-top:44px;display:grid;grid-template-columns:1fr 1fr;gap:22px">
  {tile("62%", "истории, где он говорит ей «умница» и «ты прекрасна»")}
  {tile("32%", "с заботой после: он остаётся рядом, а не отворачивается к стене")}
  {tile("19%", "истории вообще без проникновения")}
  {tile("18%", "про любящего мужа: о своём партнёре тоже фантазируют")}
 </div>
 <div class="t" style="margin-top:46px;font-size:44px;line-height:1.25">Желанию нужны <span class="it acc">восхищение, забота и время.</span> Ровно то, что первым пропадает в долгих отношениях</div>
</div>""", "navy")

T[4] = page(4, f"""<div class="abs" style="left:72px;right:72px;top:190px">
 <div class="s" style="opacity:.85">Как вернуть это в реальную жизнь — разберём на онлайн-встрече</div>
 <div class="h" style="font-size:92px;margin-top:22px">Я тебя люблю, <span class="it acc">но секса не хочу</span></div>
 <div style="margin-top:60px;display:flex;gap:32px;align-items:center">
  <img src="angelina-big.jpg" style="width:230px;height:230px;border-radius:50%;object-fit:cover;border:8px solid {PINK}">
  <div><div class="s" style="font-size:30px;opacity:.85">Ведёт</div><div class="h" style="font-size:58px;margin-top:6px">Ангелина Прыткова</div>
  <div class="s" style="margin-top:12px;font-size:31px;opacity:.95">врач-сексолог и специалист по тазовому дну клиники «Наше время», 6 лет практики</div></div>
 </div>
 <div class="t" style="margin-top:50px;font-size:40px;line-height:1.28">Врач, а не коуч: разбирает, где дело в теле, а где в нагрузке и сценарии пары. Без чувства вины</div>
 <div style="margin-top:50px"><span class="chip" style="font-size:32px">12 ноября · 18:30 МСК · Zoom</span><span class="chip" style="font-size:32px">Биохакинг-клуб Miranna</span></div>
 <div class="t" style="margin-top:34px;font-size:40px;color:{LIME}">Что разберём →</div>
</div>""", "b")

item = lambda b, t: f'<div style="background:#fff;border-radius:24px;padding:16px 26px"><b>{b}</b><span style="opacity:.7"> — {t}</span></div>'
T[5] = page(5, f"""<div class="abs" style="left:72px;right:72px;top:180px">
 <div class="h" style="font-size:70px">Что <span class="it acc">разберём</span> 12&nbsp;ноября</div>
 <div style="margin-top:34px;display:flex;flex-direction:column;gap:12px;font-size:33px;line-height:1.25">
  {item("Либидо или усталость", "как отличить и почему у них разные решения")}
  {item("Возбуждение и удовольствие", "почему одного проникновения часто мало")}
  {item("Стресс, недосып, лекарства, гормоны", "когда идти к врачу, а не «стараться»")}
  {item("Готовые фразы", "попросить о другом и отказать без оправданий")}
  {item("Удовольствие для себя", "как без стыда понять, что нравится именно вам")}
 </div>
 <div style="margin-top:34px;font-size:32px"><span class="chip">🎁 чек-лист «Моя карта удовольствия»</span><span class="chip">вопросы — анонимно</span><span class="chip">запись останется у вас</span></div>
 <div style="margin-top:30px;display:inline-block;background:{BLUE};color:#fff;border-radius:999px;padding:20px 34px;font-size:38px;font-weight:800">Регистрация — по ссылке в посте ↓</div>
</div>""", "sky")

T[5] = T[5].replace('<div class="next">дальше →</div>', "")
jobs = []
for n, h in T.items():
    p = HERE / f"tg-{n}.html"; p.write_text(h); jobs.append([str(p), str(HERE / f"yessa-tg-{n:02d}.png")])
(HERE / "jobs-tg.json").write_text(json.dumps(jobs))
