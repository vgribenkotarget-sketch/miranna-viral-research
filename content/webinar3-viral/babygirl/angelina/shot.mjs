import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const jobs = JSON.parse(fs.readFileSync(path.join(dir, 'jobs.json')));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
for (const [h, o] of jobs) { await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(80); await p.screenshot({ path: o, omitBackground: true }); }
await b.close();
