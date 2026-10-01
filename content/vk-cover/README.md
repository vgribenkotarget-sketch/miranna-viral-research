# Обложка сообщества ВК Miranna

- `miranna-vk-cover-1920x768.png` — обложка для загрузки (Управление → Настройки → Обложка сообщества).
- `preview-mobile-safe-zone.png` — центральная зона 1196×400 (+ поля), которую ВК показывает в мобильном приложении; весь текст внутри неё.
- `cover.html` — исходник (шрифты Unbounded, Caveat, Onest в `fonts/`). Правка текста → перерендер:

```
headless_shell --no-sandbox --hide-scrollbars --allow-file-access-from-files \
  --window-size=1920,768 --virtual-time-budget=2000 \
  --screenshot=miranna-vk-cover-1920x768.png file://$PWD/cover.html
```

Требования ВК (2026): 1920×768 PNG/JPG; смысловой центр — в зоне 1196×400 по центру; на мобильных сверху и по бокам обрезается.
