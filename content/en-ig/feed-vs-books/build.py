"""EN Instagram carousel «Your feed says. The doctors say.» — v3.
Idea shown visually: top = a short-video post from «the feed» (phone-screen card, soft peach video, caption + side icons, MYTH tag);
bottom = «the doctor» = a Miranna summary (blue label, the take, summary card). Calm palette, harmonious type scale:
caption 46 / answer 42 / labels 22-24.
Sources (Miranna library + Nutrition Myths for Women protocol, Miranna Brain):
 2 The Galveston Diet — Dr. Mary Claire Haver (6:53)        3 Women, Food, and Hormones — Dr. Sara Gottfried (6:53)
 4 Ranking 17 Superfoods — Dr. Annette Bosworth (7:54)      5 Debunking Popular Weight Loss Myths — Dr. Gabrielle Lyon et al. (2:42)
 6 Why Do Most Diets Fail? — Dr. Gabrielle Lyon & Dr. Ty Beal (5:29)
python3 build.py && node render.mjs -> slide-NN.png (1080x1350)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, MUTED, BLUE, RED, BG = "#1C2330", "#7C8594", "#2F5BEA", "#E5484D", "#F6F4EF"
VIDEO = ("radial-gradient(70% 60% at 20% 20%,#FBD3C4 0%,transparent 70%),"
         "radial-gradient(60% 60% at 90% 80%,#F2A7A0 0%,transparent 70%),linear-gradient(160deg,#F7C6B5,#E99A95)")
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{BG};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.emo{{font-family:'Noto Color Emoji'}}
.lab{{font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}}
.screen{{position:absolute;border-radius:40px;overflow:hidden;background:{VIDEO};box-shadow:0 24px 50px rgba(120,60,50,.18)}}
.screen:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.18) 0%,transparent 22%,transparent 45%,rgba(0,0,0,.45) 100%)}}
.tabs{{position:absolute;z-index:2;left:0;right:0;top:28px;text-align:center;color:#fff;font-size:24px;font-weight:600}}
.tabs span{{opacity:.7;margin:0 16px}}.tabs b{{border-bottom:3px solid #fff;padding-bottom:6px;margin:0 16px}}
.icons{{position:absolute;z-index:2;right:30px;bottom:70px;display:flex;flex-direction:column;gap:30px;align-items:center;color:#fff;font-size:44px}}
.icons i{{font-style:normal;display:block;text-align:center;line-height:1}}
.btm{{position:absolute;z-index:2;left:40px;right:130px;bottom:52px}}
.handle{{display:flex;margin-bottom:14px;gap:14px;align-items:center;color:#fff;font-size:26px;font-weight:700}}
.handle u{{width:46px;height:46px;border-radius:50%;background:#fff;opacity:.9;display:block}}
.cap{{color:#fff;font-size:46px;font-weight:700;line-height:1.18;text-shadow:0 2px 12px rgba(0,0,0,.25)}}
.bar{{position:absolute;z-index:2;left:40px;right:40px;bottom:26px;height:5px;border-radius:3px;background:rgba(255,255,255,.35)}}
.bar:before{{content:'';position:absolute;left:0;top:0;bottom:0;width:62%;background:#fff;border-radius:3px}}
.tag{{position:absolute;z-index:3;background:{RED};color:#fff;font-size:24px;font-weight:800;letter-spacing:.12em;padding:12px 22px;border-radius:14px;box-shadow:0 10px 20px rgba(229,72,77,.3)}}
.say{{font-size:42px;line-height:1.3;font-weight:600}}
.card{{background:#fff;border-radius:26px;padding:22px;display:flex;gap:26px;align-items:center;box-shadow:0 10px 30px rgba(28,35,48,.07)}}
.thumb{{width:270px;height:152px;border-radius:14px;background-size:cover;background-position:center;flex:none}}
.who{{font-size:26px;line-height:1.35}}
.play{{display:inline-block;margin-top:10px;background:{BLUE};color:#fff;border-radius:999px;padding:8px 18px;font-size:22px;font-weight:700}}
.foot{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:{MUTED};font-weight:500}}
.foot img{{width:40px;height:40px;border-radius:10px}}
"""
TOTAL = 7


def page(n, body):
    foot = (f'<div class="foot"><span>{"Swipe →" if n < TOTAL else "Link in bio"}</span><img src="logo.png">'
            f'<span>{n}/{TOTAL}</span></div>')
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}{foot}</body></html>"


def screen(x, y, w, h, cap, handle="@wellness.trend"):
    return (f'<div class="screen" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="tabs"><span>Following</span><b>For You</b></div>'
            f'<div class="icons"><i>♡</i><i>💬</i><i>↗</i></div>'
            f'<div class="btm"><div class="handle"><u></u>{handle}</div><div class="cap">{cap}</div></div><div class="bar"></div></div>')


def myth(n, k, cap, say, who, title, mins, thumb):
    return page(n, f"""<div class="lab" style="position:absolute;left:64px;top:56px;color:{MUTED}">Your feed says · {k}/5</div>
{screen(64, 100, 952, 560, cap)}
<div class="tag" style="right:44px;top:80px;transform:rotate(4deg)">MYTH</div>
<div style="position:absolute;left:64px;right:64px;top:712px">
 <div class="lab" style="color:{BLUE}">✓ The doctor says</div>
 <div class="say" style="margin-top:16px">{say}</div>
</div>
<div class="card" style="position:absolute;left:64px;right:64px;bottom:110px">
 <div class="thumb" style="background-image:url(covers/{thumb}.jpg)"></div>
 <div class="who"><b>{who}</b><br>{title}<br><span class="play">▶ Listen · {mins}</span></div>
</div>""")


S = {}
S[1] = page(1, f"""<div style="position:absolute;left:64px;right:64px;top:70px">
 <div style="font-family:'Unbounded';font-weight:700;font-size:72px;line-height:1.1;letter-spacing:-.02em">Your feed says.<br><span style="color:{BLUE}">The doctors say.</span></div>
 <div style="font-size:32px;line-height:1.4;color:#4A5262;margin-top:22px">5 popular food rules vs. the books in our library</div>
</div>
{screen(64, 420, 470, 760, "Eat less.<br>Move more. <span class='emo'>🔥</span>")}
<div class="tag" style="left:400px;top:400px;transform:rotate(5deg)">MYTH</div>
<div style="position:absolute;left:510px;top:740px;z-index:4;width:84px;height:84px;border-radius:50%;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);
 display:flex;align-items:center;justify-content:center;font-family:'Unbounded';font-weight:800;font-size:28px">VS</div>
<div style="position:absolute;left:570px;right:64px;top:470px">
 <div class="thumb" style="width:446px;height:251px;background-image:url(covers/i8J5BWkXTiE.jpg);border-radius:20px;box-shadow:0 14px 30px rgba(0,0,0,.12)"></div>
 <div class="thumb" style="width:446px;height:251px;background-image:url(covers/UtDLOnC_plU.jpg);border-radius:20px;box-shadow:0 14px 30px rgba(0,0,0,.12);margin-top:22px"></div>
 <div class="lab" style="color:{BLUE};margin-top:28px">✓ What the doctors say</div>
</div>""")

S[2] = myth(2, 1, "Eat less, move more <span class='emo'>🔥</span>",
            "After 40, change what’s on the plate, not just how much. Count fiber and protein, not calories.",
            "Dr. Mary Claire Haver", "The Galveston Diet", "6:53", "i8J5BWkXTiE")
S[3] = myth(3, 2, "Just do keto. Trust me <span class='emo'>🥑</span>",
            "Strict keto can backfire for women. Find your own carb limit instead of cutting carbs to zero.",
            "Dr. Sara Gottfried", "Women, Food, and Hormones", "6:53", "UtDLOnC_plU")
S[4] = myth(4, 3, "This superfood boosts your metabolism <span class='emo'>✨</span>",
            "Some “healthy” foods spike blood sugar. Judge a food by how long it keeps you full.",
            "Dr. Annette Bosworth", "Ranking 17 Superfoods", "7:54", "m0OzPk0Ll78")
S[5] = myth(5, 4, "Skip breakfast to burn more fat <span class='emo'>⏰</span>",
            "Start the day with protein. For women, muscle is what keeps metabolism going.",
            "Dr. Gabrielle Lyon & guests", "Debunking Weight Loss Myths", "2:42", "hbfQNkmZeZY")
S[6] = myth(6, 5, "You eat clean, so you’re fine <span class='emo'>🥗</span>",
            "Plenty of women feel drained while “eating fine.” Often it’s missing nutrients, not calories.",
            "Dr. Gabrielle Lyon & Dr. Ty Beal", "Why Do Most Diets Fail?", "5:29", "cgZoKVd2SAU")
S[7] = page(7, f"""<div style="position:absolute;left:64px;right:64px;top:110px">
 <div style="font-family:'Unbounded';font-weight:700;font-size:66px;line-height:1.12;letter-spacing:-.02em">Which one did you believe?</div>
 <div style="font-size:32px;line-height:1.45;color:#4A5262;margin-top:22px">No judgment. Tell us the number in the comments.</div>
 <div style="display:flex;gap:16px;margin-top:46px">{''.join(f'<div style="flex:1;background:#fff;border-radius:22px;padding:24px 0;text-align:center;font-size:42px;font-weight:700;color:{RED};box-shadow:0 10px 30px rgba(28,35,48,.06)">{i}</div>' for i in range(1, 6))}</div>
</div>
<div style="position:absolute;left:64px;right:64px;top:640px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">
 {''.join(f'<div class="thumb" style="width:auto;height:170px;background-image:url(covers/{t}.jpg)"></div>' for t in ["i8J5BWkXTiE", "UtDLOnC_plU", "m0OzPk0Ll78"])}
</div>
<div style="position:absolute;left:64px;right:64px;top:850px;background:{BLUE};color:#fff;border-radius:28px;padding:38px 42px">
 <div style="font-size:36px;font-weight:700;line-height:1.3">All 5 summaries are in Miranna.</div>
 <div style="font-size:28px;line-height:1.4;opacity:.85;margin-top:8px">Each one under 8 minutes. Save this for your next grocery run.</div>
</div>""")

for n, h in S.items():
    (D / f"slide-{n:02d}.html").write_text(h)
