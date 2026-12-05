# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_libspng.lmx) |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Каталог](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx) |

<a id="purpose-utilities"></a>
## Контексты, память и диагностика

- [`image\WebPFree`](../../docs/core_catalog/catalog/media_libwebp.lmx#L129)
- [`image\WebPMalloc`](../../docs/core_catalog/catalog/media_libwebp.lmx#L157)
- [`image\bmp_create`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L46) — Инициализировать объект растрового изображения перед анализом.
- [`image\bmp_finalise`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L49) — Завершить обработку BMP перед уничтожением объекта.
- [`image\cp_free_indexed_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L71)
- [`image\cp_free_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L72)
- [`image\hexwave_change`](../../docs/core_catalog/catalog/base_stb.lmx#L459)
- [`image\hexwave_create`](../../docs/core_catalog/catalog/base_stb.lmx#L461)
- [`image\hexwave_init`](../../docs/core_catalog/catalog/base_stb.lmx#L464)
- [`image\hexwave_shutdown`](../../docs/core_catalog/catalog/base_stb.lmx#L465)
- [`image\ico_collection_create`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L51) — Инициализировать объект значка перед анализом.
- [`image\ico_finalise`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L52) — Завершить обработку ICO перед уничтожением объекта.
- [`image\ico_find`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L53) — Найти наиболее подходящий BMP в коллекции ICO.
- [`image\lodepng_clear_icc`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L69)
- [`image\lodepng_crc32`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L80)
- [`image\lodepng_get_bpp`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L100)
- [`image\lodepng_get_channels`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L101)
- [`image\lodepng_get_raw_size`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L102)
- [`image\lodepng_info_cleanup`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L106)
- [`image\lodepng_info_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L108)
- [`image\lodepng_inspect`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L109)
- [`image\lodepng_set_icc`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L119)
- [`image\lodepng_state_cleanup`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L120)
- [`image\lodepng_state_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L122)
- [`image\njDone`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L62)
- [`image\njGetHeight`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L67)
- [`image\njGetImage`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L68)
- [`image\njGetWidth`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L71)
- [`image\njInit`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L72)
- [`image\spng_ctx_free`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L47)
- [`image\spng_ctx_new`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L48)
- [`image\spng_ctx_new2`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L49)
- [`image\spng_get_ihdr`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L69)
- [`image\spng_get_image_limits`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L70)
- [`image\spng_get_offs`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L71)
- [`image\spng_get_option`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L72)
- [`image\spng_get_plte`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L74)
- [`image\spng_get_png_buffer`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L75)
- [`image\spng_get_row_info`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L76)
- [`image\spng_set_crc_action`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L92)
- [`image\spng_set_ihdr`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L98)
- [`image\spng_set_image_limits`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L99)
- [`image\spng_set_offs`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L100)
- [`image\spng_set_option`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L101)
- [`image\spng_set_plte`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L103)
- [`image\spng_set_png_buffer`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L104)
- [`image\spng_set_png_file`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L105)
- [`image\spng_set_png_stream`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L106)
- [`image\spng_strerror`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L114)
- [`image\spng_version_string`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L115)
- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/catalog/base_stb.lmx#L523)
- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/catalog/base_stb.lmx#L524)
- [`image\stb_c_lexer_init`](../../docs/core_catalog/catalog/base_stb.lmx#L525)
- [`image\stb_div_eucl`](../../docs/core_catalog/catalog/base_stb.lmx#L529)
- [`image\stb_div_floor`](../../docs/core_catalog/catalog/base_stb.lmx#L530)
- [`image\stb_div_trunc`](../../docs/core_catalog/catalog/base_stb.lmx#L531)
- [`image\stb_include_file`](../../docs/core_catalog/catalog/base_stb.lmx#L539)
- [`image\stb_include_free`](../../docs/core_catalog/catalog/base_stb.lmx#L541)
- [`image\stb_include_string`](../../docs/core_catalog/catalog/base_stb.lmx#L546)
- [`image\stb_include_strings`](../../docs/core_catalog/catalog/base_stb.lmx#L547)
- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/catalog/base_stb.lmx#L548)
- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/catalog/base_stb.lmx#L549)
- [`image\stb_leakcheck_free`](../../docs/core_catalog/catalog/base_stb.lmx#L550)
- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/catalog/base_stb.lmx#L551)
- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/catalog/base_stb.lmx#L552)
- [`image\stb_mod_eucl`](../../docs/core_catalog/catalog/base_stb.lmx#L553)
- [`image\stb_mod_floor`](../../docs/core_catalog/catalog/base_stb.lmx#L554)
- [`image\stb_mod_trunc`](../../docs/core_catalog/catalog/base_stb.lmx#L555)
- [`image\stbi_failure_reason`](../../docs/core_catalog/catalog/base_stb.lmx#L932)
- [`image\stbi_image_free`](../../docs/core_catalog/catalog/base_stb.lmx#L936)
- [`image\stbi_info`](../../docs/core_catalog/catalog/base_stb.lmx#L937)
- [`image\stbi_info2`](../../docs/core_catalog/catalog/base_stb.lmx#L938)
- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L939)
- [`image\stbi_info2_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L940)
- [`image\stbi_info2_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L941)
- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L942)
- [`image\stbi_info_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L943)
- [`image\stbi_info_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L944)
- [`image\stbi_is_16_bit`](../../docs/core_catalog/catalog/base_stb.lmx#L945)
- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L946)
- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L947)
- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L948)
- [`image\stbi_is_hdr`](../../docs/core_catalog/catalog/base_stb.lmx#L949)
- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L950)
- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L951)
- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L952)
- [`image\strkey`](../../docs/core_catalog/catalog/base_stb.lmx#L1795)

<a id="example-capi_6da1feb467611d74"></a>
### Пример: `image\stb_div_eucl`

Евклидово целочисленное деление с неотрицательным остатком.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_stb\capi_6da1feb467611d74(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value_to_be_divided` | `-7` — Знаковое делимое. |
| `value_to_divide_by` | `3` — Положительный ненулевой делитель. |

В проверке примера ожидается: `-3`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_stb.help.lmx)

<a id="example-capi_40c443e47b01356f"></a>
### Пример: `image\lodepng_get_bpp`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx)

<a id="example-capi_ce856e10ad48ded1"></a>
### Пример: `image\njGetWidth`

Чтение ширины 16 после успешного декодирования baseline JPEG 16 × 8.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nanojpeg\capi_ce856e10ad48ded1(request := activeRequest)
```

Условия примера:

- Перед вызовом этого метода чтения без аргументов пример выполняет `njInit` и успешно декодирует полный baseline JPEG размером 16×8.
- Изолируйте глобальный декодер от параллельных вызовов декодирования и завершения. Освободите его буферы через `njDone`.

В проверке примера ожидается: `16`.

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx)

<a id="example-capi_f7586062245cbde5"></a>
### Пример: `image\ico_find`

Выбор точного размера 32 × 32 из разобранного ICO с изображениями 16 × 16 и 32 × 32.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsbmp\capi_f7586062245cbde5(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ico` | Живой `ico_collection`, инициализированный с корректными callback растровых изображений и успешно обработанный `ico_analyse` на полном ICO с двумя изображениями 16×16 и 32×32. |
| `width` | `32` — Требуемая ширина значка. |
| `height` | `32` — Требуемая высота значка. |

Условия примера:

- Возвращённый `bmp_image` заимствован у коллекции. Байты ICO и коллекция должны оставаться живыми; затем завершите работу коллекции.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
