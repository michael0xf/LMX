# Шрифты

Шрифты — библиотека stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\font`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L1704) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |

## Содержание

- [Glyph и метрики](#purpose-glyphs)
- [Растеризация и bitmap](#purpose-rasterization)
- [Шрифты и параметры](#purpose-font)

<a id="purpose-glyphs"></a>
## Glyph и метрики

Кодовая точка преобразуется в индекс glyph выбранного шрифта. Метрики задают положение и продвижение пера, контур — геометрию, bitmap или SDF — растровое представление.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `codepoint`, `glyph`, `glyph_index`, `font`, `unicode_codepoint`, `fontdata`, `index` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `scale`, `padding` | Масштаб и сдвиг растеризации, размер в пикселях, padding и oversampling. Эти параметры задают геометрию итогового bitmap/SDF. |
| `output`, `width`, `height`, `out_w`, `out_h`, `out_stride`, `xoff`, `yoff` | Растровый буфер с размерами и шагом строки. Width/height и xoff/yoff в функциях получения bitmap принимают размеры и смещение относительно начала glyph. |
| `ix0`, `iy0`, `ix1`, `iy1`, `advanceWidth`, `leftSideBearing`, `ascent`, `descent` | Места для метрик шрифта/glyph, bounding box, контура или SVG-представления. AdvanceWidth задаёт продвижение пера, leftSideBearing — отступ от его начала. |

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2096)

  Учитывая offset в файле, определяющем шрифт, эта function создает необходимую кэшированную информацию для остальной части системы. Вы должны выделить stbtt_fontinfo самостоятельно, а stbtt_InitFont заполнит его. Вам не нужно делать ничего особенного, чтобы освободить его, поскольку содержимое представляет собой чистые данные без каких-либо дополнительных structure данных. Возвращает 0 в случае сбоя.

  **Форма вызова [`stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2096):**

  ```lm2
  text\font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1525)

  Источник: [stb_truetype.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L738) · [stb_truetype.h:749](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_7ce163514c6fa80a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FindGlyphIndex](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)

- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1977)

  освобождает растровое изображение, расположенное ниже

  **Форма вызова [`stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1977):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3912)

  Источник: [stb_truetype.h:889](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L889) · [stb_truetype.h:891](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b2fcb8f5df8f3f61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891)

- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2203)

  то же, что stbtt_MakeCodepointBitmapSubpixel, но выполняется предварительная фильтрация (см. stbtt_PackSetOversampling)

  **Форма вызова [`stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2203):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2862)

  Источник: [stb_truetype.h:915](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L915) · [stb_truetype.h:918](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0fa04ae3cf9e49ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmapBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918)

- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2153)

  получить bbox растрового изображения, центрированный вокруг начала координат глифа; поэтому ширина растрового изображения равна ix1-ix0, высота — iy1-iy0, а место для размещения растрового изображения в левом верхнем углу — (leftSideBearing*scale,iy0). (Обратите внимание, что растровое изображение использует y-увеличение вниз, а фигура использует y-увеличение вверх, поэтому CodepointBitmapBox и CodepointBox инвертируются.)

  **Форма вызова [`stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2153):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2857)

  Источник: [stb_truetype.h:919](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L919) · [stb_truetype.h:925](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_abc6931c06e702cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmapBoxSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925)

- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1925)

  выделяет достаточно большое одноканальное растровое изображение с разрешением 8 бит на пиксель и отображает в нем указанный символ/глиф в указанном масштабе со сглаживанием. 0 — без покрытия (прозрачный), 255 — полностью закрытый (непрозрачный). *width и *height заполняются шириной и высотой растрового изображения, которые хранятся слева направо и сверху вниз.

  **Форма вызова [`stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1925):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3897)

  Источник: [stb_truetype.h:892](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L892) · [stb_truetype.h:900](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_45c81b55e7b4835b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900)

- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2321)

  дополнительная сумма для добавления к значению 'advance' между ch1 и ch2

  **Форма вызова [`stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2321):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1687)

  Источник: [stb_truetype.h:810](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L810) · [stb_truetype.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9aac3fcb8f60a71b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812)

- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2271)

  положение и толщина подчеркивания, как определено в таблице "post".

  **Форма вызова [`stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2271):**

  ```lm2
  text\font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2714)

  Источник: [stb_truetype.h:800](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L800) · [stb_truetype.h:804](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a9204f079e2ed5f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointHMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)

- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2242)

  leftSideBearing — это offset от текущего горизонтального положения до левого края символа. advanceWidth — это offset от текущего горизонтального положения до следующего горизонтального положения. Они выражаются в немасштабированных координатах.

  **Форма вызова [`stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2242):**

  ```lm2
  text\font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2707)

  Источник: [stb_truetype.h:805](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L805) · [stb_truetype.h:809](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_113d407437c1314f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointKernAdvance](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809)

- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L2029)

  **Форма вызова [`stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L2029):**

  ```lm2
  text\font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4884)

  Источник: [stb_truetype.h:966](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966) · [stb_truetype.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c81c40eb31d4d962).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointSDF](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966)

- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2123)

  **Форма вызова [`stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2123):**

  ```lm2
  text\font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2824)

  Источник: [stb_truetype.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878) · [stb_truetype.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3307e57ef7bbf927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointSVG](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878)

- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2368)

  возвращает ненулевое значение, если для этого глифа ничего не нарисовано

  **Форма вызова [`stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2368):**

  ```lm2
  text\font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1635)

  Источник: [stb_truetype.h:860](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L860) · [stb_truetype.h:862](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9a6724ce88b93923).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetCodepointShape](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862)

- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2471)

  восхождение — это координата над базовой линией, на которую простирается шрифт; спуск — это координата ниже базовой линии, на которую расширяется шрифт (т. е. обычно она отрицательна) lineGap — это расстояние между спуском одной строки и подъемом следующей строки... поэтому вам следует увеличить вертикальное положение на "*ascent - *descent + *lineGap", они выражены в немасштабированных координатах, поэтому вы должны умножить на коэффициент масштабирования для данного размера

  **Форма вызова [`stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2471):**

  ```lm2
  text\font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2731)

  Источник: [stb_truetype.h:780](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L780) · [stb_truetype.h:787](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3e5fd449fa1ed91d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontHMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787)

- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2421)

  ограничивающая рамка вокруг всех возможных символов

  **Форма вызова [`stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2421):**

  ```lm2
  text\font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2757)

  Источник: [stb_truetype.h:797](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L797) · [stb_truetype.h:799](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a8c582c985c251ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontUnderlineMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799)

- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2438)

  вычисляет коэффициент масштабирования для создания шрифта, размер EM которого сопоставлен с высотой 'pixels'. Вероятно, это то, что вычисляют традиционные API, но я не уверен.

  **Форма вызова [`stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2438):**

  ```lm2
  text\font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2724)

  Источник: [stb_truetype.h:775](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L775) · [stb_truetype.h:779](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b0a4056c7052fe65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontVMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)

- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2453)

  **Форма вызова [`stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2453):**

  ```lm2
  text\font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2738)

  Источник: [stb_truetype.h:790](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_013af1b2b2453109).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontVMetricsOS2](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)

- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2001)

  то же, что stbtt_GetCodepointBitmapBox, но для персонажа можно указать субпиксельный сдвиг

  **Форма вызова [`stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2001):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3868)

  Источник: [stb_truetype.h:926](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L926) · [stb_truetype.h:931](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fa89d79d6f8641eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931)

- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2225)

  **Форма вызова [`stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2225):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2852)

  Источник: [stb_truetype.h:936](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936) · [stb_truetype.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L936)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_83c3387019b897ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmapBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936)

- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2179)

  **Форма вызова [`stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2179):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2834)

  Источник: [stb_truetype.h:937](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937) · [stb_truetype.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0b33d68b6dea4f41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmapBoxSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937)

- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1952)

  **Форма вызова [`stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1952):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3828)

  Источник: [stb_truetype.h:932](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932) · [stb_truetype.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0e477a172496d271).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932)

- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2340)

  **Форма вызова [`stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2340):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1671)

  Источник: [stb_truetype.h:818](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818) · [stb_truetype.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L818)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_92af9fea25f18ebb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818)

- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2300)

  Получает ограничивающую рамку видимой части глифа в немасштабированных координатах.

  **Форма вызова [`stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2300):**

  ```lm2
  text\font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2363)

  Источник: [stb_truetype.h:813](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L813) · [stb_truetype.h:815](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_489d9036355a66ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphHMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)

- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2255)

  **Форма вызова [`stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2255):**

  ```lm2
  text\font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2694)

  Источник: [stb_truetype.h:817](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817) · [stb_truetype.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L817)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c72f68e197285ca7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphKernAdvance](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817)

- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L2057)

  освобождает растровое изображение SDF, расположенное ниже

  **Форма вызова [`stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L2057):**

  ```lm2
  text\font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4692)

  Источник: [stb_truetype.h:963](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L963) · [stb_truetype.h:965](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_46c1e3194b691975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphSDF](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965)

- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2110)

  **Форма вызова [`stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2110):**

  ```lm2
  text\font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2807)

  Источник: [stb_truetype.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879) · [stb_truetype.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_796693376c813002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphSVG](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879)

- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2354)

  **Форма вызова [`stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2354):**

  ```lm2
  text\font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2355)

  Источник: [stb_truetype.h:863](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863) · [stb_truetype.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L863)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9a81821d53cfb931).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphShape](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863)

- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2285)

  **Форма вызова [`stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2285):**

  ```lm2
  text\font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2375)

  Источник: [stb_truetype.h:816](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816) · [stb_truetype.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_461d6ab56b748f98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetGlyphVMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816)

- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2504)

  **Форма вызова [`stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2504):**

  ```lm2
  text\font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2396)

  Источник: [stb_truetype.h:829](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829) · [stb_truetype.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_005b33f77b8b2ad4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetKerningTable](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829)

- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2920)

  **Форма вызова [`stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2920):**

  ```lm2
  text\font\stb\stbtt_GetKerningTableLength(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2381)

  Источник: [stb_truetype.h:828](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_188da48024c3241a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetKerningTableLength](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)

- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1812)

  **Форма вызова [`stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1812):**

  ```lm2
  text\font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4467)

  Источник: [stb_truetype.h:568](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568) · [stb_truetype.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e8233bff2977512d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetScaledFontVMetrics](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568)

- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2081)

  **Форма вызова [`stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2081):**

  ```lm2
  text\font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1692)

  Источник: [stb_truetype.h:859](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_734526c0ee35157a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_IsGlyphEmpty](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)

- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2666)

  то же, что stbtt_GetCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

  **Форма вызова [`stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2666):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3917)

  Источник: [stb_truetype.h:901](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L901) · [stb_truetype.h:904](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_63faa20bd83e533c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeCodepointBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904)

- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2616)

  то же самое, что stbtt_GetCodepointBitmap, но вы передаете в storage растровое изображение в виде 'output', с интервалом между строками 'out_stride' byte. растровое изображение обрезается до out_w/out_h bytes. Вызовите stbtt_GetCodepointBitmapBox, чтобы сначала получить информацию о ширине, высоте и расположении.

  **Форма вызова [`stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2616):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3907)

  Источник: [stb_truetype.h:905](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L905) · [stb_truetype.h:910](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_680ed38b98edbeed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeCodepointBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910)

- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2586)

  то же, что stbtt_MakeCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

  **Форма вызова [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2586):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3902)

  Источник: [stb_truetype.h:911](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L911) · [stb_truetype.h:914](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a0a81f19afa31936).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeCodepointBitmapSubpixelPrefilter](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914)

- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2688)

  **Форма вызова [`stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2688):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3892)

  Источник: [stb_truetype.h:933](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933) · [stb_truetype.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_031a6f26cb84b557).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeGlyphBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933)

- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2642)

  **Форма вызова [`stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2642):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3873)

  Источник: [stb_truetype.h:934](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934) · [stb_truetype.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a52be9f9ed95f5f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeGlyphBitmapSubpixel](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934)

- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2551)

  **Форма вызова [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2551):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4299)

  Источник: [stb_truetype.h:935](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935) · [stb_truetype.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L935)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c082555542385f1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_MakeGlyphBitmapSubpixelPrefilter](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935)

- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2814)

  Передискретизация шрифта повышает качество за счет более качественного позиционирования субпикселей и особенно ценна при меньших размерах текста.

  **Форма вызова [`stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2814):**

  ```lm2
  text\font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4120)

  Источник: [stb_truetype.h:640](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L640) · [stb_truetype.h:655](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ee76426260126798).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackSetSkipMissingCodepoints](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655)

<a id="purpose-rasterization"></a>
## Растеризация и bitmap

Размер шрифта переводят в масштаб, затем растеризуют отдельный glyph или набор в атлас. Упаковка возвращает координаты размещения; выделенные bitmap и SDF освобождаются соответствующими функциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Масштаб и сдвиг растеризации, размер в пикселях, padding и oversampling. Эти параметры задают геометрию итогового bitmap/SDF. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | Растровый буфер с размерами и шагом строки. Width/height и xoff/yoff в функциях получения bitmap принимают размеры и смещение относительно начала glyph. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Контекст упаковки атласа, диапазоны символов и их число. Rects задаёт/получает размещение, chardata хранит сведения для последующего вывода символов. |

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1838)

  **Форма вызова [`stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1838):**

  ```lm2
  text\font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5179)

  Источник: [stb_truetype.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537) · [stb_truetype.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_31c1b15144c8f4fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_BakeFontBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537)

- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2904)

  заполняет svg данными SVG персонажа. возвращает размер данных или 0, если SVG не найден.

  **Форма вызова [`stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2904):**

  ```lm2
  text\font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3823)

  Источник: [stb_truetype.h:880](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L880) · [stb_truetype.h:888](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54f6f7d976b3da29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FreeBitmap](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888)

- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2910)

  **Форма вызова [`stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2910):**

  ```lm2
  text\font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4889)

  Источник: [stb_truetype.h:962](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962) · [stb_truetype.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L962)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b83cb527a23b4f75).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FreeSDF](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962)

- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1861)

  **Форма вызова [`stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1861):**

  ```lm2
  text\font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3974)

  Источник: [stb_truetype.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553) · [stb_truetype.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_76c8c0417902bfe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetBakedQuad](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553)

- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2714)

  Если пропустить != 0, это указывает stb_truetype пропустить любые кодовые точки, для которых нет соответствующего глифа. Если Skip=0, что является значением по умолчанию, то кодовые точки без глифа получают глиф "missing character" шрифта, который по соглашению обычно представляет собой пустое поле.

  **Форма вызова [`stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2714):**

  ```lm2
  text\font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4480)

  Источник: [stb_truetype.h:656](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L656) · [stb_truetype.h:661](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_08a4515e10f25499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetPackedQuad](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661)

- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2876)

  **Форма вызова [`stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2876):**

  ```lm2
  text\font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4072)

  Источник: [stb_truetype.h:592](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592) · [stb_truetype.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe01a7618666fb74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackBegin](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592)

- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2933)

  Инициализирует context упаковки, хранящийся в переданном stbtt_pack_context. Будущие вызовы, использующие этот context, будут упаковывать символы в переданное здесь растровое изображение: растровое изображение канала 1, имеющее ширину * высоту. stride_in_bytes — это расстояние от одной строки до другой (или 0, что означает, что они плотно прилегают друг к другу). "padding" — это величина заполнения между каждым символом (обычно вам нужен '1' для растровых изображений, которые вы будете использовать в качестве texture с билинейной фильтрацией).

  **Форма вызова [`stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2933):**

  ```lm2
  text\font\stb\stbtt_PackEnd(input_spc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4104)

  Источник: [stb_truetype.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L593) · [stb_truetype.h:603](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f5a045ed7289a027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackEnd](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)

- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2783)

  Очищает context упаковки и освобождает всю memory.

  **Форма вызова [`stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2783):**

  ```lm2
  text\font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4455)

  Источник: [stb_truetype.h:604](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L604) · [stb_truetype.h:608](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c040ced8deb7e132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRange](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608)

- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2801)

  **Форма вызова [`stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2801):**

  ```lm2
  text\font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4419)

  Источник: [stb_truetype.h:633](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633) · [stb_truetype.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_953f8a6f064acbd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRanges](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633)

- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2832)

  **Форма вызова [`stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2832):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4264)

  Источник: [stb_truetype.h:667](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667) · [stb_truetype.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f1aabfbcccd96c88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRangesGatherRects](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667)

- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2854)

  **Форма вызова [`stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2854):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4414)

  Источник: [stb_truetype.h:668](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668) · [stb_truetype.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8280e185506b6a15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRangesPackRects](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668)

- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2841)

  **Форма вызова [`stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2841):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4323)

  Источник: [stb_truetype.h:669](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669) · [stb_truetype.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e594ce634eeed8a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackFontRangesRenderIntoRects](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669)

- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2892)

  Создает растровые изображения символов из нескольких диапазонов символов, хранящихся в диапазонах. Обычно это создает более упакованное растровое изображение, чем несколько вызовов stbtt_PackFontRange. Обратите внимание, что вы можете вызывать это несколько раз в пределах одного PackBegin/PackEnd.

  **Форма вызова [`stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2892):**

  ```lm2
  text\font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4110)

  Источник: [stb_truetype.h:634](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L634) · [stb_truetype.h:639](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cf3483946d7657a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_PackSetOversampling](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639)

- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2746)

  растрировать фигуру с помощью квадратичного Безье в растровое изображение

  **Форма вызова [`stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2746):**

  ```lm2
  text\font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3810)

  Источник: [stb_truetype.h:947](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L947) · [stb_truetype.h:948](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fb7dd1bb3b3e8b53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_Rasterize](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948)

<a id="purpose-font"></a>
## Шрифты и параметры

Файл может содержать несколько шрифтов. После выбора смещения и инициализации читают имена, общие метрики и ограничения; исходные байты сохраняют на время работы со шрифтом.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Идентификаторы записи имени шрифта или две строки с длинами для сравнения. Output_buffer с ёмкостью получает стандартное полное имя шрифта в UTF-8. |

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1759)

  **Форма вызова [`stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1759):**

  ```lm2
  text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5206)

  Источник: [stb_truetype.h:1049](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049) · [stb_truetype.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L1049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ba1ec8be22fdecc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_CompareUTF8toUTF16_bigendian](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049)

- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1777)

  Эти function вычисляют дискретизированное field SDF для одного символа, подходящее для хранения в одноканальной texture, выборки с билинейной фильтрацией и тестирования на соответствие значению, превышающему некоторый порог, для создания масштабируемых шрифтов. info -- масштаб шрифта -- управляет размером результирующего растрового изображения SDF так же, как при создании обычного растрового глифа/кодовой точки -- символ для создания SDF для заполнения -- дополнительные "pixels" вокруг символа, которые заполняются расстоянием до символа (не 0), что позволяет использовать такие эффекты, как битовые контуры onedge_value -- значение 0-255  для проверки SDF для восстановления символа (т.е. изоконтура символа) pixel_dist_scale -- на какое значение должен увеличиться SDF при перемещении на один SDF "pixel"  от края (на 0..255 scale), если положительный, > onedge_value находится внутри; если отрицательное значение, < onedge_value находится внутри width,height -- выходная высота и ширина растрового изображения SDF (включая заполнение) xoff,yoff -- выходное начало символа, return value -- двумерный array byte 0..255, width*высота в размере

  **Форма вызова [`stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1777):**

  ```lm2
  text\font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5201)

  Источник: [stb_truetype.h:967](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L967) · [stb_truetype.h:1038](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1d388d4ec20cd9ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FindMatchingFont](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038)

- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2070)

  освобождает данные, выделенные выше

  **Форма вызова [`stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2070):**

  ```lm2
  text\font\stb\stbtt_FindSVGDoc(input_info input_gl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2790)

  Источник: [stb_truetype.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L875) · [stb_truetype.h:877](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_34837e5b78113425).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FindSVGDoc](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877)

- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2516)

  возвращает количество vertex и заполняет *vertices pointer на них, они выражены в координатах "unscaled"

  **Форма вызова [`stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2516):**

  ```lm2
  text\font\stb\stbtt_FreeShape(input_info input_vertices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2785)

  Источник: [stb_truetype.h:864](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L864) · [stb_truetype.h:874](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a1664a7c19edeba7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_FreeShape](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874)

- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2490)

  аналогичен GetFontVMetrics, но возвращает значения "typographic" из таблицы OS/2  (специфично для файлов MS/Windows TTF).

  **Форма вызова [`stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2490):**

  ```lm2
  text\font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2749)

  Источник: [stb_truetype.h:791](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L791) · [stb_truetype.h:796](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0f3421ec8b0096aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontBoundingBox](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796)

- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2384)

  возвращает string (которая может быть byte double с обратным порядком byte, например, для Юникода) и помещает длину в byte в *length.

  **Форма вызова [`stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2384):**

  ```lm2
  text\font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5041)

  Источник: [stb_truetype.h:1054](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1054) · [stb_truetype.h:1061](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b7d3d3b0e0ccc2fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontNameDefault](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061)

- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2406)

  возвращает 1/0 , идентична ли первая string, интерпретируемая как utf8, второй string, интерпретируемой как utf16 с прямым порядком байтов... полезно для string из следующей функции

  **Форма вызова [`stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2406):**

  ```lm2
  text\font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:4946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4946)

  Источник: [stb_truetype.h:1050](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1050) · [stb_truetype.h:1053](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a7978dd191a94fd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontNameString](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053)

- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1793)

  Эта function определит количество шрифтов в файле шрифтов. Файлы коллекции TrueType (.ttc) могут содержать несколько шрифтов, а файлы шрифтов TrueType (.ttf) содержат только один шрифт. Количество шрифтов можно использовать для индексации с помощью предыдущей function, где index находится в диапазоне от нуля до одного меньше, чем общее количество шрифтов. В случае возникновения ошибки возвращается -1.

  **Форма вызова [`stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1793):**

  ```lm2
  text\font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5186)

  Источник: [stb_truetype.h:702](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L702) · [stb_truetype.h:708](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a63cb12e8e481b00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetFontOffsetForIndex](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708)

- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1743)

  ///////////////////////////////////////////////////////////////////////////

  **Форма вызова [`stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1743):**

  ```lm2
  text\font\stb\stbtt_GetNumberOfFonts(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5191)

  Источник: [stb_truetype.h:695](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L695) · [stb_truetype.h:701](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2b0769f198608214).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_GetNumberOfFonts](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701)

- [`text\font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2760)

  **Форма вызова [`stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2760):**

  ```lm2
  text\font\stb\stbtt_InitFont(input_info input_data input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5196)

  Источник: [stb_truetype.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737) · [stb_truetype.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_truetype.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_064eb1312e950004).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_InitFont](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737)

- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1875)

  вычисляет коэффициент масштабирования для создания шрифта шириной 'pixels'. Ширина измеряется как расстояние от левого подшипника до правого подшипника.

  **Форма вызова [`stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1875):**

  ```lm2
  text\font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2779)

  Источник: [stb_truetype.h:771](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L771) · [stb_truetype.h:774](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_24bd89dac92d4325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_ScaleForMappingEmToPixels](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774)

- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1884)

  Если вы собираетесь выполнить несколько операций над одним и тем же символом и хотите ускорить процесс, вызовите эту function с символом, который собираетесь обрабатывать, а затем используйте function на основе глифов вместо function на основе кодовых точек. Возвращает 0, если код символа не определен в шрифте.

  **Форма вызова [`stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1884):**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2767)

  Источник: [stb_truetype.h:750](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L750) · [stb_truetype.h:762](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_949ec7b55761d7bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_ScaleForPixelHeight](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762)

- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1894)

  вычисляет коэффициент масштабирования для создания шрифта, высота "height" которого равна 'pixels'. Высота измеряется как расстояние от самого высокого верха до самого нижнего спускового устройства; другими словами, это эквивалентно вызову stbtt_GetFontVMetrics и вычислению: масштаб = пикселей / (подъем - спуск), поэтому, если вы предпочитаете измерять высоту только по подъему, используйте аналогичный расчет.

  **Форма вызова [`stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1894):**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_truetype.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2773)

  Источник: [stb_truetype.h:763](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L763) · [stb_truetype.h:770](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_424663d9156b1df2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbtt_ScaleForPixelWidth](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770)

[Все группы операторов](../operators.ru.md)
