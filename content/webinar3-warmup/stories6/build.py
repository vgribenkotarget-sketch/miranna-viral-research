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
      "как научиться получать удовольствие с&nbsp;партнёром, если одной проще?",
      "с&nbsp;игрушкой — за&nbsp;пару минут, без неё — никогда. это нормально?",
      "мне 34, а&nbsp;мне до&nbsp;сих пор стыдно себя трогать",
      "как вообще понять, что мне нравится?"]
cards = "".join(f'<div class="rc"><div class="rt"><div class="rh"><i></i><b></b><em></em></div><p>{q}</p></div><div class="rb">Ответить<span>›</span></div></div>' for q in QS)
html = page("""<style>
.grid{position:absolute;left:70px;right:70px;top:560px;columns:2;column-gap:24px}
.rc{break-inside:avoid;margin-bottom:24px;border-radius:30px;overflow:hidden;border:2px solid #E6E7EC;box-shadow:0 10px 26px rgba(20,21,28,.10);background:#fff}
.rt{padding:24px 26px 26px}
.rh{display:flex;align-items:center;gap:14px;margin-bottom:18px}
.rh i{width:58px;height:58px;border-radius:50%;background:#D9DBE3;filter:blur(1.5px)}
.rh b{flex:1}
.rh em{width:14px;height:14px;border-radius:50%;background:#FF3040}
.rc p{font-size:34px;line-height:1.24;font-weight:700;color:#262626}
.rb{background:#262626;color:#fff;font-size:30px;padding:24px 26px;display:flex;justify-content:space-between}
.rb span{font-size:38px;line-height:.8}
</style>""" + f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div style="font-size:52px;font-weight:800;line-height:1.2">Мы получили ваши вопросы для&nbsp;врача-{SEXOLOG}а</div>
 <div style="font-size:40px;line-height:1.35;margin-top:16px">Спасибо вам за&nbsp;доверие 🤍</div>
</div>
<div class="grid">{cards}</div>
""", "pinkbg")
(HERE / "story-1.html").write_text(html)
html2 = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:420px">
 <div style="font-size:50px;font-weight:700;line-height:1.3">Мы решили добавить тему удовольствия для себя отдельным блоком на&nbsp;нашу следующую онлайн-встречу с&nbsp;врачом-{SEXOLOG}ом.</div>
 <div style="font-size:42px;line-height:1.35;margin-top:30px">Потому что видим: для вас это действительно важно 🤍</div>
</div>
<div class="card abs" style="left:80px;right:80px;top:1120px;background:var(--lime);transform:rotate(-1.5deg)">
 <div class="hand" style="font-size:66px;line-height:1.05">анонс — уже сегодня.<br>не переключайтесь 🍿</div>
</div>
""", "soft")
(HERE / "story-2.html").write_text(html2)
print("ok")
