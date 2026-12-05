# Шрифты

Шрифты — библиотека stb.

[Все группы операторов](../operators.ru.md)

Группа: `text\font`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |

## Содержание

- [Glyph и метрики](#purpose-glyphs)
- [Растеризация и bitmap](#purpose-rasterization)
- [Шрифты и параметры](#purpose-font)

<a id="purpose-glyphs"></a>
## Glyph и метрики

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/catalog/base_stb.lmx#L1626) — Получить глиф символа для последующих операций с ним по индексу глифа.
- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1635) — Выделить одноканальное 8-битное изображение глифа и отрисовать его со сглаживанием в заданном масштабе. Значения от 0 до 255 задают покрытие от прозрачного до непрозрачного; `*width` и `*height` получают размеры. Строки изображения идут сверху вниз, пиксели — слева направо.
- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1636) — Получить границы растрового глифа относительно его начала: ширина `ix1-ix0`, высота `iy1-iy0`, положение верхнего левого угла `(leftSideBearing*scale,iy0)`. В растре ось y направлена вниз, в контуре — вверх.
- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1637) — Получить границы растрового глифа как `stbtt_GetCodepointBitmapBox`, с заданным субпиксельным смещением.
- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1638) — Получить растровый глиф как `stbtt_GetCodepointBitmap`, с заданным субпиксельным смещением.
- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1639) — Получить ограничивающий прямоугольник видимой части глифа в немасштабированных координатах.
- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1640) — Получить немасштабированные метрики: `leftSideBearing` — смещение до левого края символа, `advanceWidth` — шаг до следующей позиции.
- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/catalog/base_stb.lmx#L1641) — Получить дополнительное смещение к шагу между символами `ch1` и `ch2`.
- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/catalog/base_stb.lmx#L1642)
- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/catalog/base_stb.lmx#L1643)
- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/catalog/base_stb.lmx#L1644)
- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1647)
- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1652) — Получить положение и толщину подчёркивания из таблицы `post`.
- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1653)
- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/catalog/base_stb.lmx#L1654) — Получить типографские вертикальные метрики из таблицы OS/2 шрифта TTF для MS/Windows.
- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1655)
- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1656)
- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1657)
- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1658)
- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1659)
- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1660)
- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/catalog/base_stb.lmx#L1661)
- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/catalog/base_stb.lmx#L1662)
- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/catalog/base_stb.lmx#L1663) — Получить SVG-данные символа в `svg` и вернуть их размер; при отсутствии SVG вернуть 0.
- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/catalog/base_stb.lmx#L1664)
- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1665)
- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/catalog/base_stb.lmx#L1666) — Получить пары кернинга шрифта: записать не более `table_length` элементов и вернуть число записанных элементов.
- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/catalog/base_stb.lmx#L1667)
- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1671) — Получить вертикальные метрики шрифта без предварительного создания объекта шрифта.
- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/catalog/base_stb.lmx#L1674)
- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1675) — Отрисовать глиф в переданный буфер `output` с шагом строки `out_stride` байтов и обрезкой по размерам `out_w` и `out_h`.
- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1676) — Отрисовать глиф как `stbtt_MakeCodepointBitmap`, с заданным субпиксельным смещением.
- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/catalog/base_stb.lmx#L1677) — Отрисовать глиф как `stbtt_MakeCodepointBitmapSubpixel`, с предварительной фильтрацией для oversampling.
- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1678)
- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1679)
- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/catalog/base_stb.lmx#L1680)
- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/catalog/base_stb.lmx#L1689) — При `skip != 0` пропускать кодовые точки, для которых в шрифте нет глифа.

<a id="purpose-rasterization"></a>
## Растеризация и bitmap

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1622)
- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1631)
- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/catalog/base_stb.lmx#L1632)
- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/catalog/base_stb.lmx#L1634)
- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/catalog/base_stb.lmx#L1670)
- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/catalog/base_stb.lmx#L1681) — Инициализировать контекст упаковки в переданном `stbtt_pack_context`.
- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/catalog/base_stb.lmx#L1682) — Очистить контекст упаковки и освободить всю память.
- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/catalog/base_stb.lmx#L1683) — Создать растровые изображения символов шрифта с индексом `font_index` в `fontdata`; `font_index=0` выбирает первый шрифт.
- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/catalog/base_stb.lmx#L1684) — Создать растровые изображения символов для нескольких диапазонов из `ranges`.
- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/catalog/base_stb.lmx#L1685)
- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/catalog/base_stb.lmx#L1686)
- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/catalog/base_stb.lmx#L1687) — Отрисовать диапазоны шрифта в размещённые прямоугольники после этапов `GatherRects` и `PackRects`; вместе эти шаги выполняют упаковку, соответствующую `stbtt_PackFontRanges()`.
- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/catalog/base_stb.lmx#L1688) — Повысить качество субпиксельного позиционирования шрифта с помощью oversampling; особенно полезно для мелкого текста.
- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/catalog/base_stb.lmx#L1690)

<a id="purpose-font"></a>
## Шрифты и параметры

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/catalog/base_stb.lmx#L1624)
- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/catalog/base_stb.lmx#L1627)
- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/catalog/base_stb.lmx#L1629)
- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/catalog/base_stb.lmx#L1633)
- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1646) — Получить общую ограничивающую рамку всех символов.
- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/catalog/base_stb.lmx#L1648)
- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/catalog/base_stb.lmx#L1649)
- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/catalog/base_stb.lmx#L1650) — Получить смещение шрифта по индексу в `.ttf`/`.ttc`; индексы начинаются с 0, при выходе за диапазон возвращается -1.
- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/catalog/base_stb.lmx#L1668) — Определить число шрифтов в файле.
- [`text\font\stbtt_InitFont`](../../docs/core_catalog/catalog/base_stb.lmx#L1672) — Подготовить кешированные данные шрифта по его смещению в файле.
- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/catalog/base_stb.lmx#L1691) — Вычислить масштаб, при котором размер EM составляет `pixels` пикселей.
- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/catalog/base_stb.lmx#L1692) — Вычислить масштаб для высоты шрифта `pixels` пикселей.
- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/catalog/base_stb.lmx#L1693) — Вычислить масштаб для ширины шрифта `pixels` пикселей.

[Все группы операторов](../operators.ru.md)
