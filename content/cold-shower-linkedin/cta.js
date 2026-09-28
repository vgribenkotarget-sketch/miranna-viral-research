// Slide 2: what's already inside Cold Shower + CTA. Same collage style as brief-pink.js.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1350;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');
const BASE = { paper: '#F4F2EE', dot: '#D9D5CE', ink: '#111111', grey: '#6B6B6B' };
const PALETTES = {
  pink: { ...BASE, star: '#F59AC6', hot: '#E8318A', tape: 'rgba(247,229,92,.88)', folder: '#F9C2DC', fresh: '#F59AC6', note: '#FFF3A6' },
  brand: { ...BASE, star: '#3D68E8', hot: '#2F5BE0', tape: 'rgba(139,234,139,.9)', folder: '#E3E9FB', fresh: '#8BEA8B', note: '#E3F8E3' },
};

// Items come from the community materials in the Drive docs (IG stories, carousels) + the two new guides.
const T = {
  en: {
    lang: 'en', pill: 'Cold Shower · Longevity for women', title: ['What’s', 'inside'], sub: 'free, on Telegram', fresh: 'New',
    items: [
      ['Strength Training from Scratch', 'A plan for 2 workouts a week', 1],
      ['Training for a Long and Active Life', '14 slides', 1],
      ['Supplement Evidence Map', '21 supplements, 5 levels of evidence'],
      ['Creatine for Women', '12 pages'],
      ['Nutrition Myths for Women', 'Myths vs. research'],
      ['5 Trackers Compared', 'Apple Watch, Whoop, Oura, Galaxy, Fitbit'],
    ],
    note: ['The best part:', 'real answers from women who’ve been there. HRT, supplements, energy.'],
    cta: 'Join free', ctaSub: 'link in the first comment',
    foot: ['Every source is linked', 'No ads · nothing to sell'],
  },
  ru: {
    lang: 'ru', pill: 'Cold Shower · Холодный душ', title: ['Что', 'внутри'], sub: 'бесплатно, в Telegram', fresh: 'Новое',
    items: [
      ['Силовые с нуля', 'План на 2 тренировки в неделю', 1],
      ['Тренировки для долгой и активной жизни', '14 слайдов', 1],
      ['Supplement Evidence Map', '21 добавка, 5 уровней доказательности'],
      ['Creatine for Women', '12 страниц'],
      ['Nutrition Myths for Women', 'Мифы против исследований'],
      ['Сравнение 5 трекеров', 'Apple Watch, Whoop, Oura, Galaxy, Fitbit'],
    ],
    note: ['Самое ценное:', 'живые ответы женщин, которые уже через это прошли. ГЗТ, добавки, энергия.'],
    cta: 'Вступить бесплатно', ctaSub: 'ссылка в первом комментарии',
    foot: ['У каждого тезиса есть источник', 'Без рекламы и продаж'],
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
.grid{left:64px;right:64px;top:382px;display:grid;grid-template-columns:1fr 1fr;gap:28px 28px}
.f{position:relative;height:138px;padding:30px 26px 0}
.f svg.shape{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.f .in{position:relative}
.f b{display:block;font-weight:700;font-size:25px;line-height:1.15;letter-spacing:-.01em}
.f span{display:block;margin-top:8px;font-size:18px;line-height:1.25;color:${C.grey}}
.new{position:absolute;right:-12px;top:-16px;transform:rotate(8deg);background:${C.ink};color:#fff;font-weight:700;font-size:15px;letter-spacing:.1em;text-transform:uppercase;padding:7px 14px;border-radius:999px}
.note{left:108px;top:896px;width:560px;transform:rotate(-2.5deg);background:${C.note};border:3px solid ${C.ink};padding:22px 28px 24px;box-shadow:10px 10px 0 ${C.ink}}
.note .h{font-family:Hand;font-size:44px;line-height:1}
.note p{margin-top:8px;font-weight:500;font-size:24px;line-height:1.3}
.cta{left:64px;right:64px;top:1116px;display:flex;align-items:center;justify-content:space-between;gap:26px;background:${C.ink};color:#fff;border-radius:22px;padding:24px 34px 24px 38px}
.cta .txt{display:flex;flex-direction:column;gap:6px}
.cta .circ{flex:none;width:76px;height:76px;border-radius:50%;background:${C.star};display:grid;place-items:center}
.cta b{font-family:Head;font-weight:800;font-size:38px;text-transform:uppercase;letter-spacing:-.01em;white-space:nowrap}
.cta span{font-weight:500;font-size:22px;opacity:.75;white-space:nowrap}
.cta svg{flex:none}
.foot{left:64px;right:64px;bottom:40px;display:flex;justify-content:space-between;font-weight:500;font-size:19px;color:${C.grey}}
</style></head><body><div class="dots"></div>
<svg class="abs" style="left:0;top:0" width="${W}" height="${H}">
  <path d="${asterisk(935, 990, 125, 46, 20)}" fill="${C.star}"/>
  <g transform="translate(-9,-9)"><path d="${asterisk(935, 990, 125, 46, 20)}" fill="none" stroke="${C.ink}" stroke-width="3" stroke-linejoin="round"/></g>
  <path d="M 870 78 C 910 74, 960 74, 1010 78 M 990 64 L 1012 78 L 990 92" fill="none" stroke="${C.ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<div class="abs pill">${t.pill}</div>
<h1 class="abs">${t.title.map(s => `<span class="ln">${s}</span>`).join('<br>')}</h1>
<div class="abs tape">${t.sub}</div>
<div class="abs grid">${t.items.map(([n, s, isNew]) => `<div class="f">
  <svg class="shape" viewBox="0 0 462 150" preserveAspectRatio="none"><path d="M3 22 Q3 12 13 12 H140 Q150 12 156 4 Q160 0 168 0 H250 Q258 0 260 8 L262 14 H449 Q459 14 459 24 V137 Q459 147 449 147 H13 Q3 147 3 137 Z" fill="${isNew ? C.fresh : C.folder}" stroke="${C.ink}" stroke-width="3" vector-effect="non-scaling-stroke"/></svg>
  <div class="in"><b>${n}</b><span>${s}</span></div>${isNew ? `<div class="new">${t.fresh}</div>` : ''}</div>`).join('')}</div>
<div class="abs note"><div class="h">${t.note[0]}</div><p>${t.note[1]}</p></div>
<div class="abs cta"><div class="txt"><b>${t.cta}</b><span>${t.ctaSub}</span></div><div class="circ"><svg width="40" height="24" viewBox="0 0 40 24"><path d="M2 12 H36 M25 2 L37 12 L25 22" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<div class="abs foot"><span>${t.foot[0]}</span><span>${t.foot[1]}</span></div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  for (const [pal, k] of [['pink', 'en'], ['brand', 'ru'], ['brand', 'en']]) {
    await page.setContent(html(T[k], PALETTES[pal]));
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(() => {
      const ln = document.querySelector('h1 .ln').getBoundingClientRect(), tape = document.querySelector('.tape');
      tape.style.left = Math.min(ln.right + 36, 1080 - 44 - tape.offsetWidth) + 'px';
      tape.style.top = (ln.top + ln.height / 2 - tape.offsetHeight / 2 + 6) + 'px';
    });
    const box = await page.evaluate(() => {
      const g = (s) => { const b = document.querySelector(s).getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
      const over = [...document.querySelectorAll('.f .in')].filter(e => e.getBoundingClientRect().bottom > e.parentElement.getBoundingClientRect().bottom - 8).length;
      return { h1: g('h1'), tape: g('.tape'), grid: g('.grid'), note: g('.note'), cta: g('.cta'), foot: g('.foot'), folderOverflow: over, ctaOverflow: document.querySelector('.cta').scrollWidth > document.querySelector('.cta').clientWidth };
    });
    console.log(pal, k, JSON.stringify(box));
    await page.screenshot({ path: path.join(__dirname, `cta-${pal}-${k}.png`) });
  }
  await browser.close();
})();
