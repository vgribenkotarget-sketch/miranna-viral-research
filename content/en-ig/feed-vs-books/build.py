"""EN Instagram carousel «Your feed says. The doctors say.» — 5 viral food rules vs. summaries in the Miranna library.
Each slide: a generic «feed» post (top, dark, phone-video style) stamped NOT QUITE, and the expert's take (bottom) with the Miranna summary card.
Sources (Miranna library + Nutrition Myths for Women protocol, Miranna Brain):
 2 The Galveston Diet — Dr. Mary Claire Haver (6:53)        3 Women, Food, and Hormones — Dr. Sara Gottfried (6:53)
 4 Ranking 17 Superfoods — Dr. Annette Bosworth (7:54)      5 Debunking Popular Weight Loss Myths — Dr. Gabrielle Lyon et al. (2:42)
 6 Why Do Most Diets Fail? — Dr. Gabrielle Lyon & Dr. Ty Beal (5:29)
python3 build.py && node render.mjs -> slide-NN.png (1080x1350)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, CREAM, RED, GREEN = "#17151A", "#F7F2EA", "#FF3B4E", "#16A36A"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.emo{{font-family:'Noto Color Emoji'}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.04}}
.mono{{font-family:'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase}}
.feed{{position:absolute;left:0;right:0;top:0;height:640px;overflow:hidden;
 background:radial-gradient(60% 70% at 25% 30%,#FF5E9C 0%,transparent 60%),radial-gradient(60% 70% at 85% 70%,#6D5BFF 0%,transparent 60%),#1A1026}}
.feed:after{{content:'';position:absolute;inset:0;background:linear-gradient(transparent 40%,rgba(0,0,0,.55))}}
.user{{position:absolute;left:440px;bottom:60px;z-index:2;color:#fff;font-size:28px;font-weight:600;display:flex;gap:16px;align-items:center}}
.user i{{width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,#FFD25E,#FF5E9C);display:block}}
.side{{position:absolute;right:52px;bottom:70px;z-index:2;display:flex;flex-direction:column;gap:30px;font-size:52px;color:#fff;text-align:center}}
.cap{{position:absolute;left:64px;right:180px;top:150px;z-index:2;font-family:'Unbounded';font-weight:800;font-size:76px;line-height:1.08;color:#fff;
 text-shadow:0 4px 0 #000,0 -2px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 10px 30px rgba(0,0,0,.4)}}
.stamp{{position:absolute;z-index:3;right:70px;top:120px;color:{RED};border:8px solid {RED};border-radius:18px;padding:10px 26px;
 font-family:'Unbounded';font-weight:800;font-size:46px;letter-spacing:.06em;transform:rotate(9deg);background:rgba(255,255,255,.92)}}
.tag{{position:absolute;z-index:2;left:64px;top:62px;color:#fff;font-size:24px;opacity:.85}}
.doc{{position:absolute;left:64px;right:64px;top:690px}}
.doc .lab{{color:{GREEN};font-size:24px;font-weight:700}}
.say{{font-family:'Unbounded';font-weight:700;font-size:54px;line-height:1.12;letter-spacing:-.02em;margin-top:18px}}
.row{{display:flex;gap:28px;align-items:center;margin-top:40px}}
.thumb{{width:400px;height:225px;border-radius:22px;background-size:cover;background-position:center;box-shadow:0 16px 34px rgba(0,0,0,.16);flex:none}}
.meta{{font-size:30px;line-height:1.3;color:#4A4550}}
.play{{display:inline-flex;gap:12px;align-items:center;margin-top:16px;background:{INK};color:#fff;border-radius:999px;padding:12px 24px;font-size:26px;font-weight:600}}
.foot{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:#8A8490}}
.foot img{{width:44px;height:44px;border-radius:10px}}
"""


def page(n, body, total=7):
    foot = (f'<div class="foot"><span class="mono">{"swipe →" if n < total else "link in bio"}</span>'
            f'<img src="logo.png"><span class="mono">{n}/{total}</span></div>')
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{body}{foot}</body></html>"


def myth(n, k, cap, say, who, title, mins, thumb):
    return page(n, f"""<div class="feed">
 <div class="tag mono">Your feed · rule {k} of 5</div>
 <div class="cap">{cap}</div>
 <div class="side"><span>♡</span><span>💬</span><span>↗</span></div>
 <div class="user"><i></i>@your.feed · viral</div>
</div>
<div class="stamp" style="right:auto;left:64px;top:440px;transform:rotate(-7deg)">NOT QUITE</div>
<div class="doc">
 <div class="lab mono">✓ What the doctor says</div>
 <div class="say">{say}</div>
 <div class="row"><div class="thumb" style="background-image:url(covers/{thumb}.jpg)"></div>
  <div><div class="meta"><b>{who}</b><br>{title}</div><div class="play">▶ {mins} in Miranna</div></div></div>
</div>""")


S = {}
S[1] = page(1, f"""<div style="position:absolute;left:64px;right:64px;top:90px">
 <div class="mono" style="font-size:24px;color:#8A8490">Miranna · fact-check</div>
 <div class="h" style="font-size:96px;margin-top:22px">Your feed says.<br><span style="color:{GREEN}">The doctors say.</span></div>
 <div style="font-size:38px;line-height:1.35;margin-top:28px;color:#4A4550">5 viral food rules, checked against the books and podcasts in our library</div>
</div>
<div style="position:absolute;left:90px;top:640px;width:430px;height:620px;border-radius:48px;overflow:hidden;transform:rotate(-5deg);box-shadow:0 30px 60px rgba(0,0,0,.25);
 background:radial-gradient(60% 70% at 25% 30%,#FF5E9C 0%,transparent 60%),radial-gradient(60% 70% at 85% 70%,#6D5BFF 0%,transparent 60%),#1A1026">
 <div style="position:absolute;left:36px;right:36px;top:120px;font-family:'Unbounded';font-weight:800;font-size:56px;line-height:1.1;color:#fff;
  text-shadow:0 4px 0 #000,3px 0 0 #000,-3px 0 0 #000">EAT LESS.<br>MOVE MORE. <span class="emo">🔥</span></div>
 <div style="position:absolute;left:36px;bottom:40px;color:#fff;font-size:24px;font-weight:600">@your.feed</div>
</div>
<div class="stamp" style="right:auto;left:330px;top:1010px;font-size:40px">NOT QUITE</div>
<div style="position:absolute;right:70px;top:700px;width:420px">
 <div class="thumb" style="width:420px;height:236px;background-image:url(covers/i8J5BWkXTiE.jpg);transform:rotate(3deg)"></div>
 <div class="thumb" style="width:420px;height:236px;background-image:url(covers/UtDLOnC_plU.jpg);transform:rotate(-2deg);margin-top:-40px"></div>
</div>
<div style="position:absolute;right:70px;top:1180px;font-family:'Caveat';font-weight:600;font-size:52px;color:{RED};transform:rotate(-3deg)">guess before you swipe →</div>""")

S[2] = myth(2, 1, "Eat less,<br>move more <span class='emo'>🔥</span>",
            "After 40, change what’s on the plate, not just how much. Count fiber and protein, not calories.",
            "Dr. Mary Claire Haver", "The Galveston Diet", "6:53", "i8J5BWkXTiE")
S[3] = myth(3, 2, "Just do keto.<br>Trust me <span class='emo'>🥑</span>",
            "Strict keto can backfire for women. Find your own carb limit instead of cutting carbs to zero.",
            "Dr. Sara Gottfried", "Women, Food, and Hormones", "6:53", "UtDLOnC_plU")
S[4] = myth(4, 3, "This superfood boosts your metabolism <span class='emo'>✨</span>",
            "Some “healthy” foods spike blood sugar. Judge a food by how long it keeps you full, not by its halo.",
            "Dr. Annette Bosworth", "Ranking 17 Superfoods", "7:54", "m0OzPk0Ll78")
S[5] = myth(5, 4, "Skip breakfast. Burn more fat <span class='emo'>⏰</span>",
            "Start the day with protein. For women, muscle is what keeps metabolism going.",
            "Dr. Gabrielle Lyon & guests", "Debunking Weight Loss Myths", "2:42", "hbfQNkmZeZY")
S[6] = myth(6, 5, "You eat clean, so you’re fine <span class='emo'>🥗</span>",
            "Plenty of women feel drained while “eating fine.” Often it’s missing nutrients, not calories.",
            "Dr. Gabrielle Lyon & Dr. Ty Beal", "Why Do Most Diets Fail?", "5:29", "cgZoKVd2SAU")
S[7] = page(7, f"""<div style="position:absolute;left:64px;right:64px;top:110px">
 <div class="h" style="font-size:88px">Which one did you believe?</div>
 <div style="font-size:40px;line-height:1.35;margin-top:30px;color:#4A4550">No judgment. We’ve all been there.</div>
</div>
<div style="position:absolute;left:64px;right:64px;top:520px;display:grid;grid-template-columns:repeat(5,1fr);gap:16px">
 {''.join(f'<div style="background:#fff;border-radius:24px;padding:26px 0;text-align:center;box-shadow:0 10px 24px rgba(0,0,0,.07)"><div class="h" style="font-size:64px;color:{RED}">{i}</div></div>' for i in range(1, 6))}
</div>
<div style="position:absolute;left:64px;right:64px;top:720px;font-family:'Caveat';font-weight:600;font-size:64px;color:{RED};transform:rotate(-2deg)">comment the number <span class="emo">👇</span></div>
<div style="position:absolute;left:64px;right:64px;top:900px;background:{INK};color:#fff;border-radius:36px;padding:44px 48px">
 <div style="font-size:40px;font-weight:700;line-height:1.3">All 5 summaries are in Miranna. Each one under 8 minutes.</div>
 <div style="font-size:30px;margin-top:14px;opacity:.75">Save this for your next grocery run.</div>
</div>""")

for n, h in S.items():
    (D / f"slide-{n:02d}.html").write_text(h)
