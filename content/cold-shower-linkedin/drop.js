// Slide 2: explains slide 1 — a new drop of strength guides for complete beginners. Same collage style.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1350;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');
const BASE = { paper: '#F4F2EE', dot: '#D9D5CE', ink: '#111111', grey: '#5E5E5E' };
const PALETTES = {
  pink: { ...BASE, star: '#F59AC6', hot: '#E8318A', tape: 'rgba(247,229,92,.88)', folder: '#F9C2DC', folder2: '#FFF3A6' },
  brand: { ...BASE, star: '#3D68E8', hot: '#2F5BE0', tape: 'rgba(139,234,139,.9)', folder: '#8BEA8B', folder2: '#E3E9FB' },
};

// Sources are the ones cited inside the two guides.
const T = {
  en: {
    lang: 'en', pill: 'Cold Shower · Longevity for women', title: ['New', 'drop'], sub: 'in Cold Shower',
    lead: 'Strength guides for women who’ve never trained in a gym and don’t know where to start.',
    guides: [
      ['Strength Training from Scratch', ['The brief for your trainer (yes, the one from slide 1)', '5 skills to master before you train alone', 'A plan: 2 workouts a week, 35–45 min']],
      ['Training for a Long and Active Life', ['Strength, cardio and rest in one real week', 'A habit for years, not a one-month project']],
    ],
    srcLabel: 'Built on current research and the work of',
    src: ['Stacy Sims', 'Andy Galpin', 'Don Saladino', 'Mike Israetel', 'ACSM', 'WHO', 'Mayo Clinic'],
    cta: 'Join Cold Shower', ctaSub: 'free · link in bio',
    foot: ['Summarised by Miranna', 'Educational content, not medical advice'],
  },
  ru: {
    lang: 'ru', pill: 'Сообщество «Холодный душ»', title: ['Новый', 'дроп'], sub: 'в «Холодном душе»',
    lead: 'Гайды по силовым для женщин, которые ни разу не занимались в&nbsp;зале и не знают, с чего начать.',
    guides: [
      ['Силовые с нуля', ['ТЗ для тренера (да, то самое с первой карточки)', '5 навыков, прежде чем идти в зал одной', 'План: 2 тренировки в неделю по 35–45 минут']],
      ['Тренировки для долгой и активной жизни', ['Силовые, кардио и отдых в одной реальной неделе', 'Привычка на годы, а не проект на месяц']],
    ],
    srcLabel: 'На основе научных данных и работ',
    src: ['Стейси Симс', 'Энди Галпин', 'Дон Саладино', 'Майк Исраэтел', 'ACSM', 'ВОЗ', 'Mayo Clinic'],
    cta: 'Заходите в «Холодный душ»', ctaSub: 'бесплатно · ссылка в шапке профиля',
    foot: ['Summarised by Miranna', 'Образовательный материал, не медицинская рекомендация'],
  },
};

function asterisk(cx, cy, L, w, rot) {
  const pts = [];
  for (let k = 0; k < 6; k++) {
    const a = (rot + k * 60) * Math.PI / 180, p = a + Math.PI / 2, b = a + Math.PI / 6;
    const tx = cx + L * Math.cos(a), ty = cy + L * Math.sin(a);
    pts.push([tx - (w / 2) * Math.cos(p), ty - (w / 2) * Math.sin(p)]);
    pts.push([tx + (w / 2) * Math.cos(p), ty + (w / 2) * Math.sin(p)]);
    pts.push([cx + w * Math.cos(b), cy + w * Math.sin(b)]);
  }
  return pts.map((q, i) => `${i ? 'L' : 'M'}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(' ') + 'Z';
}

const folder = (fill) => `<svg class="shape" viewBox="0 0 952 200" preserveAspectRatio="none"><path d="M3 22 Q3 12 13 12 H200 Q210 12 216 4 Q220 0 228 0 H330 Q338 0 340 8 L342 14 H939 Q949 14 949 24 V187 Q949 197 939 197 H13 Q3 197 3 187 Z" fill="${fill}" stroke="#111" stroke-width="3" vector-effect="non-scaling-stroke"/></svg>`;

const html = (t, C) => `<!doctype html><html lang="${t.lang}"><head><meta charset="utf-8"><style>
@font-face{font-family:Head;src:url(data:font/ttf;base64,${font('Unbounded-800.ttf')})}
@font-face{font-family:Hand;src:url(data:font/ttf;base64,${font('Caveat-700.ttf')})}
@font-face{font-family:Body;font-weight:500;src:url(data:font/ttf;base64,${font('Onest-500.ttf')})}
@font-face{font-family:Body;font-weight:700;src:url(data:font/ttf;base64,${font('Onest-700.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${C.paper};color:${C.ink};position:relative;overflow:hidden;font-family:Body}
.dots{position:absolute;inset:0;background-image:radial-gradient(${C.dot} 1.6px, transparent 1.8px);background-size:22px 22px;background-position:11px 11px}
.abs{position:absolute}
.pill{left:64px;top:52px;font-weight:500;font-size:22px;padding:8px 18px;border-radius:999px;background:rgba(17,17,17,.06)}
h1{left:64px;top:118px;font-family:Head;font-weight:800;text-transform:uppercase;line-height:.98;letter-spacing:-.02em;font-size:112px}
.tape{left:560px;top:150px;transform:rotate(-4deg);background:${C.tape};padding:2px 26px 8px;font-family:Hand;font-size:58px;line-height:1;white-space:nowrap;clip-path:polygon(1% 6%,4% 0,97% 3%,100% 12%,98% 94%,95% 100%,3% 97%,0 88%)}
.lead{left:64px;right:64px;top:0;font-weight:700;font-size:34px;line-height:1.25;letter-spacing:-.01em}
.guides{left:64px;right:64px;top:0;display:flex;flex-direction:column;gap:26px}
.f{position:relative;padding:34px 34px 26px}
.f svg.shape{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.f .in{position:relative}
.f b{display:block;font-weight:700;font-size:30px;line-height:1.15;letter-spacing:-.01em;margin-bottom:12px}
.f li{list-style:none;position:relative;padding-left:26px;font-weight:500;font-size:22px;line-height:1.35;margin-top:4px}
.f li::before{content:'→';position:absolute;left:0;top:0}
.new{position:absolute;right:-10px;top:-18px;transform:rotate(7deg);background:${C.ink};color:#fff;font-weight:700;font-size:15px;letter-spacing:.1em;text-transform:uppercase;padding:7px 14px;border-radius:999px}
.src{left:64px;right:64px;top:0}
.src .l{font-weight:700;font-size:16px;letter-spacing:.1em;text-transform:uppercase;color:${C.hot};margin-bottom:14px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{border:2.5px solid ${C.ink};border-radius:999px;padding:6px 16px;font-weight:500;font-size:20px;background:#fff}
.cta{left:64px;right:64px;top:1116px;display:flex;align-items:center;justify-content:space-between;gap:26px;background:${C.ink};color:#fff;border-radius:22px;padding:24px 34px 24px 38px}
.cta .txt{display:flex;flex-direction:column;gap:6px}
.cta b{font-family:Head;font-weight:800;font-size:34px;text-transform:uppercase;letter-spacing:-.01em;white-space:nowrap}
.cta span{font-weight:500;font-size:22px;opacity:.75;white-space:nowrap}
.cta .circ{flex:none;width:76px;height:76px;border-radius:50%;background:${C.star};display:grid;place-items:center}
.foot{left:64px;right:64px;bottom:40px;display:flex;justify-content:space-between;font-weight:500;font-size:18px;color:${C.grey}}
</style></head><body><div class="dots"></div>
<svg class="abs" style="left:0;top:0" width="${W}" height="${H}">
  <path d="${asterisk(1005, 1068, 52, 21, 16)}" fill="${C.star}"/>
  <g transform="translate(-6,-6)"><path d="${asterisk(1005, 1068, 52, 21, 16)}" fill="none" stroke="${C.ink}" stroke-width="3" stroke-linejoin="round"/></g>
  <path d="M 870 78 C 910 74, 960 74, 1010 78 M 990 64 L 1012 78 L 990 92" fill="none" stroke="${C.ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<div class="abs pill">${t.pill}</div>
<h1 class="abs">${t.title.map(s => `<span class="ln">${s}</span>`).join('<br>')}</h1>
<div class="abs tape">${t.sub}</div>
<div class="abs lead">${t.lead}</div>
<div class="abs guides">${t.guides.map(([n, items], i) => `<div class="f">${folder(i ? C.folder2 : C.folder)}<div class="in"><b>${n}</b><ul>${items.map(x => `<li>${x}</li>`).join('')}</ul></div><div class="new">${t.lang === 'ru' ? 'Новое' : 'New'}</div></div>`).join('')}</div>
<div class="abs src"><div class="l">${t.srcLabel}</div><div class="chips">${t.src.map(s => `<span>${s}</span>`).join('')}</div></div>
<div class="abs cta"><div class="txt"><b>${t.cta}</b><span>${t.ctaSub}</span></div><div class="circ"><svg width="40" height="24" viewBox="0 0 40 24"><path d="M2 12 H36 M25 2 L37 12 L25 22" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<div class="abs foot"><span>${t.foot[0]}</span><span>${t.foot[1]}</span></div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  for (const [pal, k] of [['brand', 'ru'], ['pink', 'en'], ['brand', 'en']]) {
    await page.setContent(html(T[k], PALETTES[pal]));
    await page.evaluate(() => document.fonts.ready);
    // flow layout: tape next to line 1; lead, guides, sources stacked; everything must end above the CTA
    const box = await page.evaluate(() => {
      const q = (s) => document.querySelector(s);
      const lns = [...document.querySelectorAll('h1 .ln')].map(e => e.getBoundingClientRect()); const ln = lns.reduce((a, b) => (b.right < a.right ? b : a)); const tape = q('.tape');
      tape.style.left = Math.min(ln.right + 36, 1080 - 44 - tape.offsetWidth) + 'px';
      tape.style.top = (ln.top + ln.height / 2 - tape.offsetHeight / 2 + 6) + 'px';
      let y = q('h1').getBoundingClientRect().bottom + 30;
      for (const [s, gap] of [['.lead', 34], ['.guides', 34], ['.src', 0]]) { q(s).style.top = y + 'px'; y = q(s).getBoundingClientRect().bottom + gap; }
      const ctaTop = q('.cta').getBoundingClientRect().top;
      return { contentBottom: Math.round(y), ctaTop: Math.round(ctaTop), fits: y < ctaTop - 24, tapeRight: Math.round(tape.getBoundingClientRect().right) };
    });
    console.log(pal, k, JSON.stringify(box));
    await page.screenshot({ path: path.join(__dirname, `drop-${pal}-${k}.png`) });
  }
  await browser.close();
})();
