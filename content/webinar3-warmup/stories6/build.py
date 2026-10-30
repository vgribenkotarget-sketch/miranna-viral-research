"""Сторис 30.10: спасибо за вопросы → отдельный блок «удовольствие для себя» на встрече с сексологом → анонс сегодня.
1080x1920, стиль stories8. Вопрос №1 — реальный ответ на сторис (без ника, слегка перефразирован для Instagram), остальные — типовые из research/self-pleasure-pains.md."""
import pathlib
HERE = pathlib.Path(__file__).parent
src = (HERE.parent.parent / "webinar2-announce/stories8/build.py").read_text().split("# ── рисованные")[0]
ns = {}
exec(src.replace('HERE = pathlib.Path(__file__).parent', f'HERE = pathlib.Path("{HERE}")'), ns)
page, LOGO = ns["page"], ns["LOGO"]
ORG, SEXOLOG = "оргaзм", "сeксолог"
QS = [f"я получаю {ORG} наедине с&nbsp;собой, но только в&nbsp;1 позе. можно ли переучить нервную систему?",
      "одной получается, а&nbsp;с&nbsp;мужем никак. со&nbsp;мной что-то не&nbsp;так?",
      "с&nbsp;игрушкой — за&nbsp;пару минут, без неё — никогда. это нормально?",
      "мне 34, а&nbsp;мне до&nbsp;сих пор стыдно себя трогать",
      "как вообще понять, что мне нравится?"]
rot = (-2, 1.5, -1, 2, -1.5)
side = ("flex-start", "flex-end", "flex-start", "flex-end", "flex-start")
cards = "".join(f'<div class="qa" style="transform:rotate({r}deg);align-self:{a}"><div class="qh"><i></i>Ответ на&nbsp;вашу историю</div>{q}</div>' for q, r, a in zip(QS, rot, side))
html = page("""<style>
.qs{position:absolute;left:70px;right:70px;top:600px;display:flex;flex-direction:column;gap:22px}
.qa{max-width:800px;background:#fff;border-radius:30px;padding:22px 30px 26px;font-size:36px;line-height:1.25;font-weight:600;box-shadow:0 14px 34px rgba(20,21,28,.14)}
.qh{display:flex;align-items:center;gap:12px;font-size:22px;font-weight:600;color:#8E93A6;margin-bottom:8px}
.qh i{width:30px;height:30px;border-radius:50%;background:linear-gradient(135deg,#FDB8F6,#3D6AE8)}
</style>""" + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <div style="font-size:54px;font-weight:800;line-height:1.15">Спасибо за&nbsp;ваши вопросы 💛</div>
 <div style="font-size:36px;line-height:1.35;margin-top:18px">Мы прочли все. Видим, как важна для вас эта тема, — и&nbsp;спасибо, что доверяете.</div>
</div>
<div class="qs">{cards}</div>
""", "pinkbg")
(HERE / "story-1.html").write_text(html)
html2 = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:420px">
 <div style="font-size:58px;font-weight:800;line-height:1.2">Поэтому на&nbsp;встрече с&nbsp;врачом-{SEXOLOG}ом будет отдельный блок — про удовольствие для себя</div>
 <div style="font-size:40px;line-height:1.35;margin-top:28px">С&nbsp;партнёром или без, без стыда и&nbsp;без «так нельзя».</div>
</div>
<div class="card abs" style="left:80px;right:80px;top:1080px;background:var(--lime);transform:rotate(-1.5deg)">
 <div class="hand" style="font-size:66px;line-height:1.05">анонс — уже сегодня.<br>не переключайтесь 🍿</div>
</div>
""", "soft")
(HERE / "story-2.html").write_text(html2)
print("ok")
