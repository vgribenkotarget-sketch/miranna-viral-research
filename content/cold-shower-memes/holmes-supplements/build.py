"""Мемы «Зачем мне тебя обманывать?» (Холмс / Филдер) про добавки со слабой доказательностью.
Источник уровней доказательности: Supplement Evidence Map for Women — Miranna Protocol (tier 4–5).
python3 build.py -> html/*.html -> node ../../webinar3-announce/sets/shot.mjs jobs.json"""
import json, pathlib, html

HERE = pathlib.Path(__file__).parent
W, H = 1080, 1204  # верх 604 + шов 10 + низ 590

# (файл, подпись над Холмс, вопрос «Я»)
MEMES = [
    ("01-magnij", "Магний", "А ты точно поможешь мне успокоиться?"),
    ("02-multivitaminy", "Мультивитамины", "Ты правда защитишь меня от всех болезней?"),
    ("03-zhiroszhigatel", "Жиросжигатель", "Ты точно сожжёшь мой жир?"),
    ("04-detoks-estrogena", "«Детокс эстрогена»", "Ты правда выведешь лишний эстроген?"),
    ("05-balans-gormonov", "«Баланс гормонов»", "Ты точно наладишь мои гормоны?"),
    ("06-kollagen-kozha", "Коллаген", "Ты правда разгладишь мои морщины?"),
    ("07-kollagen-myshcy", "Коллаген", "С тобой я точно накачаю мышцы?"),
    ("08-melatonin", "Мелатонин", "С тобой я буду спать как младенец?"),
]
ANSWER = "Зачем мне тебя обманывать?"

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:#fff;overflow:hidden}}
body{{position:relative;font-family:'Liberation Sans',Arial,sans-serif}}
.top{{position:absolute;left:0;top:0;width:{W}px;height:604px}}
.bot{{position:absolute;left:0;top:614px;width:{W}px;height:590px}}
.p{{position:absolute;top:0;height:604px;display:flex;flex-direction:column;justify-content:space-between;align-items:center;text-align:center;padding:26px 22px 30px}}
.l{{left:0;width:538px}} .r{{left:544px;width:536px}}
.lbl{{font-weight:700;font-size:60px;line-height:1;text-transform:uppercase;color:#fff;letter-spacing:.01em;
 -webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 3px 10px rgba(0,0,0,.35)}}
.logo{{position:absolute;right:18px;bottom:18px;width:44px;height:44px;border-radius:10px;opacity:.85}}
.sub{{font-size:46px;line-height:1.14;color:#fff;
 text-shadow:-2px -2px 0 #000,2px -2px 0 #000,-2px 2px 0 #000,2px 2px 0 #000,0 0 8px rgba(0,0,0,.8)}}
"""

def page(label, q):
    e = html.escape
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<img class='top' src='../src/top-row-clean.png'><img class='bot' src='../src/bottom-row.png'><img class='logo' src='../src/logo-m.png'>"
            f"<div class='p l'><div class='lbl'>Я</div><div class='sub'>{e(q)}</div></div>"
            f"<div class='p r'><div class='lbl'>{e(label)}</div><div class='sub'>{e(ANSWER)}</div></div>"
            "<script>document.querySelectorAll('.lbl').forEach(e=>{let f=60;e.style.maxWidth='100%';while((e.scrollWidth>e.parentNode.clientWidth-44||e.offsetHeight>130)&&f>30){f-=2;e.style.fontSize=f+'px'}})</script>"
            "</body></html>")

out = HERE / "html"; out.mkdir(exist_ok=True)
jobs = []
for name, label, q in MEMES:
    p = out / f"{name}.html"; p.write_text(page(label, q))
    jobs.append([str(p), str(HERE / f"meme-dobavki-{name}.png")])
(HERE / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False))
