"""Miranna Biohacking Club — webinar 04 announce carousel (8 cards, 1080x1350). Render with render.sh."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#F7F6F3;--wine:#4A1518;--plum:#2E1F3D}
html,body{width:1080px;height:1350px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.pad{position:absolute;inset:72px 72px 64px 72px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.2em;font-weight:500}
.brand .l{display:flex;align-items:center;gap:14px}
.brand img{width:52px;height:52px;border-radius:12px}
.pill{display:inline-flex;align-items:center;gap:12px;border-radius:999px;font-weight:600}
.num{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.95}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:19px}
"""

def page(css, body, cls=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{BASE}{css}</style></head><body class="{cls}">{body}</body></html>"""

def brand(n, color="var(--blue)", sep="var(--ink)"):
    return f"""<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA <b style="color:{sep};font-weight:500">·</b> БИОХАКИНГ-КЛУБ</span></div><span style="opacity:.7">{n}/8</span></div>"""

ICON = {
 "search": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>',
 "steps": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18h5v-5h5V8h6"/><path d="M17 5l3 3-3 3"/></svg>',
 "loop": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 0 1-13.7 5.6"/><path d="M4 12A8 8 0 0 1 17.7 6.4"/><path d="M18 2.5v4.2h-4.2M6 21.5v-4.2h4.2"/></svg>',
 "check": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4.5V3h6v1.5"/><path d="M8.5 12.5l2.3 2.3 4.7-4.8"/></svg>',
 "cal": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "cam": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/></svg>',
 "chat": '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><path d="M4 5.5h16v10H10l-4.5 4v-4H4z"/></svg>',
}

ICON["heart"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linejoin="round"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'
ICON["map"] = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linejoin="round"><path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/></svg>'

