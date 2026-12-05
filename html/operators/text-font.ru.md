# Шрифты

Шрифты — библиотека stb.

[Все группы операторов](../operators.ru.md)

Группа: `text\font`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |

## Содержание

- [Glyph и метрики](#purpose-glyphs)
- [Растеризация и bitmap](#purpose-rasterization)
- [Шрифты и параметры](#purpose-font)

<a id="purpose-glyphs"></a>
## Glyph и метрики

Кодовая точка преобразуется в индекс glyph выбранного шрифта. Метрики задают положение и продвижение пера, контур — геометрию, bitmap или SDF — растровое представление.

- `text\font\stbtt_FindGlyphIndex` — Получить глиф символа для последующих операций с ним по индексу глифа.
- `text\font\stbtt_GetCodepointBitmap` — Выделить одноканальное 8-битное изображение глифа и отрисовать его со сглаживанием в заданном масштабе. Значения от 0 до 255 задают покрытие от прозрачного до непрозрачного; `*width` и `*height` получают размеры. Строки изображения идут сверху вниз, пиксели — слева направо.
- `text\font\stbtt_GetCodepointBitmapBox` — Получить границы растрового глифа относительно его начала: ширина `ix1-ix0`, высота `iy1-iy0`, положение верхнего левого угла `(leftSideBearing*scale,iy0)`. В растре ось y направлена вниз, в контуре — вверх.
- `text\font\stbtt_GetCodepointBitmapBoxSubpixel` — Получить границы растрового глифа как `stbtt_GetCodepointBitmapBox`, с заданным субпиксельным смещением.
- `text\font\stbtt_GetCodepointBitmapSubpixel` — Получить растровый глиф как `stbtt_GetCodepointBitmap`, с заданным субпиксельным смещением.
- `text\font\stbtt_GetCodepointBox` — Получить ограничивающий прямоугольник видимой части глифа в немасштабированных координатах.
- `text\font\stbtt_GetCodepointHMetrics` — Получить немасштабированные метрики: `leftSideBearing` — смещение до левого края символа, `advanceWidth` — шаг до следующей позиции.
- `text\font\stbtt_GetCodepointKernAdvance` — Получить дополнительное смещение к шагу между символами `ch1` и `ch2`.
- `text\font\stbtt_GetCodepointSDF`
- `text\font\stbtt_GetCodepointSVG`
- `text\font\stbtt_GetCodepointShape`
- `text\font\stbtt_GetFontHMetrics`
- `text\font\stbtt_GetFontUnderlineMetrics` — Получить положение и толщину подчёркивания из таблицы `post`.
- `text\font\stbtt_GetFontVMetrics`
- `text\font\stbtt_GetFontVMetricsOS2` — Получить типографские вертикальные метрики из таблицы OS/2 шрифта TTF для MS/Windows.
- `text\font\stbtt_GetGlyphBitmap`
- `text\font\stbtt_GetGlyphBitmapBox`
- `text\font\stbtt_GetGlyphBitmapBoxSubpixel`
- `text\font\stbtt_GetGlyphBitmapSubpixel`
- `text\font\stbtt_GetGlyphBox`
- `text\font\stbtt_GetGlyphHMetrics`
- `text\font\stbtt_GetGlyphKernAdvance`
- `text\font\stbtt_GetGlyphSDF`
- `text\font\stbtt_GetGlyphSVG` — Получить SVG-данные символа в `svg` и вернуть их размер; при отсутствии SVG вернуть 0.
- `text\font\stbtt_GetGlyphShape`
- `text\font\stbtt_GetGlyphVMetrics`
- `text\font\stbtt_GetKerningTable` — Получить пары кернинга шрифта: записать не более `table_length` элементов и вернуть число записанных элементов.
- `text\font\stbtt_GetKerningTableLength`
- `text\font\stbtt_GetScaledFontVMetrics` — Получить вертикальные метрики шрифта без предварительного создания объекта шрифта.
- `text\font\stbtt_IsGlyphEmpty`
- `text\font\stbtt_MakeCodepointBitmap` — Отрисовать глиф в переданный буфер `output` с шагом строки `out_stride` байтов и обрезкой по размерам `out_w` и `out_h`.
- `text\font\stbtt_MakeCodepointBitmapSubpixel` — Отрисовать глиф как `stbtt_MakeCodepointBitmap`, с заданным субпиксельным смещением.
- `text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter` — Отрисовать глиф как `stbtt_MakeCodepointBitmapSubpixel`, с предварительной фильтрацией для oversampling.
- `text\font\stbtt_MakeGlyphBitmap`
- `text\font\stbtt_MakeGlyphBitmapSubpixel`
- `text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`
- `text\font\stbtt_PackSetSkipMissingCodepoints` — При `skip != 0` пропускать кодовые точки, для которых в шрифте нет глифа.

<a id="purpose-rasterization"></a>
## Растеризация и bitmap

Размер шрифта переводят в масштаб, затем растеризуют отдельный glyph или набор в атлас. Упаковка возвращает координаты размещения; выделенные bitmap и SDF освобождаются соответствующими функциями.

- `text\font\stbtt_BakeFontBitmap`
- `text\font\stbtt_FreeBitmap`
- `text\font\stbtt_FreeSDF`
- `text\font\stbtt_GetBakedQuad`
- `text\font\stbtt_GetPackedQuad`
- `text\font\stbtt_PackBegin` — Инициализировать контекст упаковки в переданном `stbtt_pack_context`.
- `text\font\stbtt_PackEnd` — Очистить контекст упаковки и освободить всю память.
- `text\font\stbtt_PackFontRange` — Создать растровые изображения символов шрифта с индексом `font_index` в `fontdata`; `font_index=0` выбирает первый шрифт.
- `text\font\stbtt_PackFontRanges` — Создать растровые изображения символов для нескольких диапазонов из `ranges`.
- `text\font\stbtt_PackFontRangesGatherRects`
- `text\font\stbtt_PackFontRangesPackRects`
- `text\font\stbtt_PackFontRangesRenderIntoRects` — Отрисовать диапазоны шрифта в размещённые прямоугольники после этапов `GatherRects` и `PackRects`; вместе эти шаги выполняют упаковку, соответствующую `stbtt_PackFontRanges()`.
- `text\font\stbtt_PackSetOversampling` — Повысить качество субпиксельного позиционирования шрифта с помощью oversampling; особенно полезно для мелкого текста.
- `text\font\stbtt_Rasterize`

<a id="purpose-font"></a>
## Шрифты и параметры

Файл может содержать несколько шрифтов. После выбора смещения и инициализации читают имена, общие метрики и ограничения; исходные байты сохраняют на время работы со шрифтом.

- `text\font\stbtt_CompareUTF8toUTF16_bigendian`
- `text\font\stbtt_FindMatchingFont`
- `text\font\stbtt_FindSVGDoc`
- `text\font\stbtt_FreeShape`
- `text\font\stbtt_GetFontBoundingBox` — Получить общую ограничивающую рамку всех символов.
- `text\font\stbtt_GetFontNameDefault`
- `text\font\stbtt_GetFontNameString`
- `text\font\stbtt_GetFontOffsetForIndex` — Получить смещение шрифта по индексу в `.ttf`/`.ttc`; индексы начинаются с 0, при выходе за диапазон возвращается -1.
- `text\font\stbtt_GetNumberOfFonts` — Определить число шрифтов в файле.
- `text\font\stbtt_InitFont` — Подготовить кешированные данные шрифта по его смещению в файле.
- `text\font\stbtt_ScaleForMappingEmToPixels` — Вычислить масштаб, при котором размер EM составляет `pixels` пикселей.
- `text\font\stbtt_ScaleForPixelHeight` — Вычислить масштаб для высоты шрифта `pixels` пикселей.
- `text\font\stbtt_ScaleForPixelWidth` — Вычислить масштаб для ширины шрифта `pixels` пикселей.

[Все группы операторов](../operators.ru.md)
