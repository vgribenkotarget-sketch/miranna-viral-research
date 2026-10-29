"""Короткий анонс вебинара 03 для Telegram-канала Ангелины (t.me/dr_pangy): 4 карточки 1080x1350.
Стили и иконки — из ../build.py. Без маскировки (Telegram). Рендер: sh render.sh"""
import pathlib, re
HERE = pathlib.Path(__file__).parent
SRC = (HERE.parent / "build.py").read_text()
ns = {"__file__": str(HERE.parent / "build.py")}
exec(SRC.split("# 1 — обложка")[0], ns)          # page, brand, ICON, FONTS, BASE, COVER_*
page, ICON = ns["page"], ns["ICON"]
T = 4

def brand(n, color="var(--blue)", sep="var(--ink)"):
    return ns["brand"](n, color, sep).replace(f"{n}/8", f"{n}/{T}")

# 1 — обложка (как card-1-final, без маскировки) --------------------------
c1 = (HERE.parent / "card-1-final.html").read_text()
c1 = c1.replace("сeкса", "секса").replace("сeксу", "сексу").replace("сeксолог", "сексолог").replace("1/8", f"1/{T}")
c1 = c1.replace('src="', 'src="../').replace("url(fonts/", "url(../fonts/")

# 2 — боль с приёма --------------------------------------------------------
C2 = page("""
body{background:var(--ink);color:#fff}
.q{margin-top:70px;font-family:'Caveat',cursive;font-weight:600;font-size:96px;line-height:1;color:var(--pink)}
.lead{margin-top:28px;font-size:36px;line-height:1.35;color:#C9CCDA;width:860px}
.list{margin-top:44px;display:flex;flex-direction:column;gap:18px}
.it{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.07);border-radius:24px;padding:22px 28px;font-size:38px;font-weight:600}
.it b{font:800 32px 'Unbounded',sans-serif;color:var(--lime);width:40px}
.it span{text-decoration:line-through;text-decoration-color:var(--pink);text-decoration-thickness:4px}
.stamp{margin-top:40px;align-self:flex-start;background:var(--lime);color:var(--ink);font-weight:800;font-size:46px;padding:18px 34px;border-radius:20px;transform:rotate(-2deg)}
.who{margin-top:auto;display:flex;align-items:center;gap:20px;font-size:28px;color:#C9CCDA}
.who img{width:84px;height:84px;border-radius:50%;object-fit:cover;object-position:50% 25%;border:3px solid var(--pink)}
.who b{color:#fff;display:block;font-size:30px}
""", f"""
<div class="pad">
{brand(2, "#fff", "var(--lime)")}
<div class="q">«Я его люблю.<br>Но секса не хочу»</div>
<div class="lead">Так часто начинают разговор на приёме. А следом звучит одно из трёх:</div>
<div class="list">
 <div class="it"><b>1</b><span>«Наверное, я просто холодная»</span></div>
 <div class="it"><b>2</b><span>«Видимо, разлюбила»</span></div>
 <div class="it"><b>3</b><span>«Надо себя заставлять, а то он уйдёт»</span></div>
</div>
<div class="stamp">Ни одно из этого не диагноз</div>
<div class="who"><img src="../photo-pouf.webp"><div><b>Ангелина Прыткова</b>врач-сексолог</div></div>
</div>
""")

# 3 — программа + бонус ----------------------------------------------------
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
{brand(3)}
<h2>Что разберём<br><em>на встрече</em></h2>
<div class="list">{rows}</div>
<div class="bonus">
 <div class="b" style="background:var(--lime)"><b>🎁 Чек-лист</b>«Моя карта удовольствия» остаётся у вас</div>
 <div class="b" style="background:var(--blue);color:#fff"><b>Ваши вопросы</b>в конце встречи, можно анонимно</div>
</div>
</div>
""")

# 4 — как попасть (card-8-tg) ---------------------------------------------
c4 = (HERE.parent / "card-8-tg.html").read_text().replace("8/8", f"4/{T}")
c4 = c4.replace('src="', 'src="../').replace("url(fonts/", "url(../fonts/")

for i, h in enumerate([c1, C2.replace("url(fonts/", "url(../fonts/").replace('src="logo.png"', 'src="../logo.png"'),
                       C3.replace("url(fonts/", "url(../fonts/").replace('src="logo.png"', 'src="../logo.png"'), c4], 1):
    (HERE / f"card-{i}.html").write_text(h)
print("ok")
