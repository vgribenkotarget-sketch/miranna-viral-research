// Cold Shower carousel in the Miranna feed style (EN + RU):
// light background, brand blue + lime, white rounded cards, blue handwritten accent with white outline, pixel steps.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const W = 1080, H = 1350;
const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');
const C = { bg: '#F2F4F9', ink: '#141826', grey: '#6B7182', blue: '#3D5BF2', blueSoft: '#E3E8FD', lime: '#D7F55B', line: '#E7EAF2', white: '#FFFFFF' };

const TXT = {
  en: {
    lang: 'en',
    brief: {
      label: 'Cold Shower · Brief No. 01', title: 'The Brief:', script: 'Personal Trainer',
      rows: [
        ['Goal', 'Teach me to train on my own'],
        ['Scope', '6 full-body exercises, twice a week'],
        ['Timeline', 'Not “in a month.” Until I’ve&nbsp;got&nbsp;it.'],
        ['Done when', 'I run the program myself while you&nbsp;watch', 'check'],
        ['Out of scope', '<s>Personal records</s><s>Training to failure</s>', 'strike'],
      ],
      foot: 'Summarised by Miranna',
    },
    drop: {
      label: 'Cold Shower · Longevity for women', title: 'New drop', script: 'in Cold Shower',
      lead: 'Strength guides for women who’ve never trained in a gym and don’t know where to start.',
      fresh: 'New',
      guides: [
        ['Strength Training from Scratch', ['The brief for your trainer (yes, the one from slide 1)', '5 skills to master before you train alone', 'A plan: 2 workouts a week, 35–45 min']],
        ['Training for a Long and Active Life', ['Strength, cardio and rest in one real week', 'A habit for years, not a one-month project']],
      ],
      srcLabel: 'Built on current research and the work of',
      src: ['Stacy Sims', 'Andy Galpin', 'Don Saladino', 'Mike Israetel', 'ACSM', 'WHO', 'Mayo Clinic'],
      cta: 'Join Cold Shower', ctaSub: 'Free · link in bio',
      foot: 'Educational content, not medical advice',
    },
  },
  ru: {
    lang: 'ru',
    brief: {
      label: 'Холодный душ · ТЗ № 01', title: 'ТЗ:', script: 'личный тренер',
      rows: [
        ['Задача', 'Научить меня тренироваться самой'],
        ['Объём', '6 упражнений на всё тело,<br>дважды в&nbsp;неделю'],
        ['Сроки', 'Не «за месяц», а пока не&nbsp;освою'],
        ['Приёмка', 'Прохожу программу сама, пока тренер&nbsp;смотрит', 'check'],
        ['Вне задачи', '<s>Рекорды</s><s>Тренировки до отказа</s>', 'strike'],
      ],
      foot: 'Summarised by Miranna',
    },
    drop: {
      label: 'Сообщество «Холодный душ»', title: 'Новый дроп', script: 'в «Холодном душе»',
      lead: 'Гайды по силовым для женщин, которые ни разу не занимались в&nbsp;зале и не знают, с чего начать.',
      fresh: 'Новое',
      guides: [
        ['Силовые с нуля', ['ТЗ для тренера (да, то самое с первой карточки)', '5 навыков, прежде чем идти в зал одной', 'План: 2 тренировки в неделю по 35–45 минут']],
        ['Тренировки для долгой и активной жизни', ['Силовые, кардио и отдых в одной реальной неделе', 'Привычка на годы, а не проект на месяц']],
      ],
      srcLabel: 'На основе научных данных и работ',
      src: ['Стейси Симс', 'Энди Галпин', 'Дон Саладино', 'Майк Исраэтел', 'ACSM', 'ВОЗ', 'Mayo Clinic'],
      cta: 'Заходите в «Холодный душ»', ctaSub: 'Бесплатно · ссылка в шапке профиля',
      foot: 'Образовательный материал, не медицинская рекомендация',
    },
  },
};

// stepped "pixel" corner, like the blue blocks in the Miranna feed
function steps(corner) {
  const s = 44, n = 4; let r = '';
  for (let i = 0; i < n; i++) {
    const h = (n - i) * s;
    if (corner === 'tr') r += `<rect x="${W - (i + 1) * s}" y="0" width="${s}" height="${h}" fill="${C.blue}"/>`;
    else r += `<rect x="${i * s}" y="${H - h}" width="${s}" height="${h}" fill="${C.blue}"/>`;
  }
  // a lighter checker step inside the staircase
  if (corner === 'tr') r += `<rect x="${W - 2 * s}" y="${2 * s}" width="${s}" height="${s}" fill="${C.blueSoft}"/><rect x="${W - s}" y="${3 * s}" width="${s}" height="${s}" fill="${C.lime}"/>`;
  else r += `<rect x="${s}" y="${H - 2 * s}" width="${s}" height="${s}" fill="${C.blueSoft}"/><rect x="0" y="${H - 3 * s}" width="${s}" height="${s}" fill="${C.lime}"/>`;
  return `<svg class="abs" style="left:0;top:0" width="${W}" height="${H}">${r}</svg>`;
}

const head = (lang) => `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><style>
@font-face{font-family:Sans;font-weight:500;src:url(data:font/ttf;base64,${font('Manrope-Medium.ttf')})}
@font-face{font-family:Sans;font-weight:600;src:url(data:font/ttf;base64,${font('Manrope-SemiBold.ttf')})}
@font-face{font-family:Sans;font-weight:800;src:url(data:font/ttf;base64,${font('Manrope-ExtraBold.ttf')})}
@font-face{font-family:Hand;src:url(data:font/ttf;base64,${font('Caveat-700.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:${C.bg};color:${C.ink};position:relative;overflow:hidden;font-family:Sans}
.abs{position:absolute}
.label{left:64px;top:64px;font-weight:600;font-size:20px;letter-spacing:.12em;text-transform:uppercase;color:${C.blue};display:flex;align-items:center;gap:12px}
.label::before{content:'';width:10px;height:10px;border-radius:50%;background:${C.blue}}
h1{left:60px;top:112px;font-weight:800;letter-spacing:-.035em;line-height:1;color:${C.ink}}
.script{font-family:Hand;color:${C.blue};line-height:1;white-space:nowrap;paint-order:stroke fill;-webkit-text-stroke:14px #fff;text-shadow:0 10px 24px rgba(61,91,242,.18);transform:rotate(-4deg);transform-origin:left center}
.card{background:${C.white};border-radius:32px;box-shadow:0 24px 60px rgba(28,44,110,.10),0 2px 6px rgba(28,44,110,.05)}
.foot{left:64px;right:64px;bottom:48px;display:flex;justify-content:space-between;align-items:center;font-weight:500;font-size:19px;color:${C.grey}}
.foot b{font-weight:800;font-size:24px;letter-spacing:-.02em;color:${C.blue}}
s{text-decoration:none;position:relative}
s::after{content:'';position:absolute;left:-5px;right:-5px;top:54%;height:4px;border-radius:4px;background:${C.blue};transform:rotate(-2deg)}
</style></head><body>`;

const briefHTML = (L) => { const t = L.brief; const ru = L.lang === 'ru'; return head(L.lang) + `<style>
h1{font-size:${ru ? 190 : 136}px}
.script{left:${ru ? 420 : 430}px;top:${ru ? 250 : 240}px;font-size:${ru ? 96 : 94}px}
.sheet{left:64px;right:64px;top:${ru ? 440 : 420}px;padding:26px 52px}
.row{display:grid;grid-template-columns:210px 1fr;align-items:baseline;padding:38px 0;border-bottom:2px solid ${C.line}}
.row:last-child{border-bottom:none}
.k{font-weight:800;font-size:16px;letter-spacing:.12em;text-transform:uppercase;color:${C.blue}}
.v{font-weight:600;font-size:31px;line-height:1.28;letter-spacing:-.015em}
.row.check{background:${C.blueSoft};margin:6px -30px;padding:36px 30px;border-radius:20px;border-bottom:none}
.row.check .v{display:flex;justify-content:space-between;align-items:center;gap:24px}
.tick{flex:none;width:58px;height:58px;border-radius:50%;background:${C.blue};display:grid;place-items:center}
.row.strike .v{display:flex;gap:36px;flex-wrap:wrap;color:${C.grey};font-weight:500}
</style>
${steps('tr')}
<div class="abs label">${t.label}</div>
<h1 class="abs">${t.title}</h1>
<div class="abs script">${t.script}</div>
<div class="abs card sheet">${t.rows.map(([k, v, m]) => `<div class="row ${m || ''}"><span class="k">${k}</span><div class="v">${m === 'check' ? `<span>${v}</span><span class="tick"><svg width="30" height="24" viewBox="0 0 30 24"><path d="M3 12.5l8 8L27 4" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>` : v}</div></div>`).join('')}</div>
<div class="abs foot"><span>${t.foot}</span><b>Miranna</b></div>
</body></html>`; };

const dropHTML = (L) => { const t = L.drop; const ru = L.lang === 'ru'; return head(L.lang) + `<style>
h1{font-size:${ru ? 116 : 128}px;white-space:nowrap}
.script{left:${ru ? 380 : 470}px;top:228px;font-size:${ru ? 80 : 92}px}
.lead{left:64px;right:64px;top:0;font-weight:800;font-size:33px;line-height:1.25;letter-spacing:-.02em}
.guides{left:64px;right:64px;top:0;display:flex;flex-direction:column;gap:22px}
.g{position:relative;padding:32px 40px 30px}
.g b{display:block;font-weight:800;font-size:31px;line-height:1.15;letter-spacing:-.02em;margin-bottom:12px;padding-right:110px}
.g li{list-style:none;position:relative;padding-left:28px;font-weight:500;font-size:22px;line-height:1.38;margin-top:3px;color:#2A2F3F}
.g li::before{content:'';position:absolute;left:0;top:13px;width:10px;height:10px;border-radius:3px;background:${C.blue}}
.new{position:absolute;right:28px;top:28px;background:${C.lime};color:${C.ink};font-weight:800;font-size:15px;letter-spacing:.1em;text-transform:uppercase;padding:8px 16px;border-radius:999px}
.src{left:64px;right:64px;top:0}
.src .l{font-weight:800;font-size:16px;letter-spacing:.12em;text-transform:uppercase;color:${C.blue};margin-bottom:14px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{background:${C.blueSoft};color:${C.ink};border-radius:999px;padding:8px 18px;font-weight:600;font-size:20px}
.cta{left:64px;right:64px;top:1108px;display:flex;align-items:center;justify-content:space-between;gap:24px;background:${C.blue};color:#fff;border-radius:28px;padding:26px 30px 26px 40px}
.cta b{display:block;font-weight:800;font-size:36px;letter-spacing:-.02em;white-space:nowrap}
.cta span{display:block;margin-top:6px;font-weight:500;font-size:21px;opacity:.85;white-space:nowrap}
.circ{flex:none;width:78px;height:78px;border-radius:50%;background:#fff;display:grid;place-items:center}
</style>
${steps('tr')}
<div class="abs label">${t.label}</div>
<h1 class="abs">${t.title}</h1>
<div class="abs script">${t.script}</div>
<div class="abs lead">${t.lead}</div>
<div class="abs guides">${t.guides.map(([n, items]) => `<div class="card g"><b>${n}</b><ul>${items.map(x => `<li>${x}</li>`).join('')}</ul><span class="new">${t.fresh}</span></div>`).join('')}</div>
<div class="abs src"><div class="l">${t.srcLabel}</div><div class="chips">${t.src.map(s => `<span>${s}</span>`).join('')}</div></div>
<div class="abs cta"><div><b>${t.cta}</b><span>${t.ctaSub}</span></div><div class="circ"><svg width="38" height="24" viewBox="0 0 38 24"><path d="M2 12 H34 M23 2 L35 12 L23 22" fill="none" stroke="${C.blue}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<div class="abs foot"><span>${t.foot}</span><b>Miranna</b></div>
</body></html>`; };

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  for (const lang of ['en', 'ru']) {
    for (const [kind, fn] of [['brief', briefHTML], ['drop', dropHTML]]) {
      await page.setContent(fn(TXT[lang]));
      await page.evaluate(() => document.fonts.ready);
      const r = await page.evaluate((kind) => {
        const q = (s) => document.querySelector(s), R = (s) => q(s).getBoundingClientRect();
        if (kind === 'drop') { // stack lead, guides, sources under the headline + script
          let y = Math.max(R('h1').bottom, R('.script').bottom) + 34;
          for (const [s, gap] of [['.lead', 30], ['.guides', 34], ['.src', 0]]) { q(s).style.top = y + 'px'; y = R(s).bottom + gap; }
        }
        const last = kind === 'drop' ? R('.src').bottom : R('.sheet').bottom;
        const limit = kind === 'drop' ? R('.cta').top - 20 : R('.foot').top - 24;
        const sc = R('.script'), label = R('.label');
        return { lastBottom: Math.round(last), limit: Math.round(limit), fits: last < limit, scriptRight: Math.round(sc.right), stepsClear: label.right < 1080 - 4 * 44 };
      }, kind);
      console.log(lang, kind, JSON.stringify(r));
      await page.screenshot({ path: path.join(__dirname, `brand-${kind}-${lang}.png`) });
    }
  }
  await browser.close();
})();
