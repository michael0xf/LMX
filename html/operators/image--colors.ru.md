# Цвета, палитры и форматы пикселей

Цвета, палитры и форматы пикселей — библиотеки cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb и tPNG.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L92943) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2669) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L87221) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L88885) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L89024) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| tPNG | [Справка](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L100597) | Декодирование PNG из буфера байтов в выделенную память RGBA с отдельными выходами ширины и высоты. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L84154) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L90609) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L100640) — Создать палитру с указанным числом цветов.
- [`image\CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L100643) — Создать палитру и связать её с поверхностью.
- [`image\DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L100644) — Освободить палитру, созданную SDL_CreatePalette().
- [`image\GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L100671) — Получить палитру поверхности.
- [`image\SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L100705) — Задать диапазон цветов палитры.
- [`image\SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L100712) — Задать палитру поверхности.
- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L100875)
- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L100964)
- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L100974)
- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L100976)
- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L100977)

<a id="family-colors-layout"></a>
### Каналы и формат пикселя

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Битовые маски каналов и число битов на пиксель. Они описывают размещение компонентов в упакованном значении. |
| `info`, `color`, `source`, `dest` | Описание цветового режима; source/dest задают исходное и целевое описание при копировании. |
| `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |

- [`image\GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L100650) — Получить число битов на пиксель и маски RGBA для указанного формата пикселей.
- [`image\GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L100651) — Создать SDL_PixelFormatDetails для указанного формата пикселей.
- [`image\GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L100652) — Определить формат пикселей по числу битов на пиксель и маскам RGBA.
- [`image\GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L100653) — Получить читаемое имя формата пикселей.
- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L100933)
- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L100934)
- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L100935)
- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L100936)
- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L100961)
- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L100962)
- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L100963)

<a id="example-capi_40c443e47b01356f"></a>
#### Пример: `image\lodepng_get_bpp`

Восьмибитный RGBA занимает 32 бита на пиксель.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\lodepng\prepared\lodepng_get_bpp(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `info` | Инициализированный `LodePNGColorMode` с `colortype = LCT_RGBA` и `bitdepth = 8`. |

Условия примера:

- Используйте корректно инициализированный режим. После примера освободите принадлежащее ему хранилище палитры.

В проверке примера ожидается: `32`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L62)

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

- [`image\ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L100636) — Скопировать блок пикселей с преобразованием формата.
- [`image\ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L100637) — Скопировать блок пикселей с преобразованием формата и цветового пространства.
- [`image\ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L100638) — Скопировать поверхность в новую с указанным форматом.
- [`image\ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L100639) — Скопировать поверхность в новую с указанным форматом и цветовым пространством.
- [`image\GetRGB`](../../docs/core_catalog/bindings/image.lm2#L100654) — Получить компоненты RGB пикселя в указанном формате.
- [`image\GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L100655) — Получить компоненты RGBA пикселя в указанном формате.
- [`image\GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L100664) — Получить дополнительное значение альфа-канала при переносе пикселей.
- [`image\MapRGB`](../../docs/core_catalog/bindings/image.lm2#L100682) — Преобразовать компоненты RGB в непрозрачный пиксель указанного формата.
- [`image\MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L100683) — Преобразовать компоненты RGBA в пиксель указанного формата.
- [`image\MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L100684) — Преобразовать компоненты RGB в непрозрачный пиксель поверхности.
- [`image\MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L100685) — Преобразовать компоненты RGBA в пиксель поверхности.
- [`image\PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L100688) — Предварительно умножить цветовые компоненты блока пикселей на альфа-канал.
- [`image\PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L100689) — Предварительно умножить цветовые компоненты поверхности на альфа-канал.
- [`image\SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L100706) — Задать дополнительное значение альфа-канала для копирования поверхностей.
- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L100714)
- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L100715)
- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L100716)
- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L100717)
- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L100718)
- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L100719)
- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L100720)
- [`image\cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L100887)
- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L100912)
- [`image\lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L100940)
- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L100972)
- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L101141)
- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L101143)
- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L101146)
- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L101165)
- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L101266)
- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L101281)
- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L101142)

<a id="example-capi_fccffc9fb2add23b"></a>
#### Пример: `image\tpng_get_rgba`

Отклонение восьмибайтовой нулевой сигнатуры со сбросом обеих выходных размерностей в ноль.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\tpng\prepared\tpng_get_rgba(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rawData` | Ровно восемь доступных для чтения нулевых байтов. |
| `rawSize` | `8` — Фактическая длина входа в байтах. |
| `w` | Доступный для записи `uint32_t`, первоначально равный 99. |
| `h` | Доступный для записи `uint32_t`, первоначально равный 99. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L62) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L93)

<a id="family-colors-surface-color"></a>
### Цветовой ключ и настройка поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность, свойство которой читается или меняется. |
| `r`, `g`, `b` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `key`, `enabled` | Цветовой ключ и его включение: пиксели выбранного цвета исключаются при переносе. |
| `colorspace` | Идентификатор цветового пространства поверхности. |

- [`image\GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L100667) — Получить цветовой ключ прозрачного пикселя поверхности.
- [`image\GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L100668) — Получить дополнительный цветовой множитель при переносе пикселей.
- [`image\GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L100669) — Получить цветовое пространство поверхности.
- [`image\SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L100709) — Задать цветовой ключ прозрачного пикселя поверхности.
- [`image\SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L100710) — Задать дополнительный цветовой множитель для копирования поверхностей.
- [`image\SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L100711) — Задать цветовое пространство поверхности.
- [`image\SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L100723)

<a id="family-colors-statistics"></a>
### Состав цвета и статистика изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `image`, `w`, `h` | Исходные пиксели и размеры изображения. |
| `info`, `mode_in` | Описание цветового режима, по которому читаются пиксели или проверяется тип цвета. |
| `stats` | Изменяемая статистика цветов, накапливаемая при анализе изображения. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L100937)
- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L100939)
- [`image\njIsColor`](../../docs/core_catalog/bindings/image.lm2#L101000)
- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L100973)

<a id="family-colors-blend"></a>
### Смешивание цветов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c1` | Адрес изменяемого упакованного цвета. Результат смешивания записывается сюда. |
| `c2` | Накладываемый цвет вместе с его alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L101016)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
