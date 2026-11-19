// Посев в t.me/olyakrumkach: все 9 квадратных карточек из ../tg-square,
// без счётчика «N/9» и с голосом третьего лица («разберут» вместо «разберём»).
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const src = path.join(dir, '..', 'tg-square');
const names = ['oblozhka', 'zagolovki', 'voprosy', '38', 'razberut-1', 'razberut-2', 's-chem-ujdete', 'spiker', 'kak-popast'];
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
for (let i = 1; i <= 9; i++) {
  await p.goto('file://' + path.join(src, `sq-0${i}.html`)); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => {
    document.querySelectorAll('.brand > span').forEach(e => e.remove());
    document.querySelectorAll('.h em').forEach(e => { if (e.textContent === 'разберём') e.textContent = 'разберут'; });
  });
  await p.waitForTimeout(200); await p.screenshot({ path: path.join(dir, `olya-0${i}-${names[i - 1]}.png`) });
}
await b.close();
