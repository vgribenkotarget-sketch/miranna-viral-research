// node sets/shot.mjs <jobs.json> — [[html, png], ...] -> скриншоты 1080x1350
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const jobs = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (const [h, png] of jobs) {
  await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({ path: png });
}
await b.close();
