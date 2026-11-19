// Альбом для посева в t.me/olyakrumkach: 3 квадратные карточки из ../tg-square без счётчика «N/9».
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const src = path.join(dir, '..', 'tg-square');
const cards = [['sq-01', 'olya-1-oblozhka'], ['sq-02', 'olya-2-zagolovki'], ['sq-07', 'olya-3-s-chem-ujdete']];
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
for (const [s, out] of cards) {
  await p.goto('file://' + path.join(src, `${s}.html`)); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.querySelectorAll('.brand > span').forEach(e => e.remove()));
  await p.waitForTimeout(200); await p.screenshot({ path: path.join(dir, `${out}.png`) });
}
await b.close();
