// Cold Shower — RU Instagram stories (1080x1920) in the Miranna feed style.
// Safe zones: top ~250px (profile bar) and bottom ~270px (reply bar) stay free of key content.
// Story 2 leaves room for the link sticker, which is added in the Instagram app.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1920, SAFE_TOP = 250, SAFE_BOTTOM = H - 270;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');
const C = { bg: '#F2F4F9', ink: '#141826', grey: '#6B7182', blue: '#3D5BF2', blueSoft: '#E3E8FD', lime: '#D7F55B', line: '#E7EAF2' };

const brief = {
  label: 'Холодный душ · ТЗ № 01', title: 'ТЗ:', script: 'личный тренер',
  rows: [
    ['Задача', 'Научить меня тренироваться самой'],
    ['Объём', '6 упражнений на всё тело,<br>дважды в&nbsp;неделю'],
    ['Сроки', 'Не «за месяц», а пока не&nbsp;освою'],
    ['Приёмка', 'Прохожу программу сама, пока тренер&nbsp;смотрит', 'check'],
    ['Вне задачи', '<s>Рекорды</s><s>Тренировки до отказа</s>', 'strike'],
  ],
  foot: 'Summarised by Miranna',
};
const drop = {
  label: 'Сообщество «Холодный душ»', title: 'Новый дроп', script: 'в «Холодном душе»',
  lead: 'Гайды по силовым для женщин, которые ни разу не занимались в&nbsp;зале и не знают, с чего начать.',
  guides: [
    ['Силовые с нуля', ['ТЗ для тренера (да, то самое с прошлой сторис)', '5 навыков, прежде чем идти в зал одной', 'План: 2 тренировки в неделю по 35–45 минут']],
    ['Тренировки для долгой и активной жизни', ['Силовые, кардио и отдых в одной реальной неделе', 'Привычка на годы, а не проект на месяц']],
  ],
  srcLabel: 'На основе научных данных и работ',
  src: ['Стейси Симс', 'Энди Галпин', 'Дон Саладино', 'Майк Исраэтел', 'ACSM', 'ВОЗ', 'Mayo Clinic'],
  cta: 'Заходите в «Холодный душ»', ctaSub: 'Бесплатно · жмите на ссылку ниже',
  foot: 'Образовательный материал, не медицинская рекомендация',
};

function steps() {
  const s = 48, n = 4; let r = '';
  for (let i = 0; i < n; i++) r += `<rect x="${W - (i + 1) * s}" y="0" width="${s}" height="${(n - i) * s + 120}" fill="${C.blue}"/>`;
  r += `<rect x="${W - 2 * s}" y="${2 * s + 120}" width="${s}" height="${s}" fill="${C.blueSoft}"/><rect x="${W - s}" y="${3 * s + 120}" width="${s}" height="${s}" fill="${C.lime}"/>`;
  return `<svg class="abs" style="left:0;top:0" width="${W}" height="${H}">${r}</svg>`;
}

const head = () => `<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>
@font-face{font-family:Sans;font-weight:500;src:url(data:font/ttf;base64,${font('Manrope-Medium.ttf')})}
@font-face{font-family:Sans;font-weight:600;src:url(data:font/ttf;base64,${font('Manrope-SemiBold.ttf')})}
@font-face{font-family:Sans;font-weight:800;src:url(data:font/ttf;base64,${font('Manrope-ExtraBold.ttf')})}
@font-face{font-family:Hand;src:url(data:font/ttf;base64,${font('Caveat-700.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${C.bg};color:${C.ink};position:relative;overflow:hidden;font-family:Sans}
.abs{position:absolute}
.label{left:72px;top:${SAFE_TOP}px;font-weight:600;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:${C.blue};display:flex;align-items:center;gap:14px}
.label::before{content:'';width:12px;height:12px;border-radius:50%;background:${C.blue}}
h1{left:66px;top:${SAFE_TOP + 44}px;font-weight:800;letter-spacing:-.035em;line-height:1;white-space:nowrap}
.script{font-family:Hand;color:${C.blue};line-height:1;white-space:nowrap;paint-order:stroke fill;-webkit-text-stroke:16px #fff;text-shadow:0 10px 24px rgba(61,91,242,.18);transform:rotate(-4deg);transform-origin:left center}
.card{background:#fff;border-radius:36px;box-shadow:0 24px 60px rgba(28,44,110,.10),0 2px 6px rgba(28,44,110,.05)}
.flow{left:72px;right:72px;top:0}
.foot{left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:500;font-size:22px;color:${C.grey}}
.foot b{font-weight:800;font-size:28px;letter-spacing:-.02em;color:${C.blue}}
s{text-decoration:none;position:relative}
s::after{content:'';position:absolute;left:-5px;right:-5px;top:54%;height:4px;border-radius:4px;background:${C.blue};transform:rotate(-2deg)}
</style></head><body>${steps()}`;

const story1 = () => head() + `<style>
h1{font-size:230px}
.script{left:420px;top:${SAFE_TOP + 172}px;font-size:106px}
.sheet{padding:30px 56px}
.row{display:grid;grid-template-columns:220px 1fr;align-items:baseline;padding:46px 0;border-bottom:2px solid ${C.line}}
.row:last-child{border-bottom:none}
.k{font-weight:800;font-size:19px;letter-spacing:.12em;text-transform:uppercase;color:${C.blue}}
.v{font-weight:600;font-size:36px;line-height:1.28;letter-spacing:-.015em}
.row.check{background:${C.blueSoft};margin:8px -32px;padding:44px 32px;border-radius:24px;border-bottom:none}
.row.check .v{display:flex;justify-content:space-between;align-items:center;gap:24px}
.tick{flex:none;width:66px;height:66px;border-radius:50%;background:${C.blue};display:grid;place-items:center}
.row.strike .v{display:flex;gap:40px;flex-wrap:wrap;color:${C.grey};font-weight:500}
</style>
<div class="abs label">${brief.label}</div>
<h1 class="abs">${brief.title}</h1>
<div class="abs script">${brief.script}</div>
<div class="abs flow card sheet" data-gap="70">${brief.rows.map(([k, v, m]) => `<div class="row ${m || ''}"><span class="k">${k}</span><div class="v">${m === 'check' ? `<span>${v}</span><span class="tick"><svg width="34" height="28" viewBox="0 0 30 24"><path d="M3 12.5l8 8L27 4" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>` : v}</div></div>`).join('')}</div>
<div class="abs flow foot" data-gap="48"><span>${brief.foot}</span><b>Miranna</b></div>
</body></html>`;

const story2 = () => head() + `<style>
h1{font-size:128px}
.script{left:330px;top:${SAFE_TOP + 180}px;font-size:92px}
.lead{font-weight:800;font-size:36px;line-height:1.24;letter-spacing:-.02em}
.guides{display:flex;flex-direction:column;gap:26px}
.g{position:relative;padding:30px 40px 28px}
.g b{display:block;font-weight:800;font-size:32px;line-height:1.15;letter-spacing:-.02em;margin-bottom:10px;padding-right:130px}
.g li{list-style:none;position:relative;padding-left:32px;font-weight:500;font-size:24px;line-height:1.36;margin-top:2px;color:#2A2F3F}
.g li::before{content:'';position:absolute;left:0;top:13px;width:12px;height:12px;border-radius:3px;background:${C.blue}}
.new{position:absolute;right:28px;top:26px;background:${C.lime};font-weight:800;font-size:17px;letter-spacing:.1em;text-transform:uppercase;padding:9px 18px;border-radius:999px}
.src .l{font-weight:800;font-size:19px;letter-spacing:.12em;text-transform:uppercase;color:${C.blue};margin-bottom:12px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{background:${C.blueSoft};border-radius:999px;padding:8px 16px;font-weight:600;font-size:21px}
.cta{display:flex;align-items:center;justify-content:space-between;gap:24px;background:${C.blue};color:#fff;border-radius:32px;padding:26px 30px 26px 40px}
.cta b{display:block;font-weight:800;font-size:42px;letter-spacing:-.02em;white-space:nowrap}
.cta span{display:block;margin-top:8px;font-weight:500;font-size:25px;opacity:.85;white-space:nowrap}
.circ{flex:none;width:88px;height:88px;border-radius:50%;background:#fff;display:grid;place-items:center}
.disc{font-weight:500;font-size:21px;color:${C.grey};text-align:center}
</style>
<div class="abs label">${drop.label}</div>
<h1 class="abs">${drop.title}</h1>
<div class="abs script">${drop.script}</div>
<div class="abs flow lead" data-gap="30">${drop.lead}</div>
<div class="abs flow guides" data-gap="30">${drop.guides.map(([n, items]) => `<div class="card g"><b>${n}</b><ul>${items.map(x => `<li>${x}</li>`).join('')}</ul><span class="new">Новое</span></div>`).join('')}</div>
<div class="abs flow src" data-gap="36"><div class="l">${drop.srcLabel}</div><div class="chips">${drop.src.map(s => `<span>${s}</span>`).join('')}</div></div>
<div class="abs flow cta" data-gap="0"><div><b>${drop.cta}</b><span>${drop.ctaSub}</span></div><div class="circ"><svg width="28" height="40" viewBox="0 0 28 40"><path d="M14 2 V36 M4 26 L14 37 L24 26" fill="none" stroke="${C.blue}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<div class="abs flow disc" id="disc">${drop.foot}</div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  for (const [name, fn] of [['story-1-tz', story1], ['story-2-drop', story2]]) {
    await page.setContent(fn());
    await page.evaluate(() => document.fonts.ready);
    const r = await page.evaluate(({ SAFE_BOTTOM, H }) => {
      const R = (e) => e.getBoundingClientRect();
      let y = Math.max(R(document.querySelector('h1')).bottom, R(document.querySelector('.script')).bottom) + 36;
      for (const e of document.querySelectorAll('.flow:not(#disc)')) { e.style.top = y + 'px'; y = R(e).bottom + Number(e.dataset.gap || 0); }
      const out = { contentBottom: Math.round(y) };
      const disc = document.getElementById('disc');
      if (disc) { // link-sticker zone: ~190px under the CTA, disclaimer just above the reply bar
        out.stickerZone = [Math.round(y), Math.round(y + 170)];
        disc.style.top = (SAFE_BOTTOM - disc.offsetHeight) + 'px';
        out.discTop = Math.round(R(disc).top);
        out.ok = y + 170 <= R(disc).top;
      } else out.ok = y <= SAFE_BOTTOM;
      return out;
    }, { SAFE_BOTTOM, H });
    console.log(name, JSON.stringify(r));
    await page.screenshot({ path: path.join(__dirname, `${name}.png`) });
  }
  await browser.close();
})();
