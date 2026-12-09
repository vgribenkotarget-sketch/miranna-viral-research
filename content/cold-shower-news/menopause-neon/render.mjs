// PNG всех сторис + MP4 для сторис 2 (анимированный график). FFMPEG по умолчанию /usr/bin/ffmpeg
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const dir = path.dirname(new URL(import.meta.url).pathname);
const FF = process.env.FFMPEG || "/usr/bin/ffmpeg", FPS = 30, VIDEO = { 1: 5, 2: 5, 3: 5, 4: 4, 5: 4 };
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const seek = (ms) => p.evaluate((t) => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), ms);
for (const n of [1,2,3,4,5]) {
  await p.goto('file://' + path.join(dir, `story-${n}.html`)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
  await seek(5000); await p.screenshot({ path: path.join(dir, `story-${n}.png`) });
  if (VIDEO[n]) {
    const tmp = path.join(dir, `.frames-${n}`); rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp);
    for (let f = 0; f < VIDEO[n] * FPS; f++) { await seek(f * 1000 / FPS); await p.screenshot({ path: path.join(tmp, `f${String(f).padStart(4, '0')}.png`) }); }
    execFileSync(FF, ['-y','-loglevel','error','-framerate',String(FPS),'-i',path.join(tmp,'f%04d.png'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18',path.join(dir,`story-${n}.mp4`)]);
    rmSync(tmp, { recursive: true, force: true });
  }
}
await b.close();
