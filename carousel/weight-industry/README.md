# Карусель «Индустрия похудения» (Remotion)

10 карточек 1080×1350 (Instagram 4:5). Тексты — `src/cards.tsx`, цвета — `src/theme.ts`,
иллюстрации (векторный коллаж) — `src/art.tsx`, вёрстка карточки — `src/Card.tsx`.

```
npm i
npm run dev                 # Remotion Studio, превью
./render.sh                 # -> out/card01..10.png + out/overview.png
# если нужен свой Chromium: BROWSER=/path/to/chrome ./render.sh
```

Шрифты: Montserrat + Playfair Display Italic (OFL), лежат в `public/fonts`.
