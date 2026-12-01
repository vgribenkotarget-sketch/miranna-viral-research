import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await p.goto('file://' + path.join(dir, 'covers.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
for (const id of ['c1','c2']) await (await p.$('#' + id)).screenshot({ path: path.join(dir, `cover-${id === 'c1' ? 'A' : 'B'}.png`) });
await b.close();
