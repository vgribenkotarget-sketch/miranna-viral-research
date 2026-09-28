// "The Brief" cards, playful collage style: dot-grid paper, pink asterisk, tape, sticker sheet (EN + RU).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1350;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');
const BASE = { paper: '#F4F2EE', dot: '#D9D5CE', ink: '#111111', grey: '#8C8C8C' };
// pink = the reference look; brand = Miranna colors from the guides (blue #3D68E8, green #8BEA8B)
const PALETTES = {
  pink: { ...BASE, star: '#F59AC6', shadow: '#F59AC6', hot: '#E8318A', tape: 'rgba(247,229,92,.88)', folder: '#F59AC6', folderTab: '#E8318A' },
  brand: { ...BASE, star: '#3D68E8', shadow: '#8BEA8B', hot: '#2F5BE0', tape: 'rgba(139,234,139,.9)', folder: '#8BEA8B', folderTab: '#3D68E8' },
};
let C = PALETTES.pink;

const T = {
  en: {
    lang: 'en', handle: 'Cold Shower', num: 'Brief No. 01', title: 'The Brief:', sub: 'Personal Trainer', titleSize: 132,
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
    lang: 'ru', handle: 'Холодный душ', num: 'ТЗ № 01', title: 'ТЗ:', sub: 'личный тренер', titleSize: 190,
    rows: [
      ['Задача', 'Научить меня тренироваться самой'],
      ['Объём', '6 упражнений на всё тело,<br>дважды в&nbsp;неделю'],
      ['Сроки', 'Не «за месяц», а пока не&nbsp;освою'],
      ['Приёмка', 'Прохожу программу сама, пока тренер&nbsp;смотрит', 'check'],
      ['Вне задачи', '<s>Рекорды</s><s>Тренировки до отказа</s>', 'strike'],
    ],
    foot: ['Summarised by Miranna', 'Сообщество «Холодный душ»'],
  },
};

// six-armed asterisk as one clean polygon
function asterisk(cx, cy, L, w, rot) {
  const pts = [];
  for (let k = 0; k < 6; k++) {
    const a = (rot + k * 60) * Math.PI / 180, p = a + Math.PI / 2, b = a + Math.PI / 6;
    const tx = cx + L * Math.cos(a), ty = cy + L * Math.sin(a);
    const slant = 0; // arms cut on a slant, like a hand-cut sticker
    pts.push([tx - (w / 2) * Math.cos(p) - slant * Math.cos(a), ty - (w / 2) * Math.sin(p) - slant * Math.sin(a)]);
    pts.push([tx + (w / 2) * Math.cos(p), ty + (w / 2) * Math.sin(p)]);
    pts.push([cx + w * Math.cos(b), cy + w * Math.sin(b)]);
  }
  // reorder so each arm is: inner(prev) -> tip corner A -> tip corner B -> inner
  const d = pts.map((q, i) => `${i ? 'L' : 'M'}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(' ') + 'Z';
  return d;
}

const check = () => `<svg class="tick" viewBox="0 0 80 70"><path d="M6 40 C 16 46, 22 54, 28 62 C 40 38, 56 18, 76 6" fill="none" stroke="${C.hot}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

const html = (t) => `<!doctype html><html lang="${t.lang}"><head><meta charset="utf-8"><style>
@font-face{font-family:Head;src:url(data:font/ttf;base64,${font('Unbounded-800.ttf')})}
@font-face{font-family:Hand;src:url(data:font/ttf;base64,${font('Caveat-700.ttf')})}
@font-face{font-family:Body;font-weight:500;src:url(data:font/ttf;base64,${font('Onest-500.ttf')})}
@font-face{font-family:Body;font-weight:700;src:url(data:font/ttf;base64,${font('Onest-700.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${C.paper};color:${C.ink};position:relative;overflow:hidden;font-family:Body}
.dots{position:absolute;inset:0;background-image:radial-gradient(${C.dot} 1.6px, transparent 1.8px);background-size:22px 22px;background-position:11px 11px}
.abs{position:absolute}
.pill{left:64px;top:52px;font-weight:500;font-size:22px;padding:8px 18px;border-radius:999px;background:rgba(17,17,17,.06)}
.num{right:64px;top:60px;font-weight:700;font-size:20px;letter-spacing:.08em;text-transform:uppercase}
h1{left:0;right:0;top:118px;text-align:center;font-family:Head;font-weight:800;text-transform:uppercase;line-height:1;letter-spacing:-.02em;font-size:${t.titleSize}px}
.tape{left:50%;top:${t.lang === 'ru' ? 318 : 262}px;transform:translateX(-18%) rotate(-5deg);background:${C.tape};padding:2px 30px 8px;font-family:Hand;font-size:70px;line-height:1;white-space:nowrap;clip-path:polygon(1% 6%,4% 0,97% 3%,100% 12%,98% 94%,95% 100%,3% 97%,0 88%)}
.sheet-wrap{left:108px;top:${t.lang === 'ru' ? 470 : 430}px;width:864px;transform:rotate(-1.6deg)}
.shadow{position:absolute;inset:0;transform:translate(16px,16px);background:${C.shadow};border:3px solid ${C.ink};border-radius:6px}
.sheet{position:relative;background:#fff;border:3px solid ${C.ink};border-radius:6px;padding:46px 52px 34px}
.row{display:grid;grid-template-columns:200px 1fr;align-items:baseline;padding:30px 0;border-bottom:2px dashed #CFCBC4}
.row:last-child{border-bottom:none}
.label{font-weight:700;font-size:17px;letter-spacing:.1em;text-transform:uppercase;color:${C.hot}}
.val{font-weight:500;font-size:31px;line-height:1.25;letter-spacing:-.01em}
.row.check .val{display:flex;justify-content:space-between;align-items:center;gap:20px}
.tick{flex:none;width:70px;height:62px;margin-right:-8px}
.row.strike .val{display:flex;gap:34px;flex-wrap:wrap;color:${C.grey}}
.val s{text-decoration:none;position:relative}
.val s::after{content:'';position:absolute;left:-6px;right:-6px;top:52%;height:5px;border-radius:5px;background:${C.hot};transform:rotate(-2deg)}
.clip{left:470px;top:${t.lang === 'ru' ? 418 : 378}px;width:64px;height:130px;transform:rotate(8deg)}
.foot{left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-weight:500;font-size:20px}
.foot span:first-child{color:#6b6b6b}
</style></head><body><div class="dots"></div>
<svg class="abs" style="left:0;top:0" width="${W}" height="${H}">
  <path d="${asterisk(975, 500, 250, 92, 14)}" fill="${C.star}"/>
  <g transform="translate(-12,-12)"><path d="${asterisk(975, 500, 250, 92, 14)}" fill="none" stroke="${C.ink}" stroke-width="3" stroke-linejoin="round"/></g>
  <path d="${asterisk(118, 1178, 84, 32, -10)}" fill="${C.star}"/>
  <g transform="translate(-7,-7)"><path d="${asterisk(118, 1178, 84, 32, -10)}" fill="none" stroke="${C.ink}" stroke-width="2.5" stroke-linejoin="round"/></g>
  <path d="M 870 78 C 910 74, 960 74, 1010 78 M 990 64 L 1012 78 L 990 92" fill="none" stroke="${C.ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" transform="translate(0,0)"/>
</svg>
<div class="abs pill">${t.handle} · ${t.num}</div>
<h1 class="abs">${t.title}</h1>
<div class="abs tape">${t.sub}</div>
<div class="abs sheet-wrap"><div class="shadow"></div><div class="sheet">
${t.rows.map(([l, v, k]) => `<div class="row ${k || ''}"><span class="label">${l}</span><div class="val">${k === 'check' ? `<span>${v}</span>${check()}` : v}</div></div>`).join('')}
</div></div>
<svg class="abs clip" viewBox="0 0 64 130"><path d="M44 30 V104 a14 14 0 0 1 -28 0 V20 a10 10 0 0 1 20 0 V96 a4 4 0 0 1 -8 0 V34" fill="none" stroke="#9A9A9A" stroke-width="5" stroke-linecap="round"/></svg>
<div class="abs foot"><span>${t.foot[0]}</span><span>${t.foot[1]}</span></div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  const jobs = [['pink', 'en'], ['pink', 'ru'], ['brand', 'ru'], ['brand', 'en']];
  for (const [pal, k] of jobs) {
    C = PALETTES[pal]; const t = T[k];
    await page.setContent(html(t));
    await page.evaluate(() => document.fonts.ready);
    const box = await page.evaluate(() => {
      const g = (s) => { const b = document.querySelector(s).getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
      return { h1: g('h1'), tape: g('.tape'), sheet: g('.sheet-wrap'), foot: g('.foot') };
    });
    console.log(k, JSON.stringify(box));
    await page.screenshot({ path: path.join(__dirname, `brief-${pal}-${k}.png`) });
  }
  await browser.close();
})();
