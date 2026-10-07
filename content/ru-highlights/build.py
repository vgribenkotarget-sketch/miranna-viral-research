# Обложки хайлайтс для RU Instagram Miranna: 1080x1920, иконка в центральной безопасной зоне ~720px.
BLUE = "#3D6AE8"; LIME = "#D4FF3A"; PERI = "#9BAEE5"; INK = "#14151C"

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden}
body{background:%(bg)s;display:grid;place-items:center}
.halo{position:absolute;left:50%%;top:50%%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%%;background:rgba(255,255,255,.09)}
.ic{position:relative;width:420px;height:420px}
.ic svg,.ic img{width:100%%;height:100%%;display:block;object-fit:contain}
</style></head><body><div class="halo"></div><div class="ic">%(icon)s</div></body></html>"""

CLUB = f"""<svg viewBox="0 0 420 420">
  <path d="M236 30 L92 238 H198 L172 390 L328 168 H220 Z" fill="#fff" stroke="#fff" stroke-width="26" stroke-linejoin="round"/>
  <path d="M352 40 Q358 76 392 82 Q358 88 352 124 Q346 88 312 82 Q346 76 352 40 Z" fill="{LIME}" stroke="{LIME}" stroke-width="8" stroke-linejoin="round"/>
  <circle cx="70" cy="110" r="16" fill="{LIME}"/>
</svg>"""

GUIDES = f"""<svg viewBox="0 0 420 420">
  <rect x="118" y="38" width="236" height="300" rx="34" fill="{PERI}" transform="rotate(8 236 188)"/>
  <path d="M88 72 a34 34 0 0 1 34 -34 H260 L326 104 V350 a34 34 0 0 1 -34 34 H122 a34 34 0 0 1 -34 -34 Z" fill="#fff"/>
  <path d="M260 38 V84 a20 20 0 0 0 20 20 H326" fill="none" stroke="{PERI}" stroke-width="14" stroke-linejoin="round"/>
  <path d="M136 176 H278 M136 236 H278 M136 296 H226" stroke="{BLUE}" stroke-width="24" stroke-linecap="round"/>
  <path d="M136 38 V122 L164 102 L192 122 V38 Z" fill="{LIME}"/>
</svg>"""

WE = '<img src="m-mark.png" style="width:86%;height:86%;margin:7%">'

for name, icon in [("klub", CLUB), ("gaidy", GUIDES), ("my", WE)]:
    open(f"{name}.html", "w").write(BASE % {"bg": BLUE, "icon": icon})
