// "The Brief" cards for the Cold Shower LinkedIn post, light editorial version (EN + RU).
// Design language: design-philosophy.md ("Quiet Protocol").
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1350, M = 88;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');
const C = { paper: '#F5F2EC', ink: '#141B2D', muted: '#8B8E98', rule: '#DAD5CA', accent: '#2C49D0', tint: '#E9ECF8' };

const T = {
  en: {
    lang: 'en', meta: ['Cold Shower', 'Brief No. 01'], title: 'The Brief:', sub: 'Personal Trainer',
    rows: [
      ['Goal', 'Teach me to train on my own'],
      ['Scope', '6 full-body exercises, twice a week'],
      ['Timeline', 'Not “in a month.” Until I’ve&nbsp;got&nbsp;it.'],
      ['Done when', 'I run the program myself while you&nbsp;watch', 'check'],
      ['Out of scope', '<s>Personal records</s><s>Training to failure</s>', 'strike'],
    ],
    foot: ['Summarised by Miranna', 'Cold Shower · Longevity for women'],
  },
  ru: {
    lang: 'ru', meta: ['Cold Shower', 'ТЗ № 01'], title: 'ТЗ:', sub: 'личный тренер',
    rows: [
      ['Задача', 'Научить меня тренироваться самой'],
      ['Объём', '6 упражнений на всё тело,<br>дважды в&nbsp;неделю'],
      ['Сроки', 'Не «за месяц», а пока не&nbsp;освою'],
      ['Приёмка', 'Прохожу программу сама, пока тренер&nbsp;смотрит', 'check'],
      ['Вне задачи', '<s>Рекорды</s><s>Тренировки до отказа</s>', 'strike'],
    ],
    foot: ['Summarised by Miranna', 'Cold Shower · Холодный душ'],
  },
};

const tick = `<svg class="box" viewBox="0 0 44 44"><rect x="1" y="1" width="42" height="42" rx="3" fill="none" stroke="${C.ink}" stroke-width="1.6"/><path d="M11 23.5l7.5 7.5L34 13" fill="none" stroke="${C.accent}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

const html = (t) => `<!doctype html><html lang="${t.lang}"><head><meta charset="utf-8"><style>
@font-face{font-family:Serif;font-weight:300;src:url(data:font/ttf;base64,${font('CormorantGaramond-Light.ttf')})}
@font-face{font-family:Serif;font-weight:300;font-style:italic;src:url(data:font/ttf;base64,${font('CormorantGaramond-LightItalic.ttf')})}
@font-face{font-family:Sans;font-weight:500;src:url(data:font/ttf;base64,${font('Manrope-Medium.ttf')})}
@font-face{font-family:Mono;src:url(data:font/ttf;base64,${font('GeistMono-Regular.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${C.paper};color:${C.ink};position:relative;overflow:hidden}
.grain{position:absolute;inset:0;opacity:.35;mix-blend-mode:multiply}
.page{position:absolute;inset:${M}px ${M}px ${M - 8}px}
.mono{font-family:Mono;letter-spacing:.16em;text-transform:uppercase}
.meta{display:flex;justify-content:space-between;font-size:15px;color:${C.muted};padding-bottom:20px;border-bottom:1px solid ${C.ink}}
.meta b{font-weight:400;color:${C.ink}}
.title{margin-top:76px;font-family:Serif;font-weight:300;line-height:.9;letter-spacing:-.02em}
.title .t1{font-size:168px;display:block}
.title .t2{font-size:92px;font-style:italic;color:${C.accent};display:block;margin-top:6px;letter-spacing:-.01em}
.rows{margin-top:70px;border-top:1px solid ${C.rule}}
.row{display:grid;grid-template-columns:60px 196px 1fr;align-items:baseline;padding:37px 0 36px;border-bottom:1px solid ${C.rule}}
.n{font-size:14px;color:${C.muted}}
.label{font-size:14px;color:${C.muted}}
.val{font-family:Sans;font-weight:500;font-size:32px;line-height:1.28;letter-spacing:-.01em}
.row.check .val{display:flex;justify-content:space-between;align-items:center;gap:32px}
.row.check{background:${C.tint};margin:0 -24px;padding-left:24px;padding-right:24px;grid-template-columns:60px 196px 1fr}
.box{flex:none;width:44px;height:44px}
.row.strike .val{display:flex;gap:40px;flex-wrap:wrap;color:${C.muted}}
.val s{text-decoration:none;background:linear-gradient(${C.accent},${C.accent}) 0 58%/100% 2.5px no-repeat}
.foot{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:space-between;align-items:flex-end;font-size:13px;color:${C.muted};padding-top:18px;border-top:1px solid ${C.ink}}
.foot b{font-weight:400;color:${C.ink}}
</style></head><body>
<svg class="grain" width="${W}" height="${H}"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .42  0 0 0 0 .36  0 0 0 .22 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
<div class="page">
  <div class="meta mono t"><b>${t.meta[0]}</b><span>${t.meta[1]}</span></div>
  <h1 class="title t"><span class="t1">${t.title}</span><span class="t2">${t.sub}</span></h1>
  <div class="rows t">${t.rows.map(([l, v, k], i) => `<div class="row ${k || ''}"><span class="n mono">0${i + 1}</span><span class="label mono">${l}</span><div class="val">${k === 'check' ? `<span>${v}</span>${tick}` : v}</div></div>`).join('')}</div>
  <div class="foot mono t"><span>${t.foot[0]}</span><b>${t.foot[1]}</b></div>
</div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  for (const [k, t] of Object.entries(T)) {
    await page.setContent(html(t));
    await page.evaluate(() => document.fonts.ready);
    const report = await page.evaluate((W) => {
      const r = [...document.querySelectorAll('.t')].map(e => { const b = e.getBoundingClientRect(); return { c: e.className, t: b.top, b: b.bottom, l: b.left, r: b.right, sw: e.scrollWidth > e.clientWidth + 1 }; });
      const issues = [];
      r.forEach(a => { if (a.l < 0 || a.r > W || a.sw) issues.push('out:' + a.c); });
      for (let i = 0; i < r.length - 1; i++) if (r[i].b > r[i + 1].t) issues.push(`overlap:${r[i].c}|${r[i + 1].c}`);
      return { gapBeforeFoot: Math.round(r[3].t - r[2].b), issues };
    }, W);
    console.log(k, JSON.stringify(report));
    await page.screenshot({ path: path.join(__dirname, `brief-card-${k}.png`) });
  }
  await browser.close();
})();
