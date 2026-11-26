# Дека вебинара 04 «Как обследоваться, если ничего не болит» — Полина Шило

Итог:
- miranna-skrining-shilo.pptx — редактируемая версия, 68 слайдов, 16:9;
- miranna-skrining-shilo.pdf — PDF из того же PPTX.

Для PPTX нужно установить шрифты из shrifty-golos-unbounded.zip (Golos Text, Unbounded), иначе PowerPoint подставит другие и вёрстка поплывёт.
Новые слайды: «Создать слайд» → макет «Miranna — контент» (обычный), «Miranna — синий» (разделитель) или «Miranna — тёмный».

Сборка:
```
NODE_PATH=<node_modules с pptxgenjs react react-dom react-icons sharp> node build.js
python3 <skill>/scripts/office/soffice.py --headless --convert-to pdf miranna-skrining-shilo.pptx
```

Текст:
- Текст спикера (source.pptx) не переписан. Порядок, количество слайдов и заметки спикера перенесены без изменений (notes.json).
- Исправлено:
  - слайд 27 «пачка-лет» → «пачко-лет», как на слайде 50;
  - мягкие переносы строк из исходника склеены.
- От себя на слайды не добавлено ничего, кроме служебной строки «MIRANNA · БИОХАКИНГ-КЛУБ» и строки «ОНЛАЙН-ВСТРЕЧА 04 · 26 НОЯБРЯ» на обложке.

Оформление:
- Стиль как у дек вебинаров 02–03.
- Иконки — Lucide.
- 3D-иллюстрации — Microsoft Fluent Emoji 3D, лицензия MIT (ill/LICENSE.txt).
- Фото спикера — polina-sq.jpg.
- Скриншоты чекапов и QR-коды — из исходной презентации (src/).
