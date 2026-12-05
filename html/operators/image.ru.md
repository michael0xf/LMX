# Изображения

Изображения — библиотеки cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec и tPNG.

[Все группы операторов](../operators.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Штрихкоды](image-barcode.ru.md) — `image\barcode`.
- [Захват изображений](image-capture.ru.md) — `image\capture`.
- [QR-коды](image-code.ru.md) — `image\code`.
- [Графика и GPU](image-gpu.ru.md) — `image\gpu`.
- [Изображения в HDF5](image-hdf5.ru.md) — `image\hdf5`.
- [Графические сцены](image-scene.ru.md) — `image\scene`.
- [Спрайты](image-sprite.ru.md) — `image\sprite`.
- [Векторные изображения SVG](image-svg.ru.md) — `image\svg`.
- [Изображения TIFF](image-tiff.ru.md) — `image\tiff`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Декодирование и чтение](image--decoding.ru.md) | 112 |
| [Цвета, палитры и форматы пикселей](image--colors.ru.md) | 66 |
| [Плитки, воксели и связность](image--tiles.ru.md) | 54 |
| [Кадры и анимация](image--animation.ru.md) | 66 |
| [Метаданные и части файла](image--metadata.ru.md) | 59 |
| [Кодирование и запись](image--encoding.ru.md) | 107 |
| [Контексты, память и диагностика](image--utilities.ru.md) | 85 |

## Содержание

- [Поверхности и пиксельные буферы](#purpose-surfaces)
- [Прямоугольники, области и примитивы](#purpose-geometry)
- [Размер, масштаб и фильтрация](#purpose-resize)

<a id="purpose-surfaces"></a>
## Поверхности и пиксельные буферы

Поверхность хранит размеры, формат пикселей и доступ к их памяти. Создайте или загрузите поверхность, выполните преобразования и освободите её после использования; при копировании области учитывайте формат и шаг строки.

Два непрозрачных пикселя в плотно упакованном RGBA8: красный и зелёный. Размер строки здесь — восемь байтов.

```lmx
Pixels:
    size_t: width 2
    size_t: height 1
    [8]u8: rgba [255 0 0 255 0 255 0 255]
```

<a id="family-surfaces-create"></a>
### Создание и освобождение поверхностей

- `image\SDL_CreateSurface` — Создать поверхность с указанным форматом пикселей.
- `image\SDL_CreateSurfaceFrom` — Создать поверхность с указанным форматом пикселей на основе существующих данных.
- `image\SDL_DestroySurface`
- `image\SDL_DuplicateSurface` — Создать копию поверхности.

<a id="family-surfaces-copy"></a>
### Копирование и заполнение пикселей

- `image\SDL_BlitSurface` — Быстро скопировать исходную поверхность в целевую с отсечением.
- `image\SDL_BlitSurface9Grid` — Скопировать поверхность с масштабированием по сетке 3×3; формат назначения может отличаться.
- `image\SDL_BlitSurfaceTiled` — Скопировать поверхность с повторением плиткой; формат назначения может отличаться.
- `image\SDL_BlitSurfaceUnchecked`
- `image\SDL_ClearSurface` — Очистить поверхность указанным цветом с компонентами с плавающей точкой.
- `image\SDL_FlipSurface` — Отразить поверхность по вертикали или горизонтали.
- `image\SDL_RotateSurface`
- `image\cp_flip_image_horizontal`
- `image\lodepng_info_copy`
- `image\lodepng_state_copy`
- `image\olivec_fill`
- `image\olivec_sprite_copy`

<a id="family-surfaces-access"></a>
### Доступ к памяти поверхности

- `image\SDL_LockSurface` — Подготовить поверхность к прямому доступу к пикселям.
- `image\SDL_UnlockSurface` — Освободить поверхность после прямого доступа к пикселям.

<a id="family-surfaces-settings"></a>
### Параметры поверхности

- `image\SDL_AddSurfaceAlternateImage` — Добавить альтернативную версию поверхности.
- `image\SDL_GetSurfaceBlendMode` — Получить режим смешивания при переносе пикселей.
- `image\SDL_GetSurfaceImages` — Получить массив всех версий поверхности.
- `image\SDL_GetSurfaceProperties` — Получить свойства поверхности.
- `image\SDL_RemoveSurfaceAlternateImages` — Удалить все альтернативные версии поверхности.
- `image\SDL_SetSurfaceBlendMode` — Задать режим смешивания при копировании поверхностей.
- `image\SDL_SetSurfaceRLE` — Задать использование ускорения RLE для поверхности.
- `image\SDL_SurfaceHasAlternateImages`
- `image\SDL_SurfaceHasRLE`
- `image\njGetImageSize`

<a id="family-surfaces-canvas"></a>
### Холст, подобласти и спрайты

- `image\olivec_canvas`
- `image\olivec_sprite_blend`
- `image\olivec_subcanvas`

<a id="family-surfaces-stretch"></a>
### Растяжение поверхности

- `image\SDL_StretchSurface` — Скопировать пиксели между поверхностями с растяжением.

<a id="purpose-geometry"></a>
## Прямоугольники, области и примитивы

Прямоугольники задают области изображения, а операции рисования меняют пиксели холста. Для холста шириной W и высотой H допустимы координаты от 0 до W − 1 и от 0 до H − 1.

<a id="family-geometry-regions"></a>
### Прямоугольники и пересечения

- `image\SDL_FillSurfaceRect` — Быстро залить прямоугольник заданным цветом.
- `image\SDL_FillSurfaceRects` — Быстро залить набор прямоугольников заданным цветом.
- `image\SDL_GetRectAndLineIntersection` — Вычислить пересечение прямоугольника и отрезка.
- `image\SDL_GetRectAndLineIntersectionFloat` — Вычислить пересечение прямоугольника и отрезка с координатами float.
- `image\SDL_GetRectEnclosingPoints` — Вычислить минимальный прямоугольник, охватывающий набор точек.
- `image\SDL_GetRectEnclosingPointsFloat` — Вычислить минимальный прямоугольник, охватывающий набор точек с координатами float.
- `image\SDL_GetRectIntersection` — Вычислить пересечение двух прямоугольников.
- `image\SDL_GetRectIntersectionFloat` — Вычислить пересечение двух прямоугольников с координатами float.
- `image\SDL_GetRectUnion` — Вычислить объединение двух прямоугольников.
- `image\SDL_GetRectUnionFloat` — Вычислить объединение двух прямоугольников с координатами float.
- `image\SDL_GetSurfaceClipRect` — Получить прямоугольник отсечения поверхности.
- `image\SDL_HasRectIntersection` — Проверить пересечение двух прямоугольников.
- `image\SDL_HasRectIntersectionFloat` — Проверить пересечение двух прямоугольников с координатами float.
- `image\SDL_PointInRect` — Проверить принадлежность точки прямоугольнику.
- `image\SDL_PointInRectFloat` — Проверить принадлежность точки прямоугольнику с координатами float.
- `image\SDL_RectEmpty` — Проверить, пуст ли прямоугольник.
- `image\SDL_RectEmptyFloat` — Проверить, пуст ли прямоугольник с координатами float.
- `image\SDL_RectToFRect` — Преобразовать SDL_Rect в SDL_FRect.
- `image\SDL_RectsEqual` — Проверить равенство двух прямоугольников.
- `image\SDL_RectsEqualEpsilon` — Проверить равенство прямоугольников с координатами float с указанным допуском.
- `image\SDL_RectsEqualFloat` — Проверить равенство прямоугольников с координатами float с допуском по умолчанию.
- `image\SDL_SetSurfaceClipRect` — Задать прямоугольник отсечения поверхности.
- `image\olivec_normalize_rect`
- `image\olivec_rect`
- `image\stbrp_pack_rects`

<a id="family-geometry-drawing"></a>
### Рисование фигур

- `image\olivec_circle`
- `image\olivec_ellipse`
- `image\olivec_line`
- `image\olivec_normalize_triangle`
- `image\olivec_pixel_bilinear`
- `image\olivec_sprite_copy_bilinear`
- `image\olivec_triangle`
- `image\olivec_triangle3c`
- `image\olivec_triangle3uv`
- `image\olivec_triangle3uv_bilinear`
- `image\olivec_triangle3z`

<a id="family-geometry-points"></a>
### Проверка координат

- `image\olivec_in_bounds`
- `image\stbvox_get_bounds`

<a id="example-capi_72a92ba9e6bc5650"></a>
#### Пример: `image\olivec_in_bounds`

Проверка, что последняя допустимая координата (1,2) находится внутри холста 2 × 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_olive\capi_72a92ba9e6bc5650(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `oc` | Передаваемый по значению `Olivec_Canvas` для живого буфера пикселей 2×3 с корректным шагом строки; требуется нативное размещение полей структуры. |
| `x` | `1` — Горизонтальная координата пикселя. |
| `y` | `2` — Вертикальная координата пикселя. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L68)

<a id="family-geometry-packing"></a>
### Настройка упаковки прямоугольников

- `image\stbrp_init_target`
- `image\stbrp_setup_allow_out_of_mem`
- `image\stbrp_setup_heuristic`

<a id="family-geometry-barycentric"></a>
### Барицентрические координаты

- `image\olivec_barycentric`

<a id="purpose-resize"></a>
## Размер, масштаб и фильтрация

Масштабирование строит изображение другого размера. Выбор фильтра определяет, как соседние отсчёты участвуют в новом пикселе; формат, число каналов и шаг строк задаются отдельно.

<a id="family-resize-config"></a>
### Фильтры и параметры масштабирования

- `image\stbir_build_samplers`
- `image\stbir_build_samplers_with_splits`
- `image\stbir_free_samplers`
- `image\stbir_resize_init`
- `image\stbir_set_buffer_ptrs`
- `image\stbir_set_datatypes`
- `image\stbir_set_edgemodes`
- `image\stbir_set_filter_callbacks`
- `image\stbir_set_filter_callbacks_new`
- `image\stbir_set_filters`
- `image\stbir_set_input_subrect`
- `image\stbir_set_non_pm_alpha_speed_over_quality`
- `image\stbir_set_output_pixel_subrect`
- `image\stbir_set_pixel_callbacks`
- `image\stbir_set_pixel_layouts`
- `image\stbir_set_pixel_subrect`
- `image\stbir_set_user_data`

<a id="family-resize-resize"></a>
### Выполнение масштабирования

- `image\SDL_BlitSurfaceScaled` — Скопировать поверхность с масштабированием; формат назначения может отличаться.
- `image\SDL_BlitSurfaceTiledWithScale` — Скопировать поверхность с масштабированием и повторением плиткой; формат назначения может отличаться.
- `image\SDL_BlitSurfaceUncheckedScaled`
- `image\SDL_ScaleSurface` — Создать копию поверхности с масштабированием до указанного размера.
- `image\stbi_hdr_to_ldr_scale`
- `image\stbi_ldr_to_hdr_scale`
- `image\stbir_resize`
- `image\stbir_resize_build_profile_info`
- `image\stbir_resize_extended`
- `image\stbir_resize_extended_profile_info`
- `image\stbir_resize_extended_split`
- `image\stbir_resize_float_linear`
- `image\stbir_resize_split_profile_info`
- `image\stbir_resize_uint8_linear`
- `image\stbir_resize_uint8_srgb`

[Все группы операторов](../operators.ru.md)
