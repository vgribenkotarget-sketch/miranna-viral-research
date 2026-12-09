"""Чек-лист «35+: цикл, сон и самочувствие» (встреча №02) -> checklist.html (A4, 7 страниц).
Текст Валерии дословно в src/checklist.txt (разметка по строкам: T заголовок страницы, L лид, H подзаголовок,
P абзац, C пункт с галочкой, X «не нужно», N/I/A заметка/справка/срочно, F строка для заполнения (___ — линия),
O варианты для обводки, M мелкий текст, S шаг-абзац, K…/K карточка, R источник). node render.mjs checklist"""
import html, pathlib, re

HERE = pathlib.Path(__file__).parent
SRC = (HERE / "src/checklist.txt").read_text().split("\n")

CSS = """
:root{--ink:#14151C;--blue:#3D6AE8;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD;--mut:#6B6F80;--line:#E3E8F5;--red:#E5484D}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Golos Text',sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#ccc}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;background:#fff;padding:20mm 15mm 16mm;page-break-after:always;break-after:page}
.pg:last-child{page-break-after:auto;break-after:auto}
.top{position:absolute;left:15mm;right:15mm;top:8mm;display:flex;justify-content:space-between;align-items:center;font:500 7.2pt 'JetBrains Mono',monospace;letter-spacing:.2em;color:var(--blue);text-transform:uppercase}
.top .br{display:flex;align-items:center;gap:7px;color:var(--ink);font:700 10pt 'Golos Text';letter-spacing:0;text-transform:none}
.top img{width:18px;height:18px;border-radius:4px}
.foot{position:absolute;left:15mm;right:15mm;bottom:7mm;display:flex;justify-content:space-between;font:500 6.8pt 'JetBrains Mono',monospace;color:var(--mut);letter-spacing:.1em}
.ref{font:600 7pt 'JetBrains Mono',monospace;color:var(--blue);background:var(--pale);border-radius:4px;padding:0 3px;white-space:nowrap;vertical-align:1px}
h1{font:800 21pt/1.08 'Golos Text';letter-spacing:-.02em}
.lead{font-size:11pt;line-height:1.45;color:var(--mut);margin-top:2mm}
.hero{background:var(--blue);color:#fff;border-radius:18px;padding:8mm 8mm 7mm;position:relative;overflow:hidden;margin-bottom:2mm}
.hero h1{font-size:27pt;margin-top:4mm}
.hero .lbl{display:inline-block;background:var(--lime);color:var(--ink);font:700 8.5pt 'Golos Text';padding:4px 11px;border-radius:999px}
.hero .lead{color:var(--pale);display:flex;align-items:center;gap:10px;margin-top:4mm}
.hero .lead img{width:36px;height:36px;border-radius:50%;object-fit:cover;border:2px solid #fff;flex:none}
.hero .ring{position:absolute;right:-18mm;top:-18mm;width:62mm;height:62mm;border-radius:50%;border:12mm solid rgba(255,255,255,.08)}
.pt{padding-bottom:1mm}
.colon{position:relative;top:-.09em}
.age{color:var(--lime);font-size:1.25em}
h2{display:flex;align-items:center;gap:3mm;font:800 13.4pt/1.2 'Golos Text';margin:6.5mm 0 2.8mm}
h2 .st{flex:none;background:var(--pink);font:700 8.5pt 'Unbounded',sans-serif;padding:1.6mm 2.8mm;border-radius:8px}
p{font-size:10.6pt;line-height:1.5;margin-bottom:2.4mm}
.c,.x{position:relative;padding:2.5mm 0 2.5mm 8.5mm;font-size:10.6pt;line-height:1.42;border-bottom:1px solid var(--line)}
.c:before{content:'';position:absolute;left:0;top:2.8mm;width:4.4mm;height:4.4mm;border:1.6px solid var(--ink);border-radius:4px;background:#fff}
.x:before{content:'✕';position:absolute;left:0;top:2.5mm;width:4.8mm;height:4.8mm;border-radius:50%;background:#FDE8E8;color:var(--red);font:700 7.5pt 'Golos Text';display:flex;align-items:center;justify-content:center}
.box{border-radius:12px;padding:3.8mm 4.6mm;margin:3.6mm 0 1mm;font-size:10.2pt;line-height:1.45}
.box.n{background:var(--bg);border-left:4px solid var(--blue)}
.box.i{background:var(--pale)}
.box.a{background:#FDE8E8;border-left:4px solid var(--red);font-size:10pt}
.box.a b,.box.i b{font-weight:700}
.f{display:flex;align-items:flex-end;gap:2mm;font-size:10pt;line-height:1.3;padding-top:4.4mm;white-space:nowrap}
.f .ln{flex:1;min-width:12mm;border-bottom:1.3px solid #A9B1C9;height:1px}
.f .ln.s{flex:0 0 20mm}
.o{font-size:10pt;padding-top:3.4mm}
.o span.opt{display:inline-block;border:1.3px solid #A9B1C9;border-radius:999px;padding:.6mm 3mm;margin:0 1mm 1mm 0;font-size:9.2pt}
.o .sl{display:none}
.m{font-size:9.2pt;line-height:1.45;color:var(--mut);margin:2.4mm 0}
.card{border:1.6px solid var(--ink);border-radius:14px;padding:3.6mm 5mm 4.6mm;margin-top:3.5mm}
.card .kt{font:700 10.6pt 'Golos Text';display:flex;align-items:center;gap:2.5mm}
.card .kt:before{content:'';width:3.2mm;height:3.2mm;border-radius:50%;background:var(--lime);border:1.5px solid var(--ink)}
.stp{display:flex;gap:3mm;align-items:center;margin:2mm 0 3mm;font-size:10.4pt;font-weight:600}
.stp .st{flex:none;background:var(--pink);font:700 8.5pt 'Unbounded',sans-serif;padding:1.6mm 2.8mm;border-radius:8px}
.r{display:block;font-size:9.8pt;line-height:1.4;color:var(--blue);text-decoration:none;padding:1.6mm 0;border-bottom:1px solid var(--line)}
"""

TOTAL = SRC.count("=PAGE")

def esc(t):
    t = html.escape(t)
    return re.sub(r"\[(\d+(?:, \d+)*)\]", r'<span class="ref">[\1]</span>', t)

def fill(t, extra=""):
    parts = esc(t).split("___")
    out = []
    for k, part in enumerate(parts):
        if part.strip():
            out.append(f"<span>{part.strip()}</span>")
        if k < len(parts) - 1:
            short = len(parts) > 2 and k < len(parts) - 2
            out.append(f'<span class="ln{" s" if short else ""}"></span>')
    return f'<div class="f">{"".join(out)}</div>'

def opts(t):
    label, rest = t.split(":", 1)
    chips = "".join(f'<span class="opt">{esc(o.strip())}</span><span class="sl">/</span>' for o in rest.split("/"))
    return f'<div class="o">{esc(label)}: {chips}</div>'

def boldlead(t):
    m = re.match(r"^(Срочная помощь:|Справка:)(.*)$", t)
    return f"<b>{m.group(1)}</b>{esc(m.group(2))}" if m else esc(t)

pages, cur = [], None
for line in SRC:
    if not line.strip():
        continue
    if line == "=PAGE":
        cur = []; pages.append(cur); continue
    tag, _, t = line.partition(" ")
    n = len(pages)
    if tag == "T":
        cur.append(("T", t))
    elif tag == "L":
        cur.append(("L", t))
    elif tag == "H":
        m = re.match(r"^(Шаг \d+)\. (.*)$", t)
        cur.append(f'<h2><span class="st">{m.group(1)}</span>{esc(m.group(2))}</h2>' if m else f"<h2>{esc(t)}</h2>")
    elif tag == "P":
        cur.append(f"<p>{esc(t)}</p>")
    elif tag == "C":
        cur.append(f'<div class="c">{esc(t)}</div>')
    elif tag == "X":
        cur.append(f'<div class="x">{esc(t)}</div>')
    elif tag in ("N", "I", "A"):
        cur.append(f'<div class="box {tag.lower()}">{boldlead(t)}</div>')
    elif tag == "F":
        cur.append(fill(t))
    elif tag == "O":
        cur.append(opts(t))
    elif tag == "M":
        cur.append(f'<div class="m">{esc(t)}</div>')
    elif tag == "S":
        a, b = t.split("|")
        cur.append(f'<div class="stp"><span class="st">{esc(a.rstrip("."))}</span><span>{esc(b)}</span></div>')
    elif tag == "K":
        cur.append(f'<div class="card"><div class="kt">{esc(t)}</div>')
    elif tag == "/K":
        cur.append("</div>")
    elif tag == "R":
        url, txt = t.split("|")
        cur.append(f'<a class="r" href="{url}">{esc(txt)} ↗</a>')

TOP = ('<div class="top"><span class="br"><img src="logo.png">miranna</span>'
       '<span>Биохакинг-клуб · встреча №02</span></div>')

out = []
for i, items in enumerate(pages, 1):
    title = next((x[1] for x in items if isinstance(x, tuple) and x[0] == "T"), "")
    lead = next((x[1] for x in items if isinstance(x, tuple) and x[0] == "L"), "")
    body = "".join(x for x in items if isinstance(x, str))
    if i == 1:
        TITLE1 = esc(title).replace("35+: ", '<span class="age">35+<span class="colon">:</span></span><br>', 1)
        head = (f'<div class="hero"><div class="ring"></div><span class="lbl">Чек-лист и дневник</span>'
                f'<h1>{TITLE1}</h1><div class="lead"><img src="valeria-sq.jpg"><span>{esc(lead)}</span></div></div>')
    else:
        head = f'<div class="pt"><h1>{esc(title)}</h1>' + (f'<div class="lead">{esc(lead)}</div>' if lead else "") + "</div>"
    foot = f'<div class="foot"><span>ЧЕК-ЛИСТ · 35+: ЦИКЛ, СОН И САМОЧУВСТВИЕ</span><span>{i}/{TOTAL}</span></div>'
    out.append(f'<section class="pg">{TOP}{head}{body}{foot}</section>')

(HERE / "checklist.html").write_text(
    f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'>"
    f"<style>{CSS}</style></head><body>{''.join(out)}</body></html>")
print("pages", len(pages))
