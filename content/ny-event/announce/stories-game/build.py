"""Сторис-игра «Угадай номинацию» к новогоднему спешл-шоу (RU Instagram, 1080x1920).
Механика: на сторис 2–4 — подсказка в «конверте премии», ниже место под стикер «Викторина» (Instagram сам покажет правильный ответ).
Финал — все ответы + «Регистрация здесь» под стикер-ссылку. Факты номинаций — со страницы club.miranna.io/ny-premiya-2026."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--blue:#3D6AE8;--blue2:#2C52C9;--lime:#D4FF3A;--pink:#FDB8F6;--gold:linear-gradient(135deg,#FFF1BF 0%,#F4C95A 35%,#C8922A 65%,#F7D980 100%)}
body{background:#888}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;margin-bottom:20px;font-family:'Golos Text';color:var(--ink);
 background:radial-gradient(600px 500px at 0% 0%,rgba(253,184,246,.55),transparent 70%),radial-gradient(640px 560px at 100% 45%,rgba(150,180,255,.5),transparent 70%),radial-gradient(500px 400px at 30% 100%,rgba(212,255,58,.3),transparent 70%),#F6F7FF}
.abs{position:absolute}
.U{font-family:Unbounded;font-weight:800;letter-spacing:-.035em}
.kick{font:700 28px 'Golos Text';letter-spacing:.16em;color:var(--blue2)}
.orn{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}
.orn i{display:block;width:2px;background:#C3C7DC}
.orn b{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}
.env{position:absolute;left:90px;right:90px;border-radius:30px;background:var(--gold);padding:14px;box-shadow:0 30px 60px rgba(150,100,20,.28)}
.env .in{background:#FFFDF6;border-radius:20px;padding:50px 54px 56px;position:relative}
.env .seal{position:absolute;left:50%;top:-58px;margin-left:-58px;width:116px;height:116px;border-radius:50%;background:#E0459B;border:6px solid #fff;display:flex;align-items:center;justify-content:center;font:800 44px Unbounded;color:#fff;box-shadow:0 10px 20px rgba(0,0,0,.2)}
.pill{display:inline-block;border-radius:999px;font-weight:700;white-space:nowrap}
.st{position:absolute;filter:drop-shadow(0 14px 18px rgba(40,40,90,.25))}
"""
def orns(lst):
    return "".join(f'<div class="orn" style="left:{x}px"><i style="height:{h}px"></i><b style="width:{w}px;height:{w}px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),{c}"></b></div>' for x,h,w,c in lst)
B,L,G,P="#3D6AE8","#D4FF3A","#F2B93B","#FDB8F6"
S = []
S.append(f'''<div class="s" id="g1">{orns([(80,210,60,B),(190,140,44,P),(880,160,52,L),(980,250,40,G)])}
 <div class="abs kick" style="left:0;right:0;top:330px;text-align:center">НОВОГОДНЕЕ СПЕШЛ-ШОУ</div>
 <div class="abs U" style="left:60px;right:60px;top:390px;text-align:center;font-size:104px;line-height:1.02">Угадай<br>номинацию</div>
 <div class="abs" style="left:110px;right:110px;top:640px;text-align:center;font:500 40px/1.4 'Golos Text'">17&nbsp;декабря врачи вручат «премии» главным событиям года в&nbsp;женском здоровье. Узнаете номинантов по&nbsp;подсказкам?</div>
 <img class="st" src="statuette.png" style="left:540px;top:930px;height:700px;transform:translateX(-50%)">
 <img class="st" src="ic/sparkles_3d.png" style="left:150px;top:1040px;width:130px">
 <img class="st" src="ic/wrapped_gift_3d.png" style="right:120px;top:1300px;width:150px;transform:rotate(8deg)">
 <div class="abs" style="left:0;right:0;top:1680px;text-align:center"><span class="pill" style="background:var(--blue);color:#fff;padding:22px 40px;font-size:38px">3 подсказки · листайте →</span></div>
</div>''')
CLUES = [
 ("1", "Её годами боялись. В&nbsp;2026-м с&nbsp;неё сняли «чёрные» предупреждения, а&nbsp;гинекологи получили новое руководство."),
 ("2", "Сменила имя. Теперь это не&nbsp;про кисты, а&nbsp;про обмен веществ — и&nbsp;касается каждой восьмой женщины."),
 ("3", "Сдают годами, а&nbsp;«нормальный» результат не&nbsp;всегда значит, что всё в&nbsp;порядке. В&nbsp;этом году порог дефицита подняли с&nbsp;15 до&nbsp;30."),
]
for n, txt in CLUES:
    S.append(f'''<div class="s" id="g{int(n)+1}">{orns([(70,120,46,P),(960,170,56,B)])}
 <div class="abs kick" style="left:0;right:0;top:250px;text-align:center">ПОДСКАЗКА {n} ИЗ 3</div>
 <div class="abs U" style="left:80px;right:80px;top:310px;text-align:center;font-size:74px;line-height:1.05">Кто номинант?</div>
 <div class="env" style="top:560px"><div class="in"><div class="seal">?</div>
  <div style="font:700 26px 'Golos Text';letter-spacing:.14em;color:#B08020;text-align:center;margin-top:20px">НОМИНАЦИЯ: ???</div>
  <div style="font:600 44px/1.36 'Golos Text';text-align:center;margin-top:24px">{txt}</div></div></div>
 <img class="st" src="ic/sparkles_3d.png" style="right:70px;top:470px;width:110px">
 <div class="abs" style="left:0;right:0;top:1640px;text-align:center;font:600 34px 'Golos Text';color:#5A5D6E">Ответ — в&nbsp;викторине ☝️</div>
</div>''')
S.append(f'''<div class="s" id="g5">{orns([(90,160,52,L),(200,90,40,P),(900,220,58,B),(990,120,40,G)])}
 <div class="abs kick" style="left:0;right:0;top:300px;text-align:center">ОТВЕТЫ</div>
 <div class="abs U" style="left:70px;right:70px;top:360px;text-align:center;font-size:70px;line-height:1.05">Номинанты премии</div>
 <div class="abs" style="left:90px;right:90px;top:560px;display:flex;flex-direction:column;gap:22px">
  <div style="background:#fff;border-radius:28px;padding:30px 36px;box-shadow:0 14px 30px rgba(40,40,90,.1)"><div style="font:700 26px 'Golos Text';letter-spacing:.12em;color:var(--blue2)">1 · РЕАБИЛИТАЦИЯ ГОДА</div><div style="font:700 40px/1.25 'Golos Text';margin-top:8px">Гормональная терапия в&nbsp;менопаузе</div></div>
  <div style="background:#fff;border-radius:28px;padding:30px 36px;box-shadow:0 14px 30px rgba(40,40,90,.1)"><div style="font:700 26px 'Golos Text';letter-spacing:.12em;color:var(--blue2)">2 · РЕБРЕНДИНГ ГОДА</div><div style="font:700 40px/1.25 'Golos Text';margin-top:8px">СПКЯ теперь PMOS</div></div>
  <div style="background:#fff;border-radius:28px;padding:30px 36px;box-shadow:0 14px 30px rgba(40,40,90,.1)"><div style="font:700 26px 'Golos Text';letter-spacing:.12em;color:var(--blue2)">3 · НОВАЯ НОРМА ГОДА</div><div style="font:700 40px/1.25 'Golos Text';margin-top:8px">Ферритин</div></div>
 </div>
 <div class="abs" style="left:90px;right:90px;top:1180px;text-align:center;font:500 38px/1.4 'Golos Text'">Что это значит для нас, разберут врачи — и&nbsp;ещё 6&nbsp;номинаций</div>
 <div class="abs" style="left:0;right:0;top:1360px;display:flex;justify-content:center;gap:14px"><span class="pill" style="background:#fff;padding:18px 30px;font-size:34px;box-shadow:0 12px 30px rgba(40,40,90,.1)">17 декабря · 18:30 МСК</span><span class="pill" style="background:var(--lime);padding:18px 30px;font-size:34px">онлайн, бесплатно</span></div>
 <div class="abs U" style="left:0;right:0;top:1520px;text-align:center;font-size:54px;color:var(--blue)">Регистрация здесь 👇</div>
 <img class="st" src="ic/christmas_tree_3d.png" style="left:60px;top:1700px;width:140px;transform:rotate(-8deg)">
 <img class="st" src="ic/snowflake_3d.png" style="right:80px;top:1720px;width:110px">
</div>''')
(D / "stories.html").write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{''.join(S)}</body></html>")
