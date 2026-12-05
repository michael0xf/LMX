# Шрифты

Шрифты — библиотека stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\font`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L1800) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |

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

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L1997) — Получить глиф символа для последующих операций с ним по индексу глифа.
- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1874) — Выделить одноканальное 8-битное изображение глифа и отрисовать его со сглаживанием в заданном масштабе. Значения от 0 до 255 задают покрытие от прозрачного до непрозрачного; `*width` и `*height` получают размеры. Строки изображения идут сверху вниз, пиксели — слева направо.
- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2065) — Получить границы растрового глифа относительно его начала: ширина `ix1-ix0`, высота `iy1-iy0`, положение верхнего левого угла `(leftSideBearing*scale,iy0)`. В растре ось y направлена вниз, в контуре — вверх.
- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2028) — Получить границы растрового глифа как `stbtt_GetCodepointBitmapBox`, с заданным субпиксельным смещением.
- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1837) — Получить растровый глиф как `stbtt_GetCodepointBitmap`, с заданным субпиксельным смещением.
- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2256) — Получить ограничивающий прямоугольник видимой части глифа в немасштабированных координатах.
- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2285) — Получить немасштабированные метрики: `leftSideBearing` — смещение до левого края символа, `advanceWidth` — шаг до следующей позиции.
- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2130) — Получить дополнительное смещение к шагу между символами `ch1` и `ch2`.
- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1911)
- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2214)
- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2226)
- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2680)
- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2654) — Получить положение и толщину подчёркивания из таблицы `post`.
- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2642)
- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2667) — Получить типографские вертикальные метрики из таблицы OS/2 шрифта TTF для MS/Windows.
- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1891)
- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2082)
- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2047)
- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1856)
- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2271)
- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2311)
- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2142)
- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L1930)
- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2190) — Получить SVG-данные символа в `svg` и вернуть их размер; при отсутствии SVG вернуть 0.
- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2202)
- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2298)
- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2348) — Получить пары кернинга шрифта: записать не более `table_length` элементов и вернуть число записанных элементов.
- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2629)
- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2117) — Получить вертикальные метрики шрифта без предварительного создания объекта шрифта.
- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L1986)
- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2498) — Отрисовать глиф в переданный буфер `output` с шагом строки `out_stride` байтов и обрезкой по размерам `out_w` и `out_h`.
- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2444) — Отрисовать глиф как `stbtt_MakeCodepointBitmap`, с заданным субпиксельным смещением.
- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2424) — Отрисовать глиф как `stbtt_MakeCodepointBitmapSubpixel`, с предварительной фильтрацией для oversampling.
- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2515)
- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2463)
- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2401)
- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2008) — При `skip != 0` пропускать кодовые точки, для которых в шрифте нет глифа.

<a id="purpose-rasterization"></a>
## Растеризация и bitmap

Размер шрифта переводят в масштаб, затем растеризуют отдельный glyph или набор в атлас. Упаковка возвращает координаты размещения; выделенные bitmap и SDF освобождаются соответствующими функциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Масштаб и сдвиг растеризации, размер в пикселях, padding и oversampling. Эти параметры задают геометрию итогового bitmap/SDF. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | Растровый буфер с размерами и шагом строки. Width/height и xoff/yoff в функциях получения bitmap принимают размеры и смещение относительно начала glyph. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Контекст упаковки атласа, диапазоны символов и их число. Rects задаёт/получает размещение, chardata хранит сведения для последующего вывода символов. |

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L2101)
- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2604)
- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2609)
- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L2177)
- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2160)
- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2480) — Инициализировать контекст упаковки в переданном `stbtt_pack_context`.
- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2715) — Очистить контекст упаковки и освободить всю память.
- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2377) — Создать растровые изображения символов шрифта с индексом `font_index` в `fontdata`; `font_index=0` выбирает первый шрифт.
- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2546) — Создать растровые изображения символов для нескольких диапазонов из `ranges`.
- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2561)
- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2360)
- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2566) — Отрисовать диапазоны шрифта в размещённые прямоугольники после этапов `GatherRects` и `PackRects`; вместе эти шаги выполняют упаковку, соответствующую `stbtt_PackFontRanges()`.
- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2592) — Повысить качество субпиксельного позиционирования шрифта с помощью oversampling; особенно полезно для мелкого текста.
- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L1952)

<a id="purpose-font"></a>
## Шрифты и параметры

Файл может содержать несколько шрифтов. После выбора смещения и инициализации читают имена, общие метрики и ограничения; исходные байты сохраняют на время работы со шрифтом.

| Аргументы | Назначение и использование |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | Шрифт, его исходные байты/смещение и кодовая точка либо индекс glyph. Байты шрифта сохраняют на время работы с объектом шрифта. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Идентификаторы записи имени шрифта или две строки с длинами для сравнения. Output_buffer с ёмкостью получает стандартное полное имя шрифта в UTF-8. |

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L2240)
- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L2324)
- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L1975)
- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2691)
- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2705) — Получить общую ограничивающую рамку всех символов.
- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2579)
- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2531)
- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1964) — Получить смещение шрифта по индексу в `.ttf`/`.ttc`; индексы начинаются с 0, при выходе за диапазон возвращается -1.
- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L2619) — Определить число шрифтов в файле.
- [`text\font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2336) — Подготовить кешированные данные шрифта по его смещению в файле.
- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1807) — Вычислить масштаб, при котором размер EM составляет `pixels` пикселей.
- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1812) — Вычислить масштаб для высоты шрифта `pixels` пикселей.
- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1817) — Вычислить масштаб для ширины шрифта `pixels` пикселей.

[Все группы операторов](../operators.ru.md)
