"""Карточка нового блока вебинара 03 «Удовольствие для себя» — 1080x1350, две версии: ig (маскировка) и tg.
Боли — research/self-pleasure-pains.md. Стили — из ../build.py. Рендер: sh render.sh"""
import pathlib
HERE = pathlib.Path(__file__).parent
ns = {"__file__": str(HERE.parent / "build.py")}
exec((HERE.parent / "build.py").read_text().split("# 1 — обложка")[0], ns)
page, ICON = ns["page"], ns["ICON"]

def card(org):
    brand = ns["brand"](0).replace('<span style="opacity:.7">0/8</span>', '')
    qs = [f"«{org.capitalize()} получается только одной, а&nbsp;с&nbsp;партнёром&nbsp;— нет»",
          "«Только в&nbsp;одной позе. Можно это переучить?»",
          "«Стыдно себя трогать — так воспитали»",
          "«Я&nbsp;вообще не&nbsp;понимаю, что мне нравится»",
          "«Я&nbsp;замужем. Нормально ли доставлять себе удовольствие самой?»"]
    bub = "".join(f'<div class="bq" style="align-self:{"flex-start" if i % 2 == 0 else "flex-end"}">{q}</div>' for i, q in enumerate(qs))
    return page("""
body{background:linear-gradient(170deg,#FBE3F8 0%,#F4E9F3 45%,#EEF2FD 100%)}
.lbl{margin-top:48px;align-self:flex-start;background:var(--ink);color:var(--lime);font-size:28px;padding:13px 26px;font-weight:800;letter-spacing:.04em}
h2{margin-top:24px;font-weight:800;font-size:80px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--blue)}
.sub{margin-top:20px;font-size:34px;line-height:1.3;font-weight:500;color:#2A2C38;width:900px}
.bubbles{margin-top:34px;display:flex;flex-direction:column;gap:14px}
.bq{max-width:780px;background:#fff;border-radius:30px 30px 30px 8px;padding:20px 28px;font-size:31px;line-height:1.25;font-weight:600;box-shadow:0 10px 28px rgba(20,21,28,.08)}
.bq:nth-child(even){border-radius:30px 30px 8px 30px;background:var(--pale)}
.fact{margin-top:auto;display:flex;align-items:center;gap:24px;background:var(--blue);color:#fff;border-radius:28px;padding:24px 30px}
.fact .num{font-size:66px;color:var(--lime);flex:none}
.fact p{font-size:27px;line-height:1.3}
.fact small{display:block;font-size:19px;opacity:.75;margin-top:6px}
""", f"""
<div class="pad">
{brand}
<span class="pill lbl">✦ ОТДЕЛЬНЫЙ БЛОК ВСТРЕЧИ</span>
<h2>Удовольствие <em>для&nbsp;себя</em></h2>
<div class="sub">Как исследовать своё тело без стыда — с&nbsp;партнёром или без. Разберём вопросы, которые вы нам присылаете:</div>
<div class="bubbles">{bub}</div>
<div class="fact"><div class="num">18%</div><p>женщин хватает одного проникновения для {org}а. Остальным нужно больше — и&nbsp;это норма<small>Herbenick et&nbsp;al., 2017, национальная выборка США</small></p></div>
</div>
""")

(HERE / "card-ig.html").write_text(card("оргaзм"))
(HERE / "card-tg.html").write_text(card("оргазм"))
for f in ("card-ig.html", "card-tg.html"):
    p = HERE / f
    p.write_text(p.read_text().replace("url(fonts/", "url(../fonts/").replace('src="logo.png"', 'src="../logo.png"'))
print("ok")
