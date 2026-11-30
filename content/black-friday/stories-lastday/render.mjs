import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + path.join(dir, 'stories.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
for (let n = 1; n <= 3; n++) await (await p.$('#s' + n)).screenshot({ path: path.join(dir, `story-${n}.png`) });
const word = h => (h % 10 === 1 && h % 100 !== 11) ? 'час' : ([2,3,4].includes(h % 10) && ![12,13,14].includes(h % 100)) ? 'часа' : 'часов';
for (const h of [12, 6, 3, 1]) {
  await p.evaluate(([h, w]) => { document.getElementById('hrs').textContent = h; document.getElementById('hw').textContent = w; }, [String(h), word(h)]);
  await (await p.$('#s4')).screenshot({ path: path.join(dir, `story-4-${h}h.png`) });
}
await b.close();
