"""Короткий анонс вебинара 03 для Telegram-канала Ангелины (t.me/dr_pangy): 5 карточек 1080x1350.
Стили и иконки — из ../build.py. Без маскировки (Telegram). Рендер: sh render.sh"""
import pathlib, re
HERE = pathlib.Path(__file__).parent
SRC = (HERE.parent / "build.py").read_text()
ns = {"__file__": str(HERE.parent / "build.py")}
exec(SRC.split("# 1 — обложка")[0], ns)          # page, brand, ICON, FONTS, BASE, COVER_*
page, ICON = ns["page"], ns["ICON"]
T = 5

def brand(n, color="var(--blue)", sep="var(--ink)"):
    return ns["brand"](n, color, sep).replace(f"{n}/8", f"{n}/{T}")

# 1 — обложка (как card-1-final, без маскировки) --------------------------
c1 = (HERE.parent / "card-1-final.html").read_text()
c1 = c1.replace("сeкса", "секса").replace("сeксу", "сексу").replace("сeксолог", "сексолог").replace("1/8", f"1/{T}")
c1 = c1.replace('src="', 'src="../').replace("url(fonts/", "url(../fonts/")

# 2 — программа ----------------------------------------------------
ITEMS = [
 ("Почему пропадает желание", "и где ваш тормоз: в теле, в голове или в сценарии пары"),
 ("Возбуждение и удовольствие", "как устроены и почему одного проникновения часто мало"),
 ("Оргазм", "что на него влияет"),
 ("Стресс, недосып, таблетки", "КОК и антидепрессанты тоже — и когда идти к врачу"),
 ("Что сказать партнёру", "попросить о своём и отказать без оправданий"),
 ("Без «обязаловки»", "как убрать давление из близости"),
]
rows = "".join(f'<div class="it"><div class="n">{i:02d}</div><p><b>{a}</b> {b}</p></div>' for i, (a, b) in enumerate(ITEMS, 1))
C3 = page("""
body{background:linear-gradient(170deg,#EEF2FD 0%,#F7F6F3 60%)}
h2{margin-top:44px;font-weight:800;font-size:78px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--blue)}
.list{margin-top:26px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:70px 1fr;gap:16px;padding:17px 0;border-top:2px solid var(--line)}
.it .n{font:700 30px 'Unbounded',sans-serif;color:var(--blue);padding-top:3px}
.it p{font-size:31px;line-height:1.25;color:#2A2C38}
.it p b{color:var(--ink);font-weight:800}
.bonus{margin-top:auto;display:flex;gap:16px}
.b{flex:1;border-radius:26px;padding:22px 26px;font-size:27px;line-height:1.3;font-weight:600}
.b b{display:block;font-size:30px;font-weight:800;margin-bottom:4px}
""", f"""
<div class="pad">
{brand(2)}
<h2>Что разберём<br><em>на встрече</em></h2>
<div class="list">{rows}</div>
<div class="bonus">
 <div class="b" style="background:var(--blue);color:#fff"><b>Ваши вопросы</b>в конце встречи — можно анонимно в чат</div>
</div>
</div>
""")

# 3 — с чем уйдёте, 4 — бонус: карточки 5 и 6 основной карусели -----------
def reuse(name, n, repl=()):
    h = (HERE.parent / name).read_text()
    h = re.sub(r"\d/8", f"{n}/{T}", h, count=1)
    for a, b in repl:
        assert a in h, a
        h = h.replace(a, b)
    return h.replace('src="', 'src="../').replace("url(fonts/", "url(../fonts/").replace("url(photo", "url(../photo")
c3 = reuse("card-5.html", 3, [("Как устроены возбуждение и удовольствие", "Как устроены возбуждение, удовольствие и оргазм")])
c4 = reuse("card-6.html", 4, [('<h2>Чек-лист <em>«Моя карта удовольствия»</em></h2>',
     '<h2>Чек-лист <em>«Моя карта удовольствия»</em></h2><div style="margin-top:22px;font-size:36px;line-height:1.32;font-weight:500;width:860px">Что включает именно вас, что тормозит и чего не хватает близости</div>')])

# 5 — как попасть (card-8-tg) ---------------------------------------------
c5 = reuse("card-8-tg.html", 5)

for i, h in enumerate([c1, C3.replace("url(fonts/", "url(../fonts/").replace('src="logo.png"', 'src="../logo.png"'), c3, c4, c5], 1):
    (HERE / f"card-{i}.html").write_text(h)
print("ok")
