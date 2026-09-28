// Renders the "Brief" cards for the Cold Shower LinkedIn post (EN + RU).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const cards = {
  en: {
    lang: 'en', kicker: 'Brief No. 01', title: ['The Brief:', 'Personal Trainer'],
    rows: [
      ['Goal', 'Teach me to train on my own'],
      ['Scope', '6 full-body exercises, twice a week'],
      ['Timeline', 'Not “in a month.” Until I’ve got it.'],
      ['Done when', 'I run the program myself while you&nbsp;watch', 'check'],
      ['Out of scope', '<s>Personal records</s><br><s>Training to failure</s>'],
    ],
    footL: 'Summarised by Miranna', footR: 'Cold Shower · Longevity for women',
  },
  ru: {
    lang: 'ru', kicker: 'Техзадание № 01', title: ['ТЗ:', 'личный тренер'],
    rows: [
      ['Задача', 'Научить меня тренироваться самой'],
      ['Объём', '6 упражнений на всё тело, дважды&nbsp;в&nbsp;неделю'],
      ['Сроки', 'Не «за месяц», а пока не освою'],
      ['Приёмка', 'Прохожу программу сама, пока тренер смотрит', 'check'],
      ['Вне задачи', '<s>Рекорды</s><br><s>Тренировки до отказа</s>'],
    ],
    footL: 'Summarised by Miranna', footR: 'Cold Shower · Холодный душ',
  },
};

const font = (f) => fs.readFileSync(path.join(__dirname, 'fonts', f)).toString('base64');

const html = (c) => `<!doctype html><html lang="${c.lang}"><head><meta charset="utf-8">
<style>
  @font-face{font-family:Manrope;font-weight:600;src:url(data:font/ttf;base64,${font('Manrope-SemiBold.ttf')})}
  @font-face{font-family:Manrope;font-weight:800;src:url(data:font/ttf;base64,${font('Manrope-ExtraBold.ttf')})}
  @font-face{font-family:'JetBrains Mono';src:url(data:font/ttf;base64,${font('JetBrainsMono-Regular.ttf')})}
  :root{--blue:#3D68E8;--ink:#2447B8;--text:#1B2236;--muted:#7A8194;--rule:#DCE2F0;--green:#8BEA8B;--greenbg:#E5F8E5}
  *{margin:0;padding:0;box-sizing:border-box}
  body{width:1080px;height:1350px;background:#fff;font-family:Manrope,sans-serif;color:var(--text);position:relative;overflow:hidden}
  .top{height:14px;background:var(--blue)}
  .head{margin:64px 72px 0;background:var(--blue);padding:52px 56px 56px;color:#fff}
  .kicker{font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;text-transform:uppercase;color:var(--green);margin-bottom:34px}
  h1{font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-.02em}
  h1 span{display:block}
  .rows{margin:26px 72px 0}
  .row{display:grid;grid-template-columns:240px 1fr;align-items:baseline;padding:30px 0;border-bottom:2px solid var(--rule)}
  .label{font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .val{font-size:36px;font-weight:600;line-height:1.28;letter-spacing:-.01em}
  .row.check .val{display:flex;align-items:center;justify-content:space-between;gap:28px}
  .val s{text-decoration-thickness:3px;text-decoration-color:var(--blue);color:var(--muted);font-weight:600}
  .box{flex:none;width:46px;height:46px;border-radius:10px;background:var(--green);display:grid;place-items:center}
  .box svg{width:28px;height:28px}
  .row.check{background:var(--greenbg);margin:0 -28px;padding:30px 28px;border-bottom-color:transparent}
  .foot{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;border-top:2px solid var(--rule);padding-top:24px;font-family:'JetBrains Mono',monospace;font-size:20px;letter-spacing:.06em;color:var(--muted)}
  .foot b{color:var(--ink);font-weight:500}
</style></head><body>
<div class="top"></div>
<div class="head"><div class="kicker">${c.kicker}</div><h1>${c.title.map(t=>`<span>${t}</span>`).join('')}</h1></div>
<div class="rows">${c.rows.map(([l,v,k])=>`<div class="row ${k||''}"><div class="label">${l}</div><div class="val">${k?`<span>${v}</span><span class="box"><svg viewBox="0 0 24 24" fill="none" stroke="#2447B8" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>`:v}</div></div>`).join('')}</div>
<div class="foot"><span>${c.footL}</span><b>${c.footR}</b></div>
</body></html>`;

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [k, c] of Object.entries(cards)) {
    await page.setContent(html(c));
    await page.evaluate(async () => { await document.fonts.ready; return [...document.fonts].map(f => f.family + f.status); }).then(r => console.log(r.join(', ')));
    const overflow = await page.evaluate(() => {
      const foot = document.querySelector('.foot').getBoundingClientRect().top;
      const last = [...document.querySelectorAll('.row')].pop().getBoundingClientRect().bottom;
      return { foot, last, ok: last < foot - 20 };
    });
    console.log(k, JSON.stringify(overflow));
    await page.screenshot({ path: path.join(__dirname, `brief-card-${k}.png`) });
  }
  await browser.close();
})();
