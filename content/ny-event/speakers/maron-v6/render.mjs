import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await p.goto('file://' + path.join(dir, process.env.SET==='c'?'carousel-c.html':'carousel.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
const order=['z1','t1','t2','t3','t4','z5','z6']; for (let i=0;i<order.length;i++) await (await p.$('#' + order[i])).screenshot({ path: path.join(dir, (process.env.SET==='c'?`color-slide-${i+1}.png`:`slide-${i+1}.png`)) });
await b.close();
