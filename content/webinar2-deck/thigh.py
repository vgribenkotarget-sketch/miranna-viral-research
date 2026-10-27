"""Схема «срез бедра в 30 и 70 лет» (по пометке спикера на слайде 15) -> thigh.svg"""
import pathlib, math, random
P = pathlib.Path(__file__).parent
def cross(cx, cy, fat, muscle, marbled):
    random.seed(4 if marbled else 2)
    s = f'<circle cx="{cx}" cy="{cy}" r="150" fill="#F7E3C9" stroke="#14151C" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{150-fat}" fill="#E8A3A3"/>'
    if marbled:
        for _ in range(26):
            a = random.uniform(0, 6.28); r = random.uniform(30, 150 - fat - 8)
            s += f'<ellipse cx="{cx+r*math.cos(a):.0f}" cy="{cy+r*math.sin(a):.0f}" rx="{random.uniform(6,14):.0f}" ry="{random.uniform(3,7):.0f}" fill="#F7E3C9" transform="rotate({random.uniform(0,180):.0f} {cx+r*math.cos(a):.0f} {cy+r*math.sin(a):.0f})"/>'
    s += f'<circle cx="{cx+8}" cy="{cy+6}" r="22" fill="#fff" stroke="#14151C" stroke-width="3"/><circle cx="{cx+8}" cy="{cy+6}" r="9" fill="#F3E6A8"/>'
    return s
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 420" font-family="Golos Text, sans-serif">
{cross(170, 180, 22, 0, False)}{cross(530, 180, 52, 0, True)}
<g font-size="28" font-weight="800" fill="#14151C" text-anchor="middle"><text x="170" y="380">30 лет</text><text x="530" y="380">70 лет</text></g>
<g font-size="15" font-weight="600" fill="#545766"><rect x="40" y="398" width="16" height="16" rx="4" fill="#E8A3A3"/><text x="64" y="411">мышцы</text>
<rect x="150" y="398" width="16" height="16" rx="4" fill="#F7E3C9" stroke="#14151C"/><text x="174" y="411">жир</text>
<circle cx="258" cy="406" r="8" fill="#fff" stroke="#14151C" stroke-width="2"/><text x="274" y="411">кость</text>
<text x="660" y="411" text-anchor="end">схема</text></g>
</svg>'''
(P / "thigh.svg").write_text(svg); print("ok")
