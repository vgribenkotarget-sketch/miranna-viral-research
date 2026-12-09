"""Сторис на 9 декабря после новостей: новый спикер (Анна Марон) → «5 врачей без очереди». Стиль лендинга премии. Без текста «регистрация по ссылке» — под стикер-ссылку оставлено место."""
import pathlib
D = pathlib.Path(__file__).parent
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#999;font-family:'Golos Text';color:#14151C}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;margin-bottom:20px;
 background:radial-gradient(60% 40% at 90% 75%,rgba(150,180,255,.5),transparent 70%),radial-gradient(55% 35% at 5% 8%,rgba(253,184,246,.5),transparent 70%),#F6F7FF}
.abs{position:absolute}.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em;line-height:1.05}
.hd{position:absolute;left:70px;top:150px;font:700 26px Unbounded;color:#2C52C9;letter-spacing:-.01em}
.pill{display:inline-block;border-radius:999px;font:700 36px 'Golos Text';padding:18px 34px;background:#fff;box-shadow:0 12px 30px rgba(40,40,90,.12);white-space:nowrap}
.pill.l{background:#D4FF3A}.pill.p{background:#FDB8F6}
.st{filter:drop-shadow(0 24px 36px rgba(40,40,90,.25))}
.orn{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}
.orn i{display:block;width:2px;background:#C3C7DC}
.orn b{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}
.cta{position:absolute;left:0;right:0;text-align:center;font:700 40px 'Golos Text'}
"""


def orn(x, h, s, c):
    return f'<div class="orn" style="left:{x}px"><i style="height:{h}px"></i><b style="width:{s}px;height:{s}px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),{c}"></b></div>'


HD = '<div class="hd">Новогоднее спешл-шоу Miranna</div>'
S = []
S.append(f'''<div class="s" id="s1">{orn(120,70,50,'#FDB8F6')}{orn(860,110,56,'#D4FF3A')}{orn(970,40,40,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:250px">
  <div style="font:600 40px 'Golos Text';color:#2C52C9">В&nbsp;составе пополнение 🎉</div>
  <div class="U" style="font-size:80px;margin-top:18px">Анна Марон</div>
  <div style="font:500 38px/1.4 'Golos Text';margin-top:18px;color:#33364A">акушер-гинеколог, основательница проекта Lovenopain</div>
 </div>
 <div class="abs" style="left:260px;top:700px;width:560px;height:560px;border-radius:50%;background:url(maron.jpg) no-repeat;background-size:1187px auto;background-position:-296px -314px;box-shadow:0 0 0 14px #fff,0 30px 70px rgba(40,40,90,.22)"></div>
 <img class="abs st" src="statuette.png" style="left:760px;top:900px;height:430px;transform:rotate(8deg)">
 <div class="abs" style="left:70px;right:70px;top:1340px;text-align:center">
  <span class="pill p" style="font-size:38px">«Реабилитация года»</span>
  <div style="font:700 44px/1.3 'Golos Text';margin-top:26px">Разберёт, почему гормональную терапию в&nbsp;менопаузе 20&nbsp;лет боялись&nbsp;— и&nbsp;что&nbsp;изменилось</div>
 </div>
</div>''')
DOCS = ["эндокринолог","гинеколог","гематолог","кардиолог","репродуктолог","дерматолог-косметолог"]
rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:16px 0;border-bottom:2px dashed #E2E5F2"><span style="width:52px;height:52px;border-radius:14px;background:#D4FF3A;display:flex;align-items:center;justify-content:center;font:800 34px Unbounded">✓</span><span style="font:600 42px Golos Text">{d}</span></div>' for d in DOCS)
S.append(f'''<div class="s" id="s2">{orn(140,90,52,'#D4FF3A')}{orn(260,40,38,'#FDB8F6')}{orn(900,130,50,'#3D6AE8')}{HD}
 <div class="abs" style="left:70px;right:70px;top:270px">
  <div class="U" style="font-size:72px">6&nbsp;врачей за&nbsp;один вечер.</div>
  <div class="U" style="font-size:72px;margin-top:8px"><span style="background:#D4FF3A;padding:0 14px;border-radius:16px">Без очередей</span></div>
  <div style="font:500 38px/1.4 'Golos Text';margin-top:28px;color:#33364A">Не&nbsp;нужно записываться к&nbsp;каждому и&nbsp;ждать приёма. 17&nbsp;декабря все&nbsp;— в&nbsp;одном эфире:</div>
 </div>
 <div class="abs" style="left:70px;right:70px;top:740px;background:#fff;border-radius:40px;padding:30px 50px 36px;box-shadow:0 30px 70px rgba(40,40,90,.16);transform:rotate(-1deg)">{rows}
  <div style="font:500 32px/1.35 'Golos Text';margin-top:22px;color:#33364A">А&nbsp;вы&nbsp;— дома, под пледом, с&nbsp;вопросами врачам в&nbsp;эфире ☕</div></div>
 <div class="abs" style="left:70px;top:1580px;display:flex;gap:14px"><span class="pill">17 декабря · 18:30 МСК</span><span class="pill l">бесплатно</span></div>
</div>''')
(D / "stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'><style>{CSS}</style></head><body>{''.join(S)}</body></html>")
