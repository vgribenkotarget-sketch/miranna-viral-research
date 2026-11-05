const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const age of ['3-5', '6-7', '8-10']) {
    await p.goto('file://' + path.join(dir, `program-${age}.html`), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const fam = await p.evaluate(() => [document.fonts.check("12px 'Nunito'"), document.fonts.check("12px 'Golos Text'")]);
    await p.pdf({ path: path.join(dir, `program-${age}.pdf`), format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(age, 'fonts', fam);
  }
  await b.close();
})();
