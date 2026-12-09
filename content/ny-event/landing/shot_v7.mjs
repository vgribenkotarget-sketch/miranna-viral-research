import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const out='/tmp/claude-0/-home-user-miranna-viral-research/008fd90e-e7da-5c1f-9fba-9d8621e9a5d3/scratchpad/';
const b = await chromium.launch();
for (const [w,h,n] of [[1440,900,'desk'],[390,844,'mob']]) {
 const p = await b.newPage({ viewport: { width: w, height: h } });
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://' + path.join(dir, 'ny-show-v7-vecher.html'), {waitUntil:'networkidle'}); await p.waitForTimeout(3000); await p.evaluate(()=>document.querySelectorAll('.fade').forEach(c=>c.classList.add('in'))); await p.waitForTimeout(1300);
 await p.screenshot({ path: out+`v7-${n}.png`, fullPage: true });
 console.log(n, await p.evaluate(()=>document.documentElement.scrollWidth));
}
await b.close();
