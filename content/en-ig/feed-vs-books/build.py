"""EN Instagram carousel «Your feed says. The doctors say.» — v2, clean light design (Design Pack / banner-design rules:
max 2 typefaces, readable sizes, one accent, contrast ≥ 4.5:1, content in the central safe zone).
Palette: off-white background, Miranna blue accent, muted coral only for the struck-through myth.
Sources (Miranna library + Nutrition Myths for Women protocol, Miranna Brain):
 2 The Galveston Diet — Dr. Mary Claire Haver (6:53)        3 Women, Food, and Hormones — Dr. Sara Gottfried (6:53)
 4 Ranking 17 Superfoods — Dr. Annette Bosworth (7:54)      5 Debunking Popular Weight Loss Myths — Dr. Gabrielle Lyon et al. (2:42)
 6 Why Do Most Diets Fail? — Dr. Gabrielle Lyon & Dr. Ty Beal (5:29)
python3 build.py && node render.mjs -> slide-NN.png (1080x1350)."""
import pathlib
D = pathlib.Path(__file__).parent
FONTS = (D / "fonts.css").read_text()
INK, MUTED, BLUE, CORAL, BG = "#1C2330", "#7C8594", "#2F5BEA", "#E46A5E", "#F7F6F2"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{BG};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.emo{{font-family:'Noto Color Emoji'}}
.lab{{font-size:24px;font-weight:600;letter-spacing:.14em;text-transform:uppercase}}
.top{{position:absolute;left:96px;right:96px;top:84px;display:flex;justify-content:space-between;align-items:center}}
.top img{{width:48px;height:48px;border-radius:12px}}
.pill{{display:inline-block;background:#E7EDFD;color:{BLUE};border-radius:999px;padding:10px 22px;font-size:22px;font-weight:700;letter-spacing:.1em}}
.myth{{font-family:'Lora',serif;font-style:italic;font-weight:500;font-size:54px;line-height:1.2;color:{MUTED};
 text-decoration:line-through;text-decoration-color:{CORAL};text-decoration-thickness:4px}}
.say{{font-size:46px;line-height:1.3;font-weight:600;color:{INK}}}
.card{{background:#fff;border-radius:28px;padding:26px;display:flex;gap:28px;align-items:center;box-shadow:0 10px 30px rgba(28,35,48,.06)}}
.thumb{{width:300px;height:169px;border-radius:16px;background-size:cover;background-position:center;flex:none}}
.who{{font-size:28px;line-height:1.35}}
.play{{display:inline-block;margin-top:12px;color:{BLUE};font-size:24px;font-weight:700}}
.foot{{position:absolute;left:96px;right:96px;bottom:70px;display:flex;justify-content:space-between;font-size:22px;color:{MUTED};font-weight:500}}
.dots{{display:flex;gap:10px;align-items:center}}.dots i{{width:10px;height:10px;border-radius:50%;background:#D5D9E0;display:block}}.dots i.on{{background:{BLUE};width:28px;border-radius:5px}}
"""
TOTAL = 7


def page(n, body):
    dots = "".join(f'<i class="{"on" if k == n else ""}"></i>' for k in range(1, TOTAL + 1))
    foot = f'<div class="foot"><span>{"Swipe →" if n < TOTAL else "Link in bio"}</span><div class="dots">{dots}</div></div>'
    top = f'<div class="top"><span class="lab" style="color:{MUTED}">Miranna · Fact-check</span><img src="logo.png"></div>'
    return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{top}{body}{foot}</body></html>"


def myth(n, k, claim, say, who, title, mins, thumb):
    return page(n, f"""<div style="position:absolute;left:96px;right:96px;top:200px">
 <span class="pill">MYTH {k} OF 5</span>
 <div class="lab" style="color:{MUTED};margin-top:46px">Your feed says</div>
 <div class="myth" style="margin-top:14px">“{claim}”</div>
 <div style="display:flex;align-items:center;gap:18px;margin:48px 0 40px"><div style="flex:1;height:2px;background:#E2E4E9"></div>
  <div style="width:56px;height:56px;border-radius:50%;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px">↓</div>
  <div style="flex:1;height:2px;background:#E2E4E9"></div></div>
 <div class="lab" style="color:{BLUE}">The doctor says</div>
 <div class="say" style="margin-top:16px">{say}</div>
</div>
<div class="card" style="position:absolute;left:96px;right:96px;bottom:150px">
 <div class="thumb" style="background-image:url(covers/{thumb}.jpg)"></div>
 <div class="who"><b>{who}</b><br>{title}<br><span class="play">▶ Listen · {mins}</span></div>
</div>""")


S = {}
S[1] = page(1, f"""<div style="position:absolute;left:96px;right:96px;top:210px">
 <div style="font-family:'Unbounded';font-weight:700;font-size:76px;line-height:1.1;letter-spacing:-.02em">Your feed says.<br><span style="color:{BLUE}">The doctors say.</span></div>
 <div style="font-size:34px;line-height:1.45;color:#4A5262;margin-top:30px">5 popular food rules, checked against the books and podcasts in our library.</div>
</div>
<div style="position:absolute;left:96px;right:96px;top:690px">
 <div style="background:#fff;border-radius:28px;padding:30px 36px;box-shadow:0 10px 30px rgba(28,35,48,.06);transform:rotate(-1.5deg)">
  <div class="lab" style="color:{MUTED};font-size:20px">Your feed</div>
  <div class="myth" style="font-size:46px;margin-top:8px">“Eat less, move more.”</div></div>
 <div style="background:{BLUE};color:#fff;border-radius:28px;padding:30px 36px;margin:24px 0 0 90px;box-shadow:0 14px 34px rgba(47,91,234,.25);transform:rotate(1deg)">
  <div class="lab" style="font-size:20px;opacity:.8">The doctor</div>
  <div style="font-size:40px;font-weight:600;line-height:1.25;margin-top:8px">Change what’s on the plate, not just how much.</div></div>
</div>
<div style="position:absolute;left:96px;bottom:150px;font-size:28px;color:#4A5262">Guess first: which ones did you believe?</div>""")

S[2] = myth(2, 1, "Eat less, move more.",
            "After 40, change what’s on the plate, not just how much. Count fiber and protein, not calories.",
            "Dr. Mary Claire Haver", "The Galveston Diet", "6:53", "i8J5BWkXTiE")
S[3] = myth(3, 2, "Just do keto.",
            "Strict keto can backfire for women. Find your own carb limit instead of cutting carbs to zero.",
            "Dr. Sara Gottfried", "Women, Food, and Hormones", "6:53", "UtDLOnC_plU")
S[4] = myth(4, 3, "This superfood boosts your metabolism.",
            "Some “healthy” foods spike blood sugar. Judge a food by how long it keeps you full.",
            "Dr. Annette Bosworth", "Ranking 17 Superfoods", "7:54", "m0OzPk0Ll78")
S[5] = myth(5, 4, "Skip breakfast to burn more fat.",
            "Start the day with protein. For women, muscle is what keeps metabolism going.",
            "Dr. Gabrielle Lyon & guests", "Debunking Weight Loss Myths", "2:42", "hbfQNkmZeZY")
S[6] = myth(6, 5, "You eat clean, so you’re fine.",
            "Plenty of women feel drained while “eating fine.” Often it’s missing nutrients, not calories.",
            "Dr. Gabrielle Lyon & Dr. Ty Beal", "Why Do Most Diets Fail?", "5:29", "cgZoKVd2SAU")
S[7] = page(7, f"""<div style="position:absolute;left:96px;right:96px;top:220px">
 <div style="font-family:'Unbounded';font-weight:700;font-size:68px;line-height:1.12;letter-spacing:-.02em">Which one did you believe?</div>
 <div style="font-size:34px;line-height:1.45;color:#4A5262;margin-top:26px">No judgment. Tell us the number in the comments.</div>
 <div style="display:flex;gap:18px;margin-top:56px">{''.join(f'<div style="flex:1;background:#fff;border-radius:22px;padding:26px 0;text-align:center;font-size:44px;font-weight:700;color:{BLUE};box-shadow:0 10px 30px rgba(28,35,48,.06)">{i}</div>' for i in range(1, 6))}</div>
</div>
<div style="position:absolute;left:96px;right:96px;top:800px;background:#E7EDFD;border-radius:28px;padding:40px 44px">
 <div style="font-size:38px;font-weight:600;line-height:1.3">All 5 summaries are in Miranna.</div>
 <div style="font-size:30px;line-height:1.4;color:#4A5262;margin-top:10px">Each one under 8 minutes. Save this for your next grocery run.</div>
</div>""")

for n, h in S.items():
    (D / f"slide-{n:02d}.html").write_text(h)
