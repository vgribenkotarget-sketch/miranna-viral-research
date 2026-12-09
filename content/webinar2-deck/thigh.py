"""Схема «срез бедра» к МРТ на слайде 15 (молодая / пожилая) -> thigh.svg.
Подписи «жир», «мышцы», «кость» стоят между срезами, стрелки ведут к обоим.
С возрастом: мышц меньше, жир прорастает в мышцы, корковый слой кости тоньше и пористее, костномозговой канал шире."""
import pathlib, math, random
P = pathlib.Path(__file__).parent


def cross(cx, cy, R, fat, marbled):
    random.seed(4 if marbled else 2)
    s = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#F7E3C9" stroke="#14151C" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{R - fat}" fill="#E8A3A3"/>'
    if marbled:   # жир прорастает в мышцы
        for _ in range(22):
            a = random.uniform(0, 6.28); r = random.uniform(30, R - fat - 8)
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            s += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(5, 11):.0f}" ry="{random.uniform(3, 6):.0f}" '
                  f'fill="#F7E3C9" transform="rotate({random.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>')
    # кость: молодая — толстый плотный корковый слой и узкий костный мозг;
    # пожилая — тонкий пористый корковый слой, полость костного мозга шире
    if not marbled:
        s += f'<circle cx="{cx}" cy="{cy}" r="27" fill="#fff" stroke="#14151C" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="10" fill="#F3E6A8"/>'
    else:
        s += f'<circle cx="{cx}" cy="{cy}" r="27" fill="#fff" stroke="#14151C" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="19" fill="#F3E6A8"/>'
        for k in range(12):   # поры в корковом слое
            a = k * 6.283 / 12 + .3
            s += f'<circle cx="{cx + 23 * math.cos(a):.1f}" cy="{cy + 23 * math.sin(a):.1f}" r="2.4" fill="#9C8B5E"/>'
    return s


def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1); h = 11
    p1 = (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)); p2 = (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#3D6AE8" stroke-width="2.5"/>'
            f'<path d="M{x2:.0f} {y2:.0f}L{p1[0]:.0f} {p1[1]:.0f}L{p2[0]:.0f} {p2[1]:.0f}z" fill="#3D6AE8"/>')


L, Rx, CY = 140, 560, 140          # центры срезов
# как на МРТ: у пожилой бедро меньше, мышц меньше, жир прорастает в мышцы
RY, FY, RO, FO = 120, 26, 96, 22
lab = ''
# жир: к кольцу жира сверху-сбоку
lab += arrow(314, 46, L + 82, CY - 82) + arrow(386, 46, Rx - 62, CY - 66)
# мышцы
lab += arrow(296, 140, L + 62, CY + 6) + arrow(404, 140, Rx - 46, CY + 6)
# кость
lab += arrow(304, 230, L + 24, CY + 16) + arrow(396, 230, Rx - 24, CY + 16)
labels = ('<g font-size="24" font-weight="800" fill="#14151C" text-anchor="middle">'
          '<text x="350" y="54">жир</text><text x="350" y="148">мышцы</text><text x="350" y="240">кость</text></g>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 320" font-family="Golos Text, sans-serif">
{cross(L, CY, RY, FY, False)}{cross(Rx, CY, RO, FO, True)}{lab}{labels}
<g font-size="24" font-weight="800" fill="#3D6AE8" text-anchor="middle"><text x="{L}" y="306">21 год</text><text x="{Rx}" y="306">71 год</text></g>
</svg>'''
(P / "thigh.svg").write_text(svg); print("ok")
