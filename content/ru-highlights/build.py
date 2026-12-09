# Обложки хайлайтс для RU Instagram Miranna: 1080x1920, иконка в центральной безопасной зоне ~720px.
BLUE = "#3D6AE8"; LIME = "#D4FF3A"; PERI = "#9BAEE5"; INK = "#14151C"

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden}
body{background:%(bg)s;display:grid;place-items:center}
.halo{position:absolute;left:50%%;top:50%%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%%;background:rgba(255,255,255,.09)}
.ic{position:relative;width:420px;height:420px}
.ic svg,.ic img{width:100%%;height:100%%;display:block;object-fit:contain}
</style></head><body><div class="halo"></div><div class="ic">%(icon)s</div></body></html>"""

# Клуб: смарт-кольцо — главный гаджет биохакинга и одновременно «кольцо» клуба; лаймовый сенсор = пиксель из логотипа.
CLUB = f"""<svg viewBox="0 0 420 420">
  <defs><clipPath id="hole"><ellipse cx="210" cy="176" rx="118" ry="70"/></clipPath></defs>
  <path d="M30 176 V244 A180 112 0 0 0 390 244 V176 Z" fill="{PERI}"/>
  <ellipse cx="210" cy="176" rx="180" ry="112" fill="#fff"/>
  <g clip-path="url(#hole)">
    <rect x="0" y="0" width="420" height="420" fill="#C9D6F7"/>
    <ellipse cx="210" cy="244" rx="118" ry="70" fill="{BLUE}"/>
  </g>
  <rect x="186" y="116" width="48" height="30" rx="5" fill="{LIME}"/>
</svg>"""

# Гайды: маршрут от старта к цели — гайд как путь, финиш = лаймовый пиксель.
GUIDES = f"""<svg viewBox="0 0 420 420">
  <path d="M92 352 C 92 270, 330 300, 318 210 S 110 170, 120 110 S 260 60, 300 70" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round" stroke-dasharray="2 50"/>
  <circle cx="92" cy="352" r="38" fill="#fff"/><circle cx="92" cy="352" r="14" fill="{BLUE}"/>
  <rect x="290" y="26" width="84" height="84" rx="10" fill="{LIME}"/>
</svg>"""

# Мы: диалог — мы на связи с участницами; «печатает…» из трёх пикселей, последний лаймовый.
WE = f"""<svg viewBox="0 0 420 420">
  <path d="M176 70 H352 a40 40 0 0 1 40 40 V218 a40 40 0 0 1 -40 40 H340 V300 L296 258 H176 a40 40 0 0 1 -40 -40 V110 a40 40 0 0 1 40 -40 Z" fill="{PERI}"/>
  <path d="M68 150 H262 a42 42 0 0 1 42 42 V306 a42 42 0 0 1 -42 42 H128 L74 392 V348 H68 a42 42 0 0 1 -42 -42 V192 a42 42 0 0 1 42 -42 Z" fill="#fff"/>
  <rect x="78" y="226" width="44" height="44" rx="7" fill="{BLUE}"/>
  <rect x="143" y="226" width="44" height="44" rx="7" fill="{BLUE}"/>
  <rect x="208" y="226" width="44" height="44" rx="7" fill="{LIME}"/>
</svg>"""

for name, icon in [("klub", CLUB), ("gaidy", GUIDES), ("my", WE)]:
    open(f"{name}.html", "w").write(BASE % {"bg": BLUE, "icon": icon})
