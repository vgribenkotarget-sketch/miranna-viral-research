import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const out = path.join(dir, '../../posev');
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1300, height: 2000 } });
await p.goto('file://' + path.join(dir, 'kit2-radfems.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await (await p.$('#n3')).screenshot({ path: path.join(out, 'posev-ny-radfems-sq.png') });
await b.close();
