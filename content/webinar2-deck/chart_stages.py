"""График «Этапы менопаузы» (перевод украинской картинки со слайда 3) в цветах Miranna -> stages.svg"""
import pathlib
P = pathlib.Path(__file__).parent
INK, BLUE, PALE, PINK = "#14151C", "#3D6AE8", "#D6E2FC", "#FDB8F6"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 470" font-family="Golos Text, sans-serif">
<text x="70" y="38" font-size="26" font-weight="800" fill="{INK}">ЭТАПЫ МЕНОПАУЗЫ</text>
<text transform="translate(28 380) rotate(-90)" font-size="15" font-weight="800" fill="{BLUE}" letter-spacing="1">УРОВЕНЬ ЭСТРОГЕНОВ</text>
<line x1="56" y1="400" x2="56" y2="56" stroke="{INK}" stroke-width="2.5"/><path d="M50 64l6-12 6 12" fill="{INK}"/>
<line x1="56" y1="400" x2="735" y2="400" stroke="{INK}" stroke-width="2.5"/><path d="M727 394l12 6-12 6" fill="{INK}"/>
<!-- уровни -->
<path d="M56 220 C150 214 230 218 300 236 L300 400 L56 400Z" fill="{PALE}"/>
<path d="M300 236 C318 240 320 262 334 262 C350 262 350 240 366 250 C380 262 378 292 398 290 C418 288 414 262 432 278 C448 294 446 320 470 318 C494 316 490 300 512 312 C526 320 528 340 540 348 L540 400 L300 400Z" fill="{BLUE}"/>
<path d="M540 348 C556 356 600 356 630 356 L630 400 L540 400Z" fill="#7F9BEF"/>
<path d="M630 356 L735 356 L735 400 L630 400Z" fill="{PINK}"/>
<!-- силуэт -->
<g fill="#B9C9F7"><circle cx="120" cy="262" r="12"/><path d="M106 278h28l6 52h-8l-3 66h-8l-3-46-3 46h-8l-3-66h-8z"/></g>
<!-- вертикали -->
<g stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 5" opacity=".55"><line x1="300" y1="140" x2="300" y2="400"/><line x1="540" y1="140" x2="540" y2="400"/><line x1="630" y1="140" x2="630" y2="400"/><line x1="735" y1="140" x2="735" y2="400"/></g>
<!-- подписи этапов -->
<g font-size="13.5" font-weight="800" text-anchor="middle">
<text x="178" y="162" fill="{BLUE}">ПРЕМЕНОПАУЗА</text><text x="420" y="162" fill="{BLUE}">ПЕРИМЕНОПАУЗА</text>
<text x="585" y="162" fill="#5A79E6">МЕНОПАУЗА</text><text x="672" y="184" fill="#D96CCB">ПОСТМЕНОПАУЗА</text></g>
<g font-size="12.5" font-weight="700" fill="{INK}" text-anchor="middle">
<text x="178" y="104">Нормальный</text><text x="178" y="120">репродуктивный возраст</text>
<text x="637" y="120">Полное прекращение менструаций</text></g>
<g stroke="{INK}" stroke-width="1.6"><line x1="60" y1="134" x2="296" y2="134"/><line x1="544" y1="134" x2="731" y2="134"/></g>
<g fill="{INK}"><path d="M60 134l8-5v10z"/><path d="M296 134l-8-5v10z"/><path d="M544 134l8-5v10z"/><path d="M731 134l-8-5v10z"/></g>
<!-- флажки -->
<g font-size="12" font-weight="700" fill="{INK}" text-anchor="middle">
<path d="M236 176h128v34h-56l-8 12-8-12h-56z" fill="{PINK}"/><text x="300" y="191">Последние регулярные</text><text x="300" y="205">менструации</text>
<path d="M490 176h100v34h-42l-8 12-8-12h-42z" fill="{PINK}"/><text x="540" y="191">Последние</text><text x="540" y="205">менструации</text></g>
<!-- ось возраста -->
<g font-size="20" font-weight="800" fill="{BLUE}" text-anchor="middle"><text x="56" y="438">0</text><text x="300" y="438">35–45</text><text x="540" y="438">~51</text><text x="712" y="438">ВОЗРАСТ</text></g>
</svg>'''
(P / "stages.svg").write_text(svg); print("ok")
