"""Посев в Telegram Yessa: 2 картинки. 1 — обложка (tg-cover.html, из v5-1 без точек, «Рассказываем ниже ↓»). 2 — карточка встречи.
В Telegram не маскируем. Использует стили и page() из build_v5.py."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
src = (HERE / "build_v5.py").read_text().split("\nS = {}")[0]
g = {"__file__": str(HERE / "build_v5.py")}
exec(src, g)
g_top = g["top"]
g["foot"] = lambda n: ""
g["top"] = lambda: g_top().replace("🎧 ДАННЫЕ", "🗓 12 НОЯБРЯ")
page, PINK, LIME, INK = g["page"], g["PINK"], g["LIME"], g["INK"]
chip = 'class="chip" style="font-size:31px"'
html = page(4, f"""<div class="abs" style="left:72px;right:72px;top:190px">
 <div class="s" style="opacity:.85">Онлайн-встреча Биохакинг-клуба Miranna</div>
 <div class="h" style="font-size:92px;margin-top:20px">Я тебя люблю, <span class="it acc">но секса не хочу</span></div>
 <div class="t" style="margin-top:28px;font-size:42px;line-height:1.28">Почему уходит желание в долгих отношениях и как его вернуть</div>
 <div style="margin-top:56px;display:flex;gap:32px;align-items:center">
  <img src="angelina-big.jpg" style="width:220px;height:220px;border-radius:50%;object-fit:cover;border:8px solid {PINK}">
  <div><div class="h" style="font-size:58px">Ангелина Прыткова</div>
  <div class="s" style="margin-top:12px;font-size:31px;opacity:.95">врач-сексолог и специалист по тазовому дну клиники «Наше время», 6 лет практики</div></div>
 </div>
 <div style="margin-top:56px"><span {chip}>12 ноября · 18:30 МСК · Zoom</span><span {chip}>вопросы — анонимно</span><span {chip}>запись останется у вас</span><span {chip}>🎁 чек-лист «Моя карта удовольствия»</span></div>
 <div style="margin-top:56px;display:inline-block;background:{LIME};color:{INK};border-radius:999px;padding:20px 34px;font-size:38px;font-weight:800">Регистрация — по ссылке в посте</div>
</div>""", "b")
p = HERE / "tg-event.html"; p.write_text(html)
(HERE / "jobs-tg.json").write_text(json.dumps([[str(HERE / "tg-cover.html"), str(HERE / "yessa-tg-oblozhka.png")],
                                               [str(p), str(HERE / "yessa-tg-vstrecha.png")]]))
