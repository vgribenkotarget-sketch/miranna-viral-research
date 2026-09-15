# Community Promo (Remotion)

Vertical 1080×1920 promo for the free Miranna Telegram community.
27 s, 30 fps, no audio track — add trending audio in the Reels editor.

## Structure

- `src/promo/theme.ts` — brand colors, scene list and durations (total length is derived here)
- `src/promo/ui.tsx` — Stage, Headline, Kicker, Support, Logo, footer watermark
- `src/promo/anim.ts` — frame-driven animation helpers (no CSS animations)
- `src/promo/scenes/` — one file per scene, in story order:
  Noise → Gap → Reveal → Research → Gadgets → Guides → Voices → Cta

Copy is English. Facts on screen (wearable prices, creatine line, guide titles)
come from the Miranna guides in the community — keep them in sync if the guides change.
No medical claims: lifestyle/support angle only.

## Run

```bash
npm install
npx remotion studio                      # preview and edit copy live
npx remotion render CommunityPromo out/miranna-community-promo.mp4 --codec=h264 --crf=18
```

In a sandbox without Chrome download access, point Remotion at a local Chromium:

```bash
npx remotion render CommunityPromo out/promo.mp4 \
  --browser-executable=/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell
```
