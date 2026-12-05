# Декодирование и чтение

Декодирование и чтение — библиотеки cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb и TJpgDec.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Декодирование baseline JPEG в буферы библиотеки. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_qoi.lm3) | Кодирование и декодирование Quite OK Image. |
| TJpgDec | [Справка](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3) | Декодирование baseline JPEG через синхронный обработчик потока и рабочий пул памяти вызывающего. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-decoding"></a>
## Декодирование и чтение

Декодер превращает сжатые байты в пиксели. Сначала прочитайте размеры и формат, затем подготовьте выходную память либо получите её от декодера. Потоковые формы продолжают разбор по мере поступления данных.

<a id="family-decoding-decoder"></a>
### Подготовка декодера и сведения о результате

- `image\WebPAnimDecoderDelete`
- `image\WebPAnimDecoderGetInfo`
- `image\WebPAnimDecoderNew`
- `image\WebPAnimDecoderNewInternal`
- `image\WebPAnimDecoderReset`
- `image\WebPGetFeatures`
- `image\WebPGetFeaturesInternal`
- `image\WebPGetInfo`
- `image\WebPIDecGetRGB`
- `image\WebPIDecGetYUV`
- `image\WebPIDecGetYUVA`
- `image\stbi_zlib_decode_malloc_guesssize_headerflag`
- `image\stbi_zlib_decode_noheader_buffer`
- `image\stbi_zlib_decode_noheader_malloc`

<a id="family-decoding-incremental"></a>
### Чтение кадрами и порциями

- `image\WebPAnimDecoderGetNext`
- `image\WebPAnimDecoderHasMoreFrames`
- `image\WebPIAppend`
- `image\WebPIDecode`
- `image\WebPIDecodedArea`
- `image\WebPIDelete`
- `image\WebPINewDecoder`
- `image\WebPINewRGB`
- `image\WebPINewYUV`
- `image\WebPINewYUVA`
- `image\WebPIUpdate`
- `image\WebPInitDecBuffer`
- `image\WebPInitDecBufferInternal`
- `image\WebPInitDecoderConfig`
- `image\WebPInitDecoderConfigInternal`
- `image\WebPIsAlphaMode`
- `image\WebPIsPremultipliedMode`
- `image\WebPIsRGBMode`
- `image\spng_decode_row`
- `image\spng_decode_scanline`
- `image\stbi_load_gif_from_memory`

<a id="family-decoding-files"></a>
### Чтение из файла или потока

- `image\SDL_LoadBMP` — Загрузить изображение BMP из файла.
- `image\SDL_LoadBMP_IO` — Загрузить изображение BMP из потока SDL с поддержкой изменения позиции.
- `image\SDL_LoadPNG` — Загрузить изображение PNG из файла.
- `image\SDL_LoadPNG_IO` — Загрузить изображение PNG из потока SDL с поддержкой изменения позиции.
- `image\SDL_LoadSurface` — Загрузить изображение BMP или PNG из файла.
- `image\SDL_LoadSurface_IO` — Загрузить изображение BMP или PNG из потока SDL с поддержкой изменения позиции.
- `image\jd_prepare`
- `image\lodepng_decode24_file`
- `image\lodepng_decode32_file`
- `image\lodepng_decode_file`
- `image\lodepng_load_file`
- `image\stbi_load_16_from_callbacks`
- `image\stbi_load_from_callbacks`
- `image\stbi_load_from_file`
- `image\stbi_load_from_file_16`
- `image\stbi_loadf_from_callbacks`
- `image\stbi_loadf_from_file`

<a id="example-capi_2d369764c2d816c7"></a>
#### Пример: `image\jd_prepare`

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

[Пример на LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx#L63) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx#L85)

<a id="family-decoding-memory"></a>
### Декодирование памяти и чтение пикселей

- `image\SDL_ReadSurfacePixel` — Прочитать один пиксель поверхности.
- `image\SDL_ReadSurfacePixelFloat` — Прочитать один пиксель поверхности.
- `image\WebPAnimDecoderGetDemuxer`
- `image\WebPAnimDecoderOptionsInit`
- `image\WebPAnimDecoderOptionsInitInternal`
- `image\WebPDecode`
- `image\WebPDecodeARGB`
- `image\WebPDecodeARGBInto`
- `image\WebPDecodeBGR`
- `image\WebPDecodeBGRA`
- `image\WebPDecodeBGRAInto`
- `image\WebPDecodeBGRInto`
- `image\WebPDecodeRGB`
- `image\WebPDecodeRGBA`
- `image\WebPDecodeRGBAInto`
- `image\WebPDecodeRGBInto`
- `image\WebPDecodeYUV`
- `image\WebPDecodeYUVInto` — Декодировать WebP в YUV непосредственно в заранее выделенные буферы яркости и цветности.
- `image\WebPGetDecoderVersion`
- `image\WebPValidateDecoderConfig`
- `image\bmp_decode`
- `image\bmp_decode_trans` — Декодировать BMP с ограниченной прозрачностью.
- `image\cp_inflate`
- `image\cp_load_blank`
- `image\cp_load_indexed_png`
- `image\cp_load_indexed_png_mem`
- `image\cp_load_png`
- `image\cp_load_png_mem`
- `image\cp_load_png_wh`
- `image\jd_decomp`
- `image\lodepng_decode`
- `image\lodepng_decode24`
- `image\lodepng_decode32`
- `image\lodepng_decode_memory`
- `image\lodepng_decoder_settings_init`
- `image\lodepng_inflate`
- `image\njDecode`
- `image\nsgif_frame_decode` — Декодировать кадр GIF.
- `image\qoi_decode`
- `image\spng_decode_chunks`
- `image\spng_decode_image`
- `image\spng_decoded_image_size`
- `image\stbi_load`
- `image\stbi_load_16`
- `image\stbi_load_16_from_memory`
- `image\stbi_load_from_memory`
- `image\stbi_loadf`
- `image\stbi_loadf_from_memory`
- `image\stbi_set_flip_vertically_on_load`
- `image\stbi_set_flip_vertically_on_load_thread`
- `image\stbi_set_unpremultiply_on_load`
- `image\stbi_set_unpremultiply_on_load_thread`
- `image\stbi_zlib_decode_buffer`
- `image\stbi_zlib_decode_malloc`
- `image\stbi_zlib_decode_malloc_guesssize`

<a id="example-capi_b4fa37c89c11a23d"></a>
#### Пример: `image\WebPGetDecoderVersion`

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

[Пример на LMX](../../docs/core_catalog/bindings/media_libwebp.help.lmx#L40) · [Тест на LMX](../../docs/core_catalog/bindings/media_libwebp.help.lmx#L53)

<a id="example-capi_aaeba1d4aaa853bc"></a>
#### Пример: `image\cp_inflate`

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

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx#L60) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx#L82)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
#### Пример: `image\qoi_decode`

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

[Пример на LMX](../../docs/core_catalog/bindings/graphics_qoi.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_qoi.help.lmx#L81)

<a id="example-capi_990f3d70ee3bd816"></a>
#### Пример: `image\spng_decoded_image_size`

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

[Пример на LMX](../../docs/core_catalog/bindings/graphics_libspng.help.lmx#L56) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_libspng.help.lmx#L78)

<a id="family-decoding-container"></a>
### Подготовка изображения и освобождение буфера

- `image\WebPFreeDecBuffer`
- `image\bmp_analyse` — Проанализировать BMP перед декодированием.
- `image\gd_open_gif`
- `image\ico_analyse` — Проанализировать ICO перед декодированием.
- `image\qoi_read`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
