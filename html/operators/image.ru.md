# Изображения

Изображения — библиотеки cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec и tPNG.

[Все группы операторов](../operators.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_olive.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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
| [Декодирование и чтение](image--decoding.ru.md) | 114 |
| [Цвета, палитры и форматы пикселей](image--colors.ru.md) | 61 |
| [Плитки, воксели и связность](image--tiles.ru.md) | 53 |
| [Кадры и анимация](image--animation.ru.md) | 66 |
| [Метаданные и части файла](image--metadata.ru.md) | 59 |
| [Кодирование и запись](image--encoding.ru.md) | 107 |
| [Контексты, память и диагностика](image--utilities.ru.md) | 87 |

## Содержание

- [Поверхности и пиксельные буферы](#purpose-surfaces)
- [Прямоугольники, области и примитивы](#purpose-geometry)
- [Размер, масштаб и фильтрация](#purpose-resize)

<a id="purpose-surfaces"></a>
## Поверхности и пиксельные буферы

- [`image\SDL_AddSurfaceAlternateImage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4642) — Добавить альтернативную версию поверхности.
- [`image\SDL_BlitSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4714) — Быстро скопировать исходную поверхность в целевую с отсечением.
- [`image\SDL_BlitSurface9Grid`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4715) — Скопировать поверхность с масштабированием по сетке 3×3; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceTiled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4717) — Скопировать поверхность с повторением плиткой; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceUnchecked`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4719)
- [`image\SDL_ClearSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4744) — Очистить поверхность указанным цветом с компонентами с плавающей точкой.
- [`image\SDL_CreateSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4814) — Создать поверхность с указанным форматом пикселей.
- [`image\SDL_CreateSurfaceFrom`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4815) — Создать поверхность с указанным форматом пикселей на основе существующих данных.
- [`image\SDL_DestroySurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4873)
- [`image\SDL_DuplicateSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4891) — Создать копию поверхности.
- [`image\SDL_FlipSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4927) — Отразить поверхность по вертикали или горизонтали.
- [`image\SDL_GetSurfaceBlendMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5329) — Получить режим смешивания при переносе пикселей.
- [`image\SDL_GetSurfaceImages`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5334) — Получить массив всех версий поверхности.
- [`image\SDL_GetSurfaceProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5336) — Получить свойства поверхности.
- [`image\SDL_LockSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5582) — Подготовить поверхность к прямому доступу к пикселям.
- [`image\SDL_RemoveSurfaceAlternateImages`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5760) — Удалить все альтернативные версии поверхности.
- [`image\SDL_RotateSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5836)
- [`image\SDL_SetSurfaceBlendMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5967) — Задать режим смешивания при копировании поверхностей.
- [`image\SDL_SetSurfaceRLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5973) — Задать использование ускорения RLE для поверхности.
- [`image\SDL_StretchSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6045) — Скопировать пиксели между поверхностями с растяжением.
- [`image\SDL_SurfaceHasAlternateImages`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6049)
- [`image\SDL_SurfaceHasRLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6051)
- [`image\SDL_UnlockSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6104) — Освободить поверхность после прямого доступа к пикселям.
- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L70)
- [`image\lodepng_info_copy`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L107)
- [`image\lodepng_state_copy`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L121)
- [`image\njGetImageSize`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L69)
- [`image\olivec_canvas`](../../docs/core_catalog/catalog/graphics_olive.lmx#L59)
- [`image\olivec_fill`](../../docs/core_catalog/catalog/graphics_olive.lmx#L62)
- [`image\olivec_sprite_blend`](../../docs/core_catalog/catalog/graphics_olive.lmx#L70)
- [`image\olivec_sprite_copy`](../../docs/core_catalog/catalog/graphics_olive.lmx#L71)
- [`image\olivec_subcanvas`](../../docs/core_catalog/catalog/graphics_olive.lmx#L73)

<a id="purpose-geometry"></a>
## Прямоугольники, области и примитивы

- [`image\SDL_FillSurfaceRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4923) — Быстро залить прямоугольник заданным цветом.
- [`image\SDL_FillSurfaceRects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4924) — Быстро залить набор прямоугольников заданным цветом.
- [`image\SDL_GetRectAndLineIntersection`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5272) — Вычислить пересечение прямоугольника и отрезка.
- [`image\SDL_GetRectAndLineIntersectionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5273) — Вычислить пересечение прямоугольника и отрезка с координатами float.
- [`image\SDL_GetRectEnclosingPoints`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5275) — Вычислить минимальный прямоугольник, охватывающий набор точек.
- [`image\SDL_GetRectEnclosingPointsFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5276) — Вычислить минимальный прямоугольник, охватывающий набор точек с координатами float.
- [`image\SDL_GetRectIntersection`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5277) — Вычислить пересечение двух прямоугольников.
- [`image\SDL_GetRectIntersectionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5278) — Вычислить пересечение двух прямоугольников с координатами float.
- [`image\SDL_GetRectUnion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5279) — Вычислить объединение двух прямоугольников.
- [`image\SDL_GetRectUnionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5280) — Вычислить объединение двух прямоугольников с координатами float.
- [`image\SDL_GetSurfaceClipRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5330) — Получить прямоугольник отсечения поверхности.
- [`image\SDL_HasRectIntersection`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5455) — Проверить пересечение двух прямоугольников.
- [`image\SDL_HasRectIntersectionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5456) — Проверить пересечение двух прямоугольников с координатами float.
- [`image\SDL_PointInRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5676) — Проверить принадлежность точки прямоугольнику.
- [`image\SDL_PointInRectFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5677) — Проверить принадлежность точки прямоугольнику с координатами float.
- [`image\SDL_RectEmpty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5736) — Проверить, пуст ли прямоугольник.
- [`image\SDL_RectEmptyFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5737) — Проверить, пуст ли прямоугольник с координатами float.
- [`image\SDL_RectToFRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5739) — Преобразовать SDL_Rect в SDL_FRect.
- [`image\SDL_RectsEqual`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5740) — Проверить равенство двух прямоугольников.
- [`image\SDL_RectsEqualEpsilon`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5741) — Проверить равенство прямоугольников с координатами float с указанным допуском.
- [`image\SDL_RectsEqualFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5742) — Проверить равенство прямоугольников с координатами float с допуском по умолчанию.
- [`image\SDL_SetSurfaceClipRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5968) — Задать прямоугольник отсечения поверхности.
- [`image\olivec_barycentric`](../../docs/core_catalog/catalog/graphics_olive.lmx#L57)
- [`image\olivec_circle`](../../docs/core_catalog/catalog/graphics_olive.lmx#L60)
- [`image\olivec_ellipse`](../../docs/core_catalog/catalog/graphics_olive.lmx#L61)
- [`image\olivec_in_bounds`](../../docs/core_catalog/catalog/graphics_olive.lmx#L64)
- [`image\olivec_line`](../../docs/core_catalog/catalog/graphics_olive.lmx#L65)
- [`image\olivec_normalize_rect`](../../docs/core_catalog/catalog/graphics_olive.lmx#L66)
- [`image\olivec_normalize_triangle`](../../docs/core_catalog/catalog/graphics_olive.lmx#L67)
- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/catalog/graphics_olive.lmx#L68)
- [`image\olivec_rect`](../../docs/core_catalog/catalog/graphics_olive.lmx#L69)
- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/catalog/graphics_olive.lmx#L72)
- [`image\olivec_triangle`](../../docs/core_catalog/catalog/graphics_olive.lmx#L75)
- [`image\olivec_triangle3c`](../../docs/core_catalog/catalog/graphics_olive.lmx#L76)
- [`image\olivec_triangle3uv`](../../docs/core_catalog/catalog/graphics_olive.lmx#L77)
- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/catalog/graphics_olive.lmx#L78)
- [`image\olivec_triangle3z`](../../docs/core_catalog/catalog/graphics_olive.lmx#L79)
- [`image\stbrp_init_target`](../../docs/core_catalog/catalog/base_stb.lmx#L1479)
- [`image\stbrp_pack_rects`](../../docs/core_catalog/catalog/base_stb.lmx#L1480)
- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/catalog/base_stb.lmx#L1481)
- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/catalog/base_stb.lmx#L1482)
- [`image\stbvox_get_bounds`](../../docs/core_catalog/catalog/base_stb.lmx#L1768)

<a id="example-capi_72a92ba9e6bc5650"></a>
### Пример: `image\olivec_in_bounds`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_olive.help.lmx)

<a id="purpose-resize"></a>
## Размер, масштаб и фильтрация

- [`image\SDL_BlitSurfaceScaled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4716) — Скопировать поверхность с масштабированием; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceTiledWithScale`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4718) — Скопировать поверхность с масштабированием и повторением плиткой; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceUncheckedScaled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4720)
- [`image\SDL_ScaleSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5858) — Создать копию поверхности с масштабированием до указанного размера.
- [`image\hexwave_generate_samples`](../../docs/core_catalog/catalog/base_stb.lmx#L463)
- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L112)
- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/catalog/base_stb.lmx#L935)
- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/catalog/base_stb.lmx#L954)
- [`image\stbir_build_samplers`](../../docs/core_catalog/catalog/base_stb.lmx#L1380)
- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/catalog/base_stb.lmx#L1381)
- [`image\stbir_free_samplers`](../../docs/core_catalog/catalog/base_stb.lmx#L1382)
- [`image\stbir_resize`](../../docs/core_catalog/catalog/base_stb.lmx#L1393)
- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/catalog/base_stb.lmx#L1394)
- [`image\stbir_resize_extended`](../../docs/core_catalog/catalog/base_stb.lmx#L1395)
- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/catalog/base_stb.lmx#L1396)
- [`image\stbir_resize_extended_split`](../../docs/core_catalog/catalog/base_stb.lmx#L1397)
- [`image\stbir_resize_float_linear`](../../docs/core_catalog/catalog/base_stb.lmx#L1398)
- [`image\stbir_resize_init`](../../docs/core_catalog/catalog/base_stb.lmx#L1399)
- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/catalog/base_stb.lmx#L1400)
- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/catalog/base_stb.lmx#L1401)
- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/catalog/base_stb.lmx#L1402)
- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/catalog/base_stb.lmx#L1405)
- [`image\stbir_set_datatypes`](../../docs/core_catalog/catalog/base_stb.lmx#L1406)
- [`image\stbir_set_edgemodes`](../../docs/core_catalog/catalog/base_stb.lmx#L1407)
- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L1408)
- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/catalog/base_stb.lmx#L1409)
- [`image\stbir_set_filters`](../../docs/core_catalog/catalog/base_stb.lmx#L1410)
- [`image\stbir_set_input_subrect`](../../docs/core_catalog/catalog/base_stb.lmx#L1411)
- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/catalog/base_stb.lmx#L1412)
- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/catalog/base_stb.lmx#L1413)
- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L1414)
- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/catalog/base_stb.lmx#L1415)
- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/catalog/base_stb.lmx#L1416)
- [`image\stbir_set_user_data`](../../docs/core_catalog/catalog/base_stb.lmx#L1417)

[Все группы операторов](../operators.ru.md)
