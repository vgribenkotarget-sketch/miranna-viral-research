# Kling 3.0: правила промпта для роликов с Верой

Собрано из гайдов по Kling 3.0 (см. источники внизу) и разбора дубля 1.

## Персонаж
1. Всегда эталон `Vera-master` (`<<<cf4bd76e-38b4-4dea-97ab-274971171a34>>>`) — 4 ракурса.
2. **Старт- и финал-кадр.** Сначала генерируем неподвижные кадры начала и конца с Верой (через эталон), затем Kling ведёт ролик от первого ко второму. Kling 3.0 позволяет привязать эталон персонажа к старт/финал-кадрам — лицо фиксируется с двух сторон.
3. Внешность описываем один раз в начале промпта одними и теми же словами в каждом ролике. Прядь: «one narrow silver-grey streak, no lilac or purple tint».
4. Камера: статичная, на штативе, план по грудь. Ручная камера и наезды увеличивают «плавание» лица.

## Руки и предметы
5. **Руки всегда держатся за предмет**, никогда не двигаются в пустоте: «both hands grip the left and right sides of the box», а не «she opens the box».
6. **Явная пространственная связь:** «inside the large box sits a medium box», «she lifts the medium box out with both hands and places it on the table in front of the large box».
7. **Точное количество и свойства предметов:** «exactly three plain brown corrugated cardboard boxes, no printing, no labels, no tape text».
8. **Одно действие на один временной отрезок.** Меньше действий — меньше галлюцинаций. Летающая бумага и разрывание — главный источник мусора в дубле 1, убираем.
9. Телефон: «a smartphone in a plain black case, screen facing the camera, held still with both hands at chest height».

## Речь
10. Тег спикера и подача: `[Vera, warm amused voice, American accent]: "..."`.
11. Короткие фразы, простая грамматика; ~2,5 слова в секунду.

## Негатив (в конце каждого промпта)
deformed hands, extra fingers, incorrect finger count, morphing objects, objects appearing or disappearing, floating objects, face distortion, asymmetrical face, changing hairstyle, lilac hair, printed packaging, text on boxes, on-screen text, captions, subtitles, watermark, background shifting, flicker.

## Источники
- Atlabs AI — Kling 3.0 Prompt Guide (2026)
- Kling — Video 3.0 Model Guide; Omni native lip-sync guide; Element Library guide
- VEED — Kling AI prompting guide
- Atlas Cloud — character consistency in Kling 3.0 image-to-video
