# Декодирование и чтение

Декодирование и чтение — библиотеки cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb и TJpgDec.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_gifdec.lmx) |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_libspng.lmx) |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_qoi.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_qoi.lmx) |
| TJpgDec | [Справка](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx) |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Каталог](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx) |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-decoding"></a>
## Декодирование и чтение

- [`image\SDL_LoadBMP`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5560) — Загрузить изображение BMP из файла.
- [`image\SDL_LoadBMP_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5561) — Загрузить изображение BMP из потока SDL с поддержкой изменения позиции.
- [`image\SDL_LoadPNG`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5568) — Загрузить изображение PNG из файла.
- [`image\SDL_LoadPNG_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5569) — Загрузить изображение PNG из потока SDL с поддержкой изменения позиции.
- [`image\SDL_LoadSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5570) — Загрузить изображение BMP или PNG из файла.
- [`image\SDL_LoadSurface_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5571) — Загрузить изображение BMP или PNG из потока SDL с поддержкой изменения позиции.
- [`image\SDL_ReadSurfacePixel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5727) — Прочитать один пиксель поверхности.
- [`image\SDL_ReadSurfacePixelFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5728) — Прочитать один пиксель поверхности.
- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L64)
- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/catalog/media_libwebp.lmx#L65)
- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/catalog/media_libwebp.lmx#L66)
- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/catalog/media_libwebp.lmx#L67)
- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/catalog/media_libwebp.lmx#L68)
- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/catalog/media_libwebp.lmx#L69)
- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L70)
- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L71)
- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L72)
- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/catalog/media_libwebp.lmx#L73)
- [`image\WebPDecode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L94)
- [`image\WebPDecodeARGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L95)
- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L96)
- [`image\WebPDecodeBGR`](../../docs/core_catalog/catalog/media_libwebp.lmx#L97)
- [`image\WebPDecodeBGRA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L98)
- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L99)
- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L100)
- [`image\WebPDecodeRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L101)
- [`image\WebPDecodeRGBA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L102)
- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L103)
- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L104)
- [`image\WebPDecodeYUV`](../../docs/core_catalog/catalog/media_libwebp.lmx#L105)
- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L106) — Декодировать WebP в YUV непосредственно в заранее выделенные буферы яркости и цветности.
- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/catalog/media_libwebp.lmx#L130)
- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L131)
- [`image\WebPGetFeatures`](../../docs/core_catalog/catalog/media_libwebp.lmx#L134)
- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L135)
- [`image\WebPGetInfo`](../../docs/core_catalog/catalog/media_libwebp.lmx#L136)
- [`image\WebPIAppend`](../../docs/core_catalog/catalog/media_libwebp.lmx#L138)
- [`image\WebPIDecGetRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L139)
- [`image\WebPIDecGetYUV`](../../docs/core_catalog/catalog/media_libwebp.lmx#L140)
- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L141)
- [`image\WebPIDecode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L142)
- [`image\WebPIDecodedArea`](../../docs/core_catalog/catalog/media_libwebp.lmx#L143)
- [`image\WebPIDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L144)
- [`image\WebPINewDecoder`](../../docs/core_catalog/catalog/media_libwebp.lmx#L145)
- [`image\WebPINewRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L146)
- [`image\WebPINewYUV`](../../docs/core_catalog/catalog/media_libwebp.lmx#L147)
- [`image\WebPINewYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L148)
- [`image\WebPIUpdate`](../../docs/core_catalog/catalog/media_libwebp.lmx#L149)
- [`image\WebPInitDecBuffer`](../../docs/core_catalog/catalog/media_libwebp.lmx#L150)
- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L151)
- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/catalog/media_libwebp.lmx#L152)
- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L153)
- [`image\WebPIsAlphaMode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L154)
- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L155)
- [`image\WebPIsRGBMode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L156)
- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/catalog/media_libwebp.lmx#L205)
- [`image\bmp_analyse`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L41) — Проанализировать BMP перед декодированием.
- [`image\bmp_decode`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L47)
- [`image\bmp_decode_trans`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L48) — Декодировать BMP с ограниченной прозрачностью.
- [`image\cp_inflate`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L75)
- [`image\cp_load_blank`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L76)
- [`image\cp_load_indexed_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L77)
- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L78)
- [`image\cp_load_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L79)
- [`image\cp_load_png_mem`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L80)
- [`image\cp_load_png_wh`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L81)
- [`image\gd_open_gif`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L46)
- [`image\ico_analyse`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L50) — Проанализировать ICO перед декодированием.
- [`image\jd_decomp`](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx#L42)
- [`image\jd_prepare`](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx#L43)
- [`image\lodepng_decode`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L81)
- [`image\lodepng_decode24`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L82)
- [`image\lodepng_decode24_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L83)
- [`image\lodepng_decode32`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L84)
- [`image\lodepng_decode32_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L85)
- [`image\lodepng_decode_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L86)
- [`image\lodepng_decode_memory`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L87)
- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L88)
- [`image\lodepng_inflate`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L105)
- [`image\lodepng_load_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L114)
- [`image\njDecode`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L53)
- [`image\nsgif_frame_decode`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L50) — Декодировать кадр GIF.
- [`image\qoi_decode`](../../docs/core_catalog/catalog/graphics_qoi.lmx#L46)
- [`image\qoi_read`](../../docs/core_catalog/catalog/graphics_qoi.lmx#L48)
- [`image\spng_decode_chunks`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L50)
- [`image\spng_decode_image`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L51)
- [`image\spng_decode_row`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L52)
- [`image\spng_decode_scanline`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L53)
- [`image\spng_decoded_image_size`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L54)
- [`image\stbcc_query_grid_open`](../../docs/core_catalog/catalog/base_stb.lmx#L612)
- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/catalog/base_stb.lmx#L930)
- [`image\stbi_load`](../../docs/core_catalog/catalog/base_stb.lmx#L955)
- [`image\stbi_load_16`](../../docs/core_catalog/catalog/base_stb.lmx#L956)
- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L957)
- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L958)
- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L959)
- [`image\stbi_load_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L960)
- [`image\stbi_load_from_file_16`](../../docs/core_catalog/catalog/base_stb.lmx#L961)
- [`image\stbi_load_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L962)
- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L963)
- [`image\stbi_loadf`](../../docs/core_catalog/catalog/base_stb.lmx#L964)
- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L965)
- [`image\stbi_loadf_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L966)
- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L967)
- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/catalog/base_stb.lmx#L969)
- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/catalog/base_stb.lmx#L970)
- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/catalog/base_stb.lmx#L971)
- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/catalog/base_stb.lmx#L972)
- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/catalog/base_stb.lmx#L998)
- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/catalog/base_stb.lmx#L999)
- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/catalog/base_stb.lmx#L1000)
- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/catalog/base_stb.lmx#L1001)
- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/catalog/base_stb.lmx#L1002)
- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/catalog/base_stb.lmx#L1003)

<a id="example-capi_aaeba1d4aaa853bc"></a>
### Пример: `image\cp_inflate`

Распаковка одного несжатого блока DEFLATE с байтами abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_png\capi_aaeba1d4aaa853bc(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `in` | Доступные для чтения байты `[1, 3, 0, 252, 255, 97, 98, 99]`: последний несжатый блок, `LEN = 3`, дополнение `0xFFFC`, данные `abc`. |
| `in_bytes` | `8` — Точное число сжатых байтов. |
| `out` | Доступный для записи нативный буфер ровно из трёх байтов, первоначально заполненный нулями. |
| `out_bytes` | `3` — Ёмкость выходного буфера в байтах. |

Условия примера:

- Оба буфера с заданными границами должны жить до завершения вызова. Проверка примера также должна сравнить декодированный результат с `[97, 98, 99]`.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx)

<a id="example-capi_990f3d70ee3bd816"></a>
### Пример: `image\spng_decoded_image_size`

Определение размера RGBA8 для корректного PNG 1 × 1: требуется 4 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_libspng\capi_990f3d70ee3bd816(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Живой декодирующий `spng_ctx`, которому через `spng_set_png_buffer` передан полный корректный PNG размером 1×1. |
| `fmt` | `1` — `SPNG_FMT_RGBA8` из используемого заголовка. |
| `len` | Доступный для записи нативный `size_t`, установленный в контрольное значение. |

Условия примера:

- Заимствованные входные байты PNG должны жить до освобождения контекста.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_libspng.help.lmx)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
### Пример: `image\qoi_decode`

Отклонение 22 нулевых байтов как неверного заголовка QOI до выделения пикселей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_qoi\capi_3d56ff4bdb00c6eb(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Ровно 22 доступных для чтения нулевых байта. |
| `size` | `22` — Фактическая длина данных в байтах. |
| `desc` | Доступный для записи живой `qoi_desc`; после отклонения заголовка его поля не считаются достоверными. |
| `channels` | `4` — Запросить RGBA, если вход окажется корректным. |

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_qoi.help.lmx)

<a id="example-capi_2d369764c2d816c7"></a>
### Пример: `image\jd_prepare`

Поток из 16 нулевых байтов заканчивается до маркера SOI и возвращает JDR_INP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tjpgdec\capi_2d369764c2d816c7(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `jd` | Доступный для записи пустой `JDEC`, принадлежащий этому примеру. |
| `infunc` | Допустимый синхронный callback ввода, читающий из `dev` и возвращающий число фактически прочитанных байтов либо 0 при EOF. Возвращаемое значение вычисляется без обмена Message. |
| `pool` | Корректно выровненный доступный для записи рабочий пул из 4096 байтов. |
| `sz_pool` | `4096` — Фактическая ёмкость пула в байтах. |
| `dev` | Живое состояние потока примера ровно для 16 нулевых байтов, первоначально со смещением 0. |

Условия примера:

- Callback, состояние потока и пул должны жить до возврата из вызова. Ожидаемая ошибка связана с достижением EOF потока, а не с нехваткой памяти пула.
- Требуется явное чтение порядкового значения `JRESULT`: сохранённая модель результата — `NativeValue`.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx)

<a id="example-capi_b4fa37c89c11a23d"></a>
### Пример: `image\WebPGetDecoderVersion`

Декодер версии 1.6.0 сообщает числовой код 67072.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_b4fa37c89c11a23d\invoke()
```

Условия примера:

- Проверка определяет закреплённую поставляемую версию декодера. Для другой подключённой системной версии ожидаемую версию следует задать отдельно.

В проверке примера ожидается: `67072`.

[Пример и проверка результата](../../docs/core_catalog/bindings/media_libwebp.help.lmx)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
