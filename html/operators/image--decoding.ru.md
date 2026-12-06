# Декодирование и чтение

Декодирование и чтение — библиотеки cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb и TJpgDec.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67935) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1977) | Работа с PNG и распаковка DEFLATE. |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2207) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L60178) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L63513) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L64743) | Декодирование baseline JPEG в буферы библиотеки. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65346) | Кодирование и декодирование Quite OK Image. |
| TJpgDec | [Справка](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73363) | Декодирование baseline JPEG через синхронный обработчик потока и рабочий пул памяти вызывающего. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L61013) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L59821) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L59960) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66063) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-decoding"></a>
## Декодирование и чтение

Декодер превращает сжатые байты в пиксели. Сначала прочитайте размеры и формат, затем подготовьте выходную память либо получите её от декодера. Потоковые формы продолжают разбор по мере поступления данных.

<a id="family-decoding-decoder"></a>
### Подготовка декодера и сведения о результате

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `idec`, `dec_options`, `info`, `features` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `data`, `data_size`, `buffer`, `len`, `ibuffer`, `ilen` | Входные закодированные байты и их длина. У spng_decode_image/row len задаёт ёмкость выходной памяти; spng_decoded_image_size записывает туда требуемый размер. |
| `outlen`, `obuffer`, `olen`, `u`, `v`, `a` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `width`, `height` | Ширина и высота в пикселях: чтение сведений/декодирование заполняет их; cp_load_blank получает требуемый размер пустого изображения. |
| `stride`, `uv_stride`, `a_stride` | Шаг строки пикселей или отдельной плоскости в байтах. GetRGB/GetYUV возвращает шаг вместе с адресами готового результата; Into/New принимает шаг предоставленной памяти. |
| `initial_size`, `parse_header` | Начальная ёмкость выделяемого буфера и признак наличия заголовка zlib. |
| `last_y` | Количество уже декодированных строк, доступных через текущий выходной буфер. |
| `webp_data` | Описание входного массива байтов WebP-анимации. |
| `arg1`, `arg2`, `arg3`, `arg4` | У WebPAnimDecoderNewInternal: данные WebP, настройки, версия ABI. У WebPGetFeaturesInternal: входные байты, их длина, выходные характеристики, версия ABI — в порядке arg1…arg4. |

- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L62928)

  Deletes the WebPAnimDecoder object. Parameters: dec - (in/out) decoder instance to be deleted

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderDelete(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L360) · [demux.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_66075bf45dd6b172).

- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L61205)

  Get global information about the animation. Parameters: dec - (in) decoder instance to get information from. info - (out) global information fetched from the animation.

  **Результат:** True on success.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderGetInfo(dec := input_dec; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L307) · [demux.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_02dde58c9e069586).

- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L61270)

  Creates and initializes a WebPAnimDecoder object. Parameters: webp_data - (in) WebP bitstream. This should remain unchanged during the lifetime of the output WebPAnimDecoder object. dec_options - (in) decoding options. Can be passed NULL to choose reasonable defaults (in particular, color mode MODE_RGBA will be picked).

  **Результат:** A pointer to the newly created WebPAnimDecoder object, or NULL in case of
  parsing error, invalid option or memory error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderNew(webp_data := input_webp_data; dec_options := input_dec_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L281) · [demux.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_95db820e57ddacec).

- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L61253)

  Internal, version-checked, entry point.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderNewInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L277) · [demux.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_e22a86c2433a1f0e).

- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L62936)

  Resets the WebPAnimDecoder object, so that next call to WebPAnimDecoderGetNext() will restart decoding from 1st frame. This would be helpful when all frames need to be decoded multiple times (e.g. info.loop_count times) without destroying and recreating the 'dec' object. Parameters: dec - (in/out) decoder instance to be reset

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderReset(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L341) · [demux.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_98afffb434fd0f73).

- [`image\WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L61907)

  Retrieve features from the bitstream. The *features structure is filled with information gathered from the bitstream. Returns VP8_STATUS_OK when the features are successfully retrieved. Returns VP8_STATUS_NOT_ENOUGH_DATA when more data is needed to retrieve the features from headers. Returns error in other cases. Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

  **Фрагмент исходного примера:**

  ```c
  static WebPInfoStatus ProcessImageChunk(const ChunkData* const chunk_data,
                                          WebPInfo* const webp_info) {
    const uint8_t* data = chunk_data->payload - CHUNK_HEADER_SIZE;
    WebPBitstreamFeatures features;
    const VP8StatusCode vp8_status =
        WebPGetFeatures(data, chunk_data->size, &features);
    if (vp8_status != VP8_STATUS_OK) {
      LOG_ERROR("VP8/VP8L bitstream error.");
      return WEBP_INFO_BITSTREAM_ERROR;
    }
    if (!webp_info->quiet) {
      assert(features.format >= 0 && features.format <= 2);
      printf("  Width: %d\n  Height: %d\n  Alpha: %d\n  Animation: %d\n"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  Источник: [decode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L429) · [decode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c741ecf142d92c30).

- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L61889)

  Internal, version-checked, entry point

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPGetFeaturesInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L425) · [decode.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_16104e47d61a86fa).

- [`image\WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L62081)

  Retrieve basic header information: width, height. This function will also validate the header, returning true on success, false otherwise. '*width' and '*height' are only valid on successful return. Pointers 'width' and 'height' can be passed NULL if deemed irrelevant. Note: The following chunk sequences (before the raw VP8/VP8L data) are considered valid by this function: RIFF + VP8(L) RIFF + VP8X + (optional chunks) + VP8(L) ALPH + VP8 <-- Not a valid WebP format: only allowed for internal purpose. VP8(L) <-- Not a valid WebP format: only allowed for internal purpose.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPGetInfo(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [webp_dec.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L715) · [decode.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7c1bbc2db18b2bae).

- [`image\WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L61425)

  Returns the RGB/A image decoded so far. Returns NULL if output params are not initialized yet. The RGB/A output type corresponds to the colorspace specified during call to WebPINewDecoder() or WebPINewRGB(). *last_y is the index of last decoded row in raster scan order. Some pointers (*last_y, *width etc.) can be NULL if corresponding information is not needed. The values in these pointers are only valid on successful (non-NULL) return.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIDecGetRGB(idec := input_idec; last_y := input_last_y; width := input_width; height := input_height; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L344) · [decode.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c2c085d0415ee669).

- [`image\WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L61502)

  Deprecated alpha-less version of WebPIDecGetYUVA(): it will ignore the alpha information (if present). Kept for backward compatibility.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIDecGetYUV(idec := input_idec; last_y := input_last_y; u := input_u; v := input_v; width := input_width; height := input_height; stride := input_stride; uv_stride := input_uv_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L363) · [decode.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b2d698f8b40eca13).

- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L61476)

  Same as above function to get a YUVA image. Returns pointer to the luma plane or NULL in case of error. If there is no alpha information the alpha pointer '*a' will be returned NULL.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIDecGetYUVA(idec := input_idec; last_y := input_last_y; u := input_u; v := input_v; a := input_a; width := input_width; height := input_height; stride := input_stride; uv_stride := input_uv_stride; a_stride := input_a_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L355) · [decode.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_40d124326ab6c82f).

- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L68425)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(buffer := input_buffer; len := input_len; initial_size := input_initial_size; outlen := input_outlen; parse_header := input_parse_header)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:594](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c66a0c5218e9642b).

- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L70153)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_buffer(obuffer := input_obuffer; olen := input_olen; ibuffer := input_ibuffer; ilen := input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:599](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8762bef6a229dccd).

- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L68446)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_malloc(buffer := input_buffer; len := input_len; outlen := input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:598](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c9689ef6f7256d9e).

<a id="family-decoding-incremental"></a>
### Чтение кадрами и порциями

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `output_buffer` | В WebPINewDecoder — описание WebPDecBuffer; в WebPINewRGB — память пикселей с указанными ёмкостью и шагом строки. |
| `ctx`, `dec`, `idec`, `config` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `data`, `data_size` | Для Append — новая порция байтов; для Update — весь доступный префикс потока. data_size задаёт его текущую длину. |
| `buffer`, `len` | Для stbi_load_gif_from_memory — входные байты GIF и длина. WebPInitDecBuffer инициализирует описание buffer; у spng_decode_row/scanline len — ёмкость выходной строки. |
| `buf`, `timestamp` | WebPAnimDecoderGetNext возвращает адрес кадра и время конца его показа в миллисекундах. Буфер принадлежит декодеру. |
| `left`, `top`, `width`, `height` | Выходные положение и размеры уже декодированной области. |
| `x`, `y`, `z`, `delays`, `comp`, `req_comp` | У stbi_load_gif_from_memory: выходные ширина, высота, число кадров и задержки кадров в миллисекундах; comp сообщает исходные каналы, req_comp выбирает выходные. |
| `out`, `output_buffer_size`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `a_size` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `csp`, `mode` | Число/состав каналов результата. У stbi channels_in_file/comp возвращает число каналов исходного файла, desired_channels/req_comp выбирает выход; bitdepth задаёт биты компонента. |
| `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `a_stride` | Шаг строки пикселей или отдельной плоскости в байтах. GetRGB/GetYUV возвращает шаг вместе с адресами готового результата; Into/New принимает шаг предоставленной памяти. |
| `arg1`, `arg2` | У WebPInitDecBufferInternal/WebPInitDecoderConfigInternal: arg1 — заполняемое описание буфера/конфигурации, arg2 — версия ABI декодера. |

- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L62286)

  Fetch the next frame from 'dec' based on options supplied to WebPAnimDecoderNew(). This will be a fully reconstructed canvas of size 'canvas_width * 4 * canvas_height', and not just the frame sub-rectangle. The returned buffer 'buf' is valid only until the next call to WebPAnimDecoderGetNext(), WebPAnimDecoderReset() or WebPAnimDecoderDelete(). Parameters: dec - (in/out) decoder instance from which the next frame is to be fetched. buf - (out) decoded frame. timestamp - (out) timestamp of the frame in milliseconds.

  **Результат:** False if any of the arguments are NULL, or if there is a parsing or
  decoding error, or if there are no more frames. Otherwise, returns true.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderGetNext(dec := input_dec; buf := input_buf; timestamp := input_timestamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L316) · [demux.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_13a135dceeaaa027).

- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L61055)

  Check if there are more frames left to decode. Parameters: dec - (in) decoder instance to be checked.

  **Результат:** True if 'dec' is not NULL and some frames are yet to be decoded.
  Otherwise, returns false.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderHasMoreFrames(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L332) · [demux.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dfcac8f66bb386c1).

- [`image\WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L62465)

  Copies and decodes the next available data. Returns VP8_STATUS_OK when the image is successfully decoded. Returns VP8_STATUS_SUSPENDED when more data is expected. Returns error in other cases.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIAppend(idec := input_idec; data := input_data; data_size := input_data_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L330) · [decode.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bf53114ed94e0da4).

- [`image\WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L61941)

  Instantiate a new incremental decoder object with the requested configuration. The bitstream can be passed using 'data' and 'data_size' parameter, in which case the features will be parsed and stored into config->input. Otherwise, 'data' can be NULL and no parsing will occur. Note that 'config' can be NULL too, in which case a default configuration is used. If 'config' is not NULL, it must outlive the WebPIDecoder object as some references to its fields will be used. No internal copy of 'config' is made. The return WebPIDecoder object must always be deleted calling WebPIDelete(). Returns NULL in case of error (and config->status will then reflect the error condition, if available).

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIDecode(data := input_data; data_size := input_data_size; config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L491) · [decode.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b7074d203398c28e).

- [`image\WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L61446)

  Generic call to retrieve information about the displayable area. If non NULL, the left/right/width/height pointers are filled with the visible rectangular area so far. Returns NULL in case the incremental decoder object is in an invalid state. Otherwise returns the pointer to the internal representation. This structure is read-only, tied to WebPIDecoder's lifespan and should not be modified.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIDecodedArea(idec := input_idec; left := input_left; top := input_top; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L372) · [decode.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3decc44ce71f3c18).

- [`image\WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L63110)

  Deletes the WebPIDecoder object and associated memory. Must always be called if WebPINewDecoder, WebPINewRGB or WebPINewYUV succeeded.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIDelete(idec := input_idec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L326) · [decode.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bce7062b00b5902f).

- [`image\WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L63077)

  Creates a new incremental decoder with the supplied buffer parameter. This output_buffer can be passed NULL, in which case a default output buffer is used (with MODE_RGB). Otherwise, an internal reference to 'output_buffer' is kept, which means that the lifespan of 'output_buffer' must be larger than that of the returned WebPIDecoder object. The supplied 'output_buffer' content MUST NOT be changed between calls to WebPIAppend() or WebPIUpdate() unless 'output_buffer.is_external_memory' is not set to 0. In such a case, it is allowed to modify the pointers, size and stride of output_buffer.u.RGBA or output_buffer.u.YUVA, provided they remain within valid bounds. All other fields of WebPDecBuffer MUST remain constant between calls. Returns NULL if the allocation failed.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPINewDecoder(output_buffer := input_output_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [idec_dec.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L658) · [decode.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0c211d5c4434c924).

- [`image\WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L61149)

  This function allocates and initializes an incremental-decoder object, which will output the RGB/A samples specified by 'csp' into a preallocated buffer 'output_buffer'. The size of this buffer is at least 'output_buffer_size' and the stride (distance in bytes between two scanlines) is specified by 'output_stride'. Additionally, output_buffer can be passed NULL in which case the output buffer will be allocated automatically when the decoding starts. The colorspace 'csp' is taken into account for allocating this buffer. All other parameters are ignored. Returns NULL if the allocation failed, or if some parameters are invalid.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPINewRGB(csp := input_csp; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [idec_dec.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L712) · [decode.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7ff7f15c485b24fd).

- [`image\WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L62862)

  Deprecated version of the above, without the alpha plane. Kept for backward compatibility.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPINewYUV(luma := input_luma; luma_size := input_luma_size; luma_stride := input_luma_stride; u := input_u; u_size := input_u_size; u_stride := input_u_stride; v := input_v; v_size := input_v_size; v_stride := input_v_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L319) · [decode.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_0059a7469d5b820e).

- [`image\WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L62835)

  This function allocates and initializes an incremental-decoder object, which will output the raw luma/chroma samples into a preallocated planes if supplied. The luma plane is specified by its pointer 'luma', its size 'luma_size' and its stride 'luma_stride'. Similarly, the chroma-u plane is specified by the 'u', 'u_size' and 'u_stride' parameters, and the chroma-v plane by 'v' and 'v_size'. And same for the alpha-plane. The 'a' pointer can be pass NULL in case one is not interested in the transparency plane. Conversely, 'luma' can be passed NULL if no preallocated planes are supplied. In this case, the output buffer will be automatically allocated (using MODE_YUVA) when decoding starts. All parameters are then ignored. Returns NULL if the allocation failed or if a parameter is invalid.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPINewYUVA(luma := input_luma; luma_size := input_luma_size; luma_stride := input_luma_stride; u := input_u; u_size := input_u_size; u_stride := input_u_stride; v := input_v; v_size := input_v_size; v_stride := input_v_stride; a := input_a; a_size := input_a_size; a_stride := input_a_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L302) · [decode.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2cee5b557c32f941).

- [`image\WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L62475)

  A variant of the above function to be used when data buffer contains partial data from the beginning. In this case data buffer is not copied to the internal memory. Note that the value of the 'data' pointer can change between calls to WebPIUpdate, for instance when the data buffer is resized to fit larger data.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIUpdate(idec := input_idec; data := input_data; data_size := input_data_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L336) · [decode.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ef922be3d8759220).

- [`image\WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L63054)

  Initialize the structure as empty. Must be called before any other use. Returns false in case of version mismatch

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPInitDecBuffer(buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L222) · [decode.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_1b850d7d394cb499).

- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L62436)

  Internal, version-checked, entry point

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPInitDecBufferInternal(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer_dec.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/buffer_dec.c#L230) · [decode.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_75c532d2ee127464).

- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L63089)

  Initialize the configuration as empty. This function must always be called first, unless WebPGetFeatures() is to be called. Returns false in case of mismatched version.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPInitDecoderConfig(config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L478) · [decode.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_f5a5d54ac7373102).

- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L62449)

  Internal, version-checked, entry point

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPInitDecoderConfigInternal(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [webp_dec.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L736) · [decode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a70d581cb47c50cf).

- [`image\WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L61032)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIsAlphaMode(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_f6024dfd2dc0da83).

- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L61038)

  Some useful macros:

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIsPremultipliedMode(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L165) · [decode.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_488d43f9ec949f60).

- [`image\WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L61043)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPIsRGBMode(mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2dee8587081f65cc).

- [`image\spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L60720)

  **Фрагмент исходного примера:**

  ```c
  do
  {
      ret = spng_get_row_info(ctx, &row_info);
      if(ret) break;

      ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
  }
  while(!ret);

  if(ret != SPNG_EOI)
  {
      printf("progressive decode error: %s\n", spng_strerror(ret));

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  Источник: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9b1d4c0ba9c35ee1).

- [`image\spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L60728)

  Progressive decode

  **Форма вызова:**

  ```lm2
  image\libspng\spng_decode_scanline(ctx := input_ctx; out := input_out; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ec227e9e25325ecb).

- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68823)

  for stbi_load_from_file, file pointer is left pointing immediately after image

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_gif_from_memory(buffer := input_buffer; len := input_len; delays := input_delays; x := input_x; y := input_y; z := input_z; comp := input_comp; req_comp := input_req_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L471) · [stb_image.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b5b10c442ca2b571).

<a id="family-decoding-files"></a>
### Чтение из файла или потока

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `f`, `file`, `filename`, `src`, `clbk`, `user`, `closeio` | Файл, поток или callbacks чтения; user передаётся callbacks, closeio задаёт закрытие потока после загрузки. |
| `jd` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `out`, `outsize` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `w`, `h` | Ширина и высота в пикселях: чтение сведений/декодирование заполняет их; cp_load_blank получает требуемый размер пустого изображения. |
| `channels_in_file`, `desired_channels`, `bitdepth`, `colortype` | Число/состав каналов результата. У stbi channels_in_file/comp возвращает число каналов исходного файла, desired_channels/req_comp выбирает выход; bitdepth задаёт биты компонента. |
| `x`, `y` | Выходные размеры изображения в stbi_load*. |
| `infunc`, `dev`, `pool`, `sz_pool` | Callback чтения JPEG, его контекст и рабочая память с размером в байтах. pool сохраняется на время работы декодера jd. |

- [`image\LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L66174)

  Load a BMP image from a file.

  **Результат:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\LoadBMP(file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L574) · [SDL_surface.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a7bce868151416f).

- [`image\LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L66651)

  Load a BMP image from a seekable SDL data stream.

  **Результат:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\LoadBMP_IO(src := input_src; closeio := input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L552) · [SDL_surface.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39fc47f9b0415e49).

- [`image\LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L66181)

  Load a PNG image from a file.

  **Результат:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\LoadPNG(file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L670) · [SDL_surface.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1608d6c1b448c77).

- [`image\LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L66659)

  Load a PNG image from a seekable SDL data stream.

  **Результат:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\LoadPNG_IO(src := input_src; closeio := input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L644) · [SDL_surface.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_439de9e0bb774c60).

- [`image\LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L66188)

  Load a BMP or PNG image from a file.

  **Результат:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\LoadSurface(file := input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L533) · [SDL_surface.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a69859430d1651d).

- [`image\LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L66667)

  Load a BMP or PNG image from a seekable SDL data stream.

  **Результат:** a pointer to a new SDL_Surface structure or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\LoadSurface_IO(src := input_src; closeio := input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L512) · [SDL_surface.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_255061f3065f7ac7).

- [`image\jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L73394)

  TJpgDec API functions

  **Форма вызова:**

  ```lm2
  image\tjpgdec\jd_prepare(jd := input_jd; infunc := input_infunc; pool := input_pool; sz_pool := input_sz_pool; dev := input_dev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#method-capi_2d369764c2d816c7).

- [`image\lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L64136)

  Same as lodepng_decode_file, but always decodes to 24-bit RGB raw image.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_decode24_file(out := input_out; w := input_w; h := input_h; filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L181) · [lodepng.h:185](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4ef60fb082640e25).

- [`image\lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L64145)

  Same as lodepng_decode_file, but always decodes to 32-bit RGBA raw image.

  **Фрагмент исходного примера:**

  ```c
  void decodeOneStep(const char* filename) {
    unsigned error;
    unsigned char* image = 0;
    unsigned width, height;

    error = lodepng_decode32_file(&image, &width, &height, filename);
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    /*use image here*/

    free(image);
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:174](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L174) · [lodepng.h:178](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a957778a973168d6).

- [`image\lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L64119)

  Load PNG from disk, from file with given name. Same as the other decode functions, but instead takes a filename as input.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_decode_file(out := input_out; w := input_w; h := input_h; filename := input_filename; colortype := input_colortype; bitdepth := input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:164](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L164) · [lodepng.h:170](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0727a498dc88b698).

- [`image\lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L63922)

  Load a file from disk into buffer. The function allocates the out buffer, and after usage you should free it.

  **Результат:** error code (0 means ok)

  NOTE: Wide-character filenames are not supported, you can use an external method
  to handle such files and decode in-memory.

  **Фрагмент исходного примера:**

  ```c
  unsigned char* image = 0;
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);

  /*use image here*/

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:1168](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1168) · [lodepng.h:1179](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1179)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_849b11263f6983ce).

- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68670)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_16_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:488](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_52b404e7dfec095c).

- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68651)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_63f4398042afd023).

- [`image\stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L68927)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_from_file(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_89715e7a5d12f9cc).

- [`image\stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L68944)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_from_file_16(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_93e91ba8166864dd).

- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68689)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_loadf_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_16e530e2fafb691d).

- [`image\stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L68961)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_loadf_from_file(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8e39fc20fea207ce).

<a id="example-capi_2d369764c2d816c7"></a>
#### Шаблон вызова: `image\jd_prepare`

Поток из 16 нулевых байтов заканчивается до маркера SOI и возвращает JDR_INP.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.JDEC: jd
        c.lmx_graphics_tjpgdec_size_t_JDEC_uint8_t_size_t_cf2deaacdf: infunc
        @: pool
        size_t: sz_pool
        @: dev
        return: c.JRESULT
        run:
            return: image\jd_prepare(jd := jd; infunc := infunc; pool := pool; sz_pool := sz_pool; dev := dev)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `jd` | Writable blank JDEC owned by this fixture. |
| `infunc` | Admitted synchronous C input callback that reads from dev, returns actual bytes consumed, and returns 0 at EOF; it never sends Message to obtain its return value. |
| `pool` | Properly aligned writable 4096-byte work pool. |
| `sz_pool` | `4096` — Actual pool byte capacity. |
| `dev` | Live fixture stream state for exactly 16 zero bytes, initially positioned at offset zero. |

Условия этого примера:

- Keep the callback, stream state and pool alive until the call returns; the expected error depends on reaching stream EOF, not on insufficient pool storage.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2#L63) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2#L80)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-decoding-memory"></a>
### Декодирование памяти и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `dec`, `jd`, `bmp`, `gif`, `config`, `dec_options`, `desc`, `settings` | Состояние декодера, его настройки или выходное описание изображения. Метод Init готовит настройки, Decode читает подготовленное состояние. |
| `data`, `data_size`, `buffer`, `len`, `in`, `insize`, `ibuffer`, `ilen`, `jpeg`, `png_data`, `png_length`, `in_bytes`, `size` | Входные закодированные байты и их длина. У spng_decode_image/row len задаёт ёмкость выходной памяти; spng_decoded_image_size записывает туда требуемый размер. |
| `out`, `outsize`, `outlen`, `obuffer`, `olen`, `output_buffer`, `output_buffer_size`, `out_bytes`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `bitmap` | Результат декодирования: готовый буфер либо выходной указатель на выделенную память. *_size и olen у Into/New ограничивают доступную память в байтах; outsize/outlen возвращают размер выделенного результата. |
| `width`, `height`, `w`, `h` | Ширина и высота в пикселях: чтение сведений/декодирование заполняет их; cp_load_blank получает требуемый размер пустого изображения. |
| `channels`, `channels_in_file`, `desired_channels`, `bitdepth`, `colortype`, `fmt` | Число/состав каналов результата. У stbi channels_in_file/comp возвращает число каналов исходного файла, desired_channels/req_comp выбирает выход; bitdepth задаёт биты компонента. |
| `stride`, `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `uv_stride` | Шаг строки пикселей или отдельной плоскости в байтах. GetRGB/GetYUV возвращает шаг вместе с адресами готового результата; Into/New принимает шаг предоставленной памяти. |
| `filename`, `file_name` | Файл, поток или callbacks чтения; user передаётся callbacks, closeio задаёт закрытие потока после загрузки. |
| `initial_size` | Начальная ёмкость выделяемого буфера и признак наличия заголовка zlib. |
| `surface`, `r`, `g`, `b` | Поверхность SDL и выходные компоненты прочитанного пикселя; параметр a получает alpha. |
| `x`, `y` | В SDL_ReadSurfacePixel — координаты читаемого пикселя; в stbi_load* — выходные ширина и высота изображения. |
| `frame`, `transparent_colour` | Номер декодируемого кадра GIF или цвет, используемый для прозрачных пикселей BMP. |
| `outfunc`, `scale` | Callback вывода JPEG-блоков и коэффициент уменьшения декодируемого изображения. |
| `flags`, `flag_true_if_should_flip`, `flag_true_if_should_unpremultiply` | Флаги декодирования и включение вертикального отражения/снятия premultiplied alpha в stb_image. |
| `arg1`, `arg2` | У WebPAnimDecoderOptionsInitInternal: arg1 — заполняемые настройки анимации, arg2 — версия ABI. |

- [`image\ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L67221)

  Retrieves a single pixel from a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\ReadSurfacePixel(surface := input_surface; x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1657) · [SDL_surface.h:1685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1685)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f49c37b8c186e64).

- [`image\ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L67249)

  Retrieves a single pixel from a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\ReadSurfacePixelFloat(surface := input_surface; x := input_x; y := input_y; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1687) · [SDL_surface.h:1712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c90578d59c7e9bab).

- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L61067)

  Grab the internal demuxer object. Getting the demuxer object can be useful if one wants to use operations only available through demuxer; e.g. to get XMP/EXIF/ICC metadata. The returned demuxer object is owned by 'dec' and is valid only until the next call to WebPAnimDecoderDelete().

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderGetDemuxer(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L349) · [demux.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_18d57f56c95fea96).

- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L62949)

  Should always be called, to initialize a fresh WebPAnimDecoderOptions structure before modification. Returns false in case of version mismatch. WebPAnimDecoderOptionsInit() must have succeeded before using the 'dec_options' object.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInit(dec_options := input_dec_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L267) · [demux.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_942e9c1c9740dc84).

- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L62266)

  Internal, version-checked, entry point.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInitInternal(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [demux.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L263) · [demux.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_30b8d87f1888b07c).

- [`image\WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L61924)

  Non-incremental version. This version decodes the full data at once, taking 'config' into account. Returns decoding status (which should be VP8_STATUS_OK if the decoding was successful). Note that 'config' cannot be NULL.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecode(data := input_data; data_size := input_data_size; config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L505) · [decode.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_591f64bd91e96981).

- [`image\WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L62097)

  Same as WebPDecodeRGBA, but returning A, R, G, B, A, R, G, B... ordered data.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeARGB(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L64) · [decode.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_cc476b7a228e3ee0).

- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L61993)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeARGBInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_7050e504f2cc5009).

- [`image\WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L62106)

  Same as WebPDecodeRGB, but returning B, G, R, B, G, R... ordered data.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeBGR(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L77) · [decode.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_acf44acd46b24af9).

- [`image\WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L62115)

  Same as WebPDecodeRGBA, but returning B, G, R, A, B, G, R, A... ordered data.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeBGRA(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L68) · [decode.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_02837e3b1257497e).

- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L62002)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeBGRAInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c82e687311322e00).

- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L62011)

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeBGRInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_dfc8b2d3fbe836af).

- [`image\WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L62125)

  Same as WebPDecodeRGBA, but returning R, G, B, R, G, B... ordered data. If the bitstream contains transparency, it is ignored.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeRGB(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L72) · [decode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_4b9f63238488dda1).

- [`image\WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L62136)

  Decodes WebP images pointed to by 'data' and returns RGBA samples, along with the dimensions in *width and *height. The ordering of samples in memory is R, G, B, A, R, G, B, A... in scan order (endian-independent). The returned pointer should be deleted calling WebPFree(). Returns NULL in case of error.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeRGBA(data := input_data; data_size := input_data_size; width := input_width; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L56) · [decode.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_bc8d3e78c0477a13).

- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L62023)

  These five functions are variants of the above ones, that decode the image directly into a pre-allocated buffer 'output_buffer'. The maximum storage available in this buffer is indicated by 'output_buffer_size'. If this storage is not sufficient (or an error occurred), NULL is returned. Otherwise, output_buffer is returned, for convenience. The parameter 'output_stride' specifies the distance (in bytes) between scanlines. Hence, output_buffer_size is expected to be at least output_stride x picture-height.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeRGBAInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L95) · [decode.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_c1b65e9bbb83cc6d).

- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L62033)

  RGB and BGR variants. Here too the transparency information, if present, will be dropped and ignored.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeRGBInto(data := input_data; data_size := input_data_size; output_buffer := input_output_buffer; output_buffer_size := input_output_buffer_size; output_stride := input_output_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L113) · [decode.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_45e3764ce25cc545).

- [`image\WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L62061)

  Decode WebP images pointed to by 'data' to Y'UV format(*). The pointer returned is the Y samples buffer. Upon return, *u and *v will point to the U and V chroma data. These U and V buffers need NOT be passed to WebPFree(), unlike the returned Y luma one. The dimension of the U and V planes are both (*width + 1) / 2 and (*height + 1) / 2. Upon return, the Y buffer has a stride returned as '*stride', while U and V have a common stride returned as '*uv_stride'. 'width' and 'height' may be NULL, the other pointers must not be. Returns NULL in case of error. (*) Also named Y'CbCr. See: https://en.wikipedia.org/wiki/YCbCr

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeYUV(data := input_data; data_size := input_data_size; width := input_width; height := input_height; u := input_u; v := input_v; stride := input_stride; uv_stride := input_uv_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L81) · [decode.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_fc1103b16018c4f2).

- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L61975)

  WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers. This function requires the strides to be passed: one for the luma plane and one for each of the chroma ones. The size of each plane buffer is passed as 'luma_size', 'u_size' and 'v_size' respectively. Pointer to the luma plane ('*luma') is returned or NULL if an error occurred during decoding (or because some buffers were found to be too small).

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPDecodeYUVInto(data := input_data; data_size := input_data_size; luma := input_luma; luma_size := input_luma_size; luma_stride := input_luma_stride; u := input_u; u_size := input_u_size; u_stride := input_u_stride; v := input_v; v_size := input_v_size; v_stride := input_v_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L122) · [decode.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_2a8dbbe51df85a97).

- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L62889)

  Return the decoder's version number, packed in hexadecimal using 8bits for each of major/minor/revision. E.g: v2.5.7 is 0x020507.

  **Фрагмент исходного примера:**

  ```c
    } else if (!strcmp(argv[c], "-summary")) {
      show_summary = 1;
    } else if (!strcmp(argv[c], "-bitstream_info")) {
      parse_bitstream = 1;
    } else if (!strcmp(argv[c], "-version")) {
      const int version = WebPGetDecoderVersion();
      printf("WebP Decoder version: %d.%d.%d\n",
             (version >> 16) & 0xff, (version >> 8) & 0xff, version & 0xff);
      FREE_WARGV_AND_RETURN(EXIT_SUCCESS);
    } else {  // Assume the remaining are all input files.
      break;
    }
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN. Source prerequisites: WebP-файл(ы) пользователя, параметры CLI; выходные файлы по явным аргументам.

  Источник: [decode.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L39) · [decode.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_b4fa37c89c11a23d).

- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L61101)

  Returns true if 'config' is non-NULL and all configuration parameters are within their valid ranges.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPValidateDecoderConfig(config := input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L486) · [decode.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_08225e06c96dde3f).

- [`image\bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L59920)

  Decode a BMP

  **Результат:** BMP_OK on success

  **Форма вызова:**

  ```lm2
  image\libnsbmp\bmp_decode(bmp := input_bmp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [libnsbmp.c:1275](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1275) · [libnsbmp.h:192](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_61e3e1c3a25bfd45).

- [`image\bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L59833)

  Decode a BMP using "limited transparency"

  **Результат:** BMP_OK on success

  **Форма вызова:**

  ```lm2
  image\libnsbmp\bmp_decode_trans(bmp := input_bmp; transparent_colour := input_transparent_colour)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [libnsbmp.c:1342](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1342) · [libnsbmp.h:204](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_a70ae5a64bd1bfb3).

- [`image\cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2134)

  return 1 for success, 0 for failures

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_inflate(in := input_in; in_bytes := input_in_bytes; out := input_out; out_bytes := input_out_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_aaeba1d4aaa853bc).

- [`image\cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2022)

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_load_blank(w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_c045a2adb353bc95).

- [`image\cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L1999)

  loads indexed (paletted) pngs, but does not depalette the image into RGBA pixels these two functions return cp_indexed_image_t::pix as 0 in event of errors call free on cp_indexed_image_t::pix when done, or call cp_free_indexed_png

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_load_indexed_png(file_name := input_file_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_d6624ab61d095213).

- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2079)

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_load_indexed_png_mem(png_data := input_png_data; png_length := input_png_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_91c3e3dc9376e220).

- [`image\cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L1987)

  these two functions return cp_image_t::pix as 0 in event of errors call free on cp_image_t::pix when done, or call cp_free_png

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_load_png(file_name := input_file_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_c45af86eae44e39f).

- [`image\cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2068)

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_load_png_mem(png_data := input_png_data; png_length := input_png_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_45d4b590b141bf91).

- [`image\cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2095)

  Reads the w/h of the png without doing any other decompression or parsing.

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_load_png_wh(png_data := input_png_data; png_length := input_png_length; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_1f6c5ef8d872f001).

- [`image\jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L73375)

  **Форма вызова:**

  ```lm2
  image\tjpgdec\jd_decomp(jd := input_jd; outfunc := input_outfunc; scale := input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tjpgdec.md#method-capi_ad25fd77f65640fe).

- [`image\lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L64097)

  Same as lodepng_decode_memory, but uses a LodePNGState to allow custom settings and getting much more information about the PNG image and color mode.

  **Фрагмент исходного примера:**

  ```c

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);

  /*use image here*/
  /*state contains extra information about the PNG such as text chunks, ...*/

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:980](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L980) · [lodepng.h:984](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_35d8146afdd8698b).

- [`image\lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L64065)

  Same as lodepng_decode_memory, but always decodes to 24-bit RGB raw image

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_decode24(out := input_out; w := input_w; h := input_h; in := input_in; insize := input_insize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L159) · [lodepng.h:160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a3f6bf3e99e19775).

- [`image\lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L64075)

  Same as lodepng_decode_memory, but always decodes to 32-bit RGBA raw image

  **Фрагмент исходного примера:**

  ```c
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);

  /*use image here*/

  free(image);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  Источник: [lodepng.h:155](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L155) · [lodepng.h:156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_caf3978dd36bb36a).

- [`image\lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L64046)

  Converts PNG data in memory to raw pixel data. After decoding, its size is w * h * (bytes per pixel) bytes larger than initially. Bytes per pixel depends on colortype and bitdepth. Must be freed after usage with free(*out). Note: for 16-bit per channel colors, uses big endian format like PNG does.

  **Результат:** LodePNG error code (0 means no error).

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_decode_memory(out := input_out; w := input_w; h := input_h; in := input_in; insize := input_insize; colortype := input_colortype; bitdepth := input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:136](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L136) · [lodepng.h:151](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_61b08626f94e1fb0).

- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L64408)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_decoder_settings_init(settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:848](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_55d09ab62f1b7a04).

- [`image\lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L63867)

  Inflate a buffer. Inflate is the decompression step of deflate. Out buffer must be freed after use.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_inflate(out := input_out; outsize := input_outsize; in := input_in; insize := input_insize; settings := input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:1124](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1124) · [lodepng.h:1125](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_68eb03b9f9913253).

- [`image\njDecode`](../../docs/core_catalog/bindings/image.lm2#L64756)

  njDecode: Decode a JPEG image. Decodes a memory dump of a JPEG file into internal buffers. Parameters: jpeg = The pointer to the memory dump. size = The size of the JPEG file.

  **Результат:** The error code in case of failure, or NJ_OK (zero) on success.

  **Форма вызова:**

  ```lm2
  image\nanojpeg\njDecode(jpeg := input_jpeg; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nanojpeg.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L132) · [nanojpeg.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_1fe68c07d348c766).

- [`image\nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L60087)

  Decodes a GIF frame.

  **Результат:** NSGIF_OK on success, or appropriate error otherwise.

  **Форма вызова:**

  ```lm2
  image\libnsgif\nsgif_frame_decode(gif := input_gif; frame := input_frame; bitmap := input_bitmap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gif.c:1950](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1950) · [nsgif.h:348](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.md#method-capi_bf297ee77f7bb39e).

- [`image\qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L65408)

  Decode a QOI image from memory.

  **Форма вызова:**

  ```lm2
  image\qoi\qoi_decode(data := input_data; size := input_size; desc := input_desc; channels := input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [qoi.h:281](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L281) · [qoi.h:289](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_3d56ff4bdb00c6eb).

- [`image\spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L60884)

  **Форма вызова:**

  ```lm2
  image\libspng\spng_decode_chunks(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_8713fcb90bc83a7c).

- [`image\spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L60747)

  Decode

  **Фрагмент исходного примера:**

  ```c
      goto error;
  }*/

  /* Alternatively you can decode the image progressively,
     this requires an initialization step. */
  ret = spng_decode_image(ctx, NULL, 0, fmt, SPNG_DECODE_PROGRESSIVE);

  if(ret)
  {
      printf("progressive spng_decode_image() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  Источник: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ff43f251bf1564b7).

- [`image\spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L60706)

  **Фрагмент исходного примера:**

  ```c

  /* With SPNG_FMT_PNG indexed color images are output as palette indices,
     pick another format to expand them. */
  if(ihdr.color_type == SPNG_COLOR_TYPE_INDEXED) fmt = SPNG_FMT_RGB8;

  ret = spng_decoded_image_size(ctx, fmt, &image_size);

  if(ret) goto error;

  image = malloc(image_size);

  if(image == NULL) goto error;

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  Источник: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_990f3d70ee3bd816).

- [`image\stbi_load`](../../docs/core_catalog/bindings/image.lm2#L68319)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:469](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ef4d228ee73a8300).

- [`image\stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L68336)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_16(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:491](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f3d1c88d30a1d8ac).

- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68778)

  /////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_16_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:482](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L482) · [stb_image.h:487](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1a22a48a124f22b0).

- [`image\stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68758)

  /////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbi_load_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:460](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L460) · [stb_image.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_063ce5573bf961ee).

- [`image\stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L68353)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_loadf(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:504](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e47d197b591ac2dc).

- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68798)

  /////////////////////////////////

  **Форма вызова:**

  ```lm2
  image\stb\stbi_loadf_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:495](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L495) · [stb_image.h:500](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2ecb151984dd9342).

- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L68008)

  flip the image vertically, so the first pixel in the output array is the bottom left

  **Форма вызова:**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load(flag_true_if_should_flip := input_flag_true_if_should_flip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:581](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L581) · [stb_image.h:582](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f6a8bf57c199493f).

- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L68013)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load_thread(flag_true_if_should_flip := input_flag_true_if_should_flip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:589](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8aaf4d9f0d959019).

- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L68023)

  for image formats that explicitly notate that they have premultiplied alpha, we just return the colors as stored in the file. set this flag to force unpremultiplication. results are undefined if the unpremultiply overflow.

  **Форма вызова:**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load(flag_true_if_should_unpremultiply := input_flag_true_if_should_unpremultiply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:572](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L572) · [stb_image.h:575](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe812cfdf83974c7).

- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L68031)

  as above, but only applies to images loaded on the thread that calls the function this function is only available if your compiler supports thread-local variables; calling it will fail to link if your compiler doesn't

  **Форма вызова:**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load_thread(flag_true_if_should_unpremultiply := input_flag_true_if_should_unpremultiply)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:584](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L584) · [stb_image.h:587](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ef438d1748b09964).

- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L70145)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_zlib_decode_buffer(obuffer := input_obuffer; olen := input_olen; ibuffer := input_ibuffer; ilen := input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:596](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a9e633ae3dc3039a).

- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L68439)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_zlib_decode_malloc(buffer := input_buffer; len := input_len; outlen := input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:595](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6769853cc17a587f).

- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L68407)

  ZLIB client - used by PNG, available for other purposes

  **Форма вызова:**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize(buffer := input_buffer; len := input_len; initial_size := input_initial_size; outlen := input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:591](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L591) · [stb_image.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ea955e0063a4c42e).

<a id="example-capi_b4fa37c89c11a23d"></a>
#### Пример: `image\WebPGetDecoderVersion`

Декодер версии 1.6.0 сообщает числовой код 67072.

```lm2
Examples:
    usage:
        return: int
        run:
            return: image\WebPGetDecoderVersion()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_media_libwebp\Examples\usage\run()
```

Условия этого примера:

- This test intentionally identifies the pinned vendored decoder; a different admitted system version requires a separately declared expected version.

Проверка ожидает нативный результат: `67072`.

[Пример LMX](../../docs/core_catalog/bindings/media_libwebp.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/media_libwebp.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_aaeba1d4aaa853bc"></a>
#### Шаблон вызова: `image\cp_inflate`

Распаковка одного несжатого блока DEFLATE с байтами abc.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @: in
        int: in_bytes
        @: out
        int: out_bytes
        return: int
        run:
            return: image\cp_inflate(in := in; in_bytes := in_bytes; out := out; out_bytes := out_bytes)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `in` | Readable bytes [1, 3, 0, 252, 255, 97, 98, 99]: final stored block, LEN = 3, complement 0xFFFC, payload abc. |
| `in_bytes` | `8` — Exact compressed byte count. |
| `out` | A writable native output buffer of exactly three bytes, initially all zero. |
| `out_bytes` | `3` — Output capacity in bytes. |

Условия этого примера:

- Keep both bounded buffers alive through the call; the fixture harness should also compare the decoded output with [97, 98, 99].

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the bytes produced in out. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[97, 98, 99]` |

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2#L65) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2#L87)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_3d56ff4bdb00c6eb"></a>
#### Шаблон вызова: `image\qoi_decode`

Отклонение 22 нулевых байтов как неверного заголовка QOI до выделения памяти под пиксели.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_graphics_qoi_readonly_void_6c3fac0109: data
        int: size
        @c.qoi_desc: desc
        int: channels
        return: @
        run:
            return: image\qoi_decode(data := data; size := size; desc := desc; channels := channels)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Exactly 22 readable bytes, all zero. |
| `size` | `22` — Actual byte length of data. |
| `desc` | Writable live qoi_desc; its fields are not trusted after the rejected header. |
| `channels` | `4` — Request RGBA if input were valid. |

Проверка ожидает нативный результат: `NULL`.

[Пример LMX](../../docs/core_catalog/bindings/graphics_qoi.help.lm2#L59) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_qoi.help.lm2#L75)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_990f3d70ee3bd816"></a>
#### Шаблон вызова: `image\spng_decoded_image_size`

Определение размера RGBA8 для корректного PNG 1 × 1: требуется 4 байта.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.spng_ctx: ctx
        int: fmt
        @size_t: len
        return: int
        run:
            return: image\spng_decoded_image_size(ctx := ctx; fmt := fmt; len := len)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Live decoding spng_ctx supplied with a complete valid 1x1 PNG fixture via spng_set_png_buffer. |
| `fmt` | `1` — SPNG_FMT_RGBA8 in the retained header. |
| `len` | Writable native size_t initialized to a sentinel. |

Условия этого примера:

- Keep the borrowed PNG input bytes alive until the context is freed.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the size_t written through len after the successful return. | `4` |

[Пример LMX](../../docs/core_catalog/bindings/graphics_libspng.help.lm2#L60) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_libspng.help.lm2#L81)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-decoding-container"></a>
### Подготовка изображения и освобождение буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `bmp`, `ico` | Описание BMP либо контейнера ICO, заполняемое анализом входных данных. |
| `data`, `size` | Входные байты BMP/ICO и их длина. |
| `fname`, `filename` | Имя загружаемого файла GIF/QOI. |
| `desc`, `channels` | Выходное описание QOI и требуемое число цветовых каналов. |
| `buffer` | Описание декодированного буфера WebP, память которого освобождает WebPFreeDecBuffer. |

- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L63064)

  Free any memory associated with the buffer. Must always be called last. Note: doesn't free the 'buffer' structure itself.

  **Форма вызова:**

  ```lm2
  image\libwebp\WebPFreeDecBuffer(buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [decode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L228) · [decode.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_d20537252f8d2b7d).

- [`image\bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L59863)

  Analyse a BMP prior to decoding.

  **Результат:** BMP_OK on success or error code on faliure.

  **Форма вызова:**

  ```lm2
  image\libnsbmp\bmp_analyse(bmp := input_bmp; size := input_size; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [libnsbmp.c:1238](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1238) · [libnsbmp.h:161](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_8759baff11e227d5).

- [`image\gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2215)

  **Форма вызова:**

  ```lm2
  image\gifdec\gd_open_gif(fname := input_fname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gifdec.h:45](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.md#method-capi_3f53eb9c0fa1f275).

- [`image\ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L59908)

  Analyse an ICO prior to decoding.

  **Результат:** BMP_OK on success

  **Форма вызова:**

  ```lm2
  image\libnsbmp\ico_analyse(ico := input_ico; size := input_size; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [libnsbmp.c:1260](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1260) · [libnsbmp.h:177](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_2baf7620b7ee73b3).

- [`image\qoi_read`](../../docs/core_catalog/bindings/image.lm2#L65376)

  Read and decode a QOI image from the file system. If channels is 0, the number of channels from the file header is used. If channels is 3 or 4 the output format will be forced into this number of channels.

  **Фрагмент исходного примера:**

  ```c

          pixels = (void *)stbi_load(argv[1], &w, &h, NULL, channels);
  }
  else if (STR_ENDS_WITH(argv[1], ".qoi")) {
          qoi_desc desc;
          pixels = qoi_read(argv[1], &desc, 0);
          channels = desc.channels;
          w = desc.width;
          h = desc.height;
  }

  if (pixels == NULL) {
          printf("Couldn't load/decode %s\n", argv[1]);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Входной PNG/QOI и выходное имя с расширением .png либо .qoi.

  Источник: [qoi.h:255](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L255) · [qoi.h:265](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.md#method-capi_0f9e4e5c78e5c435).

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
