# Цвета, палитры и форматы пикселей

Цвета, палитры и форматы пикселей — библиотеки cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb и tPNG.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| tPNG | [Справка](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_tpng.lm3) | Декодирование PNG из буфера байтов в выделенную память RGBA с отдельными выходами ширины и высоты. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-colors"></a>
## Цвета, палитры и форматы пикселей

Формат определяет порядок каналов и размер одного пикселя. Палитра связывает индекс с цветом; преобразование формата переносит сами значения каналов. Например, RGBA8 содержит четыре восьмибитных канала на пиксель.

Один красный цвет в двух представлениях: байтовом RGBA8 и нормализованном массиве из четырёх float.

```lmx
Red:
    [4]u8: bytes [255 0 0 255]
    [4]float: normalized [1.0 0.0 0.0 1.0]
```

<a id="family-colors-palette"></a>
### Палитры и индексы цвета

- `image\SDL_CreatePalette` — Создать палитру с указанным числом цветов.
- `image\SDL_CreateSurfacePalette` — Создать палитру и связать её с поверхностью.
- `image\SDL_DestroyPalette` — Освободить палитру, созданную SDL_CreatePalette().
- `image\SDL_GetSurfacePalette` — Получить палитру поверхности.
- `image\SDL_SetPaletteColors` — Задать диапазон цветов палитры.
- `image\SDL_SetSurfacePalette` — Задать палитру поверхности.
- `image\cp_depallete_indexed_image`
- `image\lodepng_has_palette_alpha`
- `image\lodepng_is_palette_type`
- `image\lodepng_palette_add`
- `image\lodepng_palette_clear`

<a id="family-colors-layout"></a>
### Каналы и формат пикселя

- `image\SDL_GetMasksForPixelFormat` — Получить число битов на пиксель и маски RGBA для указанного формата пикселей.
- `image\SDL_GetPixelFormatDetails` — Создать SDL_PixelFormatDetails для указанного формата пикселей.
- `image\SDL_GetPixelFormatForMasks` — Определить формат пикселей по числу битов на пиксель и маскам RGBA.
- `image\SDL_GetPixelFormatName` — Получить читаемое имя формата пикселей.
- `image\lodepng_color_mode_cleanup`
- `image\lodepng_color_mode_copy`
- `image\lodepng_color_mode_init`
- `image\lodepng_color_mode_make`
- `image\lodepng_get_bpp`
- `image\lodepng_get_channels`
- `image\lodepng_get_raw_size`

<a id="example-capi_40c443e47b01356f"></a>
#### Пример: `image\lodepng_get_bpp`

Восьмибитный RGBA занимает 32 бита на пиксель.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_lodepng\capi_40c443e47b01356f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `info` | Инициализированный `LodePNGColorMode` с `colortype = LCT_RGBA` и `bitdepth = 8`. |

Условия примера:

- Используйте корректно инициализированный режим. После примера освободите принадлежащее ему хранилище палитры.

В проверке примера ожидается: `32`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L61)

<a id="family-colors-convert"></a>
### Преобразование цветов

- `image\SDL_ConvertPixels` — Скопировать блок пикселей с преобразованием формата.
- `image\SDL_ConvertPixelsAndColorspace` — Скопировать блок пикселей с преобразованием формата и цветового пространства.
- `image\SDL_ConvertSurface` — Скопировать поверхность в новую с указанным форматом.
- `image\SDL_ConvertSurfaceAndColorspace` — Скопировать поверхность в новую с указанным форматом и цветовым пространством.
- `image\SDL_GetRGB` — Получить компоненты RGB пикселя в указанном формате.
- `image\SDL_GetRGBA` — Получить компоненты RGBA пикселя в указанном формате.
- `image\SDL_GetSurfaceAlphaMod` — Получить дополнительное значение альфа-канала при переносе пикселей.
- `image\SDL_MapRGB` — Преобразовать компоненты RGB в непрозрачный пиксель указанного формата.
- `image\SDL_MapRGBA` — Преобразовать компоненты RGBA в пиксель указанного формата.
- `image\SDL_MapSurfaceRGB` — Преобразовать компоненты RGB в непрозрачный пиксель поверхности.
- `image\SDL_MapSurfaceRGBA` — Преобразовать компоненты RGBA в пиксель поверхности.
- `image\SDL_PremultiplyAlpha` — Предварительно умножить цветовые компоненты блока пикселей на альфа-канал.
- `image\SDL_PremultiplySurfaceAlpha` — Предварительно умножить цветовые компоненты поверхности на альфа-канал.
- `image\SDL_SetSurfaceAlphaMod` — Задать дополнительное значение альфа-канала для копирования поверхностей.
- `image\SharpYuvComputeConversionMatrix`
- `image\SharpYuvConvert`
- `image\SharpYuvConvertWithOptions`
- `image\SharpYuvGetConversionMatrix`
- `image\SharpYuvGetVersion`
- `image\SharpYuvOptionsInit`
- `image\SharpYuvOptionsInitInternal`
- `image\cp_premultiply`
- `image\lodepng_can_have_alpha`
- `image\lodepng_convert`
- `image\lodepng_is_alpha_type`
- `image\stbi_convert_iphone_png_to_rgb`
- `image\stbi_convert_wchar_to_utf8`
- `image\stbi_hdr_to_ldr_gamma`
- `image\stbi_ldr_to_hdr_gamma`
- `image\stbvox_get_fragment_shader_alpha_only`
- `image\tpng_get_rgba`
- `image\stbi_convert_iphone_png_to_rgb_thread`

<a id="example-capi_fccffc9fb2add23b"></a>
#### Пример: `image\tpng_get_rgba`

Отклонение восьмибайтовой нулевой сигнатуры со сбросом обеих выходных размерностей в ноль.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tpng\capi_fccffc9fb2add23b(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rawData` | Ровно восемь доступных для чтения нулевых байтов. |
| `rawSize` | `8` — Фактическая длина входа в байтах. |
| `w` | Доступный для записи `uint32_t`, первоначально равный 99. |
| `h` | Доступный для записи `uint32_t`, первоначально равный 99. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L60) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L92)

<a id="family-colors-surface-color"></a>
### Цветовой ключ и настройка поверхности

- `image\SDL_GetSurfaceColorKey` — Получить цветовой ключ прозрачного пикселя поверхности.
- `image\SDL_GetSurfaceColorMod` — Получить дополнительный цветовой множитель при переносе пикселей.
- `image\SDL_GetSurfaceColorspace` — Получить цветовое пространство поверхности.
- `image\SDL_SetSurfaceColorKey` — Задать цветовой ключ прозрачного пикселя поверхности.
- `image\SDL_SetSurfaceColorMod` — Задать дополнительный цветовой множитель для копирования поверхностей.
- `image\SDL_SetSurfaceColorspace` — Задать цветовое пространство поверхности.
- `image\SDL_SurfaceHasColorKey`

<a id="family-colors-statistics"></a>
### Состав цвета и статистика изображения

- `image\lodepng_color_stats_init`
- `image\lodepng_compute_color_stats`
- `image\njIsColor`
- `image\lodepng_is_greyscale_type`

<a id="family-colors-blend"></a>
### Смешивание цветов

- `image\olivec_blend_color`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
