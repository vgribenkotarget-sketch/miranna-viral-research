// "Patient Accumulation" cards for the Cold Shower LinkedIn post (EN + RU).
// Ten years of two strength sessions a week, drawn as a field of marks.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1350, M = 80;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');

const C = {
  bg: '#0C1A21', ink: '#EAF3F1', mark: '#CFE7E4', muted: '#6C8990', faint: '#2C444D', warm: '#FF9F73',
};

// ---- the data: 10 years x 52 weeks x 2 sessions --------------------------------
const YEARS = 10, WEEKS = 52, LEARN = 6; // first 6 weeks: learning with a trainer
const off = new Set(['3:29', '3:30', '3:31', '6:0', '6:1', '8:44', '8:45', '8:46', '5:18', '9:25']);
const single = new Set(['1:14', '2:40', '4:8', '4:9', '5:33', '7:21', '7:47', '9:3', '9:36', '2:50']);
const weekState = (y, w) => (off.has(`${y}:${w}`) ? 'off' : single.has(`${y}:${w}`) ? 'single' : 'full');
let total = 0;
for (let y = 0; y < YEARS; y++) for (let w = 0; w < WEEKS; w++) {
  const s = weekState(y, w); total += s === 'full' ? 2 : s === 'single' ? 1 : 0;
}

// ---- geometry -----------------------------------------------------------------
const GX = M + 70, GW = W - M - GX, CW = GW / WEEKS;   // grid x, width, cell width
const GY = 572, RH = 38, DY = 8, R = 2.7;               // grid y, row height, dot spacing, radius

function field() {
  let s = '';
  for (let y = 0; y < YEARS; y++) {
    const cy = GY + y * RH + RH / 2;
    const a = (0.42 + 0.58 * (y / (YEARS - 1))).toFixed(3); // marks brighten with the years
    s += `<text x="${M}" y="${cy + 5}" class="mono axis">${String(y + 1).padStart(2, '0')}</text>`;
    for (let w = 0; w < WEEKS; w++) {
      const cx = GX + w * CW + CW / 2, st = weekState(y, w);
      for (const k of [0, 1]) {
        const dy = k ? DY / 2 : -DY / 2;
        if (y === 0 && w === 0 && k === 0) { s += `<circle cx="${cx}" cy="${cy + dy}" r="${R + 0.6}" fill="${C.warm}"/>`; continue; }
        if (st === 'off' || (st === 'single' && k === 1)) { s += `<circle cx="${cx}" cy="${cy + dy}" r="0.9" fill="${C.faint}"/>`; continue; }
        if (y === 0 && w < LEARN) { s += `<circle cx="${cx}" cy="${cy + dy}" r="${R - 0.35}" fill="none" stroke="${C.mark}" stroke-width="1" opacity="${a}"/>`; continue; }
        s += `<circle cx="${cx}" cy="${cy + dy}" r="${R}" fill="${C.mark}" opacity="${a}"/>`;
      }
    }
  }
  // week axis
  for (const w of [13, 26, 39, 52]) {
    const x = GX + (w - 1) * CW + CW / 2;
    s += `<line x1="${x}" y1="${GY - 14}" x2="${x}" y2="${GY - 6}" stroke="${C.muted}" stroke-width="1"/>`;
    s += `<text x="${x}" y="${GY - 24}" class="mono axis" text-anchor="middle">${w}</text>`;
  }
  return s;
}

// annotation leaders for first and last session
function leaders(t) {
  const fx = GX + CW / 2, fy = GY + RH / 2 - DY / 2;
  const lastY = GY + (YEARS - 1) * RH + RH / 2 + DY / 2, lx = GX + (WEEKS - 1) * CW + CW / 2;
  const n = total.toLocaleString(t.locale);
  return `
  <line x1="${fx}" y1="${fy - 6}" x2="${fx}" y2="${GY - 62}" stroke="${C.warm}" stroke-width="1"/>
  <line x1="${fx}" y1="${GY - 62}" x2="${fx + 16}" y2="${GY - 62}" stroke="${C.warm}" stroke-width="1"/>
  <text x="${fx + 24}" y="${GY - 57}" class="mono note" fill="${C.warm}">${t.first}</text>
  <line x1="${lx}" y1="${lastY + 6}" x2="${lx}" y2="${lastY + 40}" stroke="${C.mark}" stroke-width="1"/>
  <line x1="${lx}" y1="${lastY + 40}" x2="${lx - 16}" y2="${lastY + 40}" stroke="${C.mark}" stroke-width="1"/>
  <text x="${lx - 24}" y="${lastY + 45}" class="mono note" fill="${C.mark}" text-anchor="end">${t.last.replace('{n}', n)}</text>`;
}

const T = {
  en: {
    lang: 'en', locale: 'en-US',
    head: ['Cold Shower · Field notes', 'Fig. 01'],
    line1: 'Learn first.', line2: 'Then repeat for years.',
    axisY: 'Year', axisX: 'Week',
    first: 'Session 01 — with a trainer', last: 'Session {n} — on your own',
    legend: ['Learning with a trainer', 'Strength session', 'A missed week. Then back.'],
    kicker: 'Two new guides in the community',
    guides: ['Strength Training from Scratch', 'Training for a Long and Active Life'],
    cta: 'Free · on Telegram',
    foot: ['Two sessions a week, ten years. Schematic.', 'Summarised by Miranna'],
  },
  ru: {
    lang: 'ru', locale: 'ru-RU',
    head: ['Cold Shower · Полевые заметки', 'Рис. 01'],
    line1: 'Сначала научиться.', line2: 'Потом годами повторять.',
    axisY: 'Год', axisX: 'Неделя',
    first: 'Тренировка 01 — с тренером', last: 'Тренировка {n} — самостоятельно',
    legend: ['Учусь с тренером', 'Силовая тренировка', 'Пропустила неделю. Вернулась.'],
    kicker: 'Два новых гайда в сообществе',
    guides: ['Силовые с нуля', 'Тренировки для долгой и активной жизни'],
    cta: 'Бесплатно · в Telegram',
    foot: ['Две тренировки в неделю, десять лет. Схема.', 'Summarised by Miranna'],
  },
};

const html = (t) => `<!doctype html><html lang="${t.lang}"><head><meta charset="utf-8"><style>
@font-face{font-family:Serif;font-weight:300;src:url(data:font/ttf;base64,${font('CormorantGaramond-Light.ttf')})}
@font-face{font-family:Serif;font-weight:300;font-style:italic;src:url(data:font/ttf;base64,${font('CormorantGaramond-LightItalic.ttf')})}
@font-face{font-family:Mono;src:url(data:font/ttf;base64,${font('GeistMono-Regular.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${C.bg};color:${C.ink};position:relative;overflow:hidden}
.bg{position:absolute;inset:0;background:radial-gradient(120% 70% at 30% 45%, #12262E 0%, ${C.bg} 70%)}
svg{position:absolute;left:0;top:0}
.mono{font-family:Mono;letter-spacing:.14em;text-transform:uppercase}
.axis{font-size:13px;fill:${C.muted}}
.note{font-size:14px;letter-spacing:.1em}
.abs{position:absolute}
.head{left:${M}px;right:${M}px;top:${M}px;display:flex;justify-content:space-between;font-size:15px;color:${C.muted};padding-bottom:22px;border-bottom:1px solid ${C.faint}}
h1{left:${M}px;top:176px;width:${W - 2 * M}px;font-family:Serif;font-weight:300;line-height:.98;letter-spacing:-.01em;color:${C.ink}}
h1 span{display:block;white-space:nowrap}
h1 em{color:${C.mark};font-style:italic}
.axlab{font-size:12px;color:${C.muted}}
.legend{left:${M}px;right:${M}px;top:1006px;display:flex;gap:44px;font-size:13px;color:${C.muted};align-items:center}
.legend i{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:12px;vertical-align:1px}
.guides{left:${M}px;right:${M}px;top:1078px;border-top:1px solid ${C.faint};padding-top:34px;display:flex;justify-content:space-between;align-items:flex-end}
.kick{font-size:13px;color:${C.warm};margin-bottom:14px}
.g{font-family:Serif;font-style:italic;font-weight:300;font-size:36px;line-height:1.12;color:${C.ink}}
.cta{font-size:13px;color:${C.mark};white-space:nowrap;padding-bottom:6px}
.foot{left:${M}px;right:${M}px;bottom:${M - 18}px;display:flex;justify-content:space-between;font-size:12px;color:${C.muted}}
</style></head><body><div class="bg"></div>
<div class="abs head mono t"><span>${t.head[0]}</span><span>${t.head[1]}</span></div>
<h1 class="abs t" id="h1"><span>${t.line1}</span><span><em>${t.line2}</em></span></h1>
<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${field()}${leaders(t)}
  <text x="${M}" y="${GY - 24}" class="mono axis">${t.axisY}</text>
</svg>
<div class="abs legend mono t">
  <span><i style="border:1px solid ${C.mark}"></i>${t.legend[0]}</span>
  <span><i style="background:${C.mark}"></i>${t.legend[1]}</span>
  <span><i style="background:${C.faint};width:4px;height:4px"></i>${t.legend[2]}</span>
</div>
<div class="abs guides t"><div><div class="kick mono">${t.kicker}</div>${t.guides.map(g => `<div class="g">${g}</div>`).join('')}</div><div class="cta mono">${t.cta}</div></div>
<div class="abs foot mono t"><span>${t.foot[0]}</span><span>${t.foot[1]}</span></div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  for (const [k, t] of Object.entries(T)) {
    await page.setContent(html(t));
    await page.evaluate(() => document.fonts.ready);
    // fit the headline to the measure
    await page.evaluate((max) => {
      const h = document.getElementById('h1'); let s = 104;
      h.style.fontSize = s + 'px';
      while ([...h.children].some(c => c.scrollWidth > max) && s > 40) h.style.fontSize = (--s) + 'px';
    }, W - 2 * M);
    // layout check: text blocks inside canvas, no overlaps with each other or the field
    const report = await page.evaluate(({ W, H, fieldTop, fieldBottom }) => {
      const r = [...document.querySelectorAll('.t')].map(e => { const b = e.getBoundingClientRect(); return { c: e.className, t: b.top, b: b.bottom, l: b.left, r: b.right }; });
      const issues = [];
      r.forEach(a => { if (a.l < 0 || a.r > W || a.t < 0 || a.b > H) issues.push('out:' + a.c); });
      for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length; j++) {
        const a = r[i], b = r[j]; if (a.l < b.r && b.l < a.r && a.t < b.b && b.t < a.b) issues.push(`overlap:${a.c}|${b.c}`);
      }
      r.forEach(a => { if (a.t < fieldBottom && a.b > fieldTop) issues.push('field:' + a.c); });
      return { h1: getComputedStyle(document.getElementById('h1')).fontSize, h1bottom: r[1].b, issues };
    }, { W, H, fieldTop: GY - 70, fieldBottom: GY + YEARS * RH + 52 });
    console.log(k, 'sessions', total, JSON.stringify(report));
    await page.screenshot({ path: path.join(__dirname, `cold-shower-card-${k}.png`) });
  }
  await browser.close();
})();
