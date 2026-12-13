# Шрифты

Шрифты — библиотека stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\font`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L1713) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |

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

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2040)

  Учитывая offset в файле, определяющем шрифт, эта function создает необходимую кэшированную информацию для остальной части системы. Вы должны выделить stbtt_fontinfo самостоятельно, а stbtt_InitFont заполнит его. Вам не нужно делать ничего особенного, чтобы освободить его, поскольку содержимое представляет собой чистые данные без каких-либо дополнительных structure данных. Возвращает 0 в случае сбоя.

  **Форма вызова [`stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2040):**

  ```lm2
  text\font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ///////////////////////////////////////////////////////////////////////////

  CHARACTER TO GLYPH-INDEX CONVERSION

  </details>

  **Реализация в заголовке:** [stb_truetype.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1525) · [Адаптер LMX: text.lm2:2029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029)

  Источник: [stb_truetype.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-738) · [Адаптер LMX: text.lm2:2029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029) · [stb_truetype.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-749) · [Адаптер LMX: text.lm2:2029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_7ce163514c6fa80a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:749 (stb: stbtt_FindGlyphIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-749) · [Адаптер LMX: text.lm2:2029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2029)

- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1933)

  освобождает растровое изображение, расположенное ниже

  **Форма вызова [`stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1933):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3912) · [Адаптер LMX: text.lm2:1917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917)

  Источник: [stb_truetype.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-889) · [Адаптер LMX: text.lm2:1917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917) · [stb_truetype.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-891) · [Адаптер LMX: text.lm2:1917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b2fcb8f5df8f3f61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:891 (stb: stbtt_GetCodepointBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-891) · [Адаптер LMX: text.lm2:1917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1917)

- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2131)

  то же, что stbtt_MakeCodepointBitmapSubpixel, но выполняется предварительная фильтрация (см. stbtt_PackSetOversampling)

  **Форма вызова [`stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2131):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2862) · [Адаптер LMX: text.lm2:2116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116)

  Источник: [stb_truetype.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-915) · [Адаптер LMX: text.lm2:2116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116) · [stb_truetype.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-918) · [Адаптер LMX: text.lm2:2116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0fa04ae3cf9e49ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:918 (stb: stbtt_GetCodepointBitmapBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-918) · [Адаптер LMX: text.lm2:2116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2116)

- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2091)

  получить bbox растрового изображения, центрированный вокруг начала координат глифа; поэтому ширина растрового изображения равна ix1-ix0, высота — iy1-iy0, а место для размещения растрового изображения в левом верхнем углу — (leftSideBearing*scale,iy0). (Обратите внимание, что растровое изображение использует y-увеличение вниз, а фигура использует y-увеличение вверх, поэтому CodepointBitmapBox и CodepointBox инвертируются.)

  **Форма вызова [`stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2091):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2857) · [Адаптер LMX: text.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072)

  Источник: [stb_truetype.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-919) · [Адаптер LMX: text.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072) · [stb_truetype.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-925) · [Адаптер LMX: text.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_abc6931c06e702cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:925 (stb: stbtt_GetCodepointBitmapBoxSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-925) · [Адаптер LMX: text.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2072)

- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1891)

  выделяет достаточно большое одноканальное растровое изображение с разрешением 8 бит на пиксель и отображает в нем указанный символ/глиф в указанном масштабе со сглаживанием. 0 — без покрытия (прозрачный), 255 — полностью закрытый (непрозрачный). *width и *height заполняются шириной и высотой растрового изображения, которые хранятся слева направо и сверху вниз.

  **Форма вызова [`stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1891):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  xoff/yoff — это offset в пикселях от начала координат глифа до верхнего левого угла растрового изображения.

  </details>

  **Реализация в заголовке:** [stb_truetype.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3897) · [Адаптер LMX: text.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871)

  Источник: [stb_truetype.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-892) · [Адаптер LMX: text.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871) · [stb_truetype.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-900) · [Адаптер LMX: text.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_45c81b55e7b4835b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:900 (stb: stbtt_GetCodepointBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-900) · [Адаптер LMX: text.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1871)

- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2237)

  дополнительная сумма для добавления к значению 'advance' между ch1 и ch2

  **Форма вызова [`stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2237):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
  ```

  **Реализация в заголовке:** [stb_truetype.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1687) · [Адаптер LMX: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224)

  Источник: [stb_truetype.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-810) · [Адаптер LMX: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224) · [stb_truetype.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-812) · [Адаптер LMX: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9aac3fcb8f60a71b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:812 (stb: stbtt_GetCodepointBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-812) · [Адаптер LMX: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2224)

- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2192)

  положение и толщина подчеркивания, как определено в таблице "post".

  **Форма вызова [`stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2192):**

  ```lm2
  text\font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

  </details>

  **Реализация в заголовке:** [stb_truetype.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2714) · [Адаптер LMX: text.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182)

  Источник: [stb_truetype.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-800) · [Адаптер LMX: text.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182) · [stb_truetype.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-804) · [Адаптер LMX: text.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a9204f079e2ed5f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:804 (stb: stbtt_GetCodepointHMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-804) · [Адаптер LMX: text.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2182)

- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2165)

  leftSideBearing — это offset от текущего горизонтального положения до левого края символа. advanceWidth — это offset от текущего горизонтального положения до следующего горизонтального положения. Они выражаются в немасштабированных координатах.

  **Форма вызова [`stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2165):**

  ```lm2
  text\font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2707) · [Адаптер LMX: text.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154)

  Источник: [stb_truetype.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-805) · [Адаптер LMX: text.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154) · [stb_truetype.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-809) · [Адаптер LMX: text.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_113d407437c1314f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:809 (stb: stbtt_GetCodepointKernAdvance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-809) · [Адаптер LMX: text.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2154)

- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1977)

  **Форма вызова [`stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1977):**

  ```lm2
  text\font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4884) · [Адаптер LMX: text.lm2:1958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958)

  Источник: [stb_truetype.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-966) · [Адаптер LMX: text.lm2:1958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958) · [stb_truetype.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-966) · [Адаптер LMX: text.lm2:1958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c81c40eb31d4d962).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:966 (stb: stbtt_GetCodepointSDF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-966) · [Адаптер LMX: text.lm2:1958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1958)

- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2067)

  **Форма вызова [`stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2067):**

  ```lm2
  text\font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2824) · [Адаптер LMX: text.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058)

  Источник: [stb_truetype.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-878) · [Адаптер LMX: text.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058) · [stb_truetype.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-878) · [Адаптер LMX: text.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3307e57ef7bbf927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:878 (stb: stbtt_GetCodepointSVG)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-878) · [Адаптер LMX: text.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2058)

- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2281)

  возвращает ненулевое значение, если для этого глифа ничего не нарисовано

  **Форма вызова [`stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2281):**

  ```lm2
  text\font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
  ```

  **Реализация в заголовке:** [stb_truetype.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1635) · [Адаптер LMX: text.lm2:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271)

  Источник: [stb_truetype.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-860) · [Адаптер LMX: text.lm2:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271) · [stb_truetype.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-862) · [Адаптер LMX: text.lm2:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9a6724ce88b93923).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:862 (stb: stbtt_GetCodepointShape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-862) · [Адаптер LMX: text.lm2:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2271)

- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2374)

  восхождение — это координата над базовой линией, на которую простирается шрифт; спуск — это координата ниже базовой линии, на которую расширяется шрифт (т. е. обычно она отрицательна) lineGap — это расстояние между спуском одной строки и подъемом следующей строки... поэтому вам следует увеличить вертикальное положение на "*ascent - *descent + *lineGap", они выражены в немасштабированных координатах, поэтому вы должны умножить на коэффициент масштабирования для данного размера

  **Форма вызова [`stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2374):**

  ```lm2
  text\font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2731) · [Адаптер LMX: text.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362)

  Источник: [stb_truetype.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-780) · [Адаптер LMX: text.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362) · [stb_truetype.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-787) · [Адаптер LMX: text.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3e5fd449fa1ed91d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:787 (stb: stbtt_GetFontHMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-787) · [Адаптер LMX: text.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2362)

- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2330)

  ограничивающая рамка вокруг всех возможных символов

  **Форма вызова [`stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2330):**

  ```lm2
  text\font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2757) · [Адаптер LMX: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321)

  Источник: [stb_truetype.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-797) · [Адаптер LMX: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321) · [stb_truetype.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-799) · [Адаптер LMX: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a8c582c985c251ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:799 (stb: stbtt_GetFontUnderlineMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-799) · [Адаптер LMX: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2321)

- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2345)

  вычисляет коэффициент масштабирования для создания шрифта, размер EM которого сопоставлен с высотой 'pixels'. Вероятно, это то, что вычисляют традиционные API, но я не уверен.

  **Форма вызова [`stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2345):**

  ```lm2
  text\font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2724) · [Адаптер LMX: text.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335)

  Источник: [stb_truetype.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-775) · [Адаптер LMX: text.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335) · [stb_truetype.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-779) · [Адаптер LMX: text.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b0a4056c7052fe65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:779 (stb: stbtt_GetFontVMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-779) · [Адаптер LMX: text.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2335)

- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2358)

  **Форма вызова [`stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2358):**

  ```lm2
  text\font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2738) · [Адаптер LMX: text.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2349)

  Источник: [stb_truetype.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-790) · [Адаптер LMX: text.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_013af1b2b2453109).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:790 (stb: stbtt_GetFontVMetricsOS2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-790) · [Адаптер LMX: text.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2349)

- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1953)

  то же, что stbtt_GetCodepointBitmapBox, но для персонажа можно указать субпиксельный сдвиг

  **Форма вызова [`stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1953):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие function эквивалентны вышеуказанным function, но работают с index глифов вместо кодовых точек Unicode (для эффективности)

  </details>

  **Реализация в заголовке:** [stb_truetype.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3868) · [Адаптер LMX: text.lm2:1937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937)

  Источник: [stb_truetype.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-926) · [Адаптер LMX: text.lm2:1937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937) · [stb_truetype.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-931) · [Адаптер LMX: text.lm2:1937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fa89d79d6f8641eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:931 (stb: stbtt_GetGlyphBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-931) · [Адаптер LMX: text.lm2:1937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1937)

- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2149)

  **Форма вызова [`stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2149):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2852) · [Адаптер LMX: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135)

  Источник: [stb_truetype.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-936) · [Адаптер LMX: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135) · [stb_truetype.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-936) · [Адаптер LMX: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_83c3387019b897ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:936 (stb: stbtt_GetGlyphBitmapBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-936) · [Адаптер LMX: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2135)

- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2111)

  **Форма вызова [`stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2111):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2834) · [Адаптер LMX: text.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095)

  Источник: [stb_truetype.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-937) · [Адаптер LMX: text.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095) · [stb_truetype.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-937) · [Адаптер LMX: text.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0b33d68b6dea4f41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:937 (stb: stbtt_GetGlyphBitmapBoxSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-937) · [Адаптер LMX: text.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2095)

- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1912)

  **Форма вызова [`stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1912):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3828) · [Адаптер LMX: text.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895)

  Источник: [stb_truetype.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-932) · [Адаптер LMX: text.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895) · [stb_truetype.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-932) · [Адаптер LMX: text.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0e477a172496d271).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:932 (stb: stbtt_GetGlyphBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-932) · [Адаптер LMX: text.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1895)

- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2253)

  **Форма вызова [`stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2253):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
  ```

  **Реализация в заголовке:** [stb_truetype.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1671) · [Адаптер LMX: text.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241)

  Источник: [stb_truetype.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-818) · [Адаптер LMX: text.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241) · [stb_truetype.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-818) · [Адаптер LMX: text.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_92af9fea25f18ebb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:818 (stb: stbtt_GetGlyphBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-818) · [Адаптер LMX: text.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2241)

- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2219)

  Получает ограничивающую рамку видимой части глифа в немасштабированных координатах.

  **Форма вызова [`stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2219):**

  ```lm2
  text\font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2363) · [Адаптер LMX: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209)

  Источник: [stb_truetype.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-813) · [Адаптер LMX: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209) · [stb_truetype.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-815) · [Адаптер LMX: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_489d9036355a66ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:815 (stb: stbtt_GetGlyphHMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-815) · [Адаптер LMX: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2209)

- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2177)

  **Форма вызова [`stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2177):**

  ```lm2
  text\font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2694) · [Адаптер LMX: text.lm2:2169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169)

  Источник: [stb_truetype.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-817) · [Адаптер LMX: text.lm2:2169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169) · [stb_truetype.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-817) · [Адаптер LMX: text.lm2:2169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c72f68e197285ca7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:817 (stb: stbtt_GetGlyphKernAdvance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-817) · [Адаптер LMX: text.lm2:2169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2169)

- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L2001)

  освобождает растровое изображение SDF, расположенное ниже

  **Форма вызова [`stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L2001):**

  ```lm2
  text\font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4692) · [Адаптер LMX: text.lm2:1981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981)

  Источник: [stb_truetype.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-963) · [Адаптер LMX: text.lm2:1981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981) · [stb_truetype.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-965) · [Адаптер LMX: text.lm2:1981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_46c1e3194b691975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:965 (stb: stbtt_GetGlyphSDF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-965) · [Адаптер LMX: text.lm2:1981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1981)

- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2054)

  **Форма вызова [`stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2054):**

  ```lm2
  text\font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2807) · [Адаптер LMX: text.lm2:2045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045)

  Источник: [stb_truetype.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-879) · [Адаптер LMX: text.lm2:2045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045) · [stb_truetype.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-879) · [Адаптер LMX: text.lm2:2045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_796693376c813002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:879 (stb: stbtt_GetGlyphSVG)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-879) · [Адаптер LMX: text.lm2:2045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2045)

- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2267)

  **Форма вызова [`stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2267):**

  ```lm2
  text\font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2355) · [Адаптер LMX: text.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258)

  Источник: [stb_truetype.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-863) · [Адаптер LMX: text.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258) · [stb_truetype.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-863) · [Адаптер LMX: text.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9a81821d53cfb931).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:863 (stb: stbtt_GetGlyphShape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-863) · [Адаптер LMX: text.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2258)

- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2205)

  **Форма вызова [`stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2205):**

  ```lm2
  text\font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2375) · [Адаптер LMX: text.lm2:2196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196)

  Источник: [stb_truetype.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-816) · [Адаптер LMX: text.lm2:2196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196) · [stb_truetype.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-816) · [Адаптер LMX: text.lm2:2196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_461d6ab56b748f98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:816 (stb: stbtt_GetGlyphVMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-816) · [Адаптер LMX: text.lm2:2196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2196)

- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2404)

  **Форма вызова [`stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2404):**

  ```lm2
  text\font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2396) · [Адаптер LMX: text.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395)

  Источник: [stb_truetype.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-829) · [Адаптер LMX: text.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395) · [stb_truetype.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-829) · [Адаптер LMX: text.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_005b33f77b8b2ad4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:829 (stb: stbtt_GetKerningTable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-829) · [Адаптер LMX: text.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2395)

- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2779)

  **Форма вызова [`stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2779):**

  ```lm2
  text\font\stb\stbtt_GetKerningTableLength(input_info)
  ```

  <a id="worked-capi_188da48024c3241a"></a>
  **Пример на LMX · `stbtt_GetKerningTableLength`**

  Сравним результат `stbtt_GetKerningTableLength` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := text\font\stb\stbtt_GetKerningTableLength(info)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [stb_truetype.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2381) · [Адаптер LMX: text.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2774)

  Источник: [stb_truetype.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-828) · [Адаптер LMX: text.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_188da48024c3241a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:828 (stb: stbtt_GetKerningTableLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-828) · [Адаптер LMX: text.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2774)

- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1789)

  **Форма вызова [`stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1789):**

  ```lm2
  text\font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4467) · [Адаптер LMX: text.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777)

  Источник: [stb_truetype.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-568) · [Адаптер LMX: text.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777) · [stb_truetype.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-568) · [Адаптер LMX: text.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e8233bff2977512d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:568 (stb: stbtt_GetScaledFontVMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-568) · [Адаптер LMX: text.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1777)

- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2025)

  **Форма вызова [`stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2025):**

  ```lm2
  text\font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
  ```

  **Реализация в заголовке:** [stb_truetype.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1692) · [Адаптер LMX: text.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2018)

  Источник: [stb_truetype.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-859) · [Адаптер LMX: text.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2018)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_734526c0ee35157a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:859 (stb: stbtt_IsGlyphEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-859) · [Адаптер LMX: text.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2018)

- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2539)

  то же, что stbtt_GetCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

  **Форма вызова [`stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2539):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3917) · [Адаптер LMX: text.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523)

  Источник: [stb_truetype.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-901) · [Адаптер LMX: text.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523) · [stb_truetype.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-904) · [Адаптер LMX: text.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_63faa20bd83e533c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:904 (stb: stbtt_MakeCodepointBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-904) · [Адаптер LMX: text.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2523)

- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2497)

  то же самое, что stbtt_GetCodepointBitmap, но вы передаете в storage растровое изображение в виде 'output', с интервалом между строками 'out_stride' byte. растровое изображение обрезается до out_w/out_h bytes. Вызовите stbtt_GetCodepointBitmapBox, чтобы сначала получить информацию о ширине, высоте и расположении.

  **Форма вызова [`stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2497):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3907) · [Адаптер LMX: text.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477)

  Источник: [stb_truetype.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-905) · [Адаптер LMX: text.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477) · [stb_truetype.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-910) · [Адаптер LMX: text.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_680ed38b98edbeed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:910 (stb: stbtt_MakeCodepointBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-910) · [Адаптер LMX: text.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2477)

- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2472)

  то же, что stbtt_MakeCodepointBitmap, но для персонажа можно указать субпиксельный сдвиг

  **Форма вызова [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2472):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3902) · [Адаптер LMX: text.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448)

  Источник: [stb_truetype.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-911) · [Адаптер LMX: text.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448) · [stb_truetype.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-914) · [Адаптер LMX: text.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a0a81f19afa31936).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:914 (stb: stbtt_MakeCodepointBitmapSubpixelPrefilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-914) · [Адаптер LMX: text.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2448)

- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2558)

  **Форма вызова [`stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2558):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3892) · [Адаптер LMX: text.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543)

  Источник: [stb_truetype.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-933) · [Адаптер LMX: text.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543) · [stb_truetype.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-933) · [Адаптер LMX: text.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_031a6f26cb84b557).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:933 (stb: stbtt_MakeGlyphBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-933) · [Адаптер LMX: text.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2543)

- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2518)

  **Форма вызова [`stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2518):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3873) · [Адаптер LMX: text.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501)

  Источник: [stb_truetype.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-934) · [Адаптер LMX: text.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501) · [stb_truetype.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-934) · [Адаптер LMX: text.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a52be9f9ed95f5f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:934 (stb: stbtt_MakeGlyphBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-934) · [Адаптер LMX: text.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2501)

- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2444)

  **Форма вызова [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2444):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4299) · [Адаптер LMX: text.lm2:2421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421)

  Источник: [stb_truetype.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-935) · [Адаптер LMX: text.lm2:2421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421) · [stb_truetype.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-935) · [Адаптер LMX: text.lm2:2421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c082555542385f1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:935 (stb: stbtt_MakeGlyphBitmapSubpixelPrefilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-935) · [Адаптер LMX: text.lm2:2421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2421)

- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2677)

  Передискретизация шрифта повышает качество за счет более качественного позиционирования субпикселей и особенно ценна при меньших размерах текста.

  **Форма вызова [`stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2677):**

  ```lm2
  text\font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает величину передискретизации для всех последующих вызовов stbtt_PackFontRange(s) или stbtt_PackFontRangesGatherRects для данного context пакета. Значение по умолчанию (без передискретизации) достигается с помощью h_oversample=1
   и v_oversample=1. . Общее количество необходимых пикселей h_oversample*v_oversample  больше, чем значение по умолчанию; например, передискретизация 2x2 требует в 4 раза больше памяти, чем 1x1. Для достижения наилучших результатов визуализируйте texture с передискретизацией с помощью билинейной фильтрации. Посмотрите файл readme в stb/tests/oversample для получения информации о шрифтах с избыточной выборкой.

  Для использования с PackFontRangesGather и т. д. необходимо установить его перед вызовом PackFontRangesGatherRects.

  </details>

  **Реализация в заголовке:** [stb_truetype.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4120) · [Адаптер LMX: text.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669)

  Источник: [stb_truetype.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-640) · [Адаптер LMX: text.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669) · [stb_truetype.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-655) · [Адаптер LMX: text.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ee76426260126798).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:655 (stb: stbtt_PackSetSkipMissingCodepoints)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-655) · [Адаптер LMX: text.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2669)

<a id="purpose-rasterization"></a>
## Растеризация и bitmap

Размер шрифта переводят в масштаб, затем растеризуют отдельный glyph или набор в атлас. Упаковка возвращает координаты размещения; выделенные bitmap и SDF освобождаются соответствующими функциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Масштаб и сдвиг растеризации, размер в пикселях, padding и oversampling. Эти параметры задают геометрию итогового bitmap/SDF. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | Растровый буфер с размерами и шагом строки. Width/height и xoff/yoff в функциях получения bitmap принимают размеры и смещение относительно начала glyph. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Контекст упаковки атласа, диапазоны символов и их число. Rects задаёт/получает размещение, chardata хранит сведения для последующего вывода символов. |

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1812)

  **Форма вызова [`stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1812):**

  ```lm2
  text\font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
  ```

  **Реализация в заголовке:** [stb_truetype.h:5179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5179) · [Адаптер LMX: text.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794)

  Источник: [stb_truetype.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-537) · [Адаптер LMX: text.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794) · [stb_truetype.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-537) · [Адаптер LMX: text.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_31c1b15144c8f4fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:537 (stb: stbtt_BakeFontBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-537) · [Адаптер LMX: text.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1794)

- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2763)

  заполняет svg данными SVG персонажа. возвращает размер данных или 0, если SVG не найден.

  **Форма вызова [`stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2763):**

  ```lm2
  text\font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ///////////////////////////////////////////////////////////////////////////

  BITMAP RENDERING

  </details>

  **Реализация в заголовке:** [stb_truetype.h:3823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3823) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

  Источник: [stb_truetype.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-880) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756) · [stb_truetype.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-888) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54f6f7d976b3da29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:888 (stb: stbtt_FreeBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-888) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2769)

  **Форма вызова [`stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2769):**

  ```lm2
  text\font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4889) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

  Источник: [stb_truetype.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756) · [stb_truetype.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b83cb527a23b4f75).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:962 (stb: stbtt_FreeSDF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2756)

- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1833)

  **Форма вызова [`stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1833):**

  ```lm2
  text\font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3974) · [Адаптер LMX: text.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817)

  Источник: [stb_truetype.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-553) · [Адаптер LMX: text.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817) · [stb_truetype.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-554) · [Адаптер LMX: text.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_76c8c0417902bfe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:553 (stb: stbtt_GetBakedQuad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-553) · [Адаптер LMX: text.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1817)

- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2582)

  Если пропустить != 0, это указывает stb_truetype пропустить любые кодовые точки, для которых нет соответствующего глифа. Если Skip=0, что является значением по умолчанию, то кодовые точки без глифа получают глиф "missing character" шрифта, который по соглашению обычно представляет собой пустое поле.

  **Форма вызова [`stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2582):**

  ```lm2
  text\font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4480) · [Адаптер LMX: text.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563)

  Источник: [stb_truetype.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-656) · [Адаптер LMX: text.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563) · [stb_truetype.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-661) · [Адаптер LMX: text.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_08a4515e10f25499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:661 (stb: stbtt_GetPackedQuad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-661) · [Адаптер LMX: text.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2563)

- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2736)

  **Форма вызова [`stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2736):**

  ```lm2
  text\font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4072) · [Адаптер LMX: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722)

  Источник: [stb_truetype.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-592) · [Адаптер LMX: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722) · [stb_truetype.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-592) · [Адаптер LMX: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe01a7618666fb74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:592 (stb: stbtt_PackBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-592) · [Адаптер LMX: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2722)

- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2792)

  Инициализирует context упаковки, хранящийся в переданном stbtt_pack_context. Будущие вызовы, использующие этот context, будут упаковывать символы в переданное здесь растровое изображение: растровое изображение канала 1, имеющее ширину * высоту. stride_in_bytes — это расстояние от одной строки до другой (или 0, что означает, что они плотно прилегают друг к другу). "padding" — это величина заполнения между каждым символом (обычно вам нужен '1' для растровых изображений, которые вы будете использовать в качестве texture с билинейной фильтрацией).

  **Форма вызова [`stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2792):**

  ```lm2
  text\font\stb\stbtt_PackEnd(input_spc)
  ```

  <a id="worked-capi_f5a045ed7289a027"></a>
  **Пример на LMX · `stbtt_PackEnd`**

  Посчитаем вызовы `stbtt_PackEnd` при обработке очередного элемента.

  ```lm2
  if: hasItem
      text\font\stb\stbtt_PackEnd(spc)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0 в случае неудачи и 1 в случае успеха.

  </details>

  **Реализация в заголовке:** [stb_truetype.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4104) · [Адаптер LMX: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784)

  Источник: [stb_truetype.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-593) · [Адаптер LMX: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784) · [stb_truetype.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-603) · [Адаптер LMX: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f5a045ed7289a027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:603 (stb: stbtt_PackEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-603) · [Адаптер LMX: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2784)

- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2646)

  Очищает context упаковки и освобождает всю memory.

  **Форма вызова [`stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2646):**

  ```lm2
  text\font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4455) · [Адаптер LMX: text.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628)

  Источник: [stb_truetype.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-604) · [Адаптер LMX: text.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628) · [stb_truetype.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-608) · [Адаптер LMX: text.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c040ced8deb7e132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:608 (stb: stbtt_PackFontRange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-608) · [Адаптер LMX: text.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2628)

- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2664)

  **Форма вызова [`stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2664):**

  ```lm2
  text\font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4419) · [Адаптер LMX: text.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651)

  Источник: [stb_truetype.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-633) · [Адаптер LMX: text.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651) · [stb_truetype.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-633) · [Адаптер LMX: text.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_953f8a6f064acbd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:633 (stb: stbtt_PackFontRanges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-633) · [Адаптер LMX: text.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2651)

- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2695)

  **Форма вызова [`stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2695):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4264) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

  Источник: [stb_truetype.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-667) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682) · [stb_truetype.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-667) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f1aabfbcccd96c88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:667 (stb: stbtt_PackFontRangesGatherRects)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-667) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2717)

  **Форма вызова [`stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2717):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4414) · [Адаптер LMX: text.lm2:2709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709)

  Источник: [stb_truetype.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-668) · [Адаптер LMX: text.lm2:2709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709) · [stb_truetype.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-668) · [Адаптер LMX: text.lm2:2709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8280e185506b6a15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:668 (stb: stbtt_PackFontRangesPackRects)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-668) · [Адаптер LMX: text.lm2:2709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2709)

- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2704)

  **Форма вызова [`stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2704):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4323) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

  Источник: [stb_truetype.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-669) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682) · [stb_truetype.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-669) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e594ce634eeed8a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:669 (stb: stbtt_PackFontRangesRenderIntoRects)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-669) · [Адаптер LMX: text.lm2:2682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2682)

- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2751)

  Создает растровые изображения символов из нескольких диапазонов символов, хранящихся в диапазонах. Обычно это создает более упакованное растровое изображение, чем несколько вызовов stbtt_PackFontRange. Обратите внимание, что вы можете вызывать это несколько раз в пределах одного PackBegin/PackEnd.

  **Форма вызова [`stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2751):**

  ```lm2
  text\font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4110) · [Адаптер LMX: text.lm2:2741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741)

  Источник: [stb_truetype.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-634) · [Адаптер LMX: text.lm2:2741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741) · [stb_truetype.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-639) · [Адаптер LMX: text.lm2:2741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cf3483946d7657a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:639 (stb: stbtt_PackSetOversampling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-639) · [Адаптер LMX: text.lm2:2741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2741)

- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2609)

  растрировать фигуру с помощью квадратичного Безье в растровое изображение

  **Форма вызова [`stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2609):**

  ```lm2
  text\font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
  ```

  **Реализация в заголовке:** [stb_truetype.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-3810) · [Адаптер LMX: text.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587)

  Источник: [stb_truetype.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-947) · [Адаптер LMX: text.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587) · [stb_truetype.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-948) · [Адаптер LMX: text.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fb7dd1bb3b3e8b53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:948 (stb: stbtt_Rasterize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-948) · [Адаптер LMX: text.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2587)

<a id="purpose-font"></a>
## Шрифты и параметры

Файл может содержать несколько шрифтов. После выбора смещения и инициализации читают имена, общие метрики и ограничения; исходные байты сохраняют на время работы со шрифтом.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Идентификаторы записи имени шрифта или две строки с длинами для сравнения. Output_buffer с ёмкостью получает стандартное полное имя шрифта в UTF-8. |

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1738)

  **Форма вызова [`stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1738):**

  ```lm2
  text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
  ```

  **Реализация в заголовке:** [stb_truetype.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5206) · [Адаптер LMX: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727)

  Источник: [stb_truetype.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1049) · [Адаптер LMX: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727) · [stb_truetype.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1049) · [Адаптер LMX: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ba1ec8be22fdecc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1049 (stb: stbtt_CompareUTF8toUTF16_bigendian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1049) · [Адаптер LMX: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1727)

- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1756)

  Эти function вычисляют дискретизированное field SDF для одного символа, подходящее для хранения в одноканальной texture, выборки с билинейной фильтрацией и тестирования на соответствие значению, превышающему некоторый порог, для создания масштабируемых шрифтов. info -- масштаб шрифта -- управляет размером результирующего растрового изображения SDF так же, как при создании обычного растрового глифа/кодовой точки -- символ для создания SDF для заполнения -- дополнительные "pixels" вокруг символа, которые заполняются расстоянием до символа (не 0), что позволяет использовать такие эффекты, как битовые контуры onedge_value -- значение 0-255  для проверки SDF для восстановления символа (т.е. изоконтура символа) pixel_dist_scale -- на какое значение должен увеличиться SDF при перемещении на один SDF "pixel"  от края (на 0..255 scale), если положительный, > onedge_value находится внутри; если отрицательное значение, < onedge_value находится внутри width,height -- выходная высота и ширина растрового изображения SDF (включая заполнение) xoff,yoff -- выходное начало символа, return value -- двумерный array byte 0..255, width*высота в размере

  **Форма вызова [`stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1756):**

  ```lm2
  text\font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти function вычисляют дискретизированное field SDF для одного символа, подходящее для хранения в одноканальной texture, выборки с билинейной фильтрацией и тестирования на соответствие значению, превышающему некоторый порог, для создания масштабируемых шрифтов. info -- масштаб шрифта -- управляет размером результирующего растрового изображения SDF так же, как при создании обычного растрового глифа/кодовой точки -- символ для создания SDF для заполнения -- дополнительные "pixels" вокруг символа, которые заполняются расстоянием до символа (не 0), что позволяет использовать такие эффекты, как битовые контуры onedge_value -- значение 0-255  для проверки SDF для восстановления символа (т.е. изоконтура символа) pixel_dist_scale -- на какое значение должен увеличиться SDF при перемещении на один SDF "pixel"  от края (на 0..255 scale), если положительный, > onedge_value находится внутри; если отрицательное значение, < onedge_value находится внутри width,height -- выходная высота и ширина растрового изображения SDF (включая заполнение) xoff,yoff -- выходное начало символа, return value -- двумерный array byte 0..255, width*высота в размере

  pixel_dist_scale и onedge_value — это масштаб и offset, которые позволяют оптимально использовать ограниченный 0..255  для вашего приложения, жертвуя точностью и спецэффектами. Значения SDF вне диапазона 0..255 a ограничиваются значением 0..255.

  Пример:
  Scale = stbtt_ScaleForPixelHeight(22)
  padding = 5
  onedge_value = 180
  pixel_dist_scale = 180/5.0 = 36.0

  Это создаст растровое изображение SDF, в котором высота символа составляет около 22 пикселей, а высота всего растрового изображения — около 22+5+5=32  пикселей. Чтобы создать фигуру с заливкой, выберите SDF в каждом пикселе и заполните пиксель, если значение SDF больше или равно 180/255. (. На самом деле вам понадобится сглаживание, что выходит за рамки этого примера.) Кроме того, вы можете вычислить контуры offset (например, для обводки границы символа внутри и снаружи или только снаружи).

  Например, чтобы заполнить вне символа до пикселей 3 SDF
  , вы должны сравнить его с (180-36.0*3)/255 = 72/255. . Вышеуказанный выбор переменных отображает диапазон от пикселей 5 вне формы до пикселей 2 внутри формы до 0..255; . Это предназначено в первую очередь только для применения внешних эффектов (внутренний диапазон необходим для обеспечения правильного сглаживание шрифта *меньших* размеров)

  function вычисляет SDF аналитически для каждого пикселя SDF, а не, например,
  создание растрового изображения с более высоким разрешением и его аппроксимация. Теоретически качество должно быть максимально высоким для SDF такого размера и представления, но неясно, верно ли это на практике (возможно, создание растрового изображения с более высоким разрешением и вычисления на его основе могут предотвратить выпадение).

  Алгоритм вообще не был оптимизирован, поэтому ожидайте, что он будет медленным при вычислении большого количества символов или очень больших размеров.

  ////////////////////////////////////////////////////////////////////////////

  Ищем правильный шрифт...

  Вам действительно следует просто решить эту проблему в автономном режиме, сохранить свои собственные таблицы.
  что это за шрифт, и не пытайтесь получить это из файла .ttf.
  Это потому, что извлечь его из файла .ttf очень сложно, потому что имена в файле могут появляться во многих возможных кодировках, на многих возможных языках и, например, если вам нужно сравнение без учета регистра, детали этого зависят от кодировки и языка сложным образом (фактически недостаточно указано в truetype, но также гигантское).

  Но использовать предоставленные function можно двумя возможными способами:
  stbtt_FindMatchingFont() будет использовать *чувствительные к регистру* сравнения имен в кодировке Unicode, чтобы попытаться найти нужный вам шрифт; вы можете запустить это перед вызовом stbtt_InitFont()

  stbtt_GetFontNameString() , что позволит вам самостоятельно получить любые string из файла и выполнить их собственные сравнения.
  Сначала вам нужно было вызвать stbtt_InitFont().

  </details>

  **Реализация в заголовке:** [stb_truetype.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5201) · [Адаптер LMX: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743)

  Источник: [stb_truetype.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-967) · [Адаптер LMX: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743) · [stb_truetype.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1038) · [Адаптер LMX: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1d388d4ec20cd9ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1038 (stb: stbtt_FindMatchingFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1038) · [Адаптер LMX: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1743)

- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2014)

  освобождает данные, выделенные выше

  **Форма вызова [`stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2014):**

  ```lm2
  text\font\stb\stbtt_FindSVGDoc(input_info input_gl)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2790) · [Адаптер LMX: text.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006)

  Источник: [stb_truetype.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-875) · [Адаптер LMX: text.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006) · [stb_truetype.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-877) · [Адаптер LMX: text.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_34837e5b78113425).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:877 (stb: stbtt_FindSVGDoc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-877) · [Адаптер LMX: text.lm2:2006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2006)

- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2416)

  возвращает количество vertex и заполняет *vertices pointer на них, они выражены в координатах "unscaled"

  **Форма вызова [`stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2416):**

  ```lm2
  text\font\stb\stbtt_FreeShape(input_info input_vertices)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Форма представляет собой серию контуров. Каждый из них начинается с STBTT_moveto, затем состоит из серии смешанных сегментов STBTT_lineto и STBTT_curveto. Lineto рисует линию от предыдущей конечной точки до ее x,y; кривая to рисует квадратичную кривую Безье от предыдущей конечной точки до ее x,y, используя cx,cy в качестве контрольной точки Безье.

  </details>

  **Реализация в заголовке:** [stb_truetype.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2785) · [Адаптер LMX: text.lm2:2409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409)

  Источник: [stb_truetype.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-864) · [Адаптер LMX: text.lm2:2409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409) · [stb_truetype.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-874) · [Адаптер LMX: text.lm2:2409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a1664a7c19edeba7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:874 (stb: stbtt_FreeShape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-874) · [Адаптер LMX: text.lm2:2409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2409)

- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2390)

  аналогичен GetFontVMetrics, но возвращает значения "typographic" из таблицы OS/2  (специфично для файлов MS/Windows TTF).

  **Форма вызова [`stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2390):**

  ```lm2
  text\font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 1 в случае успеха (таблица присутствует), 0 в случае неудачи.

  </details>

  **Реализация в заголовке:** [stb_truetype.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2749) · [Адаптер LMX: text.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379)

  Источник: [stb_truetype.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-791) · [Адаптер LMX: text.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379) · [stb_truetype.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-796) · [Адаптер LMX: text.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0f3421ec8b0096aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:796 (stb: stbtt_GetFontBoundingBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-796) · [Адаптер LMX: text.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2379)

- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2297)

  возвращает string (которая может быть byte double с обратным порядком byte, например, для Юникода) и помещает длину в byte в *length.

  **Форма вызова [`stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2297):**

  ```lm2
  text\font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  некоторые значения идентификаторов приведены ниже; подробнее см. спецификацию truetype:
  https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
  http://www.microsoft.com/typography/otspec/name.htm

  </details>

  **Реализация в заголовке:** [stb_truetype.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5041) · [Адаптер LMX: text.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286)

  Источник: [stb_truetype.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1054) · [Адаптер LMX: text.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286) · [stb_truetype.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1061) · [Адаптер LMX: text.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b7d3d3b0e0ccc2fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1061 (stb: stbtt_GetFontNameDefault)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1061) · [Адаптер LMX: text.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2286)

- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2316)

  возвращает 1/0 , идентична ли первая string, интерпретируемая как utf8, второй string, интерпретируемой как utf16 с прямым порядком байтов... полезно для string из следующей функции

  **Форма вызова [`stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2316):**

  ```lm2
  text\font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
  ```

  **Реализация в заголовке:** [stb_truetype.h:4946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4946) · [Адаптер LMX: text.lm2:2302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302)

  Источник: [stb_truetype.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1050) · [Адаптер LMX: text.lm2:2302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302) · [stb_truetype.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1053) · [Адаптер LMX: text.lm2:2302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a7978dd191a94fd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:1053 (stb: stbtt_GetFontNameString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-1053) · [Адаптер LMX: text.lm2:2302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2302)

- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1772)

  Эта function определит количество шрифтов в файле шрифтов. Файлы коллекции TrueType (.ttc) могут содержать несколько шрифтов, а файлы шрифтов TrueType (.ttf) содержат только один шрифт. Количество шрифтов можно использовать для индексации с помощью предыдущей function, где index находится в диапазоне от нуля до одного меньше, чем общее количество шрифтов. В случае возникновения ошибки возвращается -1.

  **Форма вызова [`stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1772):**

  ```lm2
  text\font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
  ```

  **Реализация в заголовке:** [stb_truetype.h:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5186) · [Адаптер LMX: text.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761)

  Источник: [stb_truetype.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-702) · [Адаптер LMX: text.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761) · [stb_truetype.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-708) · [Адаптер LMX: text.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a63cb12e8e481b00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:708 (stb: stbtt_GetFontOffsetForIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-708) · [Адаптер LMX: text.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1761)

- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1722)

  ///////////////////////////////////////////////////////////////////////////

  **Форма вызова [`stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1722):**

  ```lm2
  text\font\stb\stbtt_GetNumberOfFonts(input_data)
  ```

  <a id="worked-capi_2b0769f198608214"></a>
  **Пример на LMX · `stbtt_GetNumberOfFonts`**

  Сравним результат `stbtt_GetNumberOfFonts` с порогом 16, включая саму границу.

  ```lm2
  int: measured := text\font\stb\stbtt_GetNumberOfFonts(data), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  FONT LOADING

  </details>

  **Реализация в заголовке:** [stb_truetype.h:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5191) · [Адаптер LMX: text.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716)

  Источник: [stb_truetype.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-695) · [Адаптер LMX: text.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716) · [stb_truetype.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-701) · [Адаптер LMX: text.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2b0769f198608214).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:701 (stb: stbtt_GetNumberOfFonts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-701) · [Адаптер LMX: text.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1716)

- [`text\font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2623)

  **Форма вызова [`stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2623):**

  ```lm2
  text\font\stb\stbtt_InitFont(input_info input_data input_offset)
  ```

  **Реализация в заголовке:** [stb_truetype.h:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-5196) · [Адаптер LMX: text.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614)

  Источник: [stb_truetype.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-737) · [Адаптер LMX: text.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614) · [stb_truetype.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-737) · [Адаптер LMX: text.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_064eb1312e950004).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:737 (stb: stbtt_InitFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-737) · [Адаптер LMX: text.lm2:2614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-2614)

- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1847)

  вычисляет коэффициент масштабирования для создания шрифта шириной 'pixels'. Ширина измеряется как расстояние от левого подшипника до правого подшипника.

  **Форма вызова [`stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1847):**

  ```lm2
  text\font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2779) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

  Источник: [stb_truetype.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-771) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-774) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_24bd89dac92d4325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:774 (stb: stbtt_ScaleForMappingEmToPixels)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-774) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1856)

  Если вы собираетесь выполнить несколько операций над одним и тем же символом и хотите ускорить процесс, вызовите эту function с символом, который собираетесь обрабатывать, а затем используйте function на основе глифов вместо function на основе кодовых точек. Возвращает 0, если код символа не определен в шрифте.

  **Форма вызова [`stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1856):**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ///////////////////////////////////////////////////////////////////////////

  CHARACTER PROPERTIES

  </details>

  **Реализация в заголовке:** [stb_truetype.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2767) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

  Источник: [stb_truetype.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-750) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-762) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_949ec7b55761d7bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:762 (stb: stbtt_ScaleForPixelHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-762) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1866)

  вычисляет коэффициент масштабирования для создания шрифта, высота "height" которого равна 'pixels'. Высота измеряется как расстояние от самого высокого верха до самого нижнего спускового устройства; другими словами, это эквивалентно вызову stbtt_GetFontVMetrics и вычислению: масштаб = пикселей / (подъем - спуск), поэтому, если вы предпочитаете измерять высоту только по подъему, используйте аналогичный расчет.

  **Форма вызова [`stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1866):**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
  ```

  **Реализация в заголовке:** [stb_truetype.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-2773) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

  Источник: [stb_truetype.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-763) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838) · [stb_truetype.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-770) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_424663d9156b1df2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TrueType](https://ru.wikipedia.org/wiki/TrueType) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_truetype.h:770 (stb: stbtt_ScaleForPixelWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-770) · [Адаптер LMX: text.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1838)

[Все группы операторов](../operators.ru.md)
