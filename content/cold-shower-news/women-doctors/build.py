"""Сторис-новость (не про вебинар): «Пациенты врачей-женщин умирают реже». Стиль «бланк анализов» (как menopause-lab).
Источник: JAMA Network Open, 30.10.2026 (Jerath et al.), Онтарио: 958 150 госпитализаций взрослых 2008–2022, 15 165 врачей (~36% женщины).
30-дневная смертность с поправками: 12,3% у пациентов врачей-женщин vs 13,7% у врачей-мужчин; +10 п.п. дней под врачом-женщиной = −7% шансов смерти;
связь сильнее у пациенток. Наблюдательное исследование: связь, не причина. Пересказ: ynetnews, epocrates, vesty.co.il.
Гипотезы о причинах — из прошлых работ (Tsugawa et al., JAMA Intern Med, 2017): чаще следуют рекомендациям, больше времени на разговор."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, RED, BLUE, PINK, YEL = "#1B1C22", "#E5484D", "#3D6AE8", "#FF4FD8", "#FFE45C"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;
 background:#D9D4CB}}
.sheet{{position:absolute;left:54px;right:54px;top:200px;bottom:110px;background:#FDFCF8;box-shadow:0 30px 60px rgba(0,0,0,.18);transform:rotate(-.6deg);padding:60px 58px}}
.sheet:before{{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,transparent 0 63px,rgba(61,106,232,.07) 63px 64px)}}
.mono{{font-family:'JetBrains Mono',monospace}}
.hd{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:3px solid {INK};padding-bottom:22px}}
.hd .t{{font-family:'JetBrains Mono',monospace;font-size:24px;line-height:1.5;letter-spacing:.06em}}
.hd img{{width:58px;height:58px;border-radius:14px}}
.title{{font-family:'JetBrains Mono',monospace;font-weight:500;font-size:34px;letter-spacing:.14em;margin-top:30px}}
table{{width:100%;border-collapse:collapse;margin-top:26px;font-family:'JetBrains Mono',monospace;font-size:30px}}
td{{padding:18px 6px;border-bottom:2px dashed #C9C4B8}}
td.v{{text-align:right;font-weight:500}}
.hand{{font-family:'Caveat',cursive;font-weight:600;color:{PINK};line-height:1.0}}
.hand.blue{{color:{BLUE}}}
.circle{{position:absolute;border:6px solid {PINK};border-radius:50%;transform:rotate(-6deg)}}
.mark{{background:linear-gradient(transparent 52%,rgba(255,79,216,.35) 52%,rgba(255,79,216,.35) 92%,transparent 92%);padding:0 4px}}
.ymark{{background:linear-gradient(transparent 40%,{YEL} 40%,{YEL} 95%,transparent 95%);padding:0 6px}}
.note{{position:absolute;background:{YEL};box-shadow:0 18px 30px rgba(0,0,0,.18);padding:40px 42px;font-size:38px;line-height:1.3;font-weight:600}}
.note:before{{content:'';position:absolute;left:50%;top:-22px;width:170px;height:44px;margin-left:-85px;background:rgba(255,255,255,.55);transform:rotate(-3deg)}}
.big{{font-family:'Golos Text';font-weight:800;letter-spacing:-.03em;line-height:1}}
.foot{{position:absolute;left:58px;right:58px;bottom:44px;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8A867C}}
"""
def page(body):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}</body></html>"
HD = '<div style="display:flex;justify-content:flex-end"><img src="logo.png" style="width:58px;height:58px;border-radius:14px"></div>'
FOOT = '<div class="foot">Источник: JAMA Network Open, октябрь 2026 · пересказ Miranna</div>'
S = {}
S[1] = page(f"""<div class="sheet">{HD}
 <div class="big" style="font-size:112px;margin-top:40px">Пациенты врачей-женщин <span class="ymark">умирают реже</span></div>
 <div style="margin-top:50px;font-size:40px;line-height:1.35;font-weight:500">Так показало новое исследование почти миллиона госпитализаций</div>
 <table style="margin-top:40px">
  <tr><td>Госпитализаций</td><td class="v">958 150</td></tr>
  <tr><td>Врачей</td><td class="v">15 165</td></tr>
 </table>
 <div class="hand" style="font-size:66px;margin-top:70px;transform:rotate(-3deg)">насколько реже? →</div>
 {FOOT}</div>
<div class="circle" style="left:640px;top:1000px;width:360px;height:120px"></div>""")
S[2] = page(f"""<div class="sheet">{HD}
 <div class="title">СМЕРТНОСТЬ ЗА 30 ДНЕЙ ПОСЛЕ ГОСПИТАЛИЗАЦИИ</div>
 <table style="margin-top:40px;font-size:40px">
  <tr><td>Лечила врач-женщина</td><td class="v" style="color:{BLUE};font-size:64px;font-weight:700">12,3%</td></tr>
  <tr><td>Лечил врач-мужчина</td><td class="v" style="font-size:64px;font-weight:700">13,7%</td></tr>
 </table>
 <div style="margin-top:60px;font-size:44px;line-height:1.3;font-weight:700">Разница — <span class="ymark">1,4 пункта</span>, и это уже после поправок на возраст и тяжесть состояния пациентов.</div>
 <div style="margin-top:36px;font-size:38px;line-height:1.35;font-weight:500">И у пациенток-женщин разница была ещё больше.</div>
 {FOOT}</div>
<div class="circle" style="left:640px;top:470px;width:360px;height:130px"></div>""")
S[3] = page(f"""<div class="sheet">{HD}
 <div class="title">ПОЧЕМУ ТАК?</div>
 <div class="big" style="font-size:84px;margin-top:40px">Точно учёные <span class="ymark">пока не знают</span></div>
 <div style="margin-top:44px;font-size:40px;line-height:1.35;font-weight:500">Прошлые исследования предполагали, что врачи-женщины в среднем:</div>
 <table style="margin-top:20px;font-size:36px">
  <tr><td>☑ чаще следуют клиническим рекомендациям</td></tr>
  <tr><td>☑ дольше разговаривают с пациентом</td></tr>
 </table>
 {FOOT}</div>
<div class="note" style="left:110px;top:1360px;width:860px;transform:rotate(-1.5deg);font-size:34px">Это связь, а не доказательство. Хороший врач — не про пол, а про то, как он слушает.</div>""")
S[4] = page(f"""<div class="sheet">{HD}
 <div class="title">А ТЕПЕРЬ ЧЕСТНО</div>
 <div class="big" style="font-size:88px;margin-top:40px">Когда вас последний раз <span class="ymark">по-настоящему выслушал врач?</span></div>
 <div class="hand" style="font-size:60px;margin-top:70px;transform:rotate(-2deg)">ответьте в опросе ↓</div>
 {FOOT}</div>""")
S[5] = page(f"""<div class="sheet">{HD}
 <div class="title">РЕКОМЕНДАЦИЯ</div>
 <div class="big" style="font-size:84px;margin-top:36px">Врач, который слушает</div>
 <div style="margin-top:40px;font-size:40px;line-height:1.35;font-weight:500">12 ноября на онлайн-встрече Биохакинг-клуба врач-сeксолог <b>Ангелина Прыткова</b> ответит на вопросы, которые неловко задать на приёме.</div>
 <table style="margin-top:20px;font-size:32px">
  <tr><td>☑ почему уходит желание, даже когда любишь</td></tr>
  <tr><td>☑ вопросы можно задать анонимно</td></tr>
  <tr><td>☑ запись останется у вас</td></tr>
 </table>
 <div class="hand" style="font-size:66px;margin-top:50px;transform:rotate(-2deg)">записаться — по ссылке ↓</div>
 {FOOT}</div>""")
for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
