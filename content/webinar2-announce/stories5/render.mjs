// node render.mjs — PNG для всех слайдов, MP4 для анимированных (1 и 3).
// Запуск: FFMPEG=<путь к ffmpeg> node render.mjs (playwright берётся из глобальных пакетов npm)
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(import.meta.url);
const root = execFileSync('npm', ['root', '-g']).toString().trim();
const { chromium } = require(path.join(root, 'playwright'));

const dir = path.dirname(new URL(import.meta.url).pathname);
const FFMPEG = process.env.FFMPEG;
const SLIDES = [1, 2, 3, 4, 5, 6, 7];
const VIDEO = { 1: 5, 3: 5 };   // слайд: длительность, с
const FPS = 30;

const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell' });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
const seek = (ms) => page.evaluate((t) => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), ms);

for (const n of SLIDES) {
  await page.goto('file://' + path.join(dir, `story-${n}.html`));
  await page.evaluate(() => document.fonts.ready);
  await seek(3200);
  await page.screenshot({ path: path.join(dir, `story-${n}.png`) });
  if (VIDEO[n] && FFMPEG) {
    const tmp = path.join(dir, `.frames-${n}`);
    rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp);
    for (let f = 0; f < VIDEO[n] * FPS; f++) {
      await seek(f * 1000 / FPS);
      await page.screenshot({ path: path.join(tmp, `f${String(f).padStart(4, '0')}.png`) });
    }
    execFileSync(FFMPEG, ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, 'f%04d.png'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', path.join(dir, `story-${n}.mp4`)]);
    rmSync(tmp, { recursive: true, force: true });
  }
}
await browser.close();
