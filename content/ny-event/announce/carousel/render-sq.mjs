import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
await p.goto('file://' + path.join(dir, 'carousel-sq.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
for (let n = 1; n <= 13; n++) await (await p.$('#s' + n)).screenshot({ path: path.join(dir, 'sq', `${String(n).padStart(2,'0')}.png`) });
await b.close();
