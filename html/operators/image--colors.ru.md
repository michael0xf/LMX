# Цвета, палитры и форматы пикселей

Цвета, палитры и форматы пикселей — библиотеки cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb и tPNG.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `palette`, `surface`, `img`, `info` | Палитра, связанная с ней поверхность или описание цветового режима. |
| `colors`, `firstcolor`, `ncolors` | Массив цветов, первый изменяемый индекс и число записываемых цветов. |
| `r`, `g`, `b`, `a` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |

- [`image\SDL_CreatePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44791) — Создать палитру с указанным числом цветов.
- [`image\SDL_CreateSurfacePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44959) — Создать палитру и связать её с поверхностью.
- [`image\SDL_DestroyPalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45331) — Освободить палитру, созданную SDL_CreatePalette().
- [`image\SDL_GetSurfacePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49957) — Получить палитру поверхности.
- [`image\SDL_SetPaletteColors`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54834) — Задать диапазон цветов палитры.
- [`image\SDL_SetSurfacePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55165) — Задать палитру поверхности.
- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L170)
- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1439)
- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1574)
- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1600)
- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1616)

<a id="family-colors-layout"></a>
### Каналы и формат пикселя

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Битовые маски каналов и число битов на пиксель. Они описывают размещение компонентов в упакованном значении. |
| `info`, `color`, `source`, `dest` | Описание цветового режима; source/dest задают исходное и целевое описание при копировании. |
| `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |

- [`image\SDL_GetMasksForPixelFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48642) — Получить число битов на пиксель и маски RGBA для указанного формата пикселей.
- [`image\SDL_GetPixelFormatDetails`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48930) — Создать SDL_PixelFormatDetails для указанного формата пикселей.
- [`image\SDL_GetPixelFormatForMasks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48942) — Определить формат пикселей по числу битов на пиксель и маскам RGBA.
- [`image\SDL_GetPixelFormatName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48970) — Получить читаемое имя формата пикселей.
- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L989)
- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1001)
- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1014)
- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1026)
- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1401)
- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1413)
- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1425)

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src`, `dst`, `in`, `out`, `input`, `buffer`, `rawData` | Исходная и целевая поверхность либо память пикселей/компонентов. Convert читает исходные данные и записывает результат в назначение. |
| `arg1`, `arg2`, `arg3` | У SharpYuvOptionsInitInternal: arg1 — матрица RGB→YUV, arg2 — заполняемые настройки, arg3 — версия ABI SharpYUV. |
| `surface`, `img` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `width`, `height`, `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `src_pitch`, `dst_pitch` | Шаг от начала одной строки до начала следующей в байтах. Он учитывает как пиксели, так и промежутки между строками. |
| `r`, `g`, `b`, `a`, `alpha` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `src_format`, `dst_format`, `format`, `mode_in`, `mode_out`, `rgb_bit_depth`, `yuv_bit_depth` | Форматы исходных и выходных компонентов; разрядность задаётся отдельно от количества каналов. |
| `colorspace`, `src_colorspace`, `dst_colorspace`, `src_properties`, `dst_properties`, `props`, `matrix`, `matrix_type`, `yuv_matrix`, `yuv_color_space`, `options`, `info` | Цветовое пространство и параметры преобразования, включая выбранную матрицу RGB/YUV. |
| `rawSize`, `r_ptr`, `g_ptr`, `b_ptr`, `y_ptr`, `u_ptr`, `v_ptr`, `rgb_stride`, `rgb_step`, `y_stride`, `u_stride`, `v_stride`, `bufferlen` | Входная и выходная память. Плоскости RGB/YUV задаются отдельно; stride измеряет шаг строки, rgb_step — расстояние между соседними значениями одного канала. |
| `pixelvalue`, `palette`, `gamma`, `linear`, `flag_true_if_should_convert` | Упакованный пиксель и палитра для извлечения компонентов либо коэффициенты и переключатель преобразования. |

- [`image\SDL_ConvertPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44374) — Скопировать блок пикселей с преобразованием формата.
- [`image\SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44393) — Скопировать блок пикселей с преобразованием формата и цветового пространства.
- [`image\SDL_ConvertSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44416) — Скопировать поверхность в новую с указанным форматом.
- [`image\SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44429) — Скопировать поверхность в новую с указанным форматом и цветовым пространством.
- [`image\SDL_GetRGB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49116) — Получить компоненты RGB пикселя в указанном формате.
- [`image\SDL_GetRGBA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49133) — Получить компоненты RGBA пикселя в указанном формате.
- [`image\SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49865) — Получить дополнительное значение альфа-канала при переносе пикселей.
- [`image\SDL_MapRGB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51899) — Преобразовать компоненты RGB в непрозрачный пиксель указанного формата.
- [`image\SDL_MapRGBA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51915) — Преобразовать компоненты RGBA в пиксель указанного формата.
- [`image\SDL_MapSurfaceRGB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51932) — Преобразовать компоненты RGB в непрозрачный пиксель поверхности.
- [`image\SDL_MapSurfaceRGBA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51947) — Преобразовать компоненты RGBA в пиксель поверхности.
- [`image\SDL_PremultiplyAlpha`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52367) — Предварительно умножить цветовые компоненты блока пикселей на альфа-канал.
- [`image\SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52387) — Предварительно умножить цветовые компоненты поверхности на альфа-канал.
- [`image\SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55084) — Задать дополнительное значение альфа-канала для копирования поверхностей.
- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1333)
- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1346)
- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1373)
- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1400)
- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1301)
- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1412)
- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1425)
- [`image\cp_premultiply`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L327)
- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L723)
- [`image\lodepng_convert`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1079)
- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1550)
- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/base_stb.lm3#L3370)
- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/base_stb.lm3#L3394)
- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/base_stb.lm3#L3431)
- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/base_stb.lm3#L3679)
- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/base_stb.lm3#L6350)
- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/graphics_tpng.lm3#L18)
- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/base_stb.lm3#L3382)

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность, свойство которой читается или меняется. |
| `r`, `g`, `b` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `key`, `enabled` | Цветовой ключ и его включение: пиксели выбранного цвета исключаются при переносе. |
| `colorspace` | Идентификатор цветового пространства поверхности. |

- [`image\SDL_GetSurfaceColorKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49904) — Получить цветовой ключ прозрачного пикселя поверхности.
- [`image\SDL_GetSurfaceColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49917) — Получить дополнительный цветовой множитель при переносе пикселей.
- [`image\SDL_GetSurfaceColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49932) — Получить цветовое пространство поверхности.
- [`image\SDL_SetSurfaceColorKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55123) — Задать цветовой ключ прозрачного пикселя поверхности.
- [`image\SDL_SetSurfaceColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55137) — Задать дополнительный цветовой множитель для копирования поверхностей.
- [`image\SDL_SetSurfaceColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55152) — Задать цветовое пространство поверхности.
- [`image\SDL_SurfaceHasColorKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56173)

<a id="family-colors-statistics"></a>
### Состав цвета и статистика изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `image`, `w`, `h` | Исходные пиксели и размеры изображения. |
| `info`, `mode_in` | Описание цветового режима, по которому читаются пиксели или проверяется тип цвета. |
| `stats` | Изменяемая статистика цветов, накапливаемая при анализе изображения. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1039)
- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1063)
- [`image\njIsColor`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L160)
- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1562)

<a id="family-colors-blend"></a>
### Смешивание цветов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c1` | Адрес изменяемого упакованного цвета. Результат смешивания записывается сюда. |
| `c2` | Накладываемый цвет вместе с его alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/graphics_olive.lm3#L238)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
