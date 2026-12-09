"""Картинка к посту Female Founder: первые спикеры новогоднего спешл-шоу. 1080x1350, стиль лендинга."""
import pathlib
D=pathlib.Path(__file__).parent
SP=[("zav.jpg","310% auto;background-position:56% 44%","Оксана Завальная","эндокринолог","СПКЯ теперь PMOS"),
    ("pol.jpg","260% auto;background-position:50% 24%","Полина Шадрова","акушер-гинеколог, к.&nbsp;м.&nbsp;н.","Вакцина от&nbsp;ВПЧ"),
    ("kim.jpg","240% auto;background-position:58% 3%","Екатерина Ким","эндокринолог, к.&nbsp;м.&nbsp;н.","Оземпик и&nbsp;аналоги")]
cards=''.join(f'''<div style="width:300px;background:#fff;border-radius:28px;padding:12px;box-shadow:0 22px 50px rgba(40,40,90,.15);transform:rotate({r}deg)">
 <div style="height:520px;border-radius:18px;background:url({img}) no-repeat;background-size:{pos}"></div>
 <div style="padding:16px 8px 10px"><div style="font:800 25px/1.15 Unbounded;letter-spacing:-.02em">{n.replace(' ','<br>')}</div>
 <div style="font:500 21px/1.3 'Golos Text';color:#5B5E70;margin-top:8px">{role}</div>
 <div style="display:inline-block;margin-top:14px;background:#D4FF3A;border-radius:999px;padding:8px 16px;font:700 20px 'Golos Text'">{t}</div></div></div>''' for (img,pos,n,role,t),r in zip(SP,(-2,1,-1)))
html=f"""<!doctype html><html lang='ru'><head><meta charset='utf-8'><link rel='stylesheet' href='fonts.css'><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#999;font-family:'Golos Text';color:#14151C}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;background:radial-gradient(60% 45% at 90% 80%,rgba(150,180,255,.5),transparent 70%),radial-gradient(55% 40% at 5% 6%,rgba(253,184,246,.5),transparent 70%),#F6F7FF}}
.orn{{position:absolute;top:0;display:flex;flex-direction:column;align-items:center}}.orn i{{display:block;width:2px;background:#C3C7DC}}
.orn b{{display:block;border-radius:50%;margin-top:-2px;box-shadow:inset -7px -9px 16px rgba(20,21,60,.2)}}
</style></head><body><div class="s" id="s">
 <div class="orn" style="left:830px"><i style="height:70px"></i><b style="width:54px;height:54px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),#D4FF3A"></b></div>
 <div class="orn" style="left:940px"><i style="height:140px"></i><b style="width:42px;height:42px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),#3D6AE8"></b></div>
 <div class="orn" style="left:1010px"><i style="height:30px"></i><b style="width:34px;height:34px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.6) 0,transparent 40%),#FDB8F6"></b></div>
 <div style="position:absolute;left:64px;top:70px;font:700 24px Unbounded;color:#2C52C9;letter-spacing:-.01em">Новогоднее спешл-шоу Miranna</div>
 <div style="position:absolute;left:64px;top:130px;font:800 76px/1.03 Unbounded;letter-spacing:-.035em">Первые спикеры<br>уже на&nbsp;сайте</div>
 <img src="sparkles_3d.png" style="position:absolute;left:880px;top:250px;width:120px">
 <div style="position:absolute;left:54px;right:54px;top:390px;display:flex;justify-content:space-between;align-items:flex-start">{cards}</div>
 <div style="position:absolute;left:64px;bottom:70px;display:flex;gap:14px">
  <span style="background:#fff;border-radius:999px;padding:16px 28px;font:700 30px 'Golos Text';box-shadow:0 12px 30px rgba(40,40,90,.12)">17 декабря · 18:30 МСК</span>
  <span style="background:#D4FF3A;border-radius:999px;padding:16px 28px;font:700 30px 'Golos Text'">онлайн, бесплатно</span></div>
</div></body></html>"""
(D/"ff.html").write_text(html)
